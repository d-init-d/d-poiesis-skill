# Tách lượt khi các ý cùng lặp

Dùng khi có quyền mở các phiên riêng và có đủ ngân sách cho ba bản nháp cùng một lượt chọn. Nếu không, dùng một lượt theo SKILL.md. Công cụ dưới đây chỉ đọc các tệp văn bản UTF-8 đã chỉ định và in lời nhắc. Không tự tạo phiên, gọi mạng, gửi tệp hay chấm kết quả.

**Ví dụ dựng.** Chuẩn bị một tệp `brief.txt` chứa yêu cầu “Viết hai câu mở truyện về người giữ chìa khóa nghĩa trang. Không có ma. Kể ngôi thứ nhất. Chỉ đưa truyện.” Chốt giới hạn và tiêu chí trong đề trước. Với dữ liệu thật, chỉ dùng môi trường được phép.

Chạy từng lệnh riêng. Mỗi đầu ra dành cho một phiên mới, không cấp quyền xem thư mục hay nội dung phiên khác. Chỉ chuyển phần văn bản in ra. Người vận hành giữ riêng ba thành phẩm lần lượt trong `one.txt`, `two.txt`, `three.txt`.

```sh
python3 tools/compare.py DP familiar brief.txt
python3 tools/compare.py DP reframe brief.txt
python3 tools/compare.py DP resilient brief.txt
```

Tạo lời nhắc chọn cho phiên thứ tư. Đọc soát dữ liệu trước khi chuyển. Tên tệp không đi kèm. Thứ tự đầu ra được trộn, có thể ngẫu nhiên trùng thứ tự ban đầu. Công cụ giữ nguyên chữ và không thể xóa dấu vết tác giả bên trong nội dung. Không coi đây là bảo đảm chấm mù.

```sh
python3 tools/compare.py DP select brief.txt one.txt two.txt three.txt
```

Để tạo đối chứng nhiều mẫu, thay `DP` bằng `B2` trong cả bốn lệnh, sử dụng ba bản nháp mới, cùng nguồn lực. Ba lời giao sinh B2 giống nhau. Nhánh DP tách ba vai và thêm tiêu chí so sánh. Đây là quy trình hỗ trợ thủ công, tách khỏi nhánh T một lượt trong [bộ phát triển](../eval/README.md). Nếu thiếu đầu ra, ghi nhận lỗi và dừng thay vì dùng lại một kết quả làm mẫu thứ ba.
