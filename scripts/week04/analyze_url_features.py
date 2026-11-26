import csv


from pathlib import Path
def doc_du_lieu(duong_dan):
    with open(duong_dan, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return list(reader)


def phan_tich_trung_binh(du_lieu, cot):
    nhom_nhan = {}

    for dong in du_lieu:
        nhan = dong["nhan"]

        if nhan not in nhom_nhan:
            nhom_nhan[nhan] = []

        nhom_nhan[nhan].append(float(dong[cot]))

    print("\nTRUNG BINH:", cot)

    for nhan, danh_sach in nhom_nhan.items():
        trung_binh = sum(danh_sach) / len(danh_sach)

        print(nhan, ":", round(trung_binh, 4))


def thong_ke_dac_trung(du_lieu, cot):
    print("\nTHONG KE:", cot)

    for nhan in ["lua_dao", "thuong"]:
        danh_sach = [
            dong for dong in du_lieu
            if dong["nhan"] == nhan
        ]

        so_luong = sum(
            1 for dong in danh_sach
            if dong[cot].lower() == "true"
        )

        print(nhan, ":", so_luong, "/", len(danh_sach))


if __name__ == "__main__":

    du_lieu = doc_du_lieu(
        str(Path(__file__).resolve().parents[2] / "data/processed/url_features.csv")
    )

    print("TONG SO URL:", len(du_lieu))

    # So sanh cac dac trung dang so
    cac_cot_so = [
        "url_length",
        "hostname_length",
        "path_length",
        "dot_count",
        "hyphen_count",
        "digit_ratio"
    ]

    for cot in cac_cot_so:
        phan_tich_trung_binh(du_lieu, cot)

    # Thong ke cac dac trung dang True/False
    cac_cot_dung_sai = [
        "is_ip",
        "is_punycode",
        "is_https"
    ]

    for cot in cac_cot_dung_sai:
        thong_ke_dac_trung(du_lieu, cot)
