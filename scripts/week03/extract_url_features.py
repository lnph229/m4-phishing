import csv
import sys
from pathlib import Path

# Them thu muc goc du an vao sys.path de import module dung khi chay script truc tiep.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.common.url_analyzer import trich_xuat_dac_trung


def doc_du_lieu_url(duong_dan):
    with open(duong_dan, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        cot_bat_buoc = [
            "ma", "url", "nhan", "nguoi_gan", "ma_nhom"
        ]

        if not reader.fieldnames or not all(
            cot in reader.fieldnames for cot in cot_bat_buoc
        ):
            raise ValueError("File CSV thieu cot bat buoc!")

        return list(reader)


def xu_ly_du_lieu(danh_sach):
    ket_qua = []

    for dong in danh_sach:
        url = dong["url"]

        dac_trung = trich_xuat_dac_trung(url)

        dong_moi = dong.copy()
        dong_moi.update(dac_trung)

        ket_qua.append(dong_moi)

    return ket_qua


def ghi_file_csv(duong_dan, danh_sach):
    if not danh_sach:
        print("Khong co du lieu de ghi!")
        return

    ten_cot = list(danh_sach[0].keys())

    with open(
        duong_dan,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=ten_cot
        )

        writer.writeheader()
        writer.writerows(danh_sach)


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print(
            "Cach dung: python scripts/week03/extract_url_features.py "
            "<file_dau_vao> <file_dau_ra>"
        )
        sys.exit(1)

    file_dau_vao = sys.argv[1]
    file_dau_ra = sys.argv[2]

    try:
        du_lieu = doc_du_lieu_url(file_dau_vao)

        ket_qua = xu_ly_du_lieu(du_lieu)

        ghi_file_csv(file_dau_ra, ket_qua)

        print("Da xu ly thanh cong!")
        print("Tong so URL:", len(ket_qua))
        print("File ket qua:", file_dau_ra)

    except (OSError, ValueError) as loi:
        print("Loi:", loi)
        sys.exit(1)