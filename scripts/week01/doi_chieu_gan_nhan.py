"""So sánh hai phiếu đã điền; không tự điền nhãn và không sửa phiếu gốc."""
import csv
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
ALLOWED={'lua_dao','thuong','khong_chac',''}

def read(name):
    with (ROOT/'gan_nhan'/name).open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    if len({r['ma_phieu'] for r in rows})!=len(rows):
        raise ValueError(f'{name}: ma_phieu bị trùng')
    for r in rows:
        r['nhan']=r['nhan'].strip()
        if r['nhan'] not in ALLOWED:
            raise ValueError(f"{name}: nhãn không hợp lệ ở {r['ma_phieu']}")
    return {r['ma_phieu']:r for r in rows}

def main():
    h=read('phieu_Hau.csv'); l=read('phieu_Linh.csv')
    if set(h)!=set(l): raise ValueError('Hai phiếu không cùng danh sách mã')
    results=[]; complete=agree=0
    for key in h:
        for field in ['loai','tieu_de','noi_dung']:
            if h[key][field]!=l[key][field]:
                raise ValueError(f'{key}: nội dung hai phiếu đã bị thay đổi khác nhau')
        a,b=h[key]['nhan'],l[key]['nhan']
        done=bool(a and b)
        complete+=int(done); agree+=int(done and a==b)
        status='chua_du_hai_nhan' if not done else ('dong_y' if a==b else 'bat_dong')
        results.append({'ma_phieu':key,'nhan_Hau':a,'ly_do_Hau':h[key]['ly_do'],
            'nhan_Linh':b,'ly_do_Linh':l[key]['ly_do'],'trang_thai':status,
            'nhan_chot':'','can_cu_chot':''})
    out=ROOT/'reports/week01/doi_chieu_gan_nhan.csv'
    with out.open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(results[0]))
        writer.writeheader();writer.writerows(results)
    print(f'Da co {complete}/{len(results)} cap nhan duoc dien boi ca hai nguoi.')
    if complete:
        print(f'Dong y: {agree}/{complete}; ty le {agree/complete:.1%}.')
    else: print('Chua co cap nhan hoan tat; chua tinh ty le dong y.')
    print('Do la do nhat quan gan nhan tren phieu, khong phai do chinh xac mo hinh.')
    print('Da ghi reports/week01/doi_chieu_gan_nhan.csv')

if __name__=='__main__': main()
