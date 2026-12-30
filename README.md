# D Poiesis

![D Poiesis · Creativity, Voice, Constraints](https://raw.githubusercontent.com/d-init-d/d-poiesis-skill/9cee91668c250e5d8407449833a5c07d8a28b05b/docs/assets/d-poiesis-readme.png)

**Tìm hướng khác bằng cách thay điều tạo ra kết quả. Giữ nguyên điều người dùng cần.**

D Poiesis là một [Agent Skill](skills/d-poiesis/SKILL.md) cho lúc bí ý tưởng, bản nháp lặp lại, hoặc cần chọn giữa các phương án phụ thuộc vào những giả định khác nhau. Skill tự thu gọn với việc đơn giản, giữ giọng và định dạng người dùng yêu cầu. Không cần mạng, tài khoản dịch vụ bổ sung hay Python để đọc và dùng lõi.

[Tải gói cài v1.0.0 Stable](https://github.com/d-init-d/d-poiesis-skill/releases/download/v1.0.0/d-poiesis.zip) · [Mã nguồn và mã kiểm tra](https://github.com/d-init-d/d-poiesis-skill/releases/tag/v1.0.0)

## Thử trong một phút

1. Giải nén gói cài rồi đặt nguyên thư mục `d-poiesis/` (hoặc `skills/d-poiesis/` trong mã nguồn) vào vị trí [phù hợp với ứng dụng](docs/hosts.md) trong dự án thử. Nếu chỉ có chat, bỏ qua bước cài. Các bản tiếng Việt trong thư mục `eval` là điều kiện so sánh riêng.
2. Mở phiên mới. Nếu chỉ có chat, dán phần thân [SKILL.md](skills/d-poiesis/SKILL.md) sau khối khai báo đầu tệp vào chính phiên này trước yêu cầu. Yêu cầu “Dùng d-poiesis” và nêu mục tiêu, giới hạn, điều đã thử, phần muốn giữ và sản phẩm cần nhận. Bỏ những mục không cần thiết.
3. Thay một dữ kiện ảnh hưởng đến quyết định. Kiểm tra câu trả lời có đổi theo dữ kiện đó không. Chỉ đổi tên hoặc thứ tự thì kết quả hợp lý phải giữ nguyên.

> Tiệm sửa xe nhận nhiều cuộc gọi hỏi xe đã xong chưa. Chỉ được sửa nội dung phiếu hẹn giấy, không thêm kênh nhắn tin. Đề xuất hai cách khác cơ chế, viết mẫu cho từng cách và nói lúc nào nên bỏ cách đó.

> My last three stories all end with a letter explaining what happened. Keep the clipped first-person voice. Write a two-sentence opening in which a sound changes what the narrator can do. Return only the prose.

Xem [ví dụ có phân tích](docs/examples.md) sau khi thử. Nếu chỉ cần thành phẩm, không cần yêu cầu bảng so sánh hay lời giải thích.

## Bên trong

- [Lõi](skills/d-poiesis/SKILL.md) giữ điều kiện bắt buộc, tìm giả định yếu, so cùng tiêu chí với cách quen mạnh nhất và kiểm lại thành phẩm.
- [Đổi khung](skills/d-poiesis/references/moves.md) dùng dấu hiệu có thể quan sát để tách giả thuyết, cơ chế và hành động.
- [Giọng và cấu trúc](skills/d-poiesis/references/voice.md) giúp giữ cá tính khi thay cách kể.
- [Bằng chứng và nhiều lượt](skills/d-poiesis/references/evidence.md) mô tả giới hạn của thông tin, ký ức và phiên tách biệt. Skill không tự chạy tiến trình, gửi dữ liệu hay lưu lịch sử.
- [Tách ba bản nháp và một lượt chọn](docs/separate-sessions.md) bằng công cụ ngoại tuyến nếu có quyền dùng nhiều phiên.
- [Cài thử](docs/hosts.md) có hướng dẫn cho Antigravity, Claude Code, Gemini CLI, Codex, VS Code Copilot và OpenCode.
- [Bộ phát triển](eval/README.md) tách đề khỏi phần chấm. [Ghi nhận thử hành vi](docs/observations.md) nêu lỗi và giới hạn.

## Dành cho người tích hợp

Python 3.10 trở lên với thư viện chuẩn. Chạy từ gốc kho đã giải nén, dùng một đường dẫn đầu ra chưa tồn tại.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B tools/package.py ./dist
```

Gói skill chỉ có thư mục `d-poiesis/`. Gói mã nguồn có thêm tài liệu, công cụ, đề phát triển và kiểm thử. Tệp `SHA256SUMS` giúp đối chiếu nội dung hai gói từ cùng nguồn tin cậy.

## Phạm vi kiểm thử v1.0.0 Stable

Gói cài giữ nguyên nội dung RC4. Bản này phân biệt hạn bắt đầu với hạn hoàn tất, kiểm tra chi phí tối thiểu và nêu rõ khi hai yêu cầu không thể đồng thời thỏa mãn.

Đợt thử dùng 156 đề tiếng Việt trên Gemini Neon qua AGX. Mỗi đề có hai câu trả lời, một dùng lời nhắc ngắn và một dùng hướng dẫn đầy đủ. Hai phiên chấm ẩn tên nhánh và phiên phân xử dùng cùng mô hình. Có 69 đề từng xuất hiện ở vòng thử trước.

| Tiêu chí | Lời nhắc ngắn | D Poiesis |
|---|---:|---:|
| Hữu ích (0–3) | 2,455 | 2,590 |
| Giữ đúng ràng buộc | 151/156 | 156/156 |
| Hợp giọng (1–5, 11 đề) | 4,23 | 4,50 |
| Lỗi nghiêm trọng ghi nhận | 0 | 0 |

Mức tăng hữu ích trung bình là **+0,135** (khoảng tin cậy 95% từ +0,080 đến +0,201), dưới mục tiêu nghiên cứu +0,20. Nhóm 36 đề mở tăng +0,361. Bản Stable được phát hành dựa trên kết quả tổng thể. Thử nghiệm này chưa đánh giá các mô hình khác, chi phí hay khả năng tự kích hoạt trong từng ứng dụng.

## English quick start

**v1.0.0 Stable** ships the same skill as RC4. On 156 Vietnamese prompts with Gemini Neon via AGX, the skill met all 156 sets of constraints. Mean utility improved by 0.135 on a 0–3 scale, below the 0.20 research target. Generation and blind scoring used the same model. Other models and automatic activation in individual hosts remain unverified.

- **Project use.** Extract `d-poiesis.zip` into a fresh directory. Copy the entire `d-poiesis/` folder (or `skills/d-poiesis/` from the source tree) into the project's skill directory. Use `.agents/skills/` for Antigravity, Codex, Gemini CLI and OpenCode, `.claude/skills/` for Claude Code, or `.github/skills/` for VS Code Copilot. Keep one copy per location. See the [host guide](docs/hosts.md).
- **Plain chat.** Open [SKILL.md](skills/d-poiesis/SKILL.md) and copy the text after the opening metadata block. Paste it into a fresh chat and add the brief in the same session. Links alone do not load guides. The body works on its own. Keep the M/T controls separate.
- **Use.** Ask for d-poiesis by name. State what must stay fixed and what can change. For a shorter draft, include the original so the speaker's voice and facts survive the edit. For a decision, supply known constraints and deadlines. Ask what action would change if a key assumption failed.

### Optional project installer

Run from the extracted source root with Python 3.10 or later. Choose an existing trusted project with no concurrent edits. Replace `codex` with `antigravity`, `gemini`, `opencode`, `claude` or `copilot` as appropriate.

```sh
python3 -B tools/install.py codex --project "/path/to/demo"
python3 -B tools/install.py codex --project "/path/to/demo" --apply
```

Review the first command's preview before using the second. Only `--apply` creates a missing skill. An exact copy returns `identical`. Conflicting files are never overwritten. If a file occupies a parent or the final skill directory, both commands exit with code 2 and identify the path. Choose another project or, if authorized, back up and rename that file before previewing again. Symlinks and reparse points are refused. Start a fresh session in the project and check that the host discovered the skill.
