package loan;

/** Day 5 (OOP): immutable value class describing a loan applicant. */
public class Applicant {
    private final int id;
    private final String name;
    private final int age;
    private final double monthlyIncome;
    private final int creditScore;      // 300 - 900 (CIBIL style)
    private final double existingEmi;   // EMIs already being paid every month

    public Applicant(int id, String name, int age, double monthlyIncome, int creditScore, double existingEmi) {
        this.id = id; this.name = name; this.age = age;
        this.monthlyIncome = monthlyIncome; this.creditScore = creditScore; this.existingEmi = existingEmi;
    }

    public int getId() { return id; }
    public String getName() { return name; }
    public int getAge() { return age; }
    public double getMonthlyIncome() { return monthlyIncome; }
    public int getCreditScore() { return creditScore; }
    public double getExistingEmi() { return existingEmi; }

    public String toCsv() {
        return id + "," + name.replace(",", " ") + "," + age + "," + monthlyIncome + "," + creditScore + "," + existingEmi;
    }

    public static Applicant fromCsv(String line) {
        String[] p = line.split(",");
        return new Applicant(Integer.parseInt(p[0]), p[1], Integer.parseInt(p[2]),
                Double.parseDouble(p[3]), Integer.parseInt(p[4]), Double.parseDouble(p[5]));
    }

    @Override public String toString() {
        return String.format("#%d %-14s age=%d income=%,.0f credit=%d existingEMI=%,.0f",
                id, name, age, monthlyIncome, creditScore, existingEmi);
    }
}
