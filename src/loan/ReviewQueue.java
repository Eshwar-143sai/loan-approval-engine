package loan;

import java.util.PriorityQueue;
import java.util.Comparator;

/**
 * Day 2 data structure: a binary MIN-HEAP (java.util.PriorityQueue) ordered by risk score,
 * so the safest pending application is reviewed first.
 *   add  / poll : O(log n)     peek : O(1)
 */
public class ReviewQueue {
    private final PriorityQueue<LoanApplication> heap =
            new PriorityQueue<>(Comparator.comparingDouble(LoanApplication::getRiskScore).thenComparingInt(LoanApplication::getId));

    public void add(LoanApplication l) { heap.add(l); }
    public LoanApplication poll() { return heap.poll(); }
    public LoanApplication peek() { return heap.peek(); }
    public int size() { return heap.size(); }
    public boolean isEmpty() { return heap.isEmpty(); }
}
