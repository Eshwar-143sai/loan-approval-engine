"""Non-interactive showcase for the 5-minute demo: python3 demo.py"""
from loan.models import Applicant, LoanApplication, LoanType
from loan.rules import EligibilityEngine
from loan.structures import ReviewQueue
from loan.service import ReviewService
from loan.algorithms import merge_sort, binary_search

people = {p.id: p for p in [
    Applicant(1, "Asha", 29, 85000, 790, 8000), Applicant(2, "Ravi", 34, 40000, 610, 6000),
    Applicant(3, "Meera", 45, 120000, 720, 20000), Applicant(4, "Kiran", 19, 30000, 700, 0),
    Applicant(5, "Sunil", 58, 95000, 760, 5000), Applicant(6, "Divya", 31, 60000, 680, 25000)]}
requests = [(1, LoanType.HOME, 3_000_000, 240), (2, LoanType.PERSONAL, 300_000, 48),
            (3, LoanType.CAR, 900_000, 60), (4, LoanType.PERSONAL, 100_000, 24),
            (5, LoanType.HOME, 3_000_000, 180), (6, LoanType.CAR, 800_000, 60)]

queue, apps = ReviewQueue(), {}
for i, (pid, t, amt, ten) in enumerate(requests, start=1):
    apps[i] = LoanApplication.create(i, people[pid], t, amt, ten)
    queue.add(apps[i])

print("--- Submitted (all PENDING) ---")
for a in apps.values():
    print(a)
print(f"\n--- Day 2: heap peek (safest pending) = App#{queue.peek().id}")
print("\n--- Day 5: 3 officer threads with a Lock ---")
print(ReviewService(EligibilityEngine()).process_all(queue, people, 3))
print("\n--- Day 3: merge sort by risk (safest first) ---")
for a in merge_sort(list(apps.values()), key=lambda l: l.risk_score):
    print(a)
by_id = merge_sort(list(apps.values()), key=lambda l: l.id)
print("\n--- Day 3: binary search id=4 ->", binary_search(by_id, 4))
print("--- binary search id=99 ->", binary_search(by_id, 99))
