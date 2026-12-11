# 5-Minute Demo Script - Loan Approval Engine

| Time | What to show | What to say |
|---|---|---|
| 0:00-0:30 | Title slide / README | "Loan Approval Engine: it decides loans using risk scoring and bank policy rules, built with Java and a 3NF database." |
| 0:30-1:30 | `python3 main.py`, option 1 then 2 (register Asha, apply HOME 30 lakh / 240m) | "Day 1: menu-driven, loops validate input, data saved to CSV. The app gets a risk score and risk-based interest rate." |
| 1:30-2:15 | Option 6 (EMI), option 5 (rank by risk) | "Day 3: merge sort, O(n log n), stable. Option 4 uses binary search, O(log n)." |
| 2:15-3:15 | `python3 demo.py` - point at the Day 5 section | "Day 5: three officer threads drain a min-heap (Day 2) guarded by a threading.Lock. Rules are an interface, so adding a new policy needs no change to the engine. Notice each rejection reason: age, credit score, FOIR." |
| 3:15-4:30 | `python3 sql/run_sql.py` - show schema (5 tables), Q2 (LEFT JOIN), Q3 (GROUP BY) | "Day 4: 3NF, base rate lives in loan_products, not in every application. 7 join queries." |
| 4:30-5:00 | Last lines: transaction output | "Approval is a transaction: decision + status + EMI update. Scenario A commits (app 4 APPROVED), scenario B violates age policy and rolls back (app 5 still PENDING, 0 decision rows). Thank you." |
