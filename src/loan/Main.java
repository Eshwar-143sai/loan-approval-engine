package loan;

import java.util.*;

/** Day 1: menu-driven Loan Approval Engine (functions + loops + file handling). */
public class Main {
    private static final Map<Integer, Applicant> applicants = new TreeMap<>();
    private static final Map<Integer, LoanApplication> applications = new TreeMap<>();
    private static final FileStore store = new FileStore("data");
    private static final EligibilityEngine engine = new EligibilityEngine(Rules.defaultRules());
    private static final ReviewService service = new ReviewService(engine);
    private static Scanner in;

    public static void main(String[] args) throws Exception {
        in = new Scanner(System.in);
        store.load(applicants, applications);
        System.out.println("=== Loan Approval Engine === (" + applicants.size() + " applicants, " + applications.size() + " applications loaded)");
        boolean running = true;
        while (running) {
            printMenu();
            switch (readInt("Choice: ")) {
                case 1 -> registerApplicant();
                case 2 -> applyForLoan();
                case 3 -> viewApplications();
                case 4 -> searchApplication();
                case 5 -> rankByRisk();
                case 6 -> emiCalculator();
                case 7 -> processPending();
                case 8 -> { store.save(applicants, applications); System.out.println("Saved. Goodbye!"); running = false; }
                default -> System.out.println("Invalid choice, try again.");
            }
        }
    }

    static void printMenu() {
        System.out.println("\n1. Register applicant      5. Rank applications by risk (merge sort)");
        System.out.println("2. Apply for a loan        6. EMI calculator");
        System.out.println("3. View all applications   7. Process pending queue (multi-officer threads)");
        System.out.println("4. Search by application   8. Save & exit");
    }

    static void registerApplicant() {
        int id = applicants.isEmpty() ? 1 : Collections.max(applicants.keySet()) + 1;
        String name = readLine("Name: ");
        int age = readInt("Age: ");
        double income = readDouble("Monthly income (Rs): ");
        int credit = readInt("Credit score (300-900): ");
        double emi = readDouble("Existing monthly EMIs (Rs): ");
        if (age <= 0 || income <= 0 || credit < 300 || credit > 900 || emi < 0) {
            System.out.println("Invalid values, applicant not registered.");
            return;
        }
        applicants.put(id, new Applicant(id, name, age, income, credit, emi));
        System.out.println("Registered applicant #" + id);
    }

    static void applyForLoan() {
        Applicant a = applicants.get(readInt("Applicant id: "));
        if (a == null) { System.out.println("No such applicant."); return; }
        System.out.println("Loan types: " + Arrays.toString(LoanType.values()));
        LoanType type;
        try { type = LoanType.valueOf(readLine("Type: ").toUpperCase()); }
        catch (IllegalArgumentException e) { System.out.println("Unknown loan type."); return; }
        double amount = readDouble("Amount (Rs): ");
        int tenure = readInt("Tenure in months (max " + type.maxTenureMonths + "): ");
        if (amount <= 0 || tenure <= 0 || tenure > type.maxTenureMonths) { System.out.println("Invalid amount/tenure."); return; }
        int id = applications.isEmpty() ? 1 : Collections.max(applications.keySet()) + 1;
        LoanApplication l = LoanApplication.create(id, a, type, amount, tenure);
        applications.put(id, l);
        System.out.println("Submitted as PENDING:\n  " + l);
    }

    static void viewApplications() {
        if (applications.isEmpty()) { System.out.println("No applications yet."); return; }
        applications.values().forEach(l -> System.out.println(l));
    }

    static void searchApplication() {
        List<LoanApplication> sorted = Algorithms.mergeSort(new ArrayList<>(applications.values()),
                Comparator.comparingInt(LoanApplication::getId));
        LoanApplication l = Algorithms.binarySearch(sorted, readInt("Application id: "));
        System.out.println(l == null ? "Not found." : l.toString());
    }

    static void rankByRisk() {
        List<LoanApplication> ranked = Algorithms.mergeSort(new ArrayList<>(applications.values()),
                Comparator.comparingDouble(LoanApplication::getRiskScore));
        System.out.println("Safest -> riskiest:");
        ranked.forEach(l -> System.out.println("  " + l));
    }

    static void emiCalculator() {
        double p = readDouble("Principal (Rs): ");
        double r = readDouble("Annual rate (%): ");
        int n = readInt("Months: ");
        if (p <= 0 || r < 0 || n <= 0) { System.out.println("Invalid input."); return; }
        double emi = EmiCalculator.emi(p, r, n);
        System.out.printf("EMI = Rs.%,.2f | total payable = Rs.%,.2f | interest = Rs.%,.2f%n", emi, emi * n, emi * n - p);
    }

    static void processPending() throws InterruptedException {
        ReviewQueue q = new ReviewQueue();
        applications.values().stream().filter(l -> l.getStatus() == Status.PENDING).forEach(q::add);
        if (q.isEmpty()) { System.out.println("No pending applications."); return; }
        System.out.println(service.processAll(q, applicants, 3));
    }

    // ---------- input helpers (loop until valid) ----------
    static String readLine(String prompt) { System.out.print(prompt); return in.hasNextLine() ? in.nextLine().trim() : ""; }

    static int readInt(String prompt) {
        while (true) {
            if (!in.hasNextLine() && prompt.equals("Choice: ")) return 8;   // EOF -> save & exit
            try { return Integer.parseInt(readLine(prompt)); }
            catch (NumberFormatException e) { System.out.println("Please enter a whole number."); }
        }
    }

    static double readDouble(String prompt) {
        while (true) {
            try { return Double.parseDouble(readLine(prompt)); }
            catch (NumberFormatException e) { System.out.println("Please enter a number."); }
        }
    }
}
