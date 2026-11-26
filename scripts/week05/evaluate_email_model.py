
import os
import json
import pandas as pd

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# Duong dan du an
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

PREDICTION_PATH = os.path.join(
    ROOT_DIR,
    "results",
    "week05",
    "email_predictions_underthesea_word_char.csv"
)

EVIDENCE_DIR = os.path.join(
    ROOT_DIR, "evidence", "FR-06"
)

os.makedirs(EVIDENCE_DIR, exist_ok=True)

# Kiem tra file du doan
if not os.path.exists(PREDICTION_PATH):
    raise FileNotFoundError(
        "Khong tim thay file du doan: " + PREDICTION_PATH
    )

# Doc ket qua du doan
df = pd.read_csv(
    PREDICTION_PATH,
    encoding="utf-8-sig"
)

# Kiem tra cac cot can thiet
required_columns = ["nhan_thuc_te", "nhan_du_doan"]

for col in required_columns:
    if col not in df.columns:
        raise ValueError("Thieu cot du lieu: " + col)

y_true = df["nhan_thuc_te"]
y_pred = df["nhan_du_doan"]

# Thu tu nhan
labels = ["lua_dao", "thuong"]

# Tinh cac chi so
accuracy = accuracy_score(y_true, y_pred)

precision = precision_score(
    y_true, y_pred,
    pos_label="lua_dao",
    zero_division=0
)

recall = recall_score(
    y_true, y_pred,
    pos_label="lua_dao",
    zero_division=0
)

f1 = f1_score(
    y_true, y_pred,
    pos_label="lua_dao",
    zero_division=0
)

# Classification Report
report = classification_report(
    y_true,
    y_pred,
    labels=labels,
    output_dict=True,
    zero_division=0
)

report_text = classification_report(
    y_true,
    y_pred,
    labels=labels,
    zero_division=0
)

# Confusion Matrix
cm = confusion_matrix(
    y_true,
    y_pred,
    labels=labels
)

cm_df = pd.DataFrame(
    cm,
    index=["Thuc_te_lua_dao", "Thuc_te_thuong"],
    columns=["Du_doan_lua_dao", "Du_doan_thuong"]
)

# Tao du lieu metrics
metrics = {
    "model": "Underthesea Word + Char TF-IDF + Logistic Regression",
    "dataset": "Email Test - Group Split",
    "total_test_samples": int(len(df)),
    "accuracy": float(accuracy),
    "positive_class": "lua_dao",
    "precision_lua_dao": float(precision),
    "recall_lua_dao": float(recall),
    "f1_score_lua_dao": float(f1),
    "support_lua_dao": int(report["lua_dao"]["support"]),
    "support_thuong": int(report["thuong"]["support"]),
    "confusion_matrix": cm.tolist(),
    "confusion_matrix_labels": labels
}

# Luu metrics.json
metrics_path = os.path.join(
    EVIDENCE_DIR, "metrics.json"
)

with open(metrics_path, "w", encoding="utf-8") as f:
    json.dump(
        metrics,
        f,
        ensure_ascii=False,
        indent=4
    )

# Luu confusion matrix
cm_path = os.path.join(
    EVIDENCE_DIR, "confusion_matrix.csv"
)

cm_df.to_csv(
    cm_path,
    encoding="utf-8-sig"
)

# Luu classification report
report_path = os.path.join(
    EVIDENCE_DIR, "classification_report.txt"
)

with open(report_path, "w", encoding="utf-8") as f:
    f.write(report_text)

# In ket qua
print("KET QUA DANH GIA MO HINH - FR-06")
print("--------------------------------")

print("TONG SO MAU TEST:", len(df))
print("ACCURACY:", round(accuracy, 4))

print("\nCHI SO LOP LUA DAO:")
print("PRECISION:", round(precision, 4))
print("RECALL:", round(recall, 4))
print("F1-SCORE:", round(f1, 4))

print("\nCLASSIFICATION REPORT:")
print(report_text)

print("CONFUSION MATRIX:")
print(cm_df)

print("\nDA LUU BANG CHUNG:")
print(metrics_path)
print(cm_path)
print(report_path)
