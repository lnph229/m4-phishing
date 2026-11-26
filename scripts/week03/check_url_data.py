import csv


from pathlib import Path
def kiem_tra_du_lieu(duong_dan):
    with open(duong_dan, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        du_lieu = list(reader)

    print("TONG SO URL:", len(du_lieu))

    # Kiem tra URL trung lap
    danh_sach_url = [dong["url"] for dong in du_lieu]

    so_url_trung = len(danh_sach_url) - len(set(danh_sach_url))

    print("SO URL TRUNG:", so_url_trung)

    # Kiem tra du lieu thieu
    so_dong_thieu = 0

    for dong in du_lieu:
        for cot in ["ma", "url", "nhan", "nguoi_gan", "ma_nhom"]:
            if not dong[cot].strip():
                so_dong_thieu += 1
                break

    print("SO DONG THIEU DU LIEU:", so_dong_thieu)

    # Thong ke nhan
    thong_ke = {}

    for dong in du_lieu:
        nhan = dong["nhan"]
        thong_ke[nhan] = thong_ke.get(nhan, 0) + 1

    print("\nTHONG KE NHAN:")

    for nhan, so_luong in thong_ke.items():
        print(nhan, ":", so_luong)


if __name__ == "__main__":
    kiem_tra_du_lieu(str(Path(__file__).resolve().parents[2] / "data/processed/url_features.csv"))
