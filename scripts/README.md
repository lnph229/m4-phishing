# Quan ly ma nguon theo tuan

## Quy tac
- `week01`: khao sat du lieu, doi chieu phieu gan nhan va kiem tra fixture.
- `week02`: hien chua co script trong goi project; xem README rieng.
- `week03`: kiem tra URL, nhom URL va trich xuat dac trung.
- `week04`: kiem tra chat luong du lieu, trung lap, dac trung va chia Train/Test email.
- `common`: module dung chung, hien co `url_analyzer.py`.

## Cach chay
Mo Terminal tai thu muc goc project (cung cap voi README.md), sau do chay:
- `py scripts\\week01\\khao_sat_du_lieu.py`
- `py scripts\\week01\\doi_chieu_gan_nhan.py`
- `py scripts\\week03\\check_url_data.py`
- `py scripts\\week03\\check_url_groups.py`
- `py scripts\\week03\\extract_url_features.py data\\mau_goc\\url_mau.csv data\\processed\\url_features.csv`
- `py scripts\\week04\\check_dataset_week4.py`
- `py scripts\\week04\\group_split_email.py`
- `py scripts\\week04\\random_split_email.py`
- `py scripts\\week04\\validate_url_features.py`

Mot so script can thu vien ben thu ba; cai dat bang `py -m pip install -r requirements.txt`.

## Luu y
- Khong sua/xoa CSV goc trong `data/mau_goc`.
- `group_split_email.py` va `random_split_email.py` la hai cach chia de doi chieu; khong dong nghia da huan luyen mo hinh.
- Cac script tuan 4 hien in ket qua ra Terminal; hay luu log/anh bang chung vao `results/week04`.
- Khi them script moi, dat vao tuan tuong ung va cap nhat README nay.
