# ERD (Entity-Relationship Diagram)

Cú pháp code: `syntax-mermaid.md#er-erd` (crow's foot, nhúng được trên GitHub) hoặc `syntax-plantuml.md#er` (IE hoặc Chen).

## Mục đích và ba mức

ERD mô tả **cấu trúc dữ liệu lưu trữ**. Luôn ghi rõ mức và ký pháp trên diagram (hoặc ghi chú):

| Mức | Nội dung | Khóa | Kiểu dữ liệu | Người đọc |
|---|---|---|---|---|
| Conceptual | thực thể chính + quan hệ, tên nghiệp vụ | không | không | nghiệp vụ, quản lý |
| Logical | + thuộc tính, PK/FK, không phụ thuộc hệ CSDL | có | thường chưa | analyst, kiến trúc sư |
| Physical | bảng/cột cụ thể, kiểu dữ liệu theo engine, ràng buộc, index | có | có | DBA, dev |

Ranh giới conceptual/logical hơi mờ giữa các nguồn; điều quan trọng là diagram nhất quán với mức đã khai báo (đừng đưa kiểu `varchar(255)` vào ERD conceptual).

Không dùng ERD cho: hành vi, luồng xử lý, phân cấp lớp có thao tác (→ class/activity/sequence).

## Hai ký pháp: Chen và Crow's foot

| | Chen | Crow's foot (IE/Barker) |
|---|---|---|
| Thực thể | hình chữ nhật (yếu: hình chữ nhật đôi) | hộp chữ nhật có danh sách thuộc tính |
| Thuộc tính | elip nối vào thực thể (khóa gạch chân; đa trị: elip đôi; suy diễn: elip nét đứt) | liệt kê trong hộp, đánh dấu PK/FK |
| Quan hệ | hình thoi (yếu: thoi đôi) | đường nối, nhãn động từ |
| Lực lượng | `1`, `N`, `M` trên đường, **look-across** | ký hiệu ở đầu đường (cùng phía với thực thể mà nó mô tả cho phía min) |
| Thuộc tính của quan hệ | được | **không** → nâng quan hệ thành thực thể (bảng nối) |
| Hợp với | conceptual, giảng dạy | logical/physical, triển khai CSDL |

Ký hiệu crow's foot: **vòng tròn = 0, thanh = 1, chân chim = nhiều**; ký hiệu **bên trong** là *tối thiểu*, **bên ngoài** là *tối đa*:

| Ký hiệu | Nghĩa |
|---|---|
| vòng + thanh (`o\|`) | 0 hoặc 1 |
| thanh + thanh (`\|\|`) | đúng 1 |
| vòng + chân chim (`o{`) | 0 hoặc nhiều |
| thanh + chân chim (`\|{`) | 1 hoặc nhiều |

Phải nói rõ ký pháp vì cùng một hình có thể đọc ngược theo Chen (look-across) và Barker/IE (cùng phía).

Quan hệ **identifying** (khóa chính của con gồm khóa của cha; Mermaid vẽ `--`) so với **non-identifying** (con có khóa riêng, FK thường; Mermaid `..`): quy tắc này được dùng rộng rãi theo IDEF1X/Mermaid, nhưng bản nghiên cứu chưa đối chiếu được với chuẩn IDEF1X gốc — dùng nhất quán và nêu trong ghi chú nếu quan trọng.

## Quy tắc vẽ và đặt tên

1. Mỗi thực thể logical/physical có **khóa chính**. Chọn khóa tự nhiên hoặc surrogate và ghi rõ.
2. FK phải nối tới PK của bảng được tham chiếu; mỗi FK có một đường quan hệ tương ứng. Conceptual không vẽ FK.
3. Mỗi quan hệ có **cả min và max** (lực lượng + tham gia bắt buộc/tùy chọn), đọc đúng theo nghiệp vụ ("mỗi đơn hàng phải có đúng một khách hàng", "khách có thể chưa có đơn nào").
4. **N–N phải tách qua bảng nối** (junction/associative): hai quan hệ 1–N. Thuộc tính của quan hệ nằm ở bảng nối (`so_luong`, `don_gia` trong `chi_tiet_don`).
5. Tên thực thể/bảng: danh từ số ít (hoặc số nhiều theo quy ước DB của dự án, nhưng **nhất quán**); cột `snake_case`; PK `<bảng>_id`; FK giữ tên cột được tham chiếu (`khach_hang_id`). Tránh tên là từ khóa SQL (`order`, `user`).
6. Thuộc tính nguyên tử (1NF). Danh sách trong một cột (`tags = "a,b"`) → bảng riêng.
7. Chuẩn hóa tới **3NF**: mỗi thuộc tính không khóa phụ thuộc vào khóa, toàn bộ khóa và chỉ khóa. Không có phụ thuộc bắc cầu (`thanh_pho` trong `don_hang` khi đã có `khach_hang_id`).
8. Không lưu dữ liệu suy diễn (tổng tiền, số lượng) trừ khi có lý do ghi lại (hiệu năng, bất biến lịch sử). **Dữ liệu cần bất biến theo thời điểm** (giá bán, tên sản phẩm lúc bán) là *snapshot*, không phải suy diễn: lưu trên dòng giao dịch (`chi_tiet_don.don_gia`).
9. Physical: có kiểu dữ liệu, NOT NULL, UNIQUE, default, index cho FK/cột tìm kiếm chính; soft-delete, audit columns (`created_at`...) nếu dự án dùng. Không đưa bí mật/dữ liệu thật vào ghi chú.
10. Kế thừa (supertype/subtype) và composition của class diagram không có ký hiệu tương ứng trực tiếp trong crow's foot; chọn chiến lược ánh xạ (một bảng / bảng theo lớp / bảng riêng từng lớp) và nêu trong ghi chú.

## Cách suy ra từ yêu cầu / code / DDL

1. **Thực thể:** danh từ có danh tính mà nghiệp vụ cần lưu. Từ code: entity ORM, bảng trong migration/DDL. Bỏ danh từ chỉ là thuộc tính.
2. **Quan hệ:** động từ nối hai thực thể; đặt nhãn là cụm động từ.
3. **Lực lượng + tham gia:** với mỗi cặp hỏi hai chiều "một X có tối thiểu/tối đa bao nhiêu Y". Từ DDL: FK `NOT NULL` → phía con bắt buộc có cha; FK nullable → tùy chọn; `UNIQUE` trên FK → 1–1; hai FK trong một bảng chỉ gồm khóa + thuộc tính quan hệ → bảng nối của N–N.
4. **Thuộc tính và khóa:** chọn PK; gán kiểu (physical); đánh dấu UK, NOT NULL.
5. **Chuẩn hóa:** duyệt 1NF → 2NF (không phụ thuộc một phần vào khóa ghép) → 3NF (không bắc cầu). Giải thích mọi trường hợp cố ý phi chuẩn hóa.
6. **Dữ liệu lịch sử:** nghiệp vụ nào cần bất biến theo thời điểm? Thêm snapshot.
7. **Quan hệ với class diagram:** mỗi association → FK hoặc bảng nối; composition → FK (thường `ON DELETE CASCADE`) hoặc identifying; N–N → bảng nối; kế thừa → chiến lược ánh xạ.
8. Rà checklist; đối chiếu với class diagram/DFD (xem `consistency.md`).

## Lỗi thường gặp

| Lỗi | Sửa |
|---|---|
| Thực thể không có PK | thêm khóa chính (surrogate hoặc tự nhiên) |
| N–N vẽ thẳng | thêm bảng nối với hai FK (thường làm khóa ghép) |
| Quan hệ chỉ có max, thiếu min | thêm vòng/thanh bắt buộc-tùy chọn |
| Cột chứa danh sách | tách bảng (1NF) |
| Phụ thuộc bắc cầu | tách bảng (3NF) |
| Lưu dữ liệu suy diễn không lý do | bỏ hoặc ghi rõ lý do |
| Thuộc tính của quan hệ trong crow's foot | nâng thành bảng nối |
| Trộn mức (kiểu dữ liệu trong conceptual) | tách theo mức |
| Đặt tên không nhất quán (`Customer`, `order_items`, `Prod`) | một quy ước toàn dự án |
| FK có nhưng không nối tới PK bảng cha | vẽ đường child.FK → parent.PK |
| Chép hình thoi composition sang ERD | ERD dùng identifying/FK, không có hình thoi |
| Đọc ngược lực lượng (look-across vs cùng phía) | ghi ký pháp, kiểm lại từng đầu |
| Dùng giá sản phẩm hiện tại thay snapshot giá bán | thêm `don_gia` trên dòng đơn |

## Checklist

- [ ] Ghi rõ mức (conceptual/logical/physical) và ký pháp (Chen/crow's foot)?
- [ ] Mọi thực thể logical/physical có PK; mọi FK nối tới PK bảng cha?
- [ ] Mọi quan hệ có min và max, nhãn là cụm động từ?
- [ ] Mọi N–N đã tách qua bảng nối?
- [ ] Thuộc tính nguyên tử, không bắc cầu (3NF) hoặc phi chuẩn hóa có giải thích?
- [ ] Dữ liệu suy diễn bị loại hoặc đánh dấu; snapshot lịch sử có ở dòng giao dịch?
- [ ] Tên nhất quán (số ít/nhiều, snake_case, `<bảng>_id`, không trùng từ khóa SQL)?
- [ ] Physical: kiểu dữ liệu, nullable, UNIQUE, index đủ; conceptual: không có kiểu?
- [ ] Mỗi thực thể ánh xạ về một lớp (hoặc ghi rõ là bảng thuần lưu trữ)?

## Ví dụ ngắn

`khach_hang 1 — 0..* don_hang`; `don_hang 1 — 1..* chi_tiet_don` (khóa ghép `don_hang_id + san_pham_id`, identifying); `san_pham 1 — 0..* chi_tiet_don`; `danh_muc 1 — 0..* san_pham`; `danh_muc 0..1 — 0..* danh_muc` (cha–con). `chi_tiet_don.don_gia` là snapshot giá lúc bán nên được lưu. Code: `syntax-mermaid.md#er-erd`.
