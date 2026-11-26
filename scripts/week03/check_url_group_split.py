import csv
from pathlib import Path

file_path = Path(__file__).resolve().parents[2] / "data/mau_goc/url_mau.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# Thong ke nhan theo tung nhom
group_labels = {}

for row in rows:
    group = row["ma_nhom"]
    label = row["nhan"]

    if group not in group_labels:
        group_labels[group] = {}

    if label not in group_labels[group]:
        group_labels[group][label] = 0

    group_labels[group][label] += 1

print("TONG SO URL:", len(rows))
print("TONG SO NHOM:", len(group_labels))

print("\nCHI TIET NHAN THEO NHOM:")

for group, labels in sorted(group_labels.items()):
    print("\nNhom:", group)

    for label, count in labels.items():
        print(label, ":", count)

# Dem so nhom co tung nhan
nhom_lua_dao = 0
nhom_thuong = 0
nhom_hai_nhan = 0

for labels in group_labels.values():
    if labels.get("lua_dao", 0) > 0:
        nhom_lua_dao += 1

    if labels.get("thuong", 0) > 0:
        nhom_thuong += 1

    if labels.get("lua_dao", 0) > 0 and labels.get("thuong", 0) > 0:
        nhom_hai_nhan += 1

print("\nDANH GIA GROUP SPLIT:")
print("So nhom lua dao:", nhom_lua_dao)
print("So nhom thuong:", nhom_thuong)
print("So nhom co ca hai nhan:", nhom_hai_nhan)

if nhom_thuong < 2:
    print("CANH BAO: Khong du nhom thuong de chia ca hai tap")
else:
    print("Co the xem xet chia nhom de tao hai tap co du nhan")