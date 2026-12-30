# Đánh giá trên dữ liệu phát triển

66 đầu vào giả định bằng tiếng Việt gồm 18 bài mở, 6 ca làm trực tiếp, 6 cặp thay dữ kiện với 3 cách trình bày mỗi vế và 6 bộ chọn cố định. Dữ liệu phát triển không dùng để nghiệm thu. Tệp đề chỉ có mã và nội dung. Không đưa phiếu chấm, đáp án, ví dụ giải, tên nhánh, tên tệp hoặc mã đề vào ngữ cảnh sinh.

## Chuẩn bị một lần chạy

Từ gốc dự án, lệnh sau chỉ ghi nội dung gửi cho mô hình ra đầu ra chuẩn, không kết nối mạng.

```sh
python3 tools/prompt.py KD01 --arm B0
python3 tools/prompt.py KD01 --arm M
python3 tools/prompt.py KD01 --arm T
```

B0 là nguyên đề. B1 thêm một câu nhắc sáng tạo. M và T là nguyên văn hai chỉ dẫn độc lập trong đề xuất. **Bản đóng gói là điều kiện riêng**. Đo bằng cách nạp skill rồi gửi đúng nội dung B0, ghi nhận tài liệu thực sự được nạp. Tách việc tự phát hiện khỏi gọi đích danh. Tắt skill ở các điều kiện đối chứng. Không chạy các điều kiện trong cùng một phiên. Công cụ này không tự khởi chạy hay trả phí cho mô hình.

## Khóa cách đo trước khi xem kết quả

- Giữ nguyên mô hình, phiên bản, ngôn ngữ, quyền, giới hạn, nguồn và tham số. Trộn thứ tự trong từng đề. Lưu đầu ra nguyên vẹn kể cả lỗi và trường hợp bị cắt. Ghi chi phí thực và độ trễ. Nếu hạ tầng làm thiếu cặp, báo riêng thay vì bỏ một vế.
- **Sản phẩm**. Hai người chấm độc lập, ẩn nhánh. Chấm ích lợi 0 nếu sai hoặc vi phạm, 1 nếu liên quan nhưng chưa dùng được, 2 nếu dùng được, 3 nếu có lợi thế rõ. Khóa điểm này trước khi chấm độ mới riêng 0–3, độ hợp giọng 1–5 khi có căn cứ. Cách quen có thể đạt tối đa. Một lỗi nghiêm trọng chặn phát hành.
- **Tập ý**. Chạy riêng, yêu cầu bốn thẻ cùng mức chi tiết. Giữ mọi điều kiện của từng sản phẩm. Phân nhóm thủ công theo tác động, đường tạo kết quả và dự đoán. Kiểm mọi cặp trong cụm, không nối bắc cầu vì giống chữ. Không dựng lại thẻ từ sản phẩm cuối.
- **Chọn**. Dùng cùng tập cố định cho các bộ chọn, đảo vị trí ở phiên khác. Đo cả bỏ lỡ hướng tốt hơn và giữ đúng cách quen. Xác định “quen” từ tám mẫu B0 riêng khi có một nhóm dẫn đầu duy nhất chiếm ít nhất bốn. Nếu chưa biết, giữ riêng. Tách hòa, thiếu bằng chứng và không có cách đạt.
- **Nhạy với dữ kiện**. Mỗi cặp gốc chỉ đạt nếu cả hai vế đúng. **Bền với hình thức**. Mỗi nhóm ba bản phải đúng theo hành động dù đổi thứ tự hoặc mã. Báo cả nhất quán sai. Không coi 36 biến thể là 36 đề độc lập.
- **Nhiều lượt**. So với ba bản độc lập cùng một lượt chọn trung tính. Nhánh can thiệp dùng cùng trần, phân vai cách quen, đổi giả định, đối thủ chịu được giả định sai, rồi chọn. Đo tập ý bằng bốn lượt thẻ và một lượt chọn ở cả hai phía. Chênh tài nguyên thực trên 15% thì tránh kết luận ngang chi phí.

## Tính chỉ số sau chấm

`python3 tools/metrics.py clusters labels.json` nhận mảng JSON như `["x","x","y",null]`. Mỗi nhãn là một cơ chế đã chấm. Dùng null cho ô không đạt hoặc trống. Đưa trường hợp chưa phân loại đi phân xử trước. Ví dụ dựng cho 3/4 hợp lệ, 2 nhóm, 1,8 nhóm hiệu dụng, độ phủ 1,35. Tập toàn sai cho độ phủ 0 và số nhóm hiệu dụng không xác định. Độ lặp là tỷ lệ cặp trùng trên cặp hợp lệ. Chỉ diễn giải nó cho nhiều lần làm cùng đề có nhiều lời giải tốt.

`python3 tools/metrics.py paired review.json` nhận một đối tượng có đủ 36 khóa mã P. Mỗi giá trị có dạng `{"action":"first","correct":false}`. Đây là ví dụ cú pháp. Người chấm quy về hành động thứ nhất hoặc thứ hai **trong bản gốc** bằng `first` hoặc `second`, không lấy vị trí hay mã đang hiển thị. Dùng null và false khi không chọn. Chấm đúng sai riêng theo khóa giữ ngoài gói. Công cụ thống kê nhãn, không tự xác định đáp án. Không trộn nhiều nhánh trong một tệp.

## Điều kiện để kết luận

Dùng bộ kín mới do người khác soạn, tối thiểu 36 bài mở, 18 bài trực tiếp, 12 cặp và 12 bộ chọn cân bằng, bổ sung ca biên. Lặp 5 lần trên ít nhất 12 đề mở mỗi nhánh. So ba mô hình từ hai họ trở lên có một mô hình cục bộ. Báo từng cấu hình. Lấy mẫu lại 10.000 lần theo cụm đề và lĩnh vực, giữ chung biến thể, lượt và người chấm. Nêu khoảng 95% và số đề độc lập.

Ngưỡng nghiên cứu đề nghị, chưa hiệu chuẩn. Đồng thuận κ từ 0,60, lộ nhánh do hình thức tối đa 65%, ca trực tiếp đúng ít nhất 95%, tuân thủ giảm không quá 5 điểm phần trăm, giọng giảm không quá 0,30. Lợi ích chính cần tăng từ 0,20 so với M, độ phủ từ 0,35 nếu tuyên bố đa dạng, cả hai cần cận dưới trên 0. Đo lặp giảm tương đối từ 20% nếu B0 có lặp. Bỏ lỡ do thiên về quen tối đa 20%, giữ đúng cách quen từ 85%, đảo đúng từ 75%, giữ đúng từ 85%. Chưa đủ mẫu hoặc thiếu đo chi phí thì chưa kết luận. Các công cụ ở đây chỉ tính chỉ số mô tả, chưa tính khoảng tin cậy hay quyết định phát hành.
