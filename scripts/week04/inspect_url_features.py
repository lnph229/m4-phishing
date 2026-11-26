
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parents[2] / "data/processed/url_features.csv"

if not file_path.exists():
    print("KHONG TIM THAY FILE:", file_path)
    exit()

with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    columns = reader.fieldnames

print("=== THONG TIN FILE URL FEATURES ===")
print("Tong so dong:", len(rows))
print("Tong so cot:", len(columns) if columns else 0)
print("Danh sach cot:", columns)

print("\n=== KIEM TRA DU LIEU TRONG ===")
if columns:
    for col in columns:
        missing = sum(
            1 for row in rows
            if row.get(col) is None or row.get(col).strip() == ""
        )
        print(col, ":", missing)

print("\n=== 5 DONG DU LIEU DAU TIEN ===")
for row in rows[:5]:
    print(row)

print("\n=== KIEM TRA MA URL ===")
if columns and "ma" in columns:
    ids = [row["ma"] for row in rows]
    print("So ma URL:", len(ids))
    print("So ma duy nhat:", len(set(ids)))
    print("So ma trung:", len(ids) - len(set(ids)))
else:
    print("Khong tim thay cot ma trong file")
