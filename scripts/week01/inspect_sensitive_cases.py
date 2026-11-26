import csv
from pathlib import Path

file_path = Path(__file__).resolve().parents[2] / "data/mau_goc/kiem_thu_du_lieu_nhay_cam.csv"

try:
    with open(file_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)

        print("CAC COT:", reader.fieldnames)

        rows = list(reader)

        print("TONG SO CA KIEM THU:", len(rows))
        print("\nCHI TIET CAC CA:")

        for row in rows:
            print("-" * 50)

            for key, value in row.items():
                print(f"{key}: {value}")

except UnicodeDecodeError:
    print("Khong doc duoc file bang UTF-8.")
    print("Can kiem tra encoding cua file.")
except FileNotFoundError:
    print("Khong tim thay file:", file_path)