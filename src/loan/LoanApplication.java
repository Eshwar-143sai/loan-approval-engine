package loan;

/** A loan request. Risk score (0 = safest, 100 = riskiest) drives queue priority and interest rate. */
public class LoanApplication {
    private final int id;
    private final int applicantId;
    private final LoanType type;
    private final double amount;
    private final int tenureMonths;
    private final double riskScore;
    private double interestRate;
    private double emi;
    private Status status = Status.PENDING;
    private String reason = "-";

    public LoanApplication(int id, int applicantId, LoanType type, double amount, int tenureMonths, double riskScore) {
        this.id = id; this.applicantId = applicantId; this.type = type;
        this.amount = amount; this.tenureMonths = tenureMonths; this.riskScore = riskScore;
        this.interestRate = type.baseRate + riskScore / 100.0 * 2.0;      // risk-based pricing: up to +2%
        this.emi = EmiCalculator.emi(amount, interestRate, tenureMonths);
    }

    /** Factory: computes risk from the applicant's credit score and debt-to-income ratio. */
    public static LoanApplication create(int id, Applicant a, LoanType type, double amount, int tenureMonths) {
        double baseEmi = EmiCalculator.emi(amount, type.baseRate, tenureMonths);
        double dti = (a.getExistingEmi() + baseEmi) / a.getMonthlyIncome();
        double creditRisk = (900 - a.getCreditScore()) / 6.0;           // 300 -> 100, 900 -> 0
        double risk = 0.6 * creditRisk + 0.4 * Math.min(dti, 1.0) * 100;
        risk = Math.max(0, Math.min(100, risk));
        return new LoanApplication(id, a.getId(), type, amount, tenureMonths, Math.round(risk * 10) / 10.0);
    }

    public int getId() { return id; }
    public int getApplicantId() { return applicantId; }
    public LoanType getType() { return type; }
    public double getAmount() { return amount; }
    public int getTenureMonths() { return tenureMonths; }
    public double getRiskScore() { return riskScore; }
    public double getInterestRate() { return interestRate; }
    public double getEmi() { return emi; }
    public Status getStatus() { return status; }
    public String getReason() { return reason; }

    public void decide(Status s, String reason) { this.status = s; this.reason = reason; }

    public String toCsv() {
        return id + "," + applicantId + "," + type + "," + amount + "," + tenureMonths + "," + riskScore + "," + status + "," + reason.replace(",", ";");
    }

    public static LoanApplication fromCsv(String line) {
        String[] p = line.split(",", 8);
        LoanApplication l = new LoanApplication(Integer.parseInt(p[0]), Integer.parseInt(p[1]), LoanType.valueOf(p[2]),
                Double.parseDouble(p[3]), Integer.parseInt(p[4]), Double.parseDouble(p[5]));
        l.decide(Status.valueOf(p[6]), p[7]);
        return l;
    }

    @Override public String toString() {
        return String.format("App#%-3d applicant=%-3d %-9s Rs.%,10.0f %3dm risk=%5.1f rate=%5.2f%% EMI=%,9.0f %-8s %s",
                id, applicantId, type, amount, tenureMonths, riskScore, interestRate, emi, status, reason);
    }
}
