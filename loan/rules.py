"""Day 5 (OOP): an abstract interface for policy rules + concrete rules + the engine."""
from abc import ABC, abstractmethod
from .models import Status


class EligibilityRule(ABC):
    """Every bank policy is a pluggable rule. check() returns None if it passes, else a reason."""

    @abstractmethod
    def check(self, applicant, application):
        ...


class AgeRule(EligibilityRule):
    def check(self, a, l):
        if a.age < 21:
            return "Age below 21"
        if a.age + l.tenure_months // 12 > 65:
            return "Loan would end after age 65"
        return None


class CreditScoreRule(EligibilityRule):
    def __init__(self, minimum=650):
        self.minimum = minimum

    def check(self, a, l):
        return f"Credit score {a.credit_score} < {self.minimum}" if a.credit_score < self.minimum else None


class IncomeMultipleRule(EligibilityRule):
    def __init__(self, multiple=60):
        self.multiple = multiple

    def check(self, a, l):
        return f"Amount exceeds {self.multiple}x monthly income" if l.amount > a.monthly_income * self.multiple else None


class FoirRule(EligibilityRule):
    """FOIR = fixed obligations to income ratio."""

    def __init__(self, maximum=0.50):
        self.maximum = maximum

    def check(self, a, l):
        foir = (a.existing_emi + l.emi) / a.monthly_income
        return f"FOIR {foir * 100:.0f}% > {self.maximum * 100:.0f}%" if foir > self.maximum else None


def default_rules():
    return [AgeRule(), CreditScoreRule(650), IncomeMultipleRule(60), FoirRule(0.50)]


class EligibilityEngine:
    """Runs all rules (polymorphism: it never needs to know the concrete rule types)."""

    def __init__(self, rules=None):
        self.rules = rules if rules is not None else default_rules()

    def evaluate(self, applicant, application):
        failures = [msg for r in self.rules if (msg := r.check(applicant, application))]
        if failures:
            application.decide(Status.REJECTED, " | ".join(failures))
        else:
            application.decide(Status.APPROVED, "All checks passed")
