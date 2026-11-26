# Thực hành tuần 1 của Lê Nguyễn Phước Hậu

Bộ này giúp thực hiện năm buổi tuần đầu dựa trên dữ liệu M4 được cung cấp.
Phần thống kê đã chạy sẵn để tham chiếu. Phiếu gán nhãn, xác nhận của Linh và quyết định nguồn vẫn cần hai người thực hiện.

## Chuẩn bị trên Windows
1. Giải nén để có thư mục C:\DoAn\Tuan_1_M4_Phuoc_Hau hoặc một vị trí khác do bạn chọn.
2. Mở thư mục đó bằng VS Code. Chọn Terminal > New Terminal.
3. Kiểm tra Python bằng py --version. Nếu máy chỉ nhận python, dùng python thay py trong các lệnh dưới.
4. Nếu cả hai lệnh không có, cài Python từ https://www.python.org/downloads/ rồi mở lại Terminal. Tài liệu đề tài gợi ý Python 3.12. Script tuần 1 chỉ dùng thư viện chuẩn, đã chạy với Python 3.12.

## Buổi 1 hiểu nhiệm vụ
Mở docs/01_Pham_vi_Hau.md. Đọc từng FR và tự trình bày lại bốn câu cuối. Chưa đánh dấu FR đã hoàn thành vì mới có thiết kế.

## Buổi 2 khảo sát bằng chương trình
Chạy:
py scripts\week01\khao_sat_du_lieu.py

Mở docs/02_Nhan_xet_du_lieu.md và reports/week01/khao_sat_du_lieu.json. Kết quả mẫu: 120 email, 12 khuôn, 110 nội dung khác nhau; 80 URL, 7 nhóm; một nhóm URL thường.
Xem reports/week01/trung_email.csv để biết các mã email trùng. Đọc một email của mỗi khuôn trong data/mau_goc/email_mau.csv, tự giải thích vì sao nhãn như vậy.

Script dùng csv.DictReader để đọc dòng thành từ điển; Counter để đếm nhãn; defaultdict để gom nhóm; tuple tiêu đề và nội dung để phát hiện trùng; hashlib để ghi hash. Không gửi dữ liệu lên mạng và không mở URL.

## Buổi 3 rà quy ước và gán nhãn
Mở docs/QUY_UOC_NHAN_DU_THAO.md cùng Linh. Làm theo gan_nhan/HUONG_DAN.md; mỗi người tự điền phiếu của mình. Khi hai phiếu đã xong, chạy:
py scripts\week01\doi_chieu_gan_nhan.py

Rà bất đồng, bổ sung ví dụ biên và chốt quy ước trước tuần 2. Sau khi chốt, lưu bản 1.0 thành docs/QUY_UOC_NHAN.md và ghi người cùng ngày rà thực tế. Đừng sửa chữ CHƯA CHỐT nếu chưa trao đổi.

## Buổi 4 nguồn và mã nhóm
Mở docs/03_Danh_muc_nguon_DU_THAO.md. Hiện mới xác minh tài liệu mô tả nguồn; chưa nạp feed ngoài. Chọn nguồn chỉ khi quyền dùng phù hợp với cách chia sẻ dự kiến.
Linh bổ sung URL thường từ nhiều tên miền đăng ký độc lập. URL cùng tên miền đăng ký vẫn giữ cùng nhóm, không tách giả bằng tên miền con. Email biến thể cùng kịch bản giữ chung mã khuôn.

## Buổi 5 bàn giao và báo cáo
Rà docs/thiet_ke_DU_THAO.md và docs/06_Viec_can_thong_nhat_voi_Linh.md. Điền quyết định thực tế sau khi hai người trao đổi.
Mở docs/BAO_CAO_TUAN_1_DU_THAO.md hoặc bản Word trong docs, điền ngày và việc Hậu đã thực sự làm. Ghi những phần chưa xong; không đổi thành báo cáo đã hoàn tất cả tuần khi mới đọc bản chuẩn bị.

## Bằng chứng nên lưu
Ảnh Terminal chạy khảo sát trên máy Hậu; phiên bản Python; hai phiếu nhãn đã làm; bảng đối chiếu; quy ước đã chốt; danh mục nguồn; quyết định bàn giao; báo cáo cập nhật.

## Giới hạn
Đây là bộ thực hành khảo sát tuần 1, chưa có mô hình và chưa hoàn thành FR-04 đến FR-08. Bộ dữ liệu nhạy cảm là fixture riêng cho FR-02; không nhập chung vào train. Giữ nguyên dữ liệu gốc và không truy cập URL mẫu.
