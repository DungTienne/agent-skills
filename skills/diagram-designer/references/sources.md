# Nguồn và độ tin cậy của các quy tắc

Các quy tắc trong `references/` được tổng hợp từ 5 lượt nghiên cứu song song (sub-agent Haiku) ngày 2026-12-17, sau đó rà lại và hợp nhất. Đọc file này khi người dùng hỏi "quy tắc này lấy ở đâu", khi hai nguồn mâu thuẫn, hoặc khi cần quyết định giữa chuẩn UML và quy ước.

Bản ghi chú nghiên cứu thô (tiếng Anh, kèm URL và nhãn [GAP]/[STD]/[SRC] cho từng khẳng định) nằm ở `references/research-notes/`. Chỉ mở khi cần truy nguồn một quy tắc cụ thể; **đừng** dùng làm nguồn cú pháp (các ví dụ code trong đó chưa được kiểm tra, khác với `syntax-*.md`).

## Cách phân loại

- **Chuẩn UML:** có trong đặc tả UML 2.x (OMG) hoặc các nguồn trích đặc tả (Wikipedia trích UML 2.5.1, bản sao spec). Giữ nguyên khi vẽ.
- **Quy ước thực hành:** gợi ý hay của Ambler, Fowler, Visual Paradigm, c4model.com... (ví dụ một kịch bản một sequence diagram, ≤ 7-10 lifeline, ≤ 20 use case, ≤ 12 state). Đội có quy ước riêng thì **quy ước của đội thắng**; ghi lại trong `docs/conventions.md` hoặc `docs/decisions.md`.
- **Xấp xỉ do công cụ:** khi Mermaid/PlantUML không có ký hiệu gốc (use case, DFD, component trong Mermaid...). Luôn nói rõ cho người dùng.

## Những điểm các nguồn bất đồng (cách skill xử lý)

| Điểm | Xử lý trong skill |
|---|---|
| Aggregation (thoi rỗng): Fowler "modeling placebo", Visual Paradigm/Wikipedia mô tả là part-of yếu | ưu tiên association + role; thoi rỗng chỉ khi quy ước đội định nghĩa |
| Một hay nhiều initial node trong activity | một cho quy trình thường; nhiều chỉ khi trigger độc lập |
| Flow final không có trong tài liệu Microsoft nhưng có ở IBM/UML | dùng khi thật sự muốn dừng một nhánh |
| Lollipop/socket bị draw.io vẽ ngược | dùng quy ước UML (lollipop = cung cấp) + legend |
| Process Yourdon vs Gane-Sarson bị một nguồn đổi chỗ | theo đa số: Yourdon tròn, Gane-Sarson chữ nhật bo góc + legend |
| Cardinality Chen (look-across) vs Barker/IE (cùng phía) | luôn ghi ký pháp trên diagram |
| Thứ tự exit → effect → entry của transition | theo UML 2.x (kiến thức chuẩn, chưa đọc trực tiếp bản PDF trong lượt nghiên cứu này) |
| Ví dụ `alt` sai trên trang IBM (guard `[x>5]`/`[x<=5]` với x=6) | không sao chép; ví dụ trong skill đã tự kiểm |

## Chưa xác minh trực tiếp với bản đặc tả (cần cân nhắc khi cần chính xác tuyệt đối)

Đặc tả OMG UML 2.5.1 không tải được (403), uml-diagrams.org lỗi chứng chỉ TLS, agilemodeling.com không phân giải được trong lượt nghiên cứu. Do đó các điểm sau dựa trên nguồn thứ cấp hoặc kiến thức chuẩn:
- Ký hiệu chính xác thông điệp create (nét đứt trong spec, nhiều công cụ vẽ nét liền) và lost message.
- Quy tắc identifying vs non-identifying trong crow's foot (IDEF1X) và ký hiệu supertype/subtype của Chen.
- Quy ước in nghiêng thao tác trừu tượng; stereotype `<<enumeration>>` (thực hành chuẩn nhưng chưa trích từ spec).
- Gạch chân tên instance trong object diagram.
- Cú pháp PlantUML chưa được **render thật** (máy tạo skill không có Java); cú pháp lấy từ tài liệu hiện hành qua Context7 và đã lint tĩnh.

## Nguồn chính

- Visual Paradigm guides: use case, activity, sequence, state machine, class — https://www.visual-paradigm.com/guide/uml-unified-modeling-language/
- Microsoft Learn (UML guidelines/reference, bản VS 2013/2015, mô tả đúng phần tử UML) — use case, activity
- IBM Rational docs: control nodes, combined fragments, state machine
- Tobias Dürschmid, SE Book: use case — https://tobiasduerschmid.github.io/SEBook/uml_use_case_diagram.html
- Martin Fowler: Include and Extend; Aggregation and Composition — https://martinfowler.com/bliki/
- Scott Ambler, Agile Modeling: class diagram style guidelines — https://agilemodeling.com/style/classdiagram.htm
- Wikipedia: Sequence diagram, UML state machine, Class diagram, Entity–relationship model, Component/Deployment/Package/Object diagram, BPMN, Database normalization
- draw.io, Lucid, Red Gate (conceptual/logical/physical), OpenDSA (ERD notations)
- C4 model: https://c4model.com (system-context, container, component, code, notation)
- DFD: IBM data-flow-diagram; ANAP1525 DFD rules (black hole/miracle/gray hole, balancing)
- Mermaid docs (mermaid.js.org) và PlantUML docs (plantuml.com), C4-PlantUML — tra qua Context7

Ghi chú riêng tư: không đưa nội dung nghiệp vụ nhạy cảm của dự án lên dịch vụ render công khai (mermaid.live, plantuml.com) khi chưa được người dùng đồng ý.
