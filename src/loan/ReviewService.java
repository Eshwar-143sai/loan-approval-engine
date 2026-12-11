package loan;

import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.locks.ReentrantLock;

/**
 * Day 5 concurrency: several "loan officer" threads drain the shared ReviewQueue.
 * A ReentrantLock guards the queue and the shared counters, so no application is
 * processed twice and the statistics stay consistent (no lost updates).
 * Rule evaluation itself runs OUTSIDE the lock, so officers really work in parallel.
 */
public class ReviewService {
    private final ReentrantLock lock = new ReentrantLock();
    private final EligibilityEngine engine;
    private int approved, rejected;
    private final List<String> log = new ArrayList<>();

    public ReviewService(EligibilityEngine engine) { this.engine = engine; }

    public String processAll(ReviewQueue queue, Map<Integer, Applicant> applicants, int officers) throws InterruptedException {
        approved = 0; rejected = 0; log.clear();
        ExecutorService pool = Executors.newFixedThreadPool(officers);
        for (int o = 1; o <= officers; o++) {
            final String officer = "Officer-" + o;
            pool.submit(() -> {
                while (true) {
                    LoanApplication app;
                    lock.lock();
                    try { app = queue.poll(); } finally { lock.unlock(); }
                    if (app == null) return;

                    engine.evaluate(applicants.get(app.getApplicantId()), app);   // parallel work

                    lock.lock();
                    try {
                        if (app.getStatus() == Status.APPROVED) approved++; else rejected++;
                        log.add(String.format("%s -> App#%d %s (%s)", officer, app.getId(), app.getStatus(), app.getReason()));
                    } finally { lock.unlock(); }
                }
            });
        }
        pool.shutdown();
        pool.awaitTermination(30, TimeUnit.SECONDS);

        StringBuilder sb = new StringBuilder();
        log.forEach(s -> sb.append("  ").append(s).append('\n'));
        sb.append(String.format("Processed %d applications: %d approved, %d rejected%n", approved + rejected, approved, rejected));
        return sb.toString();
    }
}
