"""Day 5 concurrency: several loan-officer threads drain the shared heap.
A threading.Lock guards the queue and the shared counters, so no application is
processed twice and no counter update is lost. Rule evaluation runs OUTSIDE the lock."""
import threading
import time
from .models import Status


class ReviewService:
    def __init__(self, engine):
        self.engine = engine
        self.lock = threading.Lock()
        self.approved = 0
        self.rejected = 0
        self.log = []

    def process_all(self, queue, applicants, officers=3):
        self.approved = self.rejected = 0
        self.log = []

        def officer_work(name):
            while True:
                with self.lock:                      # critical section 1: take next application
                    app = queue.poll()
                if app is None:
                    return
                time.sleep(0.05)       # simulates a slow credit-bureau lookup (lets threads overlap)
                self.engine.evaluate(applicants[app.applicant_id], app)   # parallel part
                with self.lock:                      # critical section 2: update shared state
                    if app.status is Status.APPROVED:
                        self.approved += 1
                    else:
                        self.rejected += 1
                    self.log.append(f"{name} -> App#{app.id} {app.status.value} ({app.reason})")

        threads = [threading.Thread(target=officer_work, args=(f"Officer-{i}",)) for i in range(1, officers + 1)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        lines = ["  " + s for s in self.log]
        lines.append(f"Processed {self.approved + self.rejected} applications: "
                     f"{self.approved} approved, {self.rejected} rejected")
        return "\n".join(lines)
