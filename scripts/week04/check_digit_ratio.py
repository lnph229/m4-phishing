
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parents[2] / "data/processed/url_features.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

errors = []

for row in rows:
    hostname = row["hostname"]

    digit_count = sum(1 for c in hostname if c.isdigit())

    if len(hostname) == 0:
        expected = 0
    else:
        expected = digit_count / len(hostname)

    actual = float(row["digit_ratio"])

    if abs(actual - expected) > 1e-9:
        errors.append((row["ma"], actual, expected))

print("TONG SO URL:", len(rows))
print("SO LOI DIGIT_RATIO:", len(errors))

if errors:
    for error in errors:
        print(error)
else:
    print("PASS: Tat ca digit_ratio deu chinh xac")
