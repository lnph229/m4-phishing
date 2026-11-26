
import os
import json
import pickle
import pandas as pd

from underthesea import word_tokenize

from sklearn.model_selection import GroupShuffleSplit
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# =====================================
# 1. CAU HINH
# =====================================

ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

DATA_PATH = os.path.join(
    ROOT_DIR, "data", "mau_goc", "email_mau.csv"
)

EVIDENCE_DIR = os.path.join(
    ROOT_DIR, "evidence", "FR-08"
)

OLD_PREDICTION_PATH = os.path.join(
    ROOT_DIR,
    "results",
    "week05",
    "email_predictions_underthesea_word_char.csv"
)

os.makedirs(EVIDENCE_DIR, exist_ok=True)

RANDOM_STATE = 42
TEST_SIZE = 0.3

# =====================================
# 2. DOC VA TIEN XU LY DU LIEU
# =====================================

df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")

df["van_ban"] = (
    df["tieu_de"].fillna("").astype(str)
    + " "
    + df["noi_dung"].fillna("").astype(str)
)

df["van_ban_tach_tu"] = df["van_ban"].apply(
    lambda x: word_tokenize(x, format="text")
)

X = df["van_ban_tach_tu"]
y = df["nhan"]
groups = df["ma_khuon_mau"]

# =====================================
# 3. HAM HUAN LUYEN VA DANH GIA
# =====================================

def run_experiment(run_name):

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

    train_groups = sorted(
        groups.iloc[train_index].unique().tolist()
    )

    test_groups = sorted(
        groups.iloc[test_index].unique().tolist()
    )

    # Kiem tra group leakage
    if set(train_groups) & set(test_groups):
        raise ValueError("PHAT HIEN GROUP LEAKAGE")

    # Mo hinh M3: Word + Char TF-IDF
    feature_union = FeatureUnion([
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

    model = LogisticRegression(
        max_iter=1000,
        random_state=RANDOM_STATE
    )

    # Trich xuat dac trung
    X_train_features = feature_union.fit_transform(X_train)
    X_test_features = feature_union.transform(X_test)

    # Huan luyen
    model.fit(X_train_features, y_train)

    # Du doan
    y_pred = model.predict(X_test_features)

    probabilities = model.predict_proba(X_test_features)
    confidence = probabilities.max(axis=1)

    # Tinh chi so
    metrics = {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision_lua_dao": float(
            precision_score(
                y_test, y_pred,
                pos_label="lua_dao",
                zero_division=0
            )
        ),
        "recall_lua_dao": float(
            recall_score(
                y_test, y_pred,
                pos_label="lua_dao",
                zero_division=0
            )
        ),
        "f1_lua_dao": float(
            f1_score(
                y_test, y_pred,
                pos_label="lua_dao",
                zero_division=0
            )
        )
    }

    # Luu du doan
    predictions = pd.DataFrame({
        "ma": df.iloc[test_index]["ma"].values,
        "nhan_thuc_te": y_test.values,
        "nhan_du_doan": y_pred,
        "do_tin_cay": confidence
    })

    prediction_path = os.path.join(
        EVIDENCE_DIR,
        f"predictions_{run_name}.csv"
    )

    predictions.to_csv(
        prediction_path,
        index=False,
        encoding="utf-8-sig"
    )

    return {
        "metrics": metrics,
        "train_groups": train_groups,
        "test_groups": test_groups,
        "train_ids": sorted(
            df.iloc[train_index]["ma"].astype(str).tolist()
        ),
        "test_ids": sorted(
            df.iloc[test_index]["ma"].astype(str).tolist()
        ),
        "predictions": predictions,
        "prediction_path": prediction_path
    }


# =====================================
# 4. CHAY THI NGHIEM LAN 1 VA LAN 2
# =====================================

print("BAT DAU KIEM THU FR-08")
print("========================")

run1 = run_experiment("run1")
run2 = run_experiment("run2")

# =====================================
# 5. SO SANH KET QUA
# =====================================

same_train = run1["train_ids"] == run2["train_ids"]
same_test = run1["test_ids"] == run2["test_ids"]

same_groups = (
    run1["train_groups"] == run2["train_groups"]
    and run1["test_groups"] == run2["test_groups"]
)

same_predictions = (
    run1["predictions"]["nhan_du_doan"].tolist()
    == run2["predictions"]["nhan_du_doan"].tolist()
)

same_metrics = run1["metrics"] == run2["metrics"]

print("\nKET QUA LAN 1:")
print(run1["metrics"])

print("\nKET QUA LAN 2:")
print(run2["metrics"])

print("\nKIEM TRA TINH ON DINH:")
print("CUNG DANH SACH TRAIN:", "PASS" if same_train else "FAIL")
print("CUNG DANH SACH TEST:", "PASS" if same_test else "FAIL")
print("CUNG NHOM DU LIEU:", "PASS" if same_groups else "FAIL")
print("CUNG NHAN DU DOAN:", "PASS" if same_predictions else "FAIL")
print("CUNG CAC CHI SO:", "PASS" if same_metrics else "FAIL")

# =====================================
# 6. LUU BAO CAO FR-08
# =====================================

summary = {
    "model": "Underthesea Word + Char TF-IDF + Logistic Regression",
    "random_state": RANDOM_STATE,
    "test_size": TEST_SIZE,
    "run_1": run1["metrics"],
    "run_2": run2["metrics"],
    "same_train_ids": same_train,
    "same_test_ids": same_test,
    "same_groups": same_groups,
    "same_predictions": same_predictions,
    "same_metrics": same_metrics,
    "result": (
        "PASS"
        if all([
            same_train,
            same_test,
            same_groups,
            same_predictions,
            same_metrics
        ])
        else "FAIL"
    )
}

summary_path = os.path.join(
    EVIDENCE_DIR, "reproducibility_report.json"
)

with open(summary_path, "w", encoding="utf-8") as f:
    json.dump(
        summary,
        f,
        ensure_ascii=False,
        indent=4
    )

print("\nKET LUAN FR-08:", summary["result"])
print("\nDA LUU BAO CAO:")
print(summary_path)
print(run1["prediction_path"])
print(run2["prediction_path"])
