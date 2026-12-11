"""Data classes: Applicant, LoanType, Status, LoanApplication, EMI formula."""
from dataclasses import dataclass, field
from enum import Enum


class LoanType(Enum):
    # name = (base rate % p.a., max tenure in months)
    HOME = (8.5, 360)
    CAR = (9.5, 84)
    EDUCATION = (9.0, 120)
    PERSONAL = (12.0, 60)

    @property
    def base_rate(self):
        return self.value[0]

    @property
    def max_tenure(self):
        return self.value[1]


class Status(Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


def emi(principal, annual_rate_pct, months):
    """EMI = P*r*(1+r)^n / ((1+r)^n - 1), r = annual rate / 12 / 100."""
    r = annual_rate_pct / 12 / 100
    if r == 0:
        return principal / months
    p = (1 + r) ** months
    return principal * r * p / (p - 1)


@dataclass(frozen=True)          # frozen = immutable, like final fields in Java
class Applicant:
    id: int
    name: str
    age: int
    monthly_income: float
    credit_score: int            # 300 - 900
    existing_emi: float

    def to_row(self):
        return [self.id, self.name, self.age, self.monthly_income, self.credit_score, self.existing_emi]

    @staticmethod
    def from_row(r):
        return Applicant(int(r[0]), r[1], int(r[2]), float(r[3]), int(r[4]), float(r[5]))


@dataclass
class LoanApplication:
    id: int
    applicant_id: int
    loan_type: LoanType
    amount: float
    tenure_months: int
    risk_score: float            # 0 = safest, 100 = riskiest
    status: Status = Status.PENDING
    reason: str = "-"
    interest_rate: float = field(init=False)
    emi: float = field(init=False)

    def __post_init__(self):
        # risk-based pricing: up to +2 % on top of the base rate
        self.interest_rate = self.loan_type.base_rate + self.risk_score / 100 * 2.0
        self.emi = emi(self.amount, self.interest_rate, self.tenure_months)

    @staticmethod
    def create(app_id, a, loan_type, amount, tenure):
        """Factory: risk = 0.6 * credit risk + 0.4 * debt-to-income."""
        base_emi = emi(amount, loan_type.base_rate, tenure)
        dti = (a.existing_emi + base_emi) / a.monthly_income
        credit_risk = (900 - a.credit_score) / 6
        risk = 0.6 * credit_risk + 0.4 * min(dti, 1.0) * 100
        risk = round(max(0, min(100, risk)), 1)
        return LoanApplication(app_id, a.id, loan_type, amount, tenure, risk)

    def decide(self, status, reason):
        self.status, self.reason = status, reason

    def to_row(self):
        return [self.id, self.applicant_id, self.loan_type.name, self.amount, self.tenure_months,
                self.risk_score, self.status.value, self.reason]

    @staticmethod
    def from_row(r):
        app = LoanApplication(int(r[0]), int(r[1]), LoanType[r[2]], float(r[3]), int(r[4]), float(r[5]))
        app.decide(Status(r[6]), r[7])
        return app

    def __str__(self):
        return (f"App#{self.id:<3} applicant={self.applicant_id:<3} {self.loan_type.name:<9} "
                f"Rs.{self.amount:>11,.0f} {self.tenure_months:>3}m risk={self.risk_score:5.1f} "
                f"rate={self.interest_rate:5.2f}% EMI={self.emi:>9,.0f} {self.status.value:<8} {self.reason}")
