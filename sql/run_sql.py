"""Day 4: runs schema + seed + 7 queries + COMMIT/ROLLBACK transaction using Python's sqlite3. Run: python3 sql/run_sql.py"""
import sqlite3
import pathlib

here = pathlib.Path(__file__).parent
db = sqlite3.connect(":memory:")
db.isolation_level = None          # we control transactions ourselves (BEGIN / COMMIT / ROLLBACK)
db.executescript((here / "01_schema.sql").read_text())
db.executescript((here / "02_seed.sql").read_text())
for q in (here / "03_queries.sql").read_text().split(";"):
    body = "\n".join(l for l in q.splitlines() if not l.startswith("--")).strip()
    if not body:
        continue
    print(q.strip().splitlines()[0])
    cur = db.execute(body)
    print("  ", [d[0] for d in cur.description])
    for row in cur.fetchall():
        print("  ", row)
db.executescript((here / "04_transaction.sql").read_text())
print("After transaction:", db.execute(
    "SELECT app_id, status FROM loan_applications WHERE app_id IN (4,5)").fetchall())
