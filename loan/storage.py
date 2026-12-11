"""Day 1 file handling: applicants and applications saved as CSV in ./data."""
import csv
import os
from .models import Applicant, LoanApplication


class FileStore:
    def __init__(self, folder="data"):
        os.makedirs(folder, exist_ok=True)
        self.applicants_file = os.path.join(folder, "applicants.csv")
        self.applications_file = os.path.join(folder, "applications.csv")

    def save(self, applicants, applications):
        try:
            with open(self.applicants_file, "w", newline="") as f:
                csv.writer(f).writerows(a.to_row() for a in applicants.values())
            with open(self.applications_file, "w", newline="") as f:
                csv.writer(f).writerows(l.to_row() for l in applications.values())
        except OSError as e:
            print("Could not save:", e)

    def load(self, applicants, applications):
        for path, loader, target in ((self.applicants_file, Applicant.from_row, applicants),
                                     (self.applications_file, LoanApplication.from_row, applications)):
            if not os.path.exists(path):
                continue
            try:
                with open(path, newline="") as f:
                    for row in csv.reader(f):
                        if row:
                            obj = loader(row)
                            target[obj.id] = obj
            except (OSError, ValueError, IndexError, KeyError) as e:
                print(f"Could not read {path}: {e}")
