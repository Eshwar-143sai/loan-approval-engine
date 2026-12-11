package loan;

import java.util.List;

/** Concrete policy rules implementing EligibilityRule. */
public final class Rules {
    private Rules() {}

    public static List<EligibilityRule> defaultRules() {
        return List.of(new AgeRule(), new CreditScoreRule(650), new IncomeMultipleRule(60), new FoirRule(0.50));
    }

    static class AgeRule implements EligibilityRule {
        public String name() { return "Age"; }
        public String check(Applicant a, LoanApplication l) {
            if (a.getAge() < 21) return "Age below 21";
            if (a.getAge() + l.getTenureMonths() / 12 > 65) return "Loan would end after age 65";
            return null;
        }
    }

    static class CreditScoreRule implements EligibilityRule {
        private final int min;
        CreditScoreRule(int min) { this.min = min; }
        public String name() { return "CreditScore"; }
        public String check(Applicant a, LoanApplication l) {
            return a.getCreditScore() < min ? "Credit score " + a.getCreditScore() + " < " + min : null;
        }
    }

    static class IncomeMultipleRule implements EligibilityRule {
        private final int multiple;
        IncomeMultipleRule(int multiple) { this.multiple = multiple; }
        public String name() { return "IncomeMultiple"; }
        public String check(Applicant a, LoanApplication l) {
            return l.getAmount() > a.getMonthlyIncome() * multiple ? "Amount exceeds " + multiple + "x monthly income" : null;
        }
    }

    /** FOIR = fixed obligations to income ratio. */
    static class FoirRule implements EligibilityRule {
        private final double max;
        FoirRule(double max) { this.max = max; }
        public String name() { return "FOIR"; }
        public String check(Applicant a, LoanApplication l) {
            double foir = (a.getExistingEmi() + l.getEmi()) / a.getMonthlyIncome();
            return foir > max ? String.format("FOIR %.0f%% > %.0f%%", foir * 100, max * 100) : null;
        }
    }
}
