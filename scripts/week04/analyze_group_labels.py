import csv
from pathlib import Path
from collections import defaultdict, Counter

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "mau_goc"


def doc_csv(ten_file):
    duong_dan = DATA_DIR / ten_file

    with open(duong_dan, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def phan_tich_nhom(ten_file, cot_nhom):
    du_lieu = doc_csv(ten_file)

    nhom_du_lieu = defaultdict(list)

    for row in du_lieu:
        nhom = row[cot_nhom]
        nhan = row["nhan"]

        nhom_du_lieu[nhom].append(nhan)

    print("\n" + "=" * 60)
    print("FILE:", ten_file)
    print("=" * 60)

    print(f"{'Nhom':<35} {'Lua dao':<12} {'Thuong':<12} {'Tong':<8}")

    for nhom, danh_sach_nhan in nhom_du_lieu.items():
        thong_ke = Counter(danh_sach_nhan)

        lua_dao = thong_ke["lua_dao"]
        thuong = thong_ke["thuong"]
        tong = len(danh_sach_nhan)

        print(f"{nhom:<35} {lua_dao:<12} {thuong:<12} {tong:<8}")

    print("\nTong so nhom:", len(nhom_du_lieu))


def main():
    phan_tich_nhom("email_mau.csv", "ma_khuon_mau")
    phan_tich_nhom("url_mau.csv", "ma_nhom")


if __name__ == "__main__":
    main()