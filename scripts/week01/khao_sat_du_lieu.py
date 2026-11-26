r"""Khảo sát bộ CSV mẫu M4; chỉ đọc dữ liệu, không mở URL, không huấn luyện.

Chạy từ thư mục gói: py scripts\week01\khao_sat_du_lieu.py
Không cần cài thêm thư viện. Đường dẫn được tính từ vị trí script.
"""
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data' / 'mau_goc'
OUT = ROOT / 'reports' / 'week01'
LABELS = {'lua_dao', 'thuong'}

def read_csv(name, required):
    path = DATA / name
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        missing = set(required) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f'{name}: thiếu cột {sorted(missing)}')
        rows = list(reader)
    if not rows:
        raise ValueError(f'{name}: không có dữ liệu')
    # Tệp hiện tại phải có đúng một id duy nhất cho mỗi dòng.
    ids = [r['ma'] for r in rows]
    if len(ids) != len(set(ids)) or any(not x for x in ids):
        raise ValueError(f'{name}: mã rỗng hoặc mã bị trùng')
    return rows

def write_csv(name, fields, rows):
    with (OUT / name).open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def missing_counts(rows):
    return dict(Counter(k for r in rows for k,v in r.items()
                        if v is None or not v.strip()))

def summarize_groups(rows, group_key):
    groups = defaultdict(list)
    for row in rows:
        groups[row[group_key]].append(row)
    records = []
    for key, members in sorted(groups.items()):
        labels = Counter(r['nhan'] for r in members)
        records.append({'nhom':key,'so_mau':len(members),
                        'lua_dao':labels['lua_dao'],'thuong':labels['thuong']})
    return groups, records

def main():
    OUT.mkdir(exist_ok=True)
    email = read_csv('email_mau.csv',
                     ['ma','loai','tieu_de','noi_dung','nhan','nguoi_gan','ma_khuon_mau','nguon'])
    urls = read_csv('url_mau.csv',['ma','url','nhan','nguoi_gan','ma_nhom'])
    sensitive = read_csv('kiem_thu_du_lieu_nhay_cam.csv',['ma','noi_dung','ky_vong','ghi_chu'])
    for name, rows in [('email',email),('url',urls)]:
        unknown = sorted({r['nhan'] for r in rows} - LABELS)
        if unknown: raise ValueError(f'{name}: nhãn chưa hỗ trợ {unknown}')

    egroups, egrows = summarize_groups(email,'ma_khuon_mau')
    ugroups, ugrows = summarize_groups(urls,'ma_nhom')
    # Trùng ở đây là giống hệt cả tiêu đề và nội dung, chưa phải gần trùng.
    by_content = defaultdict(list)
    for r in email:
        by_content[(r['tieu_de'],r['noi_dung'])].append(r)
    duplicate_rows=[]
    for members in by_content.values():
        if len(members)>1:
            duplicate_rows.append({'cac_ma':'; '.join(r['ma'] for r in members),
                'so_ban':len(members),'so_ban_du':len(members)-1,
                'cac_nhom':'; '.join(sorted({r['ma_khuon_mau'] for r in members})),
                'tieu_de':members[0]['tieu_de']})

    # hostname là kết quả phân tích chuỗi, không phải kết quả truy cập URL.
    hosts=Counter((r['nhan'],urlsplit(r['url']).hostname or '') for r in urls)
    host_rows=[{'nhan':label,'hostname':host,'so_mau':count}
               for (label,host),count in sorted(hosts.items())]
    label_group_counts={label:sum(any(r['nhan']==label for r in members)
                          for members in ugroups.values()) for label in sorted(LABELS)}
    blocked=any(count<2 for count in label_group_counts.values())
    # Đây là chặn do thiếu nhóm độc lập, không phải phép đánh giá mô hình.
    summary={
      'email':{'so_dong':len(email),'nhan':dict(Counter(r['nhan'] for r in email)),
         'so_khuon':len(egroups),'so_noi_dung_khac_nhau':len(by_content),
         'so_ban_trung_du':len(email)-len(by_content),'truong_rong':missing_counts(email)},
      'url':{'so_dong':len(urls),'nhan':dict(Counter(r['nhan'] for r in urls)),
         'so_nhom':len(ugroups),'so_url_khac_nhau':len({r['url'] for r in urls}),
         'so_nhom_chua_tung_nhan':label_group_counts,
         'bi_chan_tach_hai_phia_du_nhan_do_thieu_nhom':blocked,
         'truong_rong':missing_counts(urls)},
      'ca_nhay_cam':{'so_ca':len(sensitive),'ky_vong':dict(Counter(r['ky_vong'] for r in sensitive))},
      'sha256_tep':{p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                     for p in sorted(DATA.glob('*.csv'))},
      'gioi_han':'Chỉ khảo sát dữ liệu gốc; chưa lọc dữ liệu nhạy, tách train/test hoặc huấn luyện.'
    }
    (OUT/'khao_sat_du_lieu.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    fields=['nhom','so_mau','lua_dao','thuong']
    write_csv('khuon_mau_email.csv',fields,egrows)
    write_csv('nhom_url.csv',fields,ugrows)
    write_csv('trung_email.csv',['cac_ma','so_ban','so_ban_du','cac_nhom','tieu_de'],duplicate_rows)
    write_csv('hostname_url.csv',['nhan','hostname','so_mau'],host_rows)
    report=f"""# Nhận xét dữ liệu mẫu tuần 1

## Phạm vi kiểm tra
Đọc trực tiếp ba CSV gốc. Đây là dữ liệu giả lập theo README của gói mẫu.
Chưa huấn luyện mô hình, chưa chạy bộ lọc FR-02 và chưa nghiệm thu FR-04 đến FR-08.

## Kết quả đếm
- Email: {len(email)} dòng; nhãn {summary['email']['nhan']}; {len(egroups)} khuôn mẫu.
- Có {len(by_content)} cặp tiêu đề và nội dung khác nhau, {len(email)-len(by_content)} bản trùng dư.
- URL: {len(urls)} dòng; nhãn {summary['url']['nhan']}; {len(ugroups)} nhóm.
- Có {summary['url']['so_url_khac_nhau']} URL khác nhau.
- Nhóm có mẫu từng nhãn URL: {label_group_counts}.
- Ca kiểm thử nhạy cảm: {len(sensitive)}; kỳ vọng {summary['ca_nhay_cam']['ky_vong']}.

## Phát hiện và xử lý đề xuất
1. H05 lặp nguyên văn 10 lần; H03 có E0082 và E0087 trùng nhau. Xem reports/week01/trung_email.csv.
2. 40 URL thường cùng nhóm UG-truong. Giữ nguyên nhóm thì không thể có cả hai nhãn ở cả train và test. Cần bổ sung tên miền hợp lệ độc lập.
3. Mã nhóm và mã khuôn chỉ dùng tách tập, không đưa làm đặc trưng dự đoán.
4. Các CSV gốc chưa có ngày gán; URL chưa có trường nguồn và loại riêng. Bổ sung ở schema bàn giao, không tự điền ngày cũ không biết.
5. S04 có kỳ vọng điều kiện, trong khi README mô tả bốn ca phải từ chối. Chốt chính sách OTP cùng Linh.
6. Dữ liệu lặp khuôn và có tên miền đặc trưng từng nhãn. Chưa thể kết luận hiệu quả trên dữ liệu thực.

## Bằng chứng
reports/week01/khao_sat_du_lieu.json, khuon_mau_email.csv, nhom_url.csv, trung_email.csv, hostname_url.csv.
Các nhận xét cụ thể H05, H03, UG-truong thuộc snapshot mẫu hiện tại; nếu thay bộ dữ liệu thì phải rà lại.
"""
    (ROOT/'docs/02_Nhan_xet_du_lieu.md').write_text(report,encoding='utf-8')
    print(f"EMAIL: {len(email)} dong; {len(egroups)} khuon; {len(by_content)} noi dung khac nhau")
    print(f"URL: {len(urls)} dong; {len(ugroups)} nhom")
    print('NHAN EMAIL:',dict(Counter(r['nhan'] for r in email)))
    print('NHAN URL:',dict(Counter(r['nhan'] for r in urls)))
    print('URL: can bo sung nhom doc lap truoc khi danh gia theo nhom' if blocked else 'URL: khong bi chan boi dieu kien thieu 2 nhom moi nhan; van phai kiem tra tung split')
    print('Da ghi bao cao vao reports/week01/ va docs/02_Nhan_xet_du_lieu.md')

if __name__=='__main__':
    try: main()
    except (OSError, ValueError, csv.Error) as exc:
        print('LOI:',exc,file=sys.stderr)
        raise SystemExit(1)
