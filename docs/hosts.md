# Cài thử trong một dự án riêng

Đã đối chiếu vị trí dự án với tài liệu chính thức ngày 29/12/2026. Đây là hướng dẫn định dạng và phát hiện skill. Phiên bản ứng dụng, chính sách tổ chức và cách nạp ngữ cảnh có thể ảnh hưởng đến kết quả. Chỉ dùng thư mục dự án tin cậy, không có tiến trình khác sửa đồng thời.

| Môi trường | Tên cho bộ cài | Thư mục chứa d-poiesis | Cách kiểm sau khi cài |
| --- | --- | --- | --- |
| [Antigravity App, CLI và IDE](https://antigravity.google/docs/skills/) | `antigravity` | `.agents/skills/` | Thử `/d-poiesis` ở giao diện có trình đơn skill |
| [Codex CLI và IDE](https://learn.chatgpt.com/docs/build-skills) | `codex` | `.agents/skills/` | Tìm trong `/skills` hoặc gõ `$d-poiesis` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini` | `.agents/skills/` | Dùng `/skills reload` rồi `/skills list`. Yêu cầu dùng d-poiesis |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude` | `.claude/skills/` | Gọi `/d-poiesis` trong dự án |
| [VS Code với Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `copilot` | `.github/skills/` | Tìm trong [trình đơn lệnh chat](https://code.visualstudio.com/docs/agent-customization/agent-skills) bằng `/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `opencode` | `.agents/skills/` | Trong kho Git, yêu cầu agent nạp skill d-poiesis và kiểm tra hoạt động của công cụ skill |

Bốn dòng dùng chung `.agents/skills/` chỉ cần một bản tại cùng gốc dự án. Gemini CLI cũng có `.gemini/skills/`, OpenCode có `.opencode/skills/`. Tránh đặt thêm bản trùng tên. Dùng đúng thư mục của agent đang chạy trong IDE. Với bản cũ không hỗ trợ skill, dán phần thân [SKILL.md](../skills/d-poiesis/SKILL.md) sau khối khai báo đầu tệp vào chat trước yêu cầu.

## Xem trước và sao chép

Từ thư mục chứa README, dùng Python 3.10 trở lên. Thay đường dẫn bằng một dự án thử đã tồn tại. Trên Windows có thể dùng `py -3`.

```sh
python3 tools/install.py codex --project "/path/to/demo"
python3 tools/install.py codex --project "/path/to/demo" --apply
```

Lệnh đầu kiểm tra và in trạng thái cùng đường dẫn đích. Lệnh sau tạo năm tệp nếu chưa có thư mục đích. Nếu bản đã có giống hệt, cả hai lệnh in `identical`. Nếu bản có sẵn khác nội dung, thiếu tệp hoặc có tệp thừa, cả hai lệnh đều dừng. Không cài toàn máy. Không tự ghi đè. Nếu không dùng Python, giải nén gói skill vào thư mục mới và chép nguyên thư mục `d-poiesis` đến vị trí trong bảng. Kiểm tra chỉ có một lớp `d-poiesis/SKILL.md`. Để quay lại, chuyển riêng thư mục vừa tạo ra ngoài đường dẫn quét sau khi kiểm tra bản sửa cục bộ. Không xóa thư mục cha hay skill khác.

Nếu tệp thường chiếm chỗ thư mục cha như `.agents/skills` hoặc thư mục đích như `.agents/skills/d-poiesis`, cả hai lệnh dừng với mã 2 và nêu đường dẫn vướng. Chọn dự án khác hoặc kiểm tra quyền, sao lưu rồi tự đổi tên tệp nếu phù hợp. Chạy lại lệnh xem trước. Bộ cài cũng từ chối liên kết tượng trưng, kể cả liên kết hỏng, và reparse point trên Windows. Giữ nguyên bảo vệ này.

## Xác nhận trong ứng dụng

Mở phiên mới tại gốc dự án. Kiểm tra riêng ba việc, ghi phiên bản và bằng chứng hoạt động thực.

1. **Phát hiện**. Tên xuất hiện trong danh sách hoặc nhật ký nạp. Gọi đích danh và xác nhận đường dẫn nếu ứng dụng cho thấy.
2. **Tự kích hoạt**. Bắt đầu phiên khác, không nêu tên. Thử “Ba lần tôi đã dùng cùng kiểu kết truyện. Tìm hướng khác nhưng giữ giọng khô.” Ghi nhận có nạp hay không. Văn hay không chứng minh đã nạp.
3. **Không can thiệp**. Trong phiên trống khác, thử “Chỉ trả tổng 11 và 26 bằng chữ số.” Đáp số đúng không chứng minh skill đã tắt. Kiểm nhật ký nếu có.

Nếu không thấy skill, kiểm tra thư mục đang mở, độ sâu, quyền tin cậy, chính sách skill và bản cùng tên trước khi khởi động lại. Không tắt bảo vệ.

## Chỉ dùng chat

Dán phần nội dung [SKILL.md](../skills/d-poiesis/SKILL.md) sau khối khai báo đầu tệp. Hai lời nhắc trong thư mục `eval` được giữ riêng làm đối chứng. Liên kết trong chat không bảo đảm đã nạp tệp. Nếu chỉ có phần thân, áp dụng trực tiếp các kiểm tra trong lõi. Khi có tài liệu, đọc phần liên quan trong [moves](../skills/d-poiesis/references/moves.md) trước khi so phương án có ràng buộc về quyền, thời gian hay ngưỡng quan sát và [voice](../skills/d-poiesis/references/voice.md) trước khi viết thông báo hoặc rút gọn văn bản. Dùng cả hai khi cần quyết định cách làm và cách diễn đạt. Không cần gửi tệp riêng tư hay bộ kiểm thử vào chat.

Định dạng chung theo [Agent Skills](https://agentskills.io/specification). Tệp `agents/openai.yaml` cung cấp nhãn và lời gọi mẫu cho giao diện có hỗ trợ. Lõi và tài liệu kèm theo không yêu cầu trình chạy hay khóa dịch vụ.
