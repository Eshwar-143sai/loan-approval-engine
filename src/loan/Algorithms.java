package loan;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

/**
 * Day 3 algorithms.
 *  - mergeSort:    O(n log n) time, O(n) space, STABLE (equal-risk applications keep submission order).
 *  - binarySearch: O(log n) lookup of an application by id in an id-sorted list.
 */
public final class Algorithms {
    private Algorithms() {}

    public static <T> List<T> mergeSort(List<T> list, Comparator<T> cmp) {
        if (list.size() <= 1) return new ArrayList<>(list);
        int mid = list.size() / 2;
        List<T> left = mergeSort(list.subList(0, mid), cmp);
        List<T> right = mergeSort(list.subList(mid, list.size()), cmp);
        List<T> out = new ArrayList<>(list.size());
        int i = 0, j = 0;
        while (i < left.size() && j < right.size())
            out.add(cmp.compare(left.get(i), right.get(j)) <= 0 ? left.get(i++) : right.get(j++));
        while (i < left.size()) out.add(left.get(i++));
        while (j < right.size()) out.add(right.get(j++));
        return out;
    }

    /** @param sortedById list already sorted ascending by application id */
    public static LoanApplication binarySearch(List<LoanApplication> sortedById, int id) {
        int lo = 0, hi = sortedById.size() - 1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            int cur = sortedById.get(mid).getId();
            if (cur == id) return sortedById.get(mid);
            if (cur < id) lo = mid + 1; else hi = mid - 1;
        }
        return null;
    }
}
