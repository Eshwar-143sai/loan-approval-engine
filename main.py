"""Day 1: menu-driven Loan Approval Engine (functions + loops + file handling)."""
from loan.models import Applicant, LoanApplication, LoanType, Status, emi
from loan.rules import EligibilityEngine
from loan.structures import ReviewQueue
from loan.algorithms import merge_sort, binary_search
from loan.storage import FileStore
from loan.service import ReviewService

applicants = {}
applications = {}
store = FileStore("data")
service = ReviewService(EligibilityEngine())


def read_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a whole number.")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a number.")


def next_id(d):
    return max(d) + 1 if d else 1


def print_menu():
    print("\n1. Register applicant      5. Rank applications by risk (merge sort)")
    print("2. Apply for a loan        6. EMI calculator")
    print("3. View all applications   7. Process pending queue (multi-officer threads)")
    print("4. Search by application   8. Save & exit")


def register_applicant():
    aid = next_id(applicants)
    name = input("Name: ").strip()
    age = read_int("Age: ")
    income = read_float("Monthly income (Rs): ")
    credit = read_int("Credit score (300-900): ")
    existing = read_float("Existing monthly EMIs (Rs): ")
    if not name or age <= 0 or income <= 0 or not 300 <= credit <= 900 or existing < 0:
        print("Invalid values, applicant not registered.")
        return
    applicants[aid] = Applicant(aid, name, age, income, credit, existing)
    print(f"Registered applicant #{aid}")


def apply_for_loan():
    a = applicants.get(read_int("Applicant id: "))
    if a is None:
        print("No such applicant.")
        return
    print("Loan types:", [t.name for t in LoanType])
    try:
        ltype = LoanType[input("Type: ").strip().upper()]
    except KeyError:
        print("Unknown loan type.")
        return
    amount = read_float("Amount (Rs): ")
    tenure = read_int(f"Tenure in months (max {ltype.max_tenure}): ")
    if amount <= 0 or not 0 < tenure <= ltype.max_tenure:
        print("Invalid amount/tenure.")
        return
    app = LoanApplication.create(next_id(applications), a, ltype, amount, tenure)
    applications[app.id] = app
    print("Submitted as PENDING:\n  ", app)


def view_applications():
    if not applications:
        print("No applications yet.")
    for app in applications.values():
        print(app)


def search_application():
    by_id = merge_sort(list(applications.values()), key=lambda l: l.id)
    app = binary_search(by_id, read_int("Application id: "))
    print(app if app else "Not found.")


def rank_by_risk():
    print("Safest -> riskiest:")
    for app in merge_sort(list(applications.values()), key=lambda l: l.risk_score):
        print("  ", app)


def emi_calculator():
    p = read_float("Principal (Rs): ")
    r = read_float("Annual rate (%): ")
    n = read_int("Months: ")
    if p <= 0 or r < 0 or n <= 0:
        print("Invalid input.")
        return
    e = emi(p, r, n)
    print(f"EMI = Rs.{e:,.2f} | total payable = Rs.{e * n:,.2f} | interest = Rs.{e * n - p:,.2f}")


def process_pending():
    q = ReviewQueue()
    for app in applications.values():
        if app.status is Status.PENDING:
            q.add(app)
    if len(q) == 0:
        print("No pending applications.")
        return
    print(service.process_all(q, applicants, officers=3))


def main():
    store.load(applicants, applications)
    print(f"=== Loan Approval Engine === ({len(applicants)} applicants, {len(applications)} applications loaded)")
    actions = {1: register_applicant, 2: apply_for_loan, 3: view_applications, 4: search_application,
               5: rank_by_risk, 6: emi_calculator, 7: process_pending}
    while True:
        print_menu()
        try:
            choice = read_int("Choice: ")
        except EOFError:
            choice = 8
        if choice == 8:
            store.save(applicants, applications)
            print("Saved. Goodbye!")
            break
        actions.get(choice, lambda: print("Invalid choice, try again."))()


if __name__ == "__main__":
    main()
