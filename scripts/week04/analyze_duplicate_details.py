import csv
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "mau_goc"


def doc_email():
    with open(DATA_DIR / "email_mau.csv",
              "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def chuan_hoa(text):
    return " ".join(text.strip().lower().split())


def main():
    du_lieu = doc_email()

    nhom_trung = defaultdict(list)

    for row in du_lieu:
        noi_dung = chuan_hoa(row["noi_dung"])
        nhom_trung[noi_dung].append(row)

    print("=" * 70)
    print("CHI TIET CAC NHOM EMAIL TRUNG LAP")
    print("=" * 70)

    for noi_dung, danh_sach in nhom_trung.items():
        if len(danh_sach) > 1:
            print("\nSO LUONG:", len(danh_sach))

            for row in danh_sach:
                print(
                    row["ma"],
                    "| Nhan:", row["nhan"],
                    "| Khuon mau:", row["ma_khuon_mau"],
                    "| Nguoi gan:", row["nguoi_gan"],
                    "| Nguon:", row["nguon"]
                )


if __name__ == "__main__":
    main()