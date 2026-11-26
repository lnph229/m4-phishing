
import csv
from collections import Counter

from pathlib import Path
file_path = str(Path(__file__).resolve().parents[2] / "data/processed/url_features.csv")

with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

print("=== TONG QUAN DU LIEU URL ===")
print("Tong so URL:", len(rows))

print("\n=== PHAN BO NHAN ===")
label_count = Counter(row["nhan"] for row in rows)

for label, count in label_count.items():
    print(label, ":", count)

print("\n=== PHAN BO NHOM ===")
group_count = Counter(row["ma_nhom"] for row in rows)

for group, count in group_count.items():
    print(group, ":", count)

print("\n=== PHAN BO HTTPS ===")
https_count = Counter(row["is_https"] for row in rows)

for value, count in https_count.items():
    print(value, ":", count)

print("\n=== PHAN BO IP ===")
ip_count = Counter(row["is_ip"] for row in rows)

for value, count in ip_count.items():
    print(value, ":", count)

print("\n=== PHAN BO PUNYCODE ===")
punycode_count = Counter(row["is_punycode"] for row in rows)

for value, count in punycode_count.items():
    print(value, ":", count)

print("\n=== HOAN TAT TONG HOP ===")
