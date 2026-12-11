"""Day 3 algorithms.
merge_sort    : O(n log n) time, O(n) space, STABLE.
binary_search : O(log n) lookup by id in a list already sorted by id."""


def merge_sort(items, key):
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left, right = merge_sort(items[:mid], key), merge_sort(items[mid:], key)
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):      # <= keeps equal elements in original order (stable)
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def binary_search(sorted_apps, app_id):
    lo, hi = 0, len(sorted_apps) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        cur = sorted_apps[mid].id
        if cur == app_id:
            return sorted_apps[mid]
        if cur < app_id:
            lo = mid + 1
        else:
            hi = mid - 1
    return None
