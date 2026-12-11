package loan;

import java.util.ArrayList;
import java.util.List;

/** Runs all rules; the loan is APPROVED only when every rule passes. Stateless, so it is thread-safe. */
public class EligibilityEngine {
    private final List<EligibilityRule> rules;

    public EligibilityEngine(List<EligibilityRule> rules) { this.rules = rules; }

    public void evaluate(Applicant a, LoanApplication l) {
        List<String> failures = new ArrayList<>();
        for (EligibilityRule r : rules) {
            String res = r.check(a, l);
            if (res != null) failures.add(res);
        }
        if (failures.isEmpty()) l.decide(Status.APPROVED, "All checks passed");
        else l.decide(Status.REJECTED, String.join(" | ", failures));
    }
}
