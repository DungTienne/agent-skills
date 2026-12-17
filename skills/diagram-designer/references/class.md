# Class Diagram

Cú pháp code: `syntax-plantuml.md#class` (đầy đủ quan hệ UML) hoặc `syntax-mermaid.md#class`.

## Mục đích và ba mức độ

Class diagram thể hiện **cấu trúc tĩnh**: các lớp, thuộc tính, thao tác và quan hệ. Phải chọn và **ghi rõ mức** vì quy tắc khác nhau:

| Mức | Dùng khi | Có gì | Không có gì |
|---|---|---|---|
| **Domain (phân tích)** | làm rõ khái niệm nghiệp vụ, trước khi thiết kế | tên lớp, thuộc tính nghiệp vụ, quan hệ + multiplicity; *trách nhiệm* ghi bằng ghi chú | visibility, kiểu dữ liệu ngôn ngữ, thao tác, khóa ngoại |
| **Design (thiết kế)** | mô tả phần mềm sẽ code | visibility, kiểu, thao tác, interface, hướng điều hướng | getter/setter tầm thường, mã "giàn giáo" |
| **Implementation** | thường **sinh/đảo ngược từ code**, không vẽ tay cả codebase | theo ngôn ngữ đích | — |

Không dùng class diagram cho: lược đồ CSDL (→ ERD), luồng xử lý (→ activity/sequence), triển khai (→ deployment), hay làm "bản dump mọi lớp trong code". Chọn vài lớp liên quan để trả lời một câu hỏi thiết kế. Đừng trộn domain và schema DB trong một diagram.

## Ký hiệu

**Hộp lớp** — ba ngăn: tên (in đậm, giữa; lớp trừu tượng in nghiêng) · thuộc tính · thao tác. Không vẽ hộp hai ngăn: nếu thiếu thì để ngăn rỗng hoặc dùng `...` khi cố ý rút gọn.

- Visibility: `+` public · `-` private · `#` protected · `~` package.
- Thuộc tính: `visibility tên : kiểu [multiplicity] = mặc định`. Thuộc tính suy diễn: `/tuoi`. Static: gạch chân (hoặc `{static}`), liệt kê trước thành viên instance.
- Thao tác: `visibility tên(tham_số : kiểu) : kiểu_trả_về`.
- Interface: `<<interface>>`. Enum: `<<enumeration>>` + các giá trị.

**Quan hệ** (đầu hình nằm ở phía **lớp cha / toàn thể**):

| Quan hệ | Nét vẽ | Ý nghĩa |
|---|---|---|
| Association | đường liền (mũi tên mở nếu có hướng) | hai lớp biết nhau; mũi tên = hướng điều hướng |
| Composition | hình thoi **đặc** ở phía toàn thể | phần không tồn tại thiếu toàn thể; xóa toàn thể → xóa phần; một phần chỉ thuộc một toàn thể |
| Aggregation | hình thoi **rỗng** ở phía toàn thể | "có/chứa", phần có thể sống riêng — **ngữ nghĩa gây tranh cãi** (xem dưới) |
| Generalization | đường liền + tam giác rỗng ở phía cha | "là một loại" |
| Realization | đường **đứt** + tam giác rỗng ở phía interface | lớp cài đặt interface |
| Dependency | đường đứt + mũi tên mở trỏ tới bên được dùng | dùng tạm thời (tham số, biến cục bộ) |
| Association class | hộp lớp nối bằng đường đứt vào giữa đường association | dữ liệu của chính mối liên kết (Enrollment.grade) |

**Multiplicity** ở mỗi đầu: `1`, `0..1`, `0..*`, `1..*`, `m..n`. Tránh `*` trần; viết `0..*` hoặc `1..*`. **Role name** ở đầu quan hệ khi có hai quan hệ giữa cùng cặp lớp hoặc quan hệ đệ quy. Tên association: động từ ngắn, đọc theo chiều trái → phải (thêm tam giác chỉ chiều nếu mơ hồ); không đặt tên khi đã có association class.

### Aggregation: nói thẳng về chỗ có tranh cãi

Chỉ **hình thoi đặc (composition)** có ngữ nghĩa được mọi nguồn công nhận. Với hình thoi rỗng, spec UML 2 không gán ngữ nghĩa thêm so với association; Fowler gọi là "modeling placebo". Quy tắc dùng: ưu tiên **association + role name**; chỉ dùng hình thoi rỗng khi quy ước của đội định nghĩa nó, kèm ghi chú.

## Quy tắc vẽ và đặt tên

1. Tên lớp: **danh từ số ít**, thuật ngữ miền (`DonHang`/`Order`, không `DonHangs`, `Data`, `Manager`). Thuộc tính là danh từ nghiệp vụ, thao tác là động từ mạnh. Mức design theo quy ước ngôn ngữ đích (PascalCase/camelCase).
2. Không có FK (`customerId`) trên class diagram miền: quan hệ thể hiện bằng association; FK thuộc ERD.
3. Quan hệ chỉ hai chiều khi thực sự có tương tác hai chiều; thiết kế nên một chiều.
4. Kế thừa chỉ khi câu "X là một loại Y" đúng với **mọi** instance và X thừa hưởng toàn bộ Y. Không kế thừa chỉ để dùng lại code (dùng composition/ủy quyền).
5. Interface khi nhiều lớp không liên quan chia sẻ một hợp đồng; không lặp lại các thao tác của interface trong lớp cài đặt.
6. Không vẽ quan hệ ngầm, mọi dependency lặt vặt hay mã duy trì quan hệ; chỉ vẽ cái truyền tải thiết kế.
7. Bố cục: lớp con dưới lớp cha, toàn thể bên trái phần, tránh đường cắt nhau.
8. Domain không có thao tác; design có thao tác nhưng không liệt kê getter/setter trừ khi có logic.
9. Many-to-many ở class diagram được phép (hai đầu `0..*`); khi ánh xạ sang ERD mới cần bảng nối. Quan hệ mang dữ liệu riêng → association class.

## Cách suy ra từ yêu cầu / code

1. **Danh từ → lớp:** gom danh từ từ yêu cầu, user story, glossary, màn hình, bảng/DTO/entity trong code. Giữ cái có danh tính và trạng thái quan trọng với nghiệp vụ; loại từ đồng nghĩa và thuộc tính "giả lớp" (vd. "địa chỉ" có thể chỉ là thuộc tính).
2. **Động từ nối hai danh từ → association**; động từ hành động trên một danh từ → thao tác (mức design) hoặc trách nhiệm (mức domain).
3. **Tính từ/đặc điểm → thuộc tính.** Kiểu dữ liệu chỉ ở mức design.
4. **Multiplicity:** hỏi cả hai chiều: "một A có bao nhiêu B?" và "một B thuộc bao nhiêu A?". Tối thiểu 0 khi nghiệp vụ cho phép không có. Nghi ngờ mọi `*` trần.
5. **Composition/association:** xóa cha có xóa con không? con có sống độc lập, hoặc dùng chung được không? Có → association; không → composition.
6. **Kế thừa/interface:** kiểm tra câu "là một loại"; các lớp cùng vai trò nhưng khác cài đặt → interface.
7. **Từ code (ORM/entity):** field kiểu lớp khác → association (suy multiplicity từ `@OneToMany`, `List<>`, `Optional`); `@Embedded`/cascade-delete → composition; `extends`/`implements` → generalization/realization; chỉ vẽ lớp thuộc phạm vi câu hỏi.
8. Rà checklist.

## Lỗi thường gặp

| Lỗi | Sửa |
|---|---|
| Hình thoi ở phía phần thay vì phía toàn thể | đặt hình thoi ở toàn thể |
| Kế thừa chỉ để dùng lại code | composition/ủy quyền |
| Thiếu multiplicity / dùng `*` trần | ghi `m..n` mọi đầu |
| Thao tác trên domain model | bỏ, chuyển thành trách nhiệm |
| Visibility/kiểu trên mô hình phân tích | bỏ ở mức domain |
| Hộp lớp hai ngăn | thêm ngăn rỗng |
| Lặp thao tác interface ở từng lớp cài đặt | chỉ vẽ interface + realization |
| Vừa đặt tên association vừa có association class | bỏ tên |
| Vẽ mọi dependency/quan hệ ngầm | chỉ giữ cái quan trọng |
| Tên số nhiều/mơ hồ (`Orders`, `Data`, `Manager`) | danh từ số ít của miền |
| Hai chiều trong khi chỉ dùng một chiều | thêm mũi tên một chiều |
| FK/bảng nối trong domain model | để ERD lo |
| Dùng hình thoi rỗng không giải thích | association + role hoặc thêm ghi chú |

## Checklist

- [ ] Ghi rõ mức (domain hay design)?
- [ ] Tên lớp là danh từ số ít, đúng thuật ngữ miền?
- [ ] Mọi đầu quan hệ có multiplicity, không có `*` trần?
- [ ] Role name ở nơi có hai quan hệ cùng cặp lớp và ở quan hệ đệ quy?
- [ ] Hình thoi đặc chỉ ở quan hệ sở hữu có chung vòng đời, và nằm ở phía toàn thể?
- [ ] Mọi generalization đọc đúng "là một loại"; con ở dưới cha?
- [ ] Interface dùng realization (đứt + tam giác rỗng)?
- [ ] Visibility/kiểu chỉ có ở mức design; domain không có thao tác/FK?
- [ ] Không vẽ quan hệ ngầm/giàn giáo; số lớp vừa đủ cho một câu hỏi?
- [ ] Mọi thao tác xuất hiện trong sequence diagram đều có ở đây (hoặc ngược lại có ghi chú)?

## Ví dụ ngắn

Domain: `KhachHang 1 — 0..* DonHang`; `DonHang 1 ◆— 1..* DongDonHang` (composition: dòng đơn không sống thiếu đơn); `DongDonHang 0..* — 1 SanPham`; `SanPham ▷— {SanPhamSo, SanPhamVatLy}` chỉ khi hai loại khác hành vi/thuộc tính. Code: `syntax-plantuml.md#class`.
