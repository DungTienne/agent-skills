---
name: diagram-designer
description: Phân tích dự án (yêu cầu, user story, code, schema/DDL, thư mục docs/) rồi vẽ hoặc rà soát diagram đúng quy tắc UML và kiến trúc, gồm use case, activity/swimlane, sequence, class, ERD, state machine, component, deployment, C4, DFD, BPMN; xuất Mermaid/PlantUML, tự kiểm tra cú pháp và đối chiếu chéo giữa các diagram. Dùng skill này khi người dùng nhờ vẽ, sinh, cập nhật, review hay tài liệu hóa sơ đồ/diagram/UML/ERD/lược đồ CSDL/luồng nghiệp vụ/luồng xử lý/kiến trúc hệ thống/vòng đời trạng thái, hoặc nói "phân tích thiết kế hệ thống", "vẽ giúp luồng ...", "thiết kế database", kể cả khi không nêu tên loại diagram hay Mermaid/PlantUML. Không dùng cho biểu đồ số liệu (chart), mockup giao diện, slide, viết SQL/migration hay refactor code. Draw or review UML/ERD/C4/DFD diagrams from requirements, code or a DB schema.
---

# Diagram Designer

Skill này giúp vẽ diagram **đúng quy tắc** cho một dự án phần mềm: phân tích đầu vào, chọn đúng loại diagram, lập mô hình, vẽ bằng Mermaid/PlantUML, tự kiểm tra, và giữ cả bộ diagram nhất quán với nhau.

Giao tiếp và viết tài liệu bằng ngôn ngữ người dùng (thường tiếng Việt). Thuật ngữ UML giữ tiếng Anh (use case, lifeline, composition...). Nhãn trong diagram theo ngôn ngữ nghiệp vụ của dự án; **ID trong code luôn ASCII** (`dh`, `KhachHang`), nhãn tiếng Việt đặt trong dấu nháy.

## Nguyên tắc cốt lõi

Diagram là một **mô hình**, không phải bức tranh. Một diagram đẹp nhưng sai nghĩa (mũi tên include ngược, thoi thay cho thanh fork, N–N không bảng nối) còn tệ hơn không có diagram, vì người đọc sẽ tin nó. Nên mọi diagram đi qua bốn bước: **hiểu → lập mô hình bằng chữ → vẽ → kiểm tra**. Phần lớn lỗi nằm ở bước 1-2, rất ít khi nằm ở cú pháp.

Hai điều khác cần giữ:
- **Mỗi phần tử phải có nguồn.** Actor, bảng, thông điệp, trạng thái phải truy được về yêu cầu (mã `F01`...) hoặc về file/dòng code. Điều tự suy đoán thì đánh dấu "(đề xuất - chờ xác nhận)" thay vì vẽ như sự thật.
- **Một diagram trả lời một câu hỏi.** Nhồi nhiều câu hỏi vào một diagram làm nó không đọc nổi và hay sai.

## Bước 0: Xem đầu vào

1. Nếu có `docs/` (đặc biệt của skill `project-lifecycle`): đọc `CLAUDE.md`, `docs/requirements.md`, `docs/architecture.md`, `docs/conventions.md`, và `docs/diagrams/README.md` nếu đã có. Dùng lại tên/thuật ngữ đã chốt; không tự đổi kiến trúc hay tech stack khi vẽ.
2. Nếu có code: tìm nơi chứa sự thật cho loại diagram cần vẽ (entity/migration/DDL cho ERD; controller/handler cho sequence; enum trạng thái cho state; Dockerfile/compose cho deployment; module/package cho component). Khi phải quét nhiều file, giao việc *thu thập* cho sub-agent nhẹ (`haiku`/`Explore`) với brief rõ ràng (mục tiêu, thư mục, cần trả về danh sách gì), rồi **tự đọc lại kết quả**: phần phán đoán và vẽ giữ ở phiên chính.
3. Nếu không có gì ngoài lời nhờ của người dùng: vẽ từ mô tả, nhưng nói rõ mọi giả định.
4. Chỉ hỏi người dùng khi câu trả lời thay đổi diagram đáng kể (phạm vi, mức chi tiết, ký pháp Chen hay crow's foot, môi trường triển khai nào). Còn lại chọn mặc định hợp lý, ghi vào phần "Giả định".

## Bước 1: Chọn loại diagram

Nếu người dùng đã nêu loại, theo đó; nếu thấy loại đó không trả lời được điều họ cần, nói ngắn gọn và đề nghị loại phù hợp hơn.

| Câu hỏi cần trả lời | Diagram | Đọc |
|---|---|---|
| Ai dùng hệ thống, để làm gì, phạm vi ở đâu? | Use case | `references/use-case.md` |
| Quy trình diễn ra thế nào, rẽ nhánh/song song/ai làm? | Activity (hoặc BPMN nếu liên tổ chức) | `activity.md` (`dfd-bpmn.md` cho BPMN) |
| Các thành phần gọi nhau theo thứ tự nào trong một kịch bản? | Sequence | `sequence.md` |
| Có những khái niệm/lớp nào và quan hệ ra sao? | Class (domain hoặc design) | `class.md` |
| Dữ liệu lưu thế nào (bảng, khóa, quan hệ)? | ERD | `erd.md` |
| Một thực thể có những trạng thái nào và chuyển ra sao? | State machine | `state-machine.md` |
| Bức tranh lớn / các container / module-interface / chạy ở đâu / phụ thuộc package | C4, Component, Deployment, Package, Object | `architecture.md` |
| Dữ liệu chảy qua hệ thống thế nào? | DFD | `dfd-bpmn.md` |

Yêu cầu kiểu "vẽ hết diagram cho dự án" → không vẽ mọi thứ máy móc. Đề xuất bộ phù hợp quy mô theo thứ tự trong `references/consistency.md` (use case → activity cho use case chính → class/ERD → sequence cho luồng then chốt → state cho thực thể có vòng đời → C4/deployment), xin xác nhận rồi mới vẽ từng cái.

## Bước 2: Lập mô hình bằng chữ trước khi viết code diagram

Đọc file reference của loại diagram (phần "Cách suy ra"), rồi viết một bản phân tích ngắn **trước** khi viết Mermaid/PlantUML:

- **Phần tử** (actor/lớp/bảng/lifeline/trạng thái...) kèm nguồn,
- **Quan hệ** (kèm lực lượng, hướng, điều kiện),
- **Giả định và câu hỏi còn mở**.

Vì sao: sai sót (thiếu nhánh lỗi, nhầm lực lượng, đảo include/extend) lộ ra rất rẻ ở dạng bảng chữ, trong khi ở dạng code thì khó thấy; và người dùng có thể sửa bản phân tích trước khi bạn vẽ. Việc nhỏ thì bản phân tích chỉ vài dòng; việc lớn thì ghi vào chính file diagram (mục "Phân tích").

Khi yêu cầu có chỗ mơ hồ (ai được hủy đơn? trạng thái nào cho phép hoàn tiền?), đề xuất cách hiểu hợp lý, đánh dấu "(đề xuất - chờ xác nhận)" và đưa vào mục câu hỏi còn mở thay vì tự quyết rồi vẽ.

## Bước 3: Vẽ

1. Đọc file reference của loại diagram (ký hiệu, quy tắc, lỗi thường gặp) và đúng mục của loại đó trong file cú pháp (`syntax-mermaid.md` hoặc `syntax-plantuml.md`). Đây là nơi có ví dụ đã kiểm tra.
2. **Chọn công cụ** (mặc định tự chọn; người dùng/dự án chỉ định thì theo đó):

   | Dùng Mermaid | Dùng PlantUML |
   |---|---|
   | sequence, class (đơn giản), ERD crow's foot, state, flowchart/activity đơn giản, DFD xấp xỉ, nhúng README/GitHub | use case, component, deployment, C4, activity có swimlane/fork-join, ERD Chen, state có history, class cần đủ ký hiệu UML |

   Một dòng giải thích vì sao chọn công cụ đó trong báo cáo cuối. Khi chỉ có một công cụ khả dụng và loại diagram không có ký hiệu gốc (use case/DFD/component trong Mermaid), vẽ xấp xỉ và **nói rõ đó là xấp xỉ**.
3. Nguyên tắc đọc được cho mọi loại: có tiêu đề; một mức trừu tượng; số phần tử vừa phải (nếu quá, tách diagram và nối bằng `ref`/liên kết); đặt tên nhất quán; thêm legend khi ký pháp có thể hiểu hai cách (lollipop/socket, Yourdon/Gane-Sarson, Chen/crow's foot).
4. Những lỗi hay gặp nhất, soi lại trước khi giao:
   - include/extend vẽ ngược; include cho việc tùy chọn;
   - thoi (chọn một) dùng thay thanh (song song); join nhận nhánh decision;
   - sequence: nhiều kịch bản một diagram, điều kiện viết chữ thay vì `alt`, thiếu trả về;
   - class: hình thoi sai phía, thiếu multiplicity, FK trong domain model;
   - ERD: thiếu PK, N–N không bảng nối, dữ liệu suy diễn, đọc ngược lực lượng;
   - state: state là giá trị dữ liệu, thiếu initial, guard chồng nhau, state chết.

## Bước 4: Kiểm tra trước khi giao

1. **Rà checklist** ở cuối file reference của loại diagram, từng mục một, và sửa cho tới khi qua. Đây là bước chất lượng chính; đừng bỏ qua vì "nhìn ổn rồi".
2. **Kiểm tra cú pháp bằng script:**
   ```bash
   python <skill-dir>/scripts/check_diagrams.py <file-hoặc-thư-mục>
   ```
   Mermaid được parse bằng chính parser của Mermaid (cần Node.js, lần đầu tự cài vào thư mục cache). PlantUML được kiểm tra thật nếu máy có `plantuml`/Java + `PLANTUML_JAR`; nếu không chỉ lint tĩnh. Sửa mọi lỗi báo `LỖI`.
3. **Trung thực về mức kiểm tra:** parse thành công không bằng "đã render đẹp"; lint tĩnh PlantUML không bằng "đã render". Nếu chưa render thật, nói "đã kiểm tra cú pháp (Mermaid parser)" hoặc "chưa render PlantUML, bạn chạy `...` để xem", đừng viết "đã render".
3b. **Người dùng phải xem được diagram.** PlantUML không hiện trên GitHub và cần Java/extension. Khi giao PlantUML (nhất là trước buổi họp, README...), nói rõ cách xem nhanh (extension "PlantUML" của VS Code, hoặc `java -jar plantuml.jar --format svg file.puml`), và nếu người dùng có thể không có công cụ đó thì **đề nghị thêm bản Mermaid xấp xỉ** hoặc xuất SVG. Nhắc ngắn gọn rằng dán lên server công cộng (plantuml.com, mermaid.live) là gửi nội dung dự án ra ngoài.
4. Nếu script không chạy được (không có Node), nói rõ và tự rà các lỗi cú pháp thường gặp trong file cú pháp.

## Bước 5: Lưu, đối chiếu, báo cáo

**Nơi lưu** (nếu người dùng không chỉ định): `docs/diagrams/NN-<loại>-<chủ-đề>.md`, ví dụ `02-erd-don-hang.md`, và chỉ mục `docs/diagrams/README.md` (mẫu trong `references/consistency.md`). Mỗi file diagram gồm:

```markdown
# <Loại> - <Chủ đề>
- Mục đích / câu hỏi trả lời: ...
- Mức/phạm vi/ký pháp: ... (vd. ERD logical, crow's foot)
- Công cụ: Mermaid | PlantUML (+ vì sao)
- Nguồn: requirements F01-F03; src/orders/*.ts

## Phân tích
(bảng phần tử + quan hệ + nguồn)

## Diagram
(khối ```mermaid ...``` ; hoặc với PlantUML: khối ```plantuml ... ``` kèm file `NN-....puml` cùng thư mục, vì GitHub không render PlantUML)

## Giả định & câu hỏi còn mở
## Lịch sử: YYYY-MM-DD - tạo / cập nhật vì ...
```

**Đối chiếu chéo** (khi dự án có nhiều diagram): làm theo `references/consistency.md` với các diagram bị chạm tới; báo mâu thuẫn tìm thấy. Mâu thuẫn do yêu cầu/code chứ không do cách vẽ thì để người dùng quyết định.

**Báo cáo cuối, ngắn gọn:** (1) diagram đã tạo/sửa và đường dẫn; (2) công cụ + cách xem; (3) mức kiểm tra đã làm (đúng như thực tế); (4) giả định và câu hỏi còn mở quan trọng nhất; (5) mâu thuẫn hoặc thiếu sót phát hiện trong yêu cầu/code. Diagram ngắn (≲ 40 dòng) cho xem thẳng trong câu trả lời; dài thì chỉ đường dẫn.

## Khi cập nhật hoặc rà soát diagram có sẵn

Đọc diagram cũ và nguồn hiện tại (code/yêu cầu), rồi so sánh **theo checklist của loại đó**, không chỉ "xem có vẻ đúng". Báo các lỗi theo nhóm: sai ký hiệu/quy tắc UML, lệch với code/yêu cầu, thiếu/dư phần tử, đặt tên. Sửa trong cùng file, giữ tên phần tử ổn định, ghi dòng lịch sử.

## Tài liệu tham chiếu

Chỉ đọc file cần dùng (mỗi file có mục lục ở đầu):

- `references/use-case.md`, `activity.md`, `sequence.md`, `class.md`, `erd.md`, `state-machine.md`, `architecture.md` (C4/Component/Deployment/Package/Object), `dfd-bpmn.md`: ký hiệu, quy tắc, cách suy ra, lỗi thường gặp, checklist.
- `references/syntax-mermaid.md`, `syntax-plantuml.md`: cú pháp + ví dụ theo loại, lỗi cú pháp, cách render.
- `references/consistency.md`: thứ tự vẽ, bảng đối chiếu giữa các diagram, mẫu chỉ mục.
- `references/sources.md`: nguồn, điểm các nguồn bất đồng, phần chưa xác minh với đặc tả. Đọc khi cần giải thích hoặc phân xử quy tắc: quy tắc "chuẩn UML" khác với "quy ước thực hành", và quy ước riêng của đội luôn thắng quy ước chung.
- `scripts/check_diagrams.py`: kiểm tra cú pháp Mermaid/PlantUML.
