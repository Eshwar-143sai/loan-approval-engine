package loan;

/** EMI = P * r * (1+r)^n / ((1+r)^n - 1), r = annualRate / 12 / 100. */
public final class EmiCalculator {
    private EmiCalculator() {}

    public static double emi(double principal, double annualRatePct, int months) {
        double r = annualRatePct / 12.0 / 100.0;
        if (r == 0) return principal / months;
        double pow = Math.pow(1 + r, months);
        return principal * r * pow / (pow - 1);
    }
}
