# D Poiesis

[English](README.md) · **Tiếng Việt** · [Tải gói cài](https://github.com/d-init-d/d-poiesis-skill/releases/download/v1.0.0/d-poiesis.zip) · [Ghi chú phát hành](https://github.com/d-init-d/d-poiesis-skill/releases/tag/v1.0.0) · [Giấy phép](LICENSE)

![D Poiesis · Sáng tạo, giọng văn và ràng buộc](https://raw.githubusercontent.com/d-init-d/d-poiesis-skill/9cee91668c250e5d8407449833a5c07d8a28b05b/docs/assets/d-poiesis-readme.png)

[![v1.0.0 Stable](https://img.shields.io/badge/release-v1.0.0-24653f.svg)](https://github.com/d-init-d/d-poiesis-skill/releases/tag/v1.0.0)
[![Giấy phép CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](LICENSE)

**Tìm cách làm khác mà vẫn giữ điều quan trọng.**

D Poiesis là một [Agent Skill](skills/d-poiesis/SKILL.md) giúp trợ lý AI thoát khỏi lối mòn ý tưởng, biên tập mà vẫn giữ giọng riêng của người viết và chọn phương án phù hợp với thời gian, chi phí và quyền hạn thực tế.

Hãy nói rõ điều gì cần giữ nguyên và phần nào được phép thay đổi. Với câu hỏi mở, D Poiesis tìm xem trong điều kiện nào mỗi cách làm sẽ hiệu quả hơn. Với việc đơn giản, trợ lý trả lời thẳng.

## Thử ngay

> Dùng d-poiesis. Khách thường gọi đến tiệm sửa xe hỏi xe đã xong chưa. Tiệm chỉ được sửa nội dung phiếu hẹn giấy giao cho khách lúc nhận xe. Viết hai mẫu và cho biết khi nào nên dùng mỗi mẫu.

**Hai cách viết phiếu hẹn**

| Vì sao khách gọi? | Nội dung in trên phiếu |
| --- | --- |
| Khách cần biết giờ để sắp xếp việc đi lại. | “Dự kiến trả xe vào [khung giờ, ngày]. Có thể hỏi tiến độ từ [giờ].” |
| Khách chưa rõ tiệm đã được phép sửa xe chưa. | “Trước khi sửa: ☐ Cần bạn xác nhận thêm hạng mục [tên]. ☐ Bạn đã đồng ý sửa các hạng mục ghi trên phiếu.” |

Mẫu đầu cho khách biết khi nào nên hỏi tiến độ. Mẫu sau giúp khách biết mình còn cần làm gì. Nếu phải kiểm tra xe xong mới ước tính được giờ trả, tiệm chưa nên dùng mẫu đầu lúc nhận xe.

**Thử với một đoạn văn**

> Ba truyện gần đây của tôi đều kết thúc bằng một lá thư giải thích mọi chuyện. Giữ ngôi thứ nhất và giọng kể ngắn, gãy gọn. Viết hai câu mở truyện, trong đó một âm thanh làm thay đổi điều nhân vật có thể làm. Chỉ trả phần truyện.

[Xem thêm ví dụ có phân tích](docs/examples.md) · [Cách giữ giọng văn](skills/d-poiesis/references/voice.md)

## Bắt đầu

1. Tải và giải nén [d-poiesis.zip](https://github.com/d-init-d/d-poiesis-skill/releases/download/v1.0.0/d-poiesis.zip). Nếu đã tải mã nguồn, dùng thư mục `skills/d-poiesis/`.
2. Chép nguyên thư mục `d-poiesis/` vào vị trí tương ứng dưới đây, tính từ thư mục gốc của dự án. Các ứng dụng dùng chung một vị trí chỉ cần một bản.
3. Mở phiên mới trong dự án. Kiểm tra xem skill có trong danh sách của ứng dụng rồi bắt đầu yêu cầu bằng **“Dùng d-poiesis”**.

| Ứng dụng | Thư mục trong dự án |
| --- | --- |
| Antigravity, Codex, Gemini CLI, OpenCode | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| VS Code với GitHub Copilot | `.github/skills/` |

**Nếu chỉ dùng chat**, hãy dán phần nội dung [SKILL.md](skills/d-poiesis/SKILL.md) sau khối khai báo đầu tệp vào cuộc trò chuyện mới, rồi nhập yêu cầu. Bản thân skill không cần Python, kết nối mạng hay tài khoản bổ sung.

<details>
<summary>Bộ cài tùy chọn và cách đóng gói</summary>

Chạy từ thư mục gốc của mã nguồn với Python 3.10 trở lên. Chọn một dự án tin cậy đã tồn tại. Có thể thay `codex` bằng `antigravity`, `gemini`, `opencode`, `claude` hoặc `copilot`.

```sh
python3 tools/install.py codex --project "/path/to/demo"
python3 tools/install.py codex --project "/path/to/demo" --apply
```

Xem trước kết quả lệnh đầu rồi mới chạy lệnh thứ hai. Bộ cài chỉ tạo thư mục skill khi chưa có, báo `identical` nếu bản hiện tại giống hệt và dừng khi gặp tệp xung đột, liên kết tượng trưng hoặc reparse point. Nếu có tệp chắn đường dẫn, hãy chọn dự án khác hoặc xử lý xung đột trước khi thử lại.

Để chạy kiểm thử và đóng gói, chọn một thư mục đầu ra chưa tồn tại.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B tools/package.py ./dist
```

Lệnh đóng gói tạo gói skill độc lập, gói mã nguồn kèm tài liệu và kiểm thử, cùng tệp `SHA256SUMS`. Các tệp phát hành ban đầu và mã kiểm tra tương ứng có tại [v1.0.0](https://github.com/d-init-d/d-poiesis-skill/releases/tag/v1.0.0).

</details>

## Cách hoạt động

- [Đổi góc nhìn](skills/d-poiesis/references/moves.md). Thay một giả định rồi xem hành động, kết quả hay cả hai có thay đổi không.
- [Giữ giọng văn](skills/d-poiesis/references/voice.md). Giữ nhịp câu, dữ kiện và những cam kết của người viết khi biên tập.
- [Kiểm tra bằng chứng](skills/d-poiesis/references/evidence.md). Tách dữ kiện khỏi giả định và xác định điều gì có thể làm thay đổi quyết định. Bản thân skill không khởi chạy tiến trình, gửi dữ liệu hay lưu lịch sử.

[Hướng dẫn theo ứng dụng](docs/hosts.md) · [So sánh các bản nháp độc lập](docs/separate-sessions.md)

## Kết quả đánh giá

Nhóm thử nghiệm so sánh skill v1.0.0 với một lời nhắc ngắn trên **156 đề tiếng Việt** bằng Gemini Neon qua AGX. Mức cải thiện rõ nhất nằm ở 36 đề mở, với điểm hữu ích trung bình tăng **0,361 điểm**.

| Tiêu chí | Lời nhắc ngắn | D Poiesis |
| --- | ---: | ---: |
| Điểm hữu ích trung bình (0–3) | 2,455 | 2,590 |
| Bài đáp ứng mọi ràng buộc | 151/156 | 156/156 |
| Độ phù hợp với giọng văn (1–5, 11 đề) | 4,23 | 4,50 |
| Lỗi nghiêm trọng ghi nhận | 0 | 0 |

Mức tăng chung là **0,135 điểm** (khoảng tin cậy 95% từ 0,080 đến 0,201), thấp hơn mục tiêu nghiên cứu 0,20. Bản phát hành giữ nguyên nội dung skill của RC4.

Hai phiên chấm độc lập đều ẩn tên phương án. Phiên thứ ba phân xử các bài bất đồng. Các phiên tạo bài và chấm điểm dùng cùng một mô hình. Có 69 đề từng xuất hiện ở vòng thử trước. Đợt đánh giá này chưa đo chi phí, khả năng tự kích hoạt trong từng ứng dụng hay hiệu quả trên mô hình khác.

[Bộ đề phát triển](eval/README.md) · [Ghi nhận từ các vòng thử đầu tiên](docs/observations.md)

## Giấy phép

D Poiesis áp dụng giấy phép [Creative Commons Ghi công – Phi thương mại 4.0 Quốc tế](LICENSE) (`CC-BY-NC-4.0`). Bạn có thể chia sẻ và điều chỉnh nội dung cho mục đích phi thương mại với điều kiện ghi công. Khi chia sẻ, hãy dẫn liên kết đến [giấy phép](https://creativecommons.org/licenses/by-nc/4.0/) và nêu rõ những thay đổi nếu có. Để sử dụng cho mục đích thương mại, cần có sự cho phép riêng bằng văn bản của chủ sở hữu quyền.
