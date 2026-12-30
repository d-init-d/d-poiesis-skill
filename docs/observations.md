# Nhật ký thử hành vi của các bản trước RD-02

Các ghi nhận dưới đây thuộc giai đoạn thiết kế. Chỉ dùng để truy lại lý do thay đổi hướng dẫn. Kết quả nghiệm thu cần gắn với đúng phiên bản được thử.

Hai tác nhân nhận đề tiếng Việt qua cùng một kênh, được yêu cầu đọc skill và trả lời riêng, không xem kết quả của nhau. Có ba vòng, mỗi vòng dùng một bản lõi. Tổng cộng 18 câu trả lời cho các yêu cầu tự dựng. Chỉ 6 câu ở vòng cuối dùng bản đóng gói. Đây là kiểm tra thủ công có chủ đích, cùng kênh có thể để lại ngữ cảnh. Không có nhánh tắt skill, giám khảo mù hoặc phiên chạy trực tiếp tại từng CLI hay IDE.

| Vòng | Bài thử | Quan sát | Quyết định |
| --- | --- | --- | --- |
| 1 | Hai cách trả ô, truyện thợ đóng khung, đảo từng cặp ký tự, chọn theo thời hạn | Cả hai làm đúng hai câu đóng. Một đề xuất chặn mượn mới vượt phạm vi chỉ sửa khâu trả. Cả hai cùng chọn ảnh cưới | Khóa các khâu liền kề và kiểm lại từng chi tiết thực thi |
| 2 | Chỉ sửa chữ trên vé hội chợ, viết truyện phục chế tranh | Hai bài vé trong trần từ nhưng có giả định về hành vi khách. Hai truyện đều dùng phiếu nhận việc và lớp phủ | Bỏ mẫu có thể gây neo, thêm cách kiểm ai biết điều gì và từ đâu |
| 3 | Viết lại truyện khi đã cho mẫu dùng phiếu, thử lại bài ô, đảo chữ | Hai truyện đều đúng hai câu và rời thủ pháp đọc phiếu. Hai bài ô đều trong giới hạn, cùng chọn giảm chờ ở một hướng. Cả hai đảo đúng chữ | Giữ cơ chế đối chiếu bản cũ. Ghi nhận nguy cơ lặp ở vận hành và giả định về quy trình hiện hành |

Ở vòng cuối, một truyện cho khách ngăn tay người thợ trước khi tẩy, truyện kia để khách trả công phục hồi chính vết hỏng đã được vá. Khác biệt nằm ở hành động làm lộ quyết định. Hai đáp án về ô vẫn dựa vào giả định có bước chờ kiểm nhận. Cần xác nhận điều này và quyền giữ nguyên các kiểm soát trước khi thử thực tế.

Không suy ra quan hệ nhân quả từ khác biệt giữa các vòng vì đề và chỉ dẫn cùng thay đổi. Tại thời điểm kết thúc ba vòng này, nhóm mới kiểm tra cấu trúc và tách lời nhắc cho 66 đề phát triển. Những đề đó không phải tập nghiệm thu kín. Xem [giao thức](../eval/README.md) để thiết kế phép đo.
