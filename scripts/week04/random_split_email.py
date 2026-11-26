import csv
from pathlib import Path
from sklearn.model_selection import train_test_split

# Doc du lieu
file_path = Path(__file__).resolve().parents[2] / "data/mau_goc/email_mau.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# Lay nhan cua tung email
labels = [row["nhan"] for row in rows]

# Tao danh sach chi so
indices = list(range(len(rows)))

# Chia ngau nhien theo ty le 70/30
train_index, test_index = train_test_split(
    indices,
    test_size=0.3,
    random_state=42,
    stratify=labels
)

# Tao hai tap du lieu
train_data = [rows[i] for i in train_index]
test_data = [rows[i] for i in test_index]

# Lay cac nhom trong moi tap
train_groups = set(row["ma_khuon_mau"] for row in train_data)
test_groups = set(row["ma_khuon_mau"] for row in test_data)

# Thong ke
print("TONG SO MAU:", len(rows))

print("\nTRAIN")
print("So mau:", len(train_data))
print("So nhom:", len(train_groups))
print("Cac nhom:", sorted(train_groups))

print("\nTEST")
print("So mau:", len(test_data))
print("So nhom:", len(test_groups))
print("Cac nhom:", sorted(test_groups))

# Thong ke nhan
print("\nPHAN BO NHAN TRAIN")

for label in sorted(set(labels)):
    count = sum(1 for row in train_data if row["nhan"] == label)
    print(label, ":", count)

print("\nPHAN BO NHAN TEST")

for label in sorted(set(labels)):
    count = sum(1 for row in test_data if row["nhan"] == label)
    print(label, ":", count)

# Kiem tra nhom xuat hien o ca hai tap
common_groups = train_groups.intersection(test_groups)

print("\nKIEM TRA GROUP LEAKAGE")

print("So nhom xuat hien o ca hai tap:", len(common_groups))
print("Cac nhom bi trung:", sorted(common_groups))

if len(common_groups) > 0:
    print("CANH BAO: Co nguy co ro ri du lieu theo nhom")
else:
    print("Khong phat hien nhom trung")