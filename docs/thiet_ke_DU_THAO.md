# Định dạng bàn giao dữ liệu

Trạng thái: đề xuất 0.1, chờ Hậu và Linh thống nhất. Chưa phải biên bản hai người đã xác nhận.

Linh phụ trách thu hoặc soạn mẫu, gán nhãn, lọc dữ liệu nhạy và xuất snapshot. Hậu phụ trách kiểm tra snapshot, trích đặc trưng, tách tập, huấn luyện, đánh giá và trang cảnh báo.

| Trường đề xuất | Quy tắc |
|---|---|
| ma | Mã duy nhất, giữ ổn định. |
| loai | email hoặc url. URL gốc có thể bổ sung loai=url khi chuyển đổi. |
| tieu_de | Email có tiêu đề; có thể rỗng với URL. |
| noi_dung | Nội dung email hoặc chuỗi URL. |
| nhan | lua_dao hoặc thuong; khong_chac được lưu ngoài tập đánh giá chính. |
| nguoi_gan | Người đã thực sự gán; không thay tác giả nhãn cũ bằng tên Hậu. |
| ngay_gan | Ngày gán thực tế theo ISO YYYY-MM-DD; chưa biết ngày cũ thì giữ thiếu và rà lại. |
| nguon_id | Trỏ về danh mục nguồn; phân biệt gói mẫu, tự soạn, công khai, tái dựng. |
| ma_khuon_mau | Bắt buộc cho email tự soạn theo khuôn; biến thể cùng kịch bản dùng chung mã. |
| ma_nhom | Nhóm dùng tách tập; URL cùng miền đăng ký hoặc cùng chiến dịch không tách khác phía. |
| ly_do_nhan | Căn cứ gán nhãn, có thể dẫn nguồn; không dùng làm đặc trưng. |

Trong tuần 1 giữ CSV gốc ở data/mau_goc. Đây là vùng đọc để khảo sát, không phải kho đã qua bộ lọc FR-02. Tệp kiem_thu_du_lieu_nhay_cam.csv chỉ là fixture kiểm thử, không gộp vào train.

Khi chuyển thành dữ liệu chuẩn hóa: email nhận X=tieu_de + xuống dòng + noi_dung; URL nhận X=noi_dung. Nhãn y=nhan. Không đưa mã mẫu, mã nhóm, người gán, nguồn, lý do nhãn hoặc nhãn vào X.

Không tự xác định tên miền đăng ký bằng lấy hai phần cuối; khi triển khai dùng PSL offline. Cần giữ liên hệ gần trùng để kiểm tra rò rỉ theo đúng mục tiêu thí nghiệm.

## Điều kiện bàn giao chính thức
- Mẫu đã qua chính sách lọc FR-02, có nhật ký ca bị loại; dữ liệu thật hoặc bí mật không có trong snapshot.
- Có phiên bản quy ước nhãn, danh mục nguồn và ngày xuất snapshot.
- Có số dòng, phân bố nhãn, số nhóm, hash tệp và danh sách vấn đề còn mở.
- Hậu kiểm tra từng phía có đủ nhãn và không trùng nhóm khi bắt đầu đánh giá.

## Cần hai người điền sau cuộc trao đổi
Ngày thống nhất: CHƯA ĐIỀN. Linh xác nhận: CHƯA ĐIỀN. Hậu xác nhận: CHƯA ĐIỀN.
Lựa chọn định dạng cuối: CHƯA CHỐT. Chính sách S04: CHƯA CHỐT. Nguồn URL thường bổ sung: CHƯA CHỐT.
