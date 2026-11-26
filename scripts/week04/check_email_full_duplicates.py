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


def kiem_tra(du_lieu, cac_cot):
    nhom = defaultdict(list)

    for row in du_lieu:
        khoa = tuple(chuan_hoa(row[cot]) for cot in cac_cot)
        nhom[khoa].append(row["ma"])

    ket_qua = {
        khoa: ma
        for khoa, ma in nhom.items()
        if len(ma) > 1
    }

    print("\nCac cot kiem tra:", cac_cot)
    print("So nhom trung:", len(ket_qua))

    for ma in ket_qua.values():
        print("Ma trung:", ma)


def main():
    du_lieu = doc_email()

    print("=" * 60)
    print("KIEM TRA TRUNG TIEU DE")
    print("=" * 60)

    kiem_tra(du_lieu, ["tieu_de"])

    print("\n" + "=" * 60)
    print("KIEM TRA TRUNG TOAN BO EMAIL")
    print("=" * 60)

    kiem_tra(du_lieu, ["tieu_de", "noi_dung"])


if __name__ == "__main__":
    main()