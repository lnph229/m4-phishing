# Phạm vi công việc của Lê Nguyễn Phước Hậu

Sinh viên: Lê Nguyễn Phước Hậu, DH52300618. Nhóm 12.
Căn cứ: mục 3 và 7 của HD_N12_M4_Phat_hien_lua_dao.docx.

| Mã | Diễn giải bằng lời dễ hiểu | Bằng chứng cần chuẩn bị khi triển khai |
|---|---|---|
| FR-04 | Viết lệnh chia dữ liệu theo seed; in số mẫu train và test. Đề xuất giữ các mẫu cùng khuôn hoặc nhóm trong cùng một phía để tránh rò rỉ. | Log số mẫu, danh sách id và nhóm từng phía; kiểm tra giao nhóm rỗng. |
| FR-05 | Dùng mô hình trả nhãn lua_dao hoặc thuong cho một mẫu chưa nằm trong train. | Ca kiểm thử có nội dung, id hoặc hash, dự đoán và kiểm tra không thuộc train. |
| FR-06 | Tính precision và recall của lớp lua_dao trên tập giữ lại. | metrics.json và dự đoán từng mẫu; nên có ma trận nhầm lẫn. |
| FR-07 | Trang cảnh báo tiếng Việt hiện nhãn cùng tối đa ba dấu hiệu có căn cứ. | Demo một mẫu lừa đảo và một mẫu thường, ảnh hoặc video. |
| FR-08 | Cùng dữ liệu và seed thì precision và recall không đổi khi chạy lại. | Hai lần đánh giá cùng snapshot, cấu hình, phiên bản môi trường và phân chia. |

Linh phụ trách chính FR-01 đến FR-03. Hậu tham gia rà soát nhãn và dữ liệu vì chúng là đầu vào của mô hình.
Tuần 1 mới khảo sát và chốt thiết kế. Có tài liệu diễn giải không có nghĩa là các FR đã triển khai hoặc nghiệm thu.

## Tự trình bày sau khi đọc
1. Tôi nhận dữ liệu đã gán nhãn và đã qua lọc của Linh để xây bộ phân loại.
2. Tôi phải chứng minh cách chia dữ liệu không cho các mẫu cùng khuôn lọt vào hai phía.
3. Tôi báo precision và recall lớp lừa đảo, làm trang cảnh báo và kiểm tra chạy lại.
4. Tôi cùng Linh chốt nhãn, nguồn, mã nhóm và định dạng dữ liệu trước khi làm song song.
