# DFD (Data Flow Diagram) và BPMN

Cú pháp code: DFD chỉ xấp xỉ: `syntax-mermaid.md#dfd-xấp-xỉ` hoặc `syntax-plantuml.md#dfd-xấp-xỉ`. Hãy nói rõ với người dùng đây là xấp xỉ.

## DFD

### Mục đích và phạm vi

DFD cho thấy **dữ liệu di chuyển qua hệ thống**: từ nguồn/đích bên ngoài, qua các tiến trình biến đổi, tới kho dữ liệu. Tập trung vào **dữ liệu**, không phải điều khiển hay thời gian.

- Dùng cho: phân tích hệ thống thông tin (xử lý đơn, báo cáo, pipeline batch); kiểm tra mọi luồng và kho dữ liệu đều có chủ; trao đổi với nghiệp vụ/kiểm toán.
- Không dùng cho: logic quyết định (→ activity/BPMN), tương tác theo thời gian (→ sequence), cấu trúc dữ liệu (→ ERD/class), kiến trúc chạy (→ C4/deployment). Tiến trình là *chức năng*, không phải đối tượng.

### Ký hiệu (hai trường phái; chọn một, ghi trong legend)

| Phần tử | Yourdon (DeMarco/Coad) | Gane-Sarson | Ý nghĩa |
|---|---|---|---|
| External entity | chữ nhật | chữ nhật | người/hệ thống/tổ chức **ngoài** ranh giới, gửi/nhận dữ liệu |
| Process | **hình tròn** | **chữ nhật bo góc** | biến đổi dữ liệu |
| Data store | hai đường song song | chữ nhật hở một đầu | dữ liệu "nghỉ" |
| Data flow | mũi tên một chiều | mũi tên một chiều | dữ liệu đang chuyển |

Lưu ý: một số trang đổi chỗ hình process của hai trường phái; đa số nguồn (IBM, Lucid, SmartDraw) là Yourdon = tròn, Gane-Sarson = chữ nhật bo góc. Luôn có legend.

### Các mức

- **Context diagram:** đúng một process (hệ thống) + mọi external entity + các luồng giữa chúng. Không kho dữ liệu.
- **Level 0:** phân rã process duy nhất thành các process chính (1, 2, 3...) cùng kho dữ liệu nội bộ; giữ nguyên các luồng ra/vào của context.
- **Level 1, 2...:** phân rã từng process thành con (2.1, 2.2...). Nên 3-7 process mỗi diagram (heuristic, không phải luật).

### Quy tắc

1. Process: cụm động từ cụ thể ("Kiểm tra đơn hàng"); luồng: **danh từ dữ liệu** ("Yêu cầu đặt hàng"); kho: danh từ ("Đơn hàng", mã `D1`); entity: tên vai trò/hệ thống.
2. Luồng chỉ nối: process↔process, process↔kho, process↔entity. **Không** kho↔kho, entity↔entity, entity↔kho trực tiếp.
3. Mọi process có **ít nhất một luồng vào và một luồng ra**.
4. **Cân bằng (balancing):** luồng vào/ra của một process ở mức cha phải khớp luồng qua biên của diagram con.
5. Đánh số phân cấp nhất quán (2 → 2.1, 2.2).
6. Kho chỉ đọc hoặc chỉ ghi là dấu hiệu sai: phải có cả nơi ghi và nơi đọc.
7. Không dùng DFD để thể hiện rẽ nhánh/lặp; không đưa chi tiết vật lý (bảng, file, màn hình) vào DFD luận lý.

### Ba lỗi kinh điển

- **Black hole:** process chỉ có vào, không ra → thêm luồng ra (hoặc nó là entity đích).
- **Miracle (white hole):** process chỉ có ra, không vào → thêm luồng vào.
- **Gray hole:** luồng ra không thể sinh ra từ luồng vào → bổ sung dữ liệu đầu vào hoặc tách process.

### Cách suy ra

1. Entity: người/hệ thống gửi hoặc nhận dữ liệu (actor use case, tích hợp ngoài).
2. Context: một process, các luồng tên dữ liệu giữa hệ thống và từng entity.
3. Chức năng chính từ yêu cầu/use case → process của Level 0.
4. Kho dữ liệu từ nhu cầu lưu trữ; mỗi kho phải khớp một thực thể/bảng trong ERD.
5. Vẽ luồng; kiểm tra black/miracle/gray hole, cân bằng.

### Checklist

- [ ] Context chỉ có một process và các entity, không kho?
- [ ] Mọi process có vào và ra; tên process là cụm động từ, tên luồng/kho là danh từ?
- [ ] Không kho↔entity, kho↔kho, entity↔entity?
- [ ] Các mức cân bằng; đánh số phân cấp?
- [ ] Không black hole/miracle/gray hole?
- [ ] Mỗi kho khớp một thực thể ERD; mỗi entity khớp actor/hệ thống ngoài ở use case hoặc C4?
- [ ] Có legend nêu trường phái ký hiệu?

## BPMN (tóm tắt)

Dùng BPMN thay activity UML khi: người đọc là nghiệp vụ; quy trình **xuyên tổ chức/vai trò** cần pool/lane; cần luồng **thông điệp** giữa các bên; cần sự kiện và gateway phong phú (timer, boundary event, event-based). Activity UML phù hợp hơn khi mô tả hành vi phần mềm (logic một chức năng, các bước use case) cho developer. (Đây là phán đoán thực dụng; không có nguồn nào cho quy tắc chính thức.)

| Phần tử | Nghĩa |
|---|---|
| Pool / Lane | người tham gia chính (tổ chức, hệ thống) / vai trò trong pool |
| Task, Sub-process (`+`) | đơn vị công việc / công việc phân rã |
| Gateway | exclusive (XOR), parallel (AND), inclusive (OR), event-based: **định tuyến**, không "quyết định" |
| Event | start (vòng mảnh), intermediate, end (vòng dày); timer, message, error |
| Sequence flow | mũi tên liền, **không vượt qua pool** |
| Message flow | nét đứt, **chỉ giữa hai pool** |
| Data object | tài liệu/dữ liệu dùng bởi task |

Quy tắc: sequence flow nằm trong một pool; message flow phải đi qua pool; nhãn điều kiện trên nhánh gateway; mỗi gateway tách nên có gateway hợp tương ứng; mỗi process có start và ít nhất một end. Không dùng BPMN để mô hình dữ liệu. Mermaid/PlantUML không có BPMN gốc: vẽ xấp xỉ bằng flowchart/activity có swimlane và nói rõ, hoặc đề nghị công cụ BPMN (bpmn.io, Camunda Modeler).
