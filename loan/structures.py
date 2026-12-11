"""Day 2 data structure: binary min-heap (heapq) ordered by risk score.
push / pop = O(log n), peek = O(1)."""
import heapq


class ReviewQueue:
    def __init__(self):
        self._heap = []          # entries are (risk_score, app_id, application)

    def add(self, app):
        heapq.heappush(self._heap, (app.risk_score, app.id, app))   # id breaks ties

    def poll(self):
        return heapq.heappop(self._heap)[2] if self._heap else None

    def peek(self):
        return self._heap[0][2] if self._heap else None

    def __len__(self):
        return len(self._heap)
