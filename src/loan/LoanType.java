package loan;

public enum LoanType {
    HOME(8.5, 360), CAR(9.5, 84), EDUCATION(9.0, 120), PERSONAL(12.0, 60);

    public final double baseRate;     // % per annum
    public final int maxTenureMonths;

    LoanType(double baseRate, int maxTenureMonths) { this.baseRate = baseRate; this.maxTenureMonths = maxTenureMonths; }
}
