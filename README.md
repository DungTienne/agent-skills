# Agent Skills

Bộ skill cho Claude Code và các coding agent khác, cài bằng [`skills` CLI](https://skills.sh).

## project-lifecycle

Quản lý một dự án phần mềm theo **5 giai đoạn có tài liệu đi kèm**, để mọi phiên Claude Code sau đều làm nhất quán với phiên trước. Agent không tự ý đổi tech stack, kiến trúc hay conventions đã chốt.

Mỗi phiên agent mới không nhớ gì về phiên trước, nên skill coi **tài liệu trong repo là nguồn sự thật duy nhất**. Điều gì đã thống nhất thì được ghi ngay vào file, và agent đọc lại các file đó trước khi làm.

### Cài đặt

```bash
npx skills add DungTienne/agent-skills@project-lifecycle
```

Hoặc:

```bash
npx skills add https://github.com/DungTienne/agent-skills --skill project-lifecycle
```

Thêm `-g` để cài cho mọi dự án (user scope), `-y` để bỏ qua bước hỏi xác nhận.

### Các giai đoạn

| # | Giai đoạn | Kết quả |
|---|---|---|
| 1 | Yêu cầu & nghiệp vụ | `docs/requirements.md`: chức năng có mã (F01, F02...), yêu cầu phi chức năng, câu hỏi còn mở |
| 2 | Kiến trúc & tech stack | `docs/architecture.md` + ADR trong `docs/decisions.md`, gợi ý skill phù hợp với stack |
| 3 | Conventions | `docs/conventions.md`: đặt tên, cấu trúc thư mục, xử lý lỗi, test, commit |
| 4 | Giao diện mẫu | `mockups/*.html` (HTML/CSS tĩnh) + `docs/ui-design.md` (màn hình, design tokens) |
| 5 | Code | Làm từng phần trong backlog, cập nhật tài liệu sau mỗi phần |

Một giai đoạn chỉ được chốt khi người dùng đồng ý. Sau đó mọi thay đổi với điều đã chốt đều phải qua bước giải thích ảnh hưởng, hỏi xác nhận và ghi ADR.

### Cấu trúc tài liệu skill tạo ra

```
<project-root>/
├── CLAUDE.md            # Claude Code tự đọc mỗi phiên: tóm tắt, quy tắc bắt buộc, bản đồ tài liệu
├── docs/
│   ├── requirements.md
│   ├── architecture.md
│   ├── conventions.md
│   ├── ui-design.md
│   ├── decisions.md     # nhật ký quyết định (ADR)
│   └── progress.md      # giai đoạn hiện tại, backlog, nhật ký phiên, bước tiếp theo
└── mockups/
```

### Cách dùng

Skill tự kích hoạt khi bạn nói tới việc bắt đầu hoặc tiếp tục một dự án, ví dụ:

- "Mình muốn làm app quản lý quán cà phê, bắt đầu dự án giúp mình."
- "Tiếp tục dự án" / "Làm tiếp phần còn dở."
- "Chốt tech stack cho dự án này."
- "Dựng tài liệu cho repo đã có code này để các phiên sau làm nhất quán."

Đầu mỗi phiên, agent đọc `docs/progress.md`, tóm tắt hiện đang ở đâu rồi mới làm tiếp.

### Thành phần

- `SKILL.md`: quy trình chính
- `references/interview-guide.md`: bộ câu hỏi gợi ý cho giai đoạn 1-3
- `assets/templates/`: mẫu `CLAUDE.md` và các file trong `docs/`
- `evals/`: các tình huống kiểm thử hành vi của skill (khởi tạo dự án, tiếp tục phiên, làm tiếp việc dở, yêu cầu đổi stack mâu thuẫn ADR, thêm tính năng nhất quán). Người dùng skill không cần thư mục này.

## diagram-designer

Phân tích dự án (yêu cầu, user story, code, schema DB, thư mục `docs/`) rồi **vẽ hoặc rà soát diagram đúng quy tắc**: use case, activity, sequence, class, ERD, state machine, component, deployment, C4, DFD, BPMN. Xuất Mermaid hoặc PlantUML, tự kiểm tra cú pháp và đối chiếu chéo giữa các diagram để cả bộ không mâu thuẫn nhau.

Skill đi theo quy trình **hiểu, lập bản phân tích bằng chữ, vẽ, kiểm tra**: mỗi phần tử của diagram phải truy được về yêu cầu hoặc code, điều tự suy đoán được đánh dấu "(đề xuất - chờ xác nhận)", và skill nói trung thực mức kiểm tra đã làm (parse, lint hay render thật).

### Cài đặt

```bash
npx skills add DungTienne/agent-skills@diagram-designer
```

Hoặc:

```bash
npx skills add https://github.com/DungTienne/agent-skills --skill diagram-designer
```

Thêm `-g` để cài cho mọi dự án (user scope), `-y` để bỏ qua bước hỏi xác nhận.

### Cách dùng

Skill tự kích hoạt khi bạn nhờ vẽ, cập nhật hoặc review sơ đồ, ví dụ:

- "Vẽ ERD từ schema.sql để dán vào README."
- "Dựa vào docs/requirements.md vẽ use case tổng thể và activity cho chức năng F01."
- "Vẽ sequence cho luồng thanh toán và state machine cho trạng thái đơn hàng theo đúng code."
- "Phân tích hệ thống rồi vẽ các diagram cần thiết cho dự án."

Mặc định diagram được lưu ở `docs/diagrams/NN-<loại>-<chủ-đề>.md` kèm chỉ mục `docs/diagrams/README.md`.

### Thành phần

- `SKILL.md`: quy trình chính và cách chọn loại diagram, chọn công cụ
- `references/`: ký hiệu, quy tắc, cách suy ra từ yêu cầu hoặc code, lỗi thường gặp và checklist cho từng loại diagram; cú pháp Mermaid/PlantUML đã kiểm tra; quy tắc đối chiếu chéo; nguồn và những điểm chưa xác minh với đặc tả UML (`references/sources.md`)
- `scripts/check_diagrams.py`: kiểm tra cú pháp Mermaid bằng chính parser của Mermaid (cần Node.js, lần đầu tự cài `mermaid` và `jsdom`), lint tĩnh PlantUML và chạy PlantUML thật nếu máy có
- `evals/`: các tình huống kiểm thử (ERD từ schema, use case + activity từ yêu cầu, sequence + state từ code). Người dùng skill không cần thư mục này.

### Lưu ý

Ví dụ PlantUML trong skill mới được lint tĩnh, chưa render thật trên máy phát triển. Phần ký hiệu UML dựa trên nguồn thứ cấp vì chưa đọc trực tiếp đặc tả OMG; danh sách điểm chưa xác minh nằm ở `references/sources.md`.
## Ngôn ngữ

Skill viết bằng tiếng Việt. Agent giao tiếp và viết tài liệu bằng ngôn ngữ người dùng đang dùng, thuật ngữ kỹ thuật giữ nguyên tiếng Anh.

## License

[MIT](LICENSE)
