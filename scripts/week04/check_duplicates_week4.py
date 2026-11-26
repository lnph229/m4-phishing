import csv
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "mau_goc"


def doc_csv(ten_file):
    with open(DATA_DIR / ten_file, "r",
              encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def chuan_hoa_noi_dung(text):
    return " ".join(text.strip().lower().split())


def kiem_tra_trung(du_lieu, cot_noi_dung):
    nhom_trung = defaultdict(list)

    for row in du_lieu:
        noi_dung = chuan_hoa_noi_dung(row[cot_noi_dung])
        nhom_trung[noi_dung].append(row["ma"])

    ket_qua = {
        noi_dung: danh_sach_ma
        for noi_dung, danh_sach_ma in nhom_trung.items()
        if len(danh_sach_ma) > 1
    }

    return ket_qua


def main():
    # Kiem tra email
    email = doc_csv("email_mau.csv")

    print("=" * 50)
    print("KIEM TRA TRUNG LAP EMAIL")
    print("=" * 50)

    trung_email = kiem_tra_trung(email, "noi_dung")

    print("So nhom noi dung trung:", len(trung_email))

    for noi_dung, danh_sach_ma in trung_email.items():
        print("Cac ma trung:", danh_sach_ma)

    # Kiem tra URL
    url = doc_csv("url_mau.csv")

    print("\n" + "=" * 50)
    print("KIEM TRA TRUNG LAP URL")
    print("=" * 50)

    trung_url = kiem_tra_trung(url, "url")

    print("So nhom URL trung:", len(trung_url))

    for noi_dung, danh_sach_ma in trung_url.items():
        print("Cac ma trung:", danh_sach_ma)


if __name__ == "__main__":
    main()