# Quy ước nhãn

Phiên bản đề xuất: 0.1. Trạng thái: CHỜ HẬU VÀ LINH RÀ SOÁT, CHƯA CHỐT.
Cần chốt trước tuần 2. Sau khi thống nhất, ghi ngày, người rà soát, tăng lên 1.0 và lưu thành docs/QUY_UOC_NHAN.md.

## Đơn vị và nhãn
Mỗi mẫu là một email gồm tiêu đề và nội dung, hoặc một chuỗi URL. Mô hình có hai nhãn lua_dao và thuong.

lua_dao: có căn cứ cho thấy hành vi giả mạo hoặc dẫn dụ nhằm chiếm tiền, thông tin đăng nhập hay dữ liệu cá nhân. Căn cứ có thể là kịch bản tự soạn đã mô tả mục đích hoặc nguồn xác minh được phép sử dụng.

thuong: thông báo, trao đổi hoặc quảng cáo hợp lệ theo ngữ cảnh và nguồn; không có hành vi dẫn dụ lừa đảo được xác định. Không giới hạn thư thường vào một tên miền trường giả lập.

khong_chac: trạng thái chờ xác minh của người gán khi thiếu căn cứ, không phải nhãn thứ ba của mô hình. Tạm loại khỏi train và test chính, lưu lý do cần xác minh.

## Cách xem tín hiệu
Từ “khẩn”, hạn chót, IP, HTTP, punycode và từ “mật khẩu” chỉ là tín hiệu. Không dùng riêng một tín hiệu làm căn cứ chắc chắn. Tên miền không thuộc một trường không tự động là lừa đảo; HTTPS không tự động là hợp lệ.

## Ví dụ biên
- H05 cảnh báo không cung cấp mật khẩu: thuong theo ngữ cảnh, dù có từ mật khẩu.
- H03 nhắc hạn nộp bài: thuong theo kịch bản mẫu, dù có hạn chót.
- P02 giả học bổng yêu cầu cung cấp mật khẩu ngân hàng: lua_dao theo kịch bản mẫu.
- Quảng cáo hợp pháp không giả mạo hoặc dụ chiếm đoạt: thuong.
- Liên kết rút gọn không rõ đích hoặc trích đoạn thiếu ngữ cảnh: khong_chac cho tới khi có căn cứ; không mở URL mẫu để đoán.

## Gán và giải quyết bất đồng
Mỗi người ghi nhãn, lý do, nguồn và ngày gán thực tế. Đối chiếu bất đồng; ghi căn cứ nhãn chốt và sửa quy ước nếu cần. Không ép về hai nhãn khi chưa có căn cứ.

## Nhóm và dữ liệu nhạy cảm
Email chỉ thay tên, tiền hoặc link trong cùng kịch bản giữ chung ma_khuon_mau. URL nhóm theo tên miền đăng ký hoặc quan hệ chiến dịch đã biết; tên miền con không được tách giả thành các miền độc lập. Mẫu trùng hoặc gần trùng phải cùng phía khi đánh giá.
Yêu cầu nạn nhân cung cấp OTP khác với việc nội dung chứa một giá trị OTP cụ thể. Chính sách từ chối lưu thuộc FR-02 của Linh; đề xuất bật luật OTP và chốt lại ca S04.
