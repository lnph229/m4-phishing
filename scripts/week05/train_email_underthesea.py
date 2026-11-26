import os
import pickle
import pandas as pd

from underthesea import word_tokenize

from sklearn.model_selection import GroupShuffleSplit
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.metrics import classification_report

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

RANDOM_STATE = 42
TEST_SIZE = 0.3

df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")

df["tieu_de"] = df["tieu_de"].fillna("")
df["noi_dung"] = df["noi_dung"].fillna("")

df["van_ban"] = (
    df["tieu_de"].astype(str)
    + " "
    + df["noi_dung"].astype(str)
)

# Tach tu tieng Viet
df["van_ban_tach_tu"] = df["van_ban"].apply(
    lambda x: word_tokenize(x, format="text")
)

X = df["van_ban_tach_tu"]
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

print("SO MAU TRAIN:", len(X_train))
print("SO MAU TEST:", len(X_test))

print("NHOM TRAIN:", sorted(groups_train))
print("NHOM TEST:", sorted(groups_test))

if groups_train.intersection(groups_test):
    raise ValueError("PHAT HIEN GROUP LEAKAGE!")

print("PASS: Khong co group leakage")

# Tao mo hinh TF-IDF + Logistic Regression
model = Pipeline([
    (
        "tfidf",
        FeatureUnion([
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
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            random_state=RANDOM_STATE
        )
    )
])

print("\nBAT DAU HUAN LUYEN...")

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("\nKET QUA PHAN LOAI:")
print(classification_report(y_test, y_pred))

# Luu mo hinh
model_path = os.path.join(
    MODEL_DIR, "email_underthesea_word_char.pkl"
)

with open(model_path, "wb") as f:
    pickle.dump(model, f)

# Luu du doan
result = pd.DataFrame({
    "ma": df.iloc[test_index]["ma"].values,
    "nhan_thuc_te": y_test.values,
    "nhan_du_doan": y_pred
})

result_path = os.path.join(
    RESULT_DIR, "email_predictions_underthesea_word_char.csv"
)

result.to_csv(result_path, index=False, encoding="utf-8-sig")

print("\nDA LUU MO HINH:", model_path)
print("DA LUU DU DOAN:", result_path)