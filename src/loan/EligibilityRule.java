package loan;

/** Day 5 (OOP interface): every bank policy is a pluggable rule. Return null = pass, otherwise the rejection reason. */
public interface EligibilityRule {
    String name();
    String check(Applicant applicant, LoanApplication application);
}
