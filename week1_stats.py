import csv
from pathlib import Path

   # Path relative to THIS file -> works no matter where you run it
DATA_FILE = Path(__file__).parent / "data" / "sample.csv"

def load_grades(path):
       grades = []
       with open(path, newline="") as f:
           for row in csv.DictReader(f):          # reads header + rows
               grades.append(float(row["grade"]))
       return grades

def summary(data):
       return {
           "count": len(data),
           "mean": round(sum(data) / len(data), 2),
           "min": min(data),
           "max": max(data),
       }

if __name__ == "__main__":
       if not DATA_FILE.exists():
           print(f"No data file at {DATA_FILE}")
           print("   Expected: data/ is gitignored, so it's NOT on GitHub.")
           print("   Keep your datasets on your PC; push only the code.")
       else:
           grades = load_grades(DATA_FILE)
           print("Grade summary:", summary(grades))