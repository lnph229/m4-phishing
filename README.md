# M4 - Phat hien email va URL lua dao tieng Viet

Project da duoc sap xep lai theo tuan de de quan ly. Du lieu goc va noi dung
ma nguon duoc giu lai; mot so duong dan/import duoc cap nhat de phu hop voi
cau truc thu muc moi.

## Cau truc
- `data/mau_goc`: CSV goc va quy uoc nhan mau do giang vien cung cap.
- `data/processed`: du lieu da xu ly, hien co `url_features.csv`.
- `scripts/week01`: khao sat du lieu, doi chieu gan nhan, kiem tra fixture.
- `scripts/week02`: chua co script trong goi project duoc gui.
- `scripts/week03`: kiem tra nhom URL va trich xuat dac trung URL.
- `scripts/week04`: kiem tra, phan tich du lieu va chia Train/Test email.
- `scripts/common`: module dung chung.
- `tests`: kiem thu ma phan tich URL.
- `docs`: tai lieu pham vi, quy uoc va cac ban du thao.
- `reports/week01`: cac bang ket qua khao sat da co.
- `reports/week02..week04`: noi luu bang ket qua tung tuan.
- `results/week01..week04`: noi luu log, anh chup va bang chung chay.

## Cai dat
Mo Terminal tai thu muc goc project:
```powershell
py --version
py -m pip install -r requirements.txt
```

## Chay mot so chuong trinh
```powershell
py scripts\week01\khao_sat_du_lieu.py
py scripts\week01\doi_chieu_gan_nhan.py
py scripts\week03\check_url_data.py
py scripts\week03\check_url_groups.py
py scripts\week03\extract_url_features.py data\mau_goc\url_mau.csv data\processed\url_features.csv
py scripts\week04\check_dataset_week4.py
py scripts\week04\group_split_email.py
py scripts\week04\random_split_email.py
py scripts\week04\validate_url_features.py
```

## Kiem thu
```powershell
py -m unittest discover -s tests -v
```

## Trang thai can nho
- Chia Train/Test khong phai la huan luyen mo hinh.
- Goi project nay chua co script huan luyen va chua co metrics Accuracy,
  Precision, Recall, F1-score.
- URL co mot nhom nhan `thuong` theo snapshot mau; khong tu y tach mot nhom
  thanh nhieu nhom gia de ep group split co du hai nhan.
- Giu nguyen du lieu goc. Khong truy cap cac URL mau.
- `dataset_url.csv` duoc giu nguyen; README du lieu mau khong liet ke file nay
  trong danh muc CSV chinh, can xac minh muc dich truoc khi su dung.
