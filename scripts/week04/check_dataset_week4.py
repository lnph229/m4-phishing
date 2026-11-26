import csv
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "mau_goc"


def doc_csv(ten_file):
    duong_dan = DATA_DIR / ten_file

    with open(duong_dan, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def thong_ke_du_lieu(ten_file, cot_nhom):
    print("\n" + "=" * 50)
    print("FILE:", ten_file)
    print("=" * 50)

    du_lieu = doc_csv(ten_file)

    print("Tong so mau:", len(du_lieu))

    # Thong ke nhan
    thong_ke_nhan = Counter(row["nhan"] for row in du_lieu)

    print("\nThong ke nhan:")
    for nhan, so_luong in thong_ke_nhan.items():
        print(nhan, ":", so_luong)

    # Thong ke nhom
    thong_ke_nhom = Counter(row[cot_nhom] for row in du_lieu)

    print("\nSo nhom:", len(thong_ke_nhom))

    for nhom, so_luong in thong_ke_nhom.items():
        print(nhom, ":", so_luong)

    # Kiem tra du lieu thieu
    so_mau_thieu = 0

    for row in du_lieu:
        if any(not value or not value.strip()
               for value in row.values()):
            so_mau_thieu += 1

    print("\nSo mau co truong bi thieu:", so_mau_thieu)

    # Kiem tra ma trung
    ma = [row["ma"] for row in du_lieu]
    so_ma_trung = len(ma) - len(set(ma))

    print("So ma bi trung:", so_ma_trung)


def main():
    thong_ke_du_lieu("email_mau.csv", "ma_khuon_mau")
    thong_ke_du_lieu("url_mau.csv", "ma_nhom")


if __name__ == "__main__":
    main()