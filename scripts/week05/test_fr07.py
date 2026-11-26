
import os
import pickle
import pandas as pd

from underthesea import word_tokenize
from explain_email import extract_indicators

# =====================================
# 1. DUONG DAN
# =====================================

ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

MODEL_PATH = os.path.join(
    ROOT_DIR,
    "models",
    "email_underthesea_word_char.pkl"
)

DATA_PATH = os.path.join(
    ROOT_DIR,
    "data",
    "mau_goc",
    "email_mau.csv"
)

PREDICTION_PATH = os.path.join(
    ROOT_DIR,
    "results",
    "week05",
    "email_predictions_underthesea_word_char.csv"
)

EVIDENCE_DIR = os.path.join(
    ROOT_DIR,
    "evidence",
    "FR-07"
)

os.makedirs(EVIDENCE_DIR, exist_ok=True)

# =====================================
# 2. TAI DU LIEU VA MO HINH
# =====================================

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")

predictions = pd.read_csv(
    PREDICTION_PATH,
    encoding="utf-8-sig"
)

# Ghep noi dung email voi ket qua M3
data = df.merge(
    predictions[["ma", "nhan_du_doan"]],
    on="ma",
    how="inner"
)

# =====================================
# 3. CHON EMAIL DEMO
# =====================================

phishing_samples = data[
    (data["nhan"] == "lua_dao")
    & (data["nhan_du_doan"] == "lua_dao")
]

normal_samples = data[
    (data["nhan"] == "thuong")
    & (data["nhan_du_doan"] == "thuong")
]

if phishing_samples.empty:
    raise ValueError("Khong tim thay email lua dao duoc du doan dung.")

if normal_samples.empty:
    raise ValueError("Khong tim thay email thuong duoc du doan dung.")

demo_emails = [
    phishing_samples.iloc[0],
    normal_samples.iloc[0]
]

# =====================================
# 4. KIEM THU CANH BAO
# =====================================

print("KIEM THU CANH BAO EMAIL - FR-07")
print("================================")

results = []

for email in demo_emails:

    ma = email["ma"]
    tieu_de = str(email["tieu_de"])
    noi_dung = str(email["noi_dung"])

    van_ban = tieu_de + " " + noi_dung

    # Tien xu ly giong luc huan luyen
    van_ban_tach_tu = word_tokenize(
        van_ban,
        format="text"
    )

    # Mo hinh du doan
    prediction = model.predict(
        [van_ban_tach_tu]
    )[0]

    # Xu ly canh bao
    indicators = []

    if prediction == "lua_dao":
        status = "CANH BAO LUA DAO"
        indicators = extract_indicators(van_ban)
    else:
        status = "EMAIL THONG THUONG"

    print("\nMA EMAIL:", ma)
    print("TIEU DE:", tieu_de)
    print("NHAN THUC TE:", email["nhan"])
    print("NHAN DU DOAN:", prediction)
    print("TRANG THAI:", status)

    print("SO DAU HIEU:", len(indicators))

    for i, reason in enumerate(indicators, start=1):
        print(f"{i}. {reason}")

    if prediction == "lua_dao" and not indicators:
        print(
            "CHU Y: Chua trich xuat duoc dau hieu "
            "theo bo quy tac hien tai. Can kiem tra thu cong."
        )

    results.append({
        "ma": ma,
        "tieu_de": tieu_de,
        "nhan_thuc_te": email["nhan"],
        "nhan_du_doan": prediction,
        "trang_thai": status,
        "so_dau_hieu": len(indicators),
        "ly_do_1": indicators[0] if len(indicators) > 0 else "",
        "ly_do_2": indicators[1] if len(indicators) > 1 else "",
        "ly_do_3": indicators[2] if len(indicators) > 2 else ""
    })

# =====================================
# 5. KIEM TRA VA LUU BANG CHUNG
# =====================================

for result in results:
    assert result["so_dau_hieu"] <= 3

    if result["nhan_du_doan"] == "thuong":
        assert result["trang_thai"] == "EMAIL THONG THUONG"

    if result["nhan_du_doan"] == "lua_dao":
        assert result["trang_thai"] == "CANH BAO LUA DAO"

output_path = os.path.join(
    EVIDENCE_DIR,
    "ket_qua_canh_bao_fr07.csv"
)

pd.DataFrame(results).to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nKIEM TRA FR-07:")
print("PASS: Moi email co toi da 3 dau hieu.")
print("PASS: Trang thai canh bao phu hop voi nhan du doan.")

print("\nDA LUU BANG CHUNG:")
print(output_path)
