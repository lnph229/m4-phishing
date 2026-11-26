import csv


from pathlib import Path
def doc_du_lieu(duong_dan):
    with open(duong_dan, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return list(reader)


def thong_ke_nhom(du_lieu):
    thong_ke = {}

    for dong in du_lieu:
        ma_nhom = dong["ma_nhom"]
        nhan = dong["nhan"]

        if ma_nhom not in thong_ke:
            thong_ke[ma_nhom] = {}

        thong_ke[ma_nhom][nhan] = (
            thong_ke[ma_nhom].get(nhan, 0) + 1
        )

    print("TONG SO NHOM:", len(thong_ke))

    print("\nCHI TIET CAC NHOM:")

    for ma_nhom, nhan in thong_ke.items():
        print("\nNhom:", ma_nhom)

        for ten_nhan, so_luong in nhan.items():
            print(" ", ten_nhan, ":", so_luong)


if __name__ == "__main__":
    du_lieu = doc_du_lieu(
        str(Path(__file__).resolve().parents[2] / "data/processed/url_features.csv")
    )

    thong_ke_nhom(du_lieu)
