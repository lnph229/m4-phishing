
import os
import pickle
import pandas as pd

from sklearn.model_selection import GroupShuffleSplit
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.metrics import classification_report


# Duong dan du an
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

DATA_PATH = os.path.join(
    ROOT_DIR, "data", "mau_goc", "email_mau.csv"
)

MODEL_DIR = os.path.join(ROOT_DIR, "models")
RESULT_DIR = os.path.join(ROOT_DIR, "results", "week05")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(RESULT_DIR, exist_ok=True)


# Cau hinh
RANDOM_STATE = 42
TEST_SIZE = 0.3


# Doc du lieu
df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")

df["tieu_de"] = df["tieu_de"].fillna("")
df["noi_dung"] = df["noi_dung"].fillna("")

df["van_ban"] = (
    df["tieu_de"].astype(str) + " " +
    df["noi_dung"].astype(str)
)

X = df["van_ban"]
y = df["nhan"]
groups = df["ma_khuon_mau"]


# Chia Train/Test theo nhom
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE
)

train_index, test_index = next(
    splitter.split(X, y, groups)
)

X_train = X.iloc[train_index]
X_test = X.iloc[test_index]

y_train = y.iloc[train_index]
y_test = y.iloc[test_index]

groups_train = set(groups.iloc[train_index])
groups_test = set(groups.iloc[test_index])


# Kiem tra group leakage
print("SO MAU TRAIN:", len(X_train))
print("SO MAU TEST:", len(X_test))

print("NHOM TRAIN:", sorted(groups_train))
print("NHOM TEST:", sorted(groups_test))

if groups_train.intersection(groups_test):
    raise ValueError("Phat hien group leakage!")

print("PASS: Khong co group leakage")


# Xay dung TF-IDF
tfidf = FeatureUnion([
    (
        "word",
        TfidfVectorizer(
            analyzer="word",
            ngram_range=(1, 2),
            sublinear_tf=True
        )
    ),
    (
        "char",
        TfidfVectorizer(
            analyzer="char",
            ngram_range=(3, 5),
            sublinear_tf=True
        )
    )
])


# Xay dung pipeline
model = Pipeline([
    ("tfidf", tfidf),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            random_state=RANDOM_STATE
        )
    )
])


# Huan luyen
print("\nBAT DAU HUAN LUYEN...")

model.fit(X_train, y_train)

print("HUAN LUYEN HOAN TAT!")


# Du doan tren tap Test
y_pred = model.predict(X_test)


# Luu mo hinh
model_path = os.path.join(
    MODEL_DIR, "email_baseline.pkl"
)

with open(model_path, "wb") as file:
    pickle.dump(model, file)


# Luu ket qua du doan
results = pd.DataFrame({
    "ma": df.iloc[test_index]["ma"].values,
    "nhan_thuc_te": y_test.values,
    "nhan_du_doan": y_pred
})

results_path = os.path.join(
    RESULT_DIR, "email_predictions.csv"
)

results.to_csv(
    results_path,
    index=False,
    encoding="utf-8-sig"
)


# In bao cao phan loai
print("\nKET QUA PHAN LOAI:")
print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0
    )
)

print("\nDA LUU MO HINH:", model_path)
print("DA LUU DU DOAN:", results_path)
