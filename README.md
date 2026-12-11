# Loan Approval Engine (Python)
**Winter Break Training Programme · Project #3 · Banking · Intermediate**
Name: P Sai Eshwar Reddy · Reg No: 2023BCSE07AED088

Applicants request loans; each application gets a **risk score** and a risk-based interest rate, waits in a **min-heap**, and is evaluated
by several **officer threads** against pluggable **policy rules**. Data is stored in CSV files and modelled in a **3NF SQL database**.

## Days 1-5
| Day | Requirement | Where |
|---|---|---|
| 1 | Menu program, functions, loops, file handling | `main.py`, `loan/storage.py` (CSV in `data/`) |
| 2 | Core data structure | `loan/structures.py`: binary **min-heap** (`heapq`) |
| 3 | Algorithm + Big-O | `loan/algorithms.py`: **merge sort** O(n log n), **binary search** O(log n) |
| 4 | 3NF DB (5 tables), 5+ join queries, 1 transaction | `sql/01_schema.sql`, `03_queries.sql` (7), `04_transaction.sql` (COMMIT + ROLLBACK) |
| 5 | OOP classes/interfaces + threads/locks | `loan/rules.py` (abstract `EligibilityRule`), `loan/service.py` (`threading.Lock`) |

## Run (Python 3.8+, no external libraries)
```bash
python3 main.py            # interactive menu
python3 demo.py            # scripted demo
python3 sql/run_sql.py     # schema + seed + 7 queries + COMMIT/ROLLBACK
```

## Layout
```
main.py  demo.py
loan/    models.py rules.py structures.py algorithms.py storage.py service.py
sql/     01_schema.sql 02_seed.sql 03_queries.sql 04_transaction.sql run_sql.py
docs/    report_bw.pdf  demo_script.md  build_report.py
data/    applicants.csv applications.csv
```

## Rules
Risk = 0.6 x credit-risk + 0.4 x debt-to-income (0 safest, 100 riskiest). Interest = base rate + risk/100 x 2%.
Approve only if: age >= 21 and loan ends by 65 - credit score >= 650 - amount <= 60 x income - FOIR <= 50%.
EMI = P r (1+r)^n / ((1+r)^n - 1).
