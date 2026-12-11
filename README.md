# Loan Approval Engine
**Winter Break Training Programme · Project #3 · Domain: Banking · Level: Intermediate**
Team: _<Name 1>, <Name 2>, <Name 3>_

A bank-style loan processing system. Applicants request a loan, each application gets a **risk score**, queued by risk in a **min-heap**, and
several loan-officer **threads** evaluate it against pluggable **policy rules** (age, credit score, income multiple, FOIR). Data is persisted to CSV files and modelled in a **3NF SQL database**.

## What is covered (Days 1-5)
| Day | Requirement | Where |
|---|---|---|
| 1 | Menu-driven program, functions, loops, file handling | `Main.java`, `FileStore.java` (CSV in `data/`) |
| 2 | One core data structure, explained in the report | `ReviewQueue.java` - binary **min-heap** (PriorityQueue) + `TreeMap` indexes |
| 3 | One algorithm + Big-O | `Algorithms.java` - **merge sort** O(n log n) and **binary search** O(log n) |
| 4 | 3NF DB, 4-5 tables, 5+ join queries, 1 transaction | `sql/01_schema.sql` (5 tables), `03_queries.sql` (7 queries), `04_transaction.sql` (COMMIT + ROLLBACK) |
| 5 | OOP classes + interfaces, threads/locks | `EligibilityRule` interface + 4 rule classes, `EligibilityEngine`, `ReviewService` (ExecutorService + `ReentrantLock`) |

## Run it
Requires JDK 17+ (tested on 21) and Python 3 (only for the SQL runner).
```bash
./run.sh          # interactive menu
./run.sh demo     # scripted demo: queue -> 3 officer threads -> sort -> search
python3 sql/run_sql.py   # schema + seed + 7 queries + COMMIT/ROLLBACK demo (SQLite)
```
Sample data is in `data/`; delete the CSVs to start fresh.

## Project layout
```
src/loan/   Applicant, LoanType, Status, LoanApplication, EmiCalculator,
            EligibilityRule (interface), Rules, EligibilityEngine,
            ReviewQueue, Algorithms, ReviewService, FileStore, Main, DemoRunner
sql/        01_schema.sql 02_seed.sql 03_queries.sql 04_transaction.sql run_sql.py
docs/       report.pdf  demo_script.md
data/       applicants.csv applications.csv
```

## Business rules
* **Risk score (0-100)** = 0.6 x credit-risk + 0.4 x debt-to-income. Lower is safer. Interest = base rate + risk/100 x 2%.
* **Approve only if all pass:** age >= 21 and loan ends by 65 - credit score >= 650 - amount <= 60 x monthly income - FOIR (existing EMI + new EMI) / income <= 50%.
* **EMI** = P r (1+r)^n / ((1+r)^n - 1), r = annual rate / 12 / 100.

## MySQL note
The SQL is SQLite. For MySQL change `INTEGER PRIMARY KEY` to `INT AUTO_INCREMENT PRIMARY KEY`, `date('now')` to `CURDATE()`, drop the `PRAGMA`, and use `START TRANSACTION`.
