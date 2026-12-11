package loan;

import java.util.*;

/** Non-interactive showcase used for the 5-minute demo and for quick self-checks. */
public class DemoRunner {
    public static void main(String[] args) throws Exception {
        Map<Integer, Applicant> people = new TreeMap<>();
        people.put(1, new Applicant(1, "Asha", 29, 85000, 790, 8000));
        people.put(2, new Applicant(2, "Ravi", 34, 40000, 610, 6000));
        people.put(3, new Applicant(3, "Meera", 45, 120000, 720, 20000));
        people.put(4, new Applicant(4, "Kiran", 19, 30000, 700, 0));
        people.put(5, new Applicant(5, "Sunil", 58, 95000, 760, 5000));
        people.put(6, new Applicant(6, "Divya", 31, 60000, 680, 25000));

        Object[][] reqs = {{1, LoanType.HOME, 3_000_000.0, 240}, {2, LoanType.PERSONAL, 300_000.0, 48},
                {3, LoanType.CAR, 900_000.0, 60}, {4, LoanType.PERSONAL, 100_000.0, 24},
                {5, LoanType.HOME, 3_000_000.0, 180}, {6, LoanType.CAR, 800_000.0, 60}};

        ReviewQueue queue = new ReviewQueue();
        Map<Integer, LoanApplication> apps = new TreeMap<>();
        int id = 1;
        for (Object[] r : reqs) {
            LoanApplication l = LoanApplication.create(id, people.get((Integer) r[0]), (LoanType) r[1], (Double) r[2], (Integer) r[3]);
            apps.put(id++, l); queue.add(l);
        }
        System.out.println("--- Submitted (all PENDING) ---");
        apps.values().forEach(System.out::println);

        System.out.println("\n--- Day 2: heap peek (safest pending) = App#" + queue.peek().getId());
        System.out.println("\n--- Day 5: 3 officer threads with ReentrantLock ---");
        System.out.println(new ReviewService(new EligibilityEngine(Rules.defaultRules())).processAll(queue, people, 3));

        System.out.println("--- Day 3: merge sort by risk (safest first) ---");
        Algorithms.mergeSort(new ArrayList<>(apps.values()), Comparator.comparingDouble(LoanApplication::getRiskScore))
                .forEach(l -> System.out.println(l));

        List<LoanApplication> byId = Algorithms.mergeSort(new ArrayList<>(apps.values()), Comparator.comparingInt(LoanApplication::getId));
        System.out.println("\n--- Day 3: binary search id=4 -> " + Algorithms.binarySearch(byId, 4));
        System.out.println("--- binary search id=99 -> " + Algorithms.binarySearch(byId, 99));
    }
}
