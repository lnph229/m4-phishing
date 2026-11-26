# Gán thử 30 mẫu

Có 24 email (hai mẫu mỗi khuôn) và sáu URL; seed chọn phiếu là 42. Đây là bài tập rà quy ước, không phải tập test cuối để đánh giá mô hình.

1. Hậu mở phieu_Hau.csv; Linh mở phieu_Linh.csv. Chỉ chia sẻ phiếu còn trống hoặc phiếu của người nhận, chưa chia sẻ kết quả của người kia.
2. Mỗi người điền nhan = lua_dao, thuong hoặc khong_chac; ly_do; ngay_gan thực tế. Không sửa ma_phieu, loai, tieu_de hoặc noi_dung.
3. Không mở URL. Không xem tệp reports/week01/doi_chieu_voi_nhan_goc_CHI_MO_SAU.csv khi đang tự gán.
4. Khi cả hai xong, chạy py scripts\week01\doi_chieu_gan_nhan.py từ thư mục gói.
5. Mở reports/week01/doi_chieu_gan_nhan.csv; trao đổi mẫu bất đồng và điền nhan_chot, can_cu_chot thủ công.
6. Đối chiếu nhãn gốc sau cùng. Nhãn gốc là nhãn được cung cấp, không thay thế việc xem căn cứ.

Nếu đã đọc nhãn gốc hoặc nhớ dữ liệu mẫu, ghi rõ đây là rà quy ước có biết nhãn tham chiếu; không tuyên bố là phép đo đồng thuận độc lập hoặc chất lượng mô hình.
Hai phiếu ban đầu hoàn toàn chưa có nhãn của Hậu hoặc Linh. Chương trình không tự tạo ý kiến của hai người.

CSV có nội dung nhiều dòng. Khi dùng Excel, mở qua Data > From Text/CSV, chọn UTF-8 và dấu phẩy nếu bị dồn cột; không tách thủ công theo xuống dòng.
