# Dữ liệu mẫu — SRS-TTTN-M4: Phát hiện email và URL lừa đảo tiếng Việt

> Toàn bộ dữ liệu là giả lập, sinh bằng chương trình với hạt giống cố định. Không có người, tổ chức hay hệ thống thật.

## Mục đích

Cung cấp tập khởi đầu cân bằng gồm email tiếng Việt tự soạn theo 12 khuôn mẫu và URL hư cấu (tên miền trường giả lập truong-demo.edu.vn), có mã khuôn mẫu để tách tập theo nhóm, cùng bộ ca kiểm thử chặn dữ liệu nhạy cảm.

## Danh mục tệp

| Tệp | Nội dung | Phục vụ |
|---|---|---|
| `email_mau.csv` | 120 email (60 lừa đảo / 60 thường), 12 khuôn mẫu | FR-01, FR-04..FR-08 |
| `url_mau.csv` | 80 URL (40/40), cột ma_nhom để tách theo tên miền | FR-05..FR-07 |
| `kiem_thu_du_lieu_nhay_cam.csv` | 6 ca: 4 phải từ chối, 2 cho lưu | FR-02 |
| `QUY_UOC_NHAN_mau.md` | Quy ước nhãn khởi đầu | FR-03 |

## Cách sử dụng

1. Sửa và chốt QUY_UOC_NHAN_mau.md → đổi tên QUY_UOC_NHAN.md trong repo.
2. Nạp email_mau.csv, url_mau.csv vào kho nhãn qua chức năng FR-01 (bộ lọc FR-02 chạy khi nạp).
3. Chạy kiem_thu_du_lieu_nhay_cam.csv qua hàm kiểm tra: so cột ky_vong.
4. Tách tập bằng GroupShuffleSplit theo ma_khuon_mau (email) / ma_nhom (URL), seed cố định; in số mẫu mỗi phía.
5. Thử thêm: tách ngẫu nhiên không theo nhóm và so độ đo — chênh lệch là minh chứng rò rỉ dữ liệu cho báo cáo.
6. Tập mẫu nhỏ và đều; nhóm phải bổ sung dữ liệu thu từ nguồn công khai được phép trước khi kết luận.

## Kết quả mong đợi (đáp án để kiểm thử)

| Kiểm tra | Kết quả mong đợi |
|---|---|
| Phân bố nhãn email | lua_dao 60, thuong 60 |
| Số khuôn mẫu email | 12 (6 mỗi nhãn) |
| Tách theo khuôn mẫu | Không có ma_khuon_mau nào xuất hiện ở cả train và test |
| S01, S02, S03 | Bị từ chối khi lưu |
| S05, S06 | Lưu được |
| Tách ngẫu nhiên vs theo nhóm | Độ đo tách ngẫu nhiên cao hơn rõ — dấu hiệu rò rỉ |

## Lưu ý

- Mọi tên miền là hư cấu; 203.0.113.0/24 là dải địa chỉ dành cho tài liệu (RFC 5737). Không truy cập các URL này.
- Khuôn mẫu lặp lại nên mô hình dễ đạt độ đo rất cao trên tập này — đó không phải kết quả nghiên cứu.

## Sinh lại dữ liệu

`python gen_data.py <thư mục đầu ra>` trong thư mục `_build` — cùng hạt giống cho cùng kết quả.
