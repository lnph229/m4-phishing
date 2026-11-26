
import os
import pickle
import pandas as pd

from underthesea import word_tokenize

ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

MODEL_PATH = os.path.join(
    ROOT_DIR, "models", "email_underthesea_word_char.pkl"
)

DATA_PATH = os.path.join(
    ROOT_DIR, "data", "mau_goc", "email_mau.csv"
)

EVIDENCE_DIR = os.path.join(
    ROOT_DIR, "evidence", "FR-05"
)

os.makedirs(EVIDENCE_DIR, exist_ok=True)

# Kiem tra va tai mo hinh
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Khong tim thay mo hinh: " + MODEL_PATH)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

# Doc du lieu goc
df_original = pd.read_csv(DATA_PATH, encoding="utf-8-sig")
original_ids = set(df_original["ma"].astype(str))

# Danh sach email moi
samples = [
    {
        "ma": "NEW001",
        "tieu_de": "Thong bao xu ly hoc phi",
        "noi_dung": (
            "Phong tai chinh thong bao sinh vien kiem tra "
            "tinh trang hoc phi tren cong thong tin. "
            "Neu co thac mac, sinh vien lien he truc tiep "
            "phong tai chinh trong gio hanh chinh."
        )
    },
    {
        "ma": "NEW002",
        "tieu_de": "Thong bao lich sinh hoat cau lac bo",
        "noi_dung": (
            "Cau lac bo lap trinh thong bao buoi sinh hoat "
            "vao luc 14 gio thu bay tai phong A203. "
            "Thanh vien vui long sap xep thoi gian tham gia. "
            "Noi dung buoi sinh hoat la chia se kien thuc "
            "lap trinh Python."
        )
    }
]

# Kiem tra ma email moi
for sample in samples:
    if sample["ma"] in original_ids:
        raise ValueError("Ma email da ton tai: " + sample["ma"])

# Du doan
results = []

print("KIEM THU EMAIL MOI - FR-05")
print("----------------------------")

for sample in samples:
    van_ban = sample["tieu_de"] + " " + sample["noi_dung"]

    van_ban_tach_tu = word_tokenize(
        van_ban,
        format="text"
    )

    prediction = model.predict([van_ban_tach_tu])[0]

    confidence = None

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(
            [van_ban_tach_tu]
        )[0]
        confidence = float(max(probabilities))

    print("\nMA EMAIL:", sample["ma"])
    print("TIEU DE:", sample["tieu_de"])
    print("NHAN DU DOAN:", prediction)

    if confidence is not None:
        print("DO TIN CAY:", round(confidence, 4))

    results.append({
        "ma": sample["ma"],
        "tieu_de": sample["tieu_de"],
        "noi_dung": sample["noi_dung"],
        "nhan_du_doan": prediction,
        "do_tin_cay": confidence,
        "nguon_mau": "tu_soan"
    })

# Luu ket qua
output_path = os.path.join(
    EVIDENCE_DIR,
    "ket_qua_kiem_thu_email_moi.csv"
)

pd.DataFrame(results).to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nDA LUU KET QUA:")
print(output_path)
