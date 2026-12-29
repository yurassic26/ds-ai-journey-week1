"""
Week 1 — First real script in my DS & AI journey.
Goal: compute basic statistics on a small dataset.
"""

# A tiny sample (in a real project this comes from a CSV)
grades = [78, 92, 85, 60, 99, 73, 88]

def summary(data):
    n = len(data)
    mean = sum(data) / n
    minimum = min(data)
    maximum = max(data)
    return {"count": n, "mean": round(mean, 2), "min": minimum, "max": maximum}

if __name__ == "__main__":
    print("Grade summary:", summary(grades))