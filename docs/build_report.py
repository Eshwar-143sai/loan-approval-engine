from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm

# ---- EDIT HERE: team members (name, registration number) ----
TEAM = [("P Sai Eshwar Reddy", "2023BCSE07AED088")]
BLK = colors.black
ss = getSampleStyleSheet()
B = ParagraphStyle('B', parent=ss['BodyText'], fontSize=8.8, leading=11.2, spaceAfter=3, textColor=BLK)
H = ParagraphStyle('H', parent=ss['Heading2'], fontSize=10.5, spaceBefore=5, spaceAfter=2, textColor=BLK)
T = ParagraphStyle('T', parent=ss['Title'], fontSize=15, spaceAfter=2, textColor=BLK)
S = ParagraphStyle('S', parent=B, alignment=1)

def tbl(data, widths, bold_header=True):
    cs = ParagraphStyle('c', parent=B, fontSize=8, leading=9.6, spaceAfter=0)
    rows = [[Paragraph(("<b>%s</b>" % c) if (i == 0 and bold_header) else str(c), cs) for c in r] for i, r in enumerate(data)]
    t = Table(rows, colWidths=widths)
    t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.5,BLK),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
    return t

doc = SimpleDocTemplate("docs/report_bw.pdf", pagesize=A4, leftMargin=16*mm, rightMargin=16*mm, topMargin=12*mm, bottomMargin=11*mm,
                        title="Loan Approval Engine - Project Report")
team_rows = [["S.No", "Name", "Reg. No"]] + [[str(i+1), n or "&nbsp;", r or "&nbsp;"] for i, (n, r) in enumerate(TEAM)]
s = [Paragraph("Loan Approval Engine - Project Report", T),
     Paragraph("Winter Break Training Programme | Project #3 | Banking | Intermediate", S),
     Spacer(1, 3), tbl(team_rows, [14*mm, 100*mm, 68*mm]), Spacer(1, 2),
     Paragraph("GitHub: https://github.com/Eshwar-143sai/loan-approval-engine", B)]

s += [Paragraph("1. Problem and approach", H),
 Paragraph("Banks must decide quickly and consistently whether to approve a loan. Our engine takes an applicant (age, income, credit score, existing EMIs) and a loan request "
 "(type, amount, tenure), computes a <b>risk score</b> (0-100, lower is safer) and a risk-adjusted interest rate, queues the application, and has several loan-officer threads "
 "evaluate it against bank policy rules. Every rejection carries explicit reasons. Risk = 0.6 x credit-risk + 0.4 x debt-to-income; interest = base rate + risk/100 x 2%; "
 "EMI = P&middot;r&middot;(1+r)<super>n</super> / ((1+r)<super>n</super> - 1) with r = annual rate/1200. Policy: age &ge; 21 and loan ends by age 65; credit score &ge; 650; "
 "amount &le; 60 x monthly income; FOIR (existing + new EMI) / income &le; 50%.", B)]
s += [Paragraph("2. Day 1 - Menu-driven program and file handling", H),
 Paragraph("<font name='Courier'>main.py</font> offers 8 menu options (register, apply, view, search, rank, EMI calculator, process queue, save and exit) in a <i>while</i> loop; a dictionary maps each choice to a small "
 "single-purpose function. Input helpers loop until valid numbers are entered, and ranges are validated (credit 300-900, tenure &le; product maximum). "
 "<font name='Courier'>storage.py</font> persists applicants and applications to CSV with the <i>csv</i> module and <i>with</i> statements, and reloads them at start-up, so data survives restarts.", B)]
s += [Paragraph("3. Day 2 - Core data structure: binary min-heap (priority queue)", H),
 Paragraph("Pending applications are held in <font name='Courier'>ReviewQueue</font>, a <b>binary min-heap</b> built on Python's <font name='Courier'>heapq</font>, keyed by (risk score, id) tuples so ties are broken by id. A heap is a complete binary tree stored in an "
 "array where every parent is &le; its children, so the root is always the safest application. Insert sifts up and removal sifts down, each O(log n), and peeking is O(1); a sorted list "
 "would cost O(n) per insert and a plain list O(n) per extraction. We chose it because officers must always pick the next best case while new applications keep arriving. "
 "Applicants and applications are also stored in <font name='Courier'>dict</font>s (O(1) average lookup by id).", B)]
s += [Paragraph("4. Day 3 - Algorithm and time complexity", H),
 tbl([["Algorithm","Used for","Time","Space","Why"],
      ["Merge sort","Rank applications by risk","O(n log n) best/avg/worst","O(n)","Stable: equal-risk applications keep submission order (fair); guaranteed worst case."],
      ["Binary search","Find application by id","O(log n)","O(1)","Needs sorted input: we merge-sort by id first (O(n log n)) then search; worthwhile for repeated lookups."],
      ["Heap insert/poll","Choosing next application","O(log n)","O(n)","See Day 2."],
      ["EMI formula","Pricing","O(1) (** operator)","O(1)","Closed form, no iteration over months."]],
     [26*mm,38*mm,34*mm,14*mm,70*mm]), Spacer(1,2),
 Paragraph("Merge sort recurrence: T(n) = 2T(n/2) + O(n) = O(n log n). Binary search halves the range each step: T(n) = T(n/2) + O(1) = O(log n). "
 "Processing all n pending applications through the heap costs O(n log n) overall, which matches sorting.", B)]
s += [Paragraph("5. Day 4 - Database design (3NF), queries and transaction", H),
 tbl([["Table","Key columns","Notes"],
  ["customers","PK customer_id; name, age, monthly_income, credit_score, existing_emi","Attributes depend only on the customer"],
  ["loan_products","PK product_id; type_name (UNIQUE), base_rate, max_tenure_months","Rate stored once per product"],
  ["officers","PK officer_id; name, branch","Decision makers"],
  ["loan_applications","PK app_id; FK customer_id, FK product_id; amount, tenure, risk_score, status, applied_on","CHECK on status and positive amounts"],
  ["loan_decisions","PK decision_id; FK app_id (UNIQUE), FK officer_id; decision, interest_rate, reason","1 application : 0..1 decision"]],
  [30*mm,100*mm,52*mm]), Spacer(1,2),
 Paragraph("<b>Normalisation.</b> 1NF: atomic values and primary keys everywhere. 2NF: all keys are single columns, so there are no partial dependencies. 3NF: no transitive dependencies. "
 "For example, if <i>base_rate</i> were stored in loan_applications it would depend on product, not on app_id (app_id &rarr; product_id &rarr; base_rate), so it lives in loan_products; "
 "likewise officer branch lives in officers and credit data in customers. Foreign keys, CHECK constraints and indexes (customer_id, status) enforce integrity and speed up joins.", B),
 Paragraph("<b>Queries (7, all with joins).</b> Q1 three-table INNER JOIN application book; Q2 LEFT JOINs to show decisions and officers (NULL while pending); Q3 approval rate and approved amount per product (GROUP BY); "
 "Q4 customers requesting more than 10x income (JOIN + HAVING); Q5 officer workload and rejections; Q6 pending applications below average risk (subquery); Q7 data-quality check.", B),
 Paragraph("<b>Transaction.</b> Approving a loan is three writes that must be atomic: insert the decision, set the status to APPROVED and add the EMI to the customer's existing_emi. "
 "Scenario A (app 4) ends with <b>COMMIT</b>; Scenario B (app 5, a 58-year-old requesting a 15-year loan, which breaks the age-65 policy) ends with <b>ROLLBACK</b>. "
 "Verification query result: app 4 = APPROVED with 1 decision row; app 5 = PENDING with 0 decision rows, proving that no partial update remained.", B)]
s += [Paragraph("6. Day 5 - OOP design and concurrency", H),
 Paragraph("<b>Interface + polymorphism.</b> <font name='Courier'>EligibilityRule</font> is an abstract base class (<font name='Courier'>abc.ABC</font>) with an abstract <font name='Courier'>check(applicant, application)</font> method (None = pass). "
 "<font name='Courier'>AgeRule, CreditScoreRule, IncomeMultipleRule, FoirRule</font> implement it; <font name='Courier'>EligibilityEngine</font> holds a <i>list of EligibilityRule</i> objects and never "
 "knows the concrete types, so a new policy (e.g. employment type) is one new class (open/closed principle). Applicant is an immutable (frozen) dataclass; LoanType and Status are Enums; "
 "LoanApplication owns its pricing logic.", B),
 Paragraph("<b>Threads and locks.</b> <font name='Courier'>ReviewService</font> starts N officer <font name='Courier'>threading.Thread</font>s. They share the heap and the approved/rejected counters, which is a classic "
 "race condition (two officers could poll the same application, or lose a counter update). A <font name='Courier'>threading.Lock</font> (used with <i>with</i>) protects each poll and each counter/log update; the GIL does not make these multi-step operations safe, so the lock is still required. "
 "The slow part (a simulated credit-bureau lookup plus rule evaluation) runs <i>outside</i> the lock so the threads overlap. The demo (6 applications, 3 officers) always processes each application exactly once and totals match "
 "(2 approved + 4 rejected = 6).", B)]
s += [Paragraph("7. Testing and results", H),
 Paragraph("Scripted demo of six applicants produced: Asha HOME 30L approved; Meera CAR approved; Ravi rejected (credit 610 &lt; 650); Kiran rejected (age &lt; 21); Sunil rejected (loan ends after 65); "
 "Divya rejected (FOIR 70% &gt; 50%). Invalid menu input, unknown ids and bad numbers are handled without crashing. SQL scripts run cleanly on SQLite 3.45 including the commit/rollback check.", B),
 Paragraph("<b>Limitations / future work:</b> make the menu program read and write the SQLite database instead of CSV (the SQL scripts already run through Python's sqlite3), add a socket-based officer client/server, and calibrate the risk model on real data.", B)]
doc.build(s)
