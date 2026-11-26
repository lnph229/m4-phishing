
import os
import json
import pandas as pd

from sklearn.model_selection import GroupShuffleSplit

# Duong dan du an
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

DATA_PATH = os.path.join(
    ROOT_DIR, "data", "mau_goc", "email_mau.csv"
)

EVIDENCE_DIR = os.path.join(
    ROOT_DIR, "evidence", "FR-04"
)

os.makedirs(EVIDENCE_DIR, exist_ok=True)

# Doc du lieu
df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")

X = df.index
y = df["nhan"]
groups = df["ma_khuon_mau"]

# Cau hinh chia du lieu
RANDOM_STATE = 42
TEST_SIZE = 0.3

splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE
)

train_index, test_index = next(
    splitter.split(X, y, groups)
)

# Lay nhom Train va Test
train_groups = sorted(
    df.iloc[train_index]["ma_khuon_mau"].unique()
)

test_groups = sorted(
    df.iloc[test_index]["ma_khuon_mau"].unique()
)

# Kiem tra group leakage
overlap = set(train_groups) & set(test_groups)

if overlap:
    raise ValueError(
        f"PHAT HIEN GROUP LEAKAGE: {overlap}"
    )

# Tao file danh sach Train
df_train = df.iloc[train_index][
    ["ma", "nhan", "ma_khuon_mau"]
].copy()

df_train["tap_du_lieu"] = "train"

# Tao file danh sach Test
df_test = df.iloc[test_index][
    ["ma", "nhan", "ma_khuon_mau"]
].copy()

df_test["tap_du_lieu"] = "test"

# Gop va luu manifest
df_manifest = pd.concat(
    [df_train, df_test],
    ignore_index=True
)

manifest_path = os.path.join(
    EVIDENCE_DIR, "email_group_split.csv"
)

df_manifest.to_csv(
    manifest_path,
    index=False,
    encoding="utf-8-sig"
)

# Thong ke so luong nhan
train_labels = (
    df_train["nhan"].value_counts().to_dict()
)

test_labels = (
    df_test["nhan"].value_counts().to_dict()
)

# Tao bao cao tong hop
summary = {
    "random_state": RANDOM_STATE,
    "test_size": TEST_SIZE,
    "total_samples": len(df),
    "train_samples": len(df_train),
    "test_samples": len(df_test),
    "train_groups": train_groups,
    "test_groups": test_groups,
    "train_labels": train_labels,
    "test_labels": test_labels,
    "group_leakage": False
}

summary_path = os.path.join(
    EVIDENCE_DIR, "email_split_summary.json"
)

with open(summary_path, "w", encoding="utf-8") as f:
    json.dump(
        summary,
        f,
        ensure_ascii=False,
        indent=4
    )

# In ket qua
print("KET QUA CHIA GROUP TRAIN/TEST")
print("--------------------------------")

print("TONG SO MAU:", len(df))
print("SO MAU TRAIN:", len(df_train))
print("SO MAU TEST:", len(df_test))

print("NHOM TRAIN:", train_groups)
print("NHOM TEST:", test_groups)

print("\nNHAN TRAIN:")
print(df_train["nhan"].value_counts())

print("\nNHAN TEST:")
print(df_test["nhan"].value_counts())

print("\nKIEM TRA GROUP LEAKAGE:")

if not overlap:
    print("PASS: Khong co group leakage")

print("\nDA LUU BANG CHUNG:")
print(manifest_path)
print(summary_path)
