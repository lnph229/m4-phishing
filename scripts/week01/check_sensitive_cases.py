import csv
from pathlib import Path

file_path = Path(__file__).resolve().parents[2] / "data/mau_goc/kiem_thu_du_lieu_nhay_cam.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# Dem so ca theo ket qua mong doi
thong_ke = {
    "tu_choi": 0,
    "tu_choi_neu_nhom_bat_luat_OTP": 0,
    "cho_luu": 0
}

ma_da_gap = []

for row in rows:
    ma = row["ma"]
    ky_vong = row["ky_vong"]

    ma_da_gap.append(ma)

    if ky_vong in thong_ke:
        thong_ke[ky_vong] += 1
    else:
        print("Ket qua mong doi khong hop le:", ma, ky_vong)

print("TONG SO CA:", len(rows))
print("\nTHONG KE KET QUA MONG DOI:")

for ket_qua, so_luong in thong_ke.items():
    print(ket_qua, ":", so_luong)

# Kiem tra ma ca kiem thu
ma_bat_buoc = ["S01", "S02", "S03", "S04", "S05", "S06"]

print("\nKIEM TRA MA CA:")

if len(ma_da_gap) != len(set(ma_da_gap)):
    print("CO MA CA BI TRUNG")
else:
    print("KHONG CO MA CA BI TRUNG")

if set(ma_da_gap) == set(ma_bat_buoc):
    print("DU 6 MA CA KIEM THU")
else:
    print("MA CA KHONG KHOP")
    print("Ma thieu:", set(ma_bat_buoc) - set(ma_da_gap))
    print("Ma la:", set(ma_da_gap) - set(ma_bat_buoc))

# Kiem tra ket qua theo README
print("\nDOI CHIEU README:")

if thong_ke["tu_choi"] == 3:
    print("PASS: Co 3 ca tu choi truc tiep")
else:
    print("FAIL: So ca tu choi truc tiep khong dung")

if thong_ke["tu_choi_neu_nhom_bat_luat_OTP"] == 1:
    print("PASS: Co 1 ca tu choi co dieu kien OTP")
else:
    print("FAIL: So ca OTP khong dung")

if thong_ke["cho_luu"] == 2:
    print("PASS: Co 2 ca cho phep luu")
else:
    print("FAIL: So ca cho phep luu khong dung")