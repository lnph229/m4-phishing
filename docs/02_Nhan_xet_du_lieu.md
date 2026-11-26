# Nhận xét dữ liệu mẫu tuần 1

## Phạm vi kiểm tra
Đọc trực tiếp ba CSV gốc. Đây là dữ liệu giả lập theo README của gói mẫu.
Chưa huấn luyện mô hình, chưa chạy bộ lọc FR-02 và chưa nghiệm thu FR-04 đến FR-08.

## Kết quả đếm
- Email: 120 dòng; nhãn {'lua_dao': 60, 'thuong': 60}; 12 khuôn mẫu.
- Có 110 cặp tiêu đề và nội dung khác nhau, 10 bản trùng dư.
- URL: 80 dòng; nhãn {'lua_dao': 40, 'thuong': 40}; 7 nhóm.
- Có 80 URL khác nhau.
- Nhóm có mẫu từng nhãn URL: {'lua_dao': 6, 'thuong': 1}.
- Ca kiểm thử nhạy cảm: 6; kỳ vọng {'tu_choi': 3, 'tu_choi_neu_nhom_bat_luat_OTP': 1, 'cho_luu': 2}.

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
