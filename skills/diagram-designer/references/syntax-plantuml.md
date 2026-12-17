# Cú pháp PlantUML theo loại diagram

**Mức xác thực:** các cú pháp dưới đây lấy từ tài liệu PlantUML hiện hành (tra qua Context7) và đã qua lint tĩnh của `scripts/check_diagrams.py`. Máy tạo skill không có Java nên **chưa render thật** ví dụ nào. Khi người dùng có PlantUML, hãy render kiểm tra rồi mới khẳng định "đã render".

Mục lục: [Quy tắc chung](#quy-tắc-chung) · [Use case](#use-case) · [Activity](#activity-cú-pháp-mới) · [Sequence](#sequence) · [Class](#class) · [ER: IE và Chen](#er) · [State](#state) · [Component](#component) · [Deployment](#deployment) · [C4](#c4-c4-plantuml) · [DFD (xấp xỉ)](#dfd-xấp-xỉ) · [Lỗi hay gặp](#lỗi-hay-gặp) · [Render](#render)

## Quy tắc chung

- Mọi diagram nằm giữa `@startuml` ... `@enduml` (Chen: `@startchen` ... `@endchen`). Thiếu là không render.
- Tên có dấu cách hoặc tiếng Việt: `actor "Khách hàng" as kh`, rồi **chỉ dùng alias ASCII** trong quan hệ. Alias phải duy nhất.
- `title Tên diagram` ngay sau `@startuml`.
- `left to right direction` giúp use case/component dàn ngang gọn hơn.
- Chú thích: `' comment` (một dòng). Ghi chú gắn phần tử: `note right of X : nội dung`.
- GitHub **không** render khối ` ```plantuml `. Lưu file `.puml` riêng cạnh file `.md`, và ghi lệnh render hoặc xuất SVG/PNG để nhúng.
- Cần Graphviz (`dot`) cho một số loại (class, component, deployment, use case). Nếu thiếu sẽ báo lỗi layout.

## Use case

- Actor: `actor "Tên" as id` hoặc `:Tên:`. Use case: `usecase "Tên" as UC1` hoặc `(Tên)`.
- Ranh giới hệ thống: `rectangle "Tên hệ thống" { ... }` (đặt use case **bên trong**, actor **bên ngoài**).
- Association: `--` · include/extend: `.>` kèm nhãn · generalization: `--|>`.
- Khi gom actor và use case khác vùng: khai báo actor trước, use case trong `rectangle`, rồi nối ở cuối.

```plantuml
@startuml
title Use case - Cửa hàng online
left to right direction
actor "Khách hàng" as kh
actor "Cổng thanh toán" as cong
rectangle "Cửa hàng online" {
  usecase "Đặt hàng" as UC1
  usecase "Thanh toán" as UC2
  usecase "Thanh toán bằng thẻ" as UC2a
  usecase "Thanh toán COD" as UC2b
  usecase "Áp mã giảm giá" as UC3
  usecase "Theo dõi đơn hàng" as UC4
}
kh -- UC1
kh -- UC4
cong -- UC2
UC1 .> UC2 : <<include>>
UC3 .> UC1 : <<extend>>
UC2a --|> UC2
UC2b --|> UC2
@enduml
```

Hướng mũi tên: `<<include>>` đi từ use case gốc → use case được include; `<<extend>>` đi từ use case mở rộng → use case gốc; generalization có tam giác rỗng ở phía use case/actor cha. Không viết `:include` trơn mà thiếu `<<...>>` vì dễ đọc ngược.

Khối tác nhân generalization: `Quan_tri --|> Nguoi_dung` (con → cha).

## Activity (cú pháp mới)

Luôn dùng cú pháp mới: `start` / `:hành động;` / `stop`. **Không** dùng cú pháp cũ `(*) --> ...` (deprecated, sẽ sai).

- Hành động: `:Nội dung;` (**bắt buộc có `;`**), có thể nhiều dòng giữa `:` và `;`.
- Rẽ nhánh: `if (Điều kiện?) then (có) ... else (không) ... endif`; nhiều nhánh: `elseif (...) then (...)`.
- Vòng lặp: `while (Còn mục?) is (có) ... endwhile (không)`; hoặc `repeat ... repeat while (Còn lỗi?) is (có) not (không)`.
- Song song: `fork` ... `fork again` ... `end fork` (join). `end merge` nếu chỉ muốn hợp nhánh không đồng bộ.
- Swimlane: `|Tên làn|` trước các hành động thuộc làn đó.
- Kết thúc nhánh riêng (flow final): `end`; kết thúc toàn bộ: `stop`. Dùng `detach` để cắt nhánh không đi tiếp.
- Ghi chú: `note right: ...`.

```plantuml
@startuml
title Activity - Đặt hàng
|Khách hàng|
start
:Xem giỏ hàng;
if (Có mã giảm giá?) then (có)
  :Nhập mã giảm giá;
else (không)
endif
|Hệ thống|
:Kiểm tra tồn kho;
if (Còn hàng?) then (có)
  fork
    |Cổng thanh toán|
    :Thu tiền;
  fork again
    |Hệ thống|
    :Giữ hàng;
  end fork
  |Hệ thống|
  :Gửi email xác nhận;
else (không)
  :Thông báo hết hàng;
  stop
endif
|Khách hàng|
:Nhận xác nhận;
stop
@enduml
```

Lưu ý nhánh `else` rỗng (`else (không)` rồi `endif`) là hợp lệ và thể hiện rõ "không làm gì".

## Sequence

- Participant: `participant`, `actor`, `boundary`, `control`, `entity`, `database`, `collections`, `queue`. Cú pháp: `database "CSDL" as DB`.
- Mũi tên: `->` gọi đồng bộ · `-->` trả về (nét đứt) · `->>` bất đồng bộ · `->x` message mất · `-\` nửa mũi tên.
- Activation: `++` bật (trên đích), `--` tắt (trên nguồn) hoặc `activate`/`deactivate`; tạo đối tượng: `create X` hoặc `**`; hủy: `destroy X` hoặc `!!`.
- Khối: `alt/else/end`, `opt`, `loop`, `par/else`, `break`, `critical`, `group Tên`. `ref over A, B : Tên diagram khác`.
- Tự gọi: `API -> API : validate()`. Trả về: `return giá trị`.
- `autonumber` đánh số thông điệp.

```plantuml
@startuml
title Sequence - Đặt hàng (luồng chính + thanh toán thất bại)
autonumber
actor "Khách hàng" as KH
boundary "Trang đặt hàng" as UI
control "OrderController" as API
control "OrderService" as SV
database "Database" as DB
participant "Cổng thanh toán" as PAY

KH -> UI : bấm "Đặt hàng"
UI -> API ++ : POST /orders
API -> SV ++ : createOrder(cart)
SV -> DB ++ : insert(order)
DB --> SV -- : orderId
SV -> PAY ++ : charge(orderId, amount)
alt thanh toán thành công
  PAY --> SV : approved
  SV --> API : Order(PAID)
  API --> UI : 201 Created
else thanh toán thất bại
  PAY --> SV -- : declined
  SV --> API -- : PaymentError
  API --> UI -- : 402
end
UI --> KH : hiển thị kết quả
@enduml
```

Cân bằng `++`/`--`: mỗi activation bật phải được tắt, nếu không lifeline kéo dài mãi. Trong ví dụ trên, `SV` bật ở bước `API -> SV ++` và tắt ở `SV --> API --`; `API` bật ở `UI -> API ++` và tắt ở `API --> UI --`.

## Class

- Khai báo: `class`, `abstract class`, `interface`, `enum`, `annotation`. Thành viên: `+ - # ~` + `tên : kiểu` và `tên(tham số) : kiểu`. Static: `{static}`; abstract: `{abstract}`.
- Quan hệ: `<|--` kế thừa · `<|..` hoặc `..|>` realization · `*--` composition · `o--` aggregation · `-->` association có hướng · `--` association · `..>` dependency. Đầu hình thoi/tam giác ở phía lớp cha/toàn thể.
- Đa trị: `A "1" *-- "1..*" B : nhãn`.
- Generic: `class Repo<T>`. Namespace/package: `package "Domain" { ... }`.
- `hide empty members` gọn các ô rỗng; `skinparam classAttributeIconSize 0` bỏ icon hình tròn/vuông.

```plantuml
@startuml
title Class (thiết kế) - Đơn hàng
hide empty members
interface PhuongThucThanhToan {
  + charge(soTien : Money) : boolean
}
class TheTinDung
class KhachHang {
  - id : Long
  - email : String
}
class DonHang {
  - id : Long
  - ngayDat : Date
  - trangThai : TrangThai
  + them(sp : SanPham, sl : int) : void
  + tong() : Money
}
class DongDonHang {
  - soLuong : int
  - donGia : Money
}
class SanPham {
  - sku : String
  - ten : String
}
enum TrangThai {
  MOI
  DA_THANH_TOAN
  DA_GIAO
  DA_HUY
}
KhachHang "1" --> "0..*" DonHang : đặt
DonHang "1" *-- "1..*" DongDonHang : gồm
DongDonHang "0..*" --> "1" SanPham : tham chiếu
DonHang --> TrangThai
DonHang ..> PhuongThucThanhToan : dùng
PhuongThucThanhToan <|.. TheTinDung
@enduml
```

## ER

PlantUML có hai kiểu: **IE (crow's foot)** dùng `@startuml` + `entity`; **Chen** dùng `@startchen`. Ưu tiên IE; Chen chỉ khi cần ký hiệu Chen thật.

IE: dấu `*` đầu dòng = bắt buộc (not null); `--` ngăn khóa với thuộc tính khác; stereotype `<<PK>>`, `<<FK>>`, `<<generated>>`. Quan hệ dùng token `||`, `|o`, `}o`, `}|` (xem bảng ở `references/erd.md`).

```plantuml
@startuml
title ERD (logical) - Đơn hàng
hide circle
skinparam linetype ortho
entity "khach_hang" as kh {
  * khach_hang_id : bigint <<PK>>
  --
  * email : varchar(255)
  * ho_ten : varchar(100)
}
entity "don_hang" as dh {
  * don_hang_id : bigint <<PK>>
  --
  * khach_hang_id : bigint <<FK>>
  * ngay_dat : timestamp
  * trang_thai : varchar(20)
}
entity "chi_tiet_don" as ct {
  * don_hang_id : bigint <<PK>> <<FK>>
  * san_pham_id : bigint <<PK>> <<FK>>
  --
  * so_luong : int
  * don_gia : decimal(12,2)
}
entity "san_pham" as sp {
  * san_pham_id : bigint <<PK>>
  --
  * sku : varchar(50)
  * gia : decimal(12,2)
}
kh ||--o{ dh : đặt
dh ||--|{ ct : gồm
sp ||--o{ ct : xuất hiện trong
@enduml
```

Chen:

```plantuml
@startchen
entity "Khách hàng" as KH {
  "mã khách" as Ma <<key>>
  "điểm thưởng" as Diem <<derived>>
}
entity "Phim" as PHIM {
  "mã vạch" as MaVach <<key>>
}
relationship "thuê" as THUE {
  "ngày thuê" as Ngay
}
THUE -1- KH
THUE -N- PHIM
@endchen
```

Stereotype thuộc tính Chen: `<<key>>`, `<<derived>>`, `<<multi>>`, `<<weak>>`; quan hệ định danh: `<<identifying>>`.

## State

- Khởi tạo/kết thúc: `[*] --> A`, `A --> [*]`. Lịch sử: `[H]` (nông), `[H*]` (sâu).
- Chuyển tiếp: `A --> B : sự_kiện [điều_kiện] / hành_động`.
- Hoạt động trong state: dòng `Tên : entry / hành_động`, `Tên : do / hoạt_động`, `Tên : exit / hành_động`.
- Composite: `state Tên { ... }`; song song: ngăn vùng bằng `--` (vách dọc `||`).
- Pseudo-state: `state c <<choice>>`, `state f <<fork>>`, `state j <<join>>`.

```plantuml
@startuml
title State - Vòng đời đơn hàng
[*] --> ChoThanhToan
ChoThanhToan --> DaThanhToan : thanhToan(soTien) [soTien == tong] / ghiNhanThanhToan()
ChoThanhToan --> DaHuy : huy()
DaThanhToan --> DangGiao : giaoHang() / taoVanDon()
DaThanhToan --> DaHuy : huy() [chưa giao] / hoanTien()
DangGiao --> DaNhan : xacNhanNhan()
DaNhan --> [*]
DaHuy --> [*]
DaThanhToan : entry / guiMailXacNhan()
DangGiao : do / theoDoiVanChuyen()
state DangGiao {
  [*] --> DongGoi
  DongGoi --> VanChuyen
  VanChuyen --> [*]
}
note right of DangGiao : huy() bị từ chối khi đang giao
@enduml
```

## Component

- Component: `[Tên]` hoặc `component "Tên" as id`. Interface (lollipop): `interface "IOrderApi" as IApi` hoặc `() "IOrderApi" as IApi`.
- Cung cấp interface: `IApi - [API]`; dùng interface (required): `[SPA] ..> IApi : <<use>>`.
- Nhóm: `package`, `node`, `cloud`, `database`, `folder`, `frame`.
- Dependency giữa component: `-->` hoặc `..>`. Ghi tên interface/giao thức trên nhãn.

```plantuml
@startuml
title Component - Cửa hàng online
left to right direction
package "Frontend" {
  [Web SPA] as spa
}
package "Backend" {
  [Order API] as api
  [Payment Adapter] as padp
  [Data Access] as dao
}
interface "IOrderApi" as IApi
interface "IPaymentGateway" as IPay
database "Orders DB" as db
cloud "Cổng thanh toán (bên ngoài)" as ext
IApi - api
IPay - padp
spa ..> IApi : <<use>>
api ..> IPay : <<use>>
api --> dao
dao --> db : SQL
padp --> ext : HTTPS
@enduml
```

Ghi chú legend: lollipop = interface được cung cấp; `..> : <<use>>` = interface cần dùng.

## Deployment

- Phần tử: `node`, `artifact`, `database`, `cloud`, `component`, `storage`, `queue`, `actor`, `folder`, `frame`, `rectangle`.
- Lồng nhau: `node "Host" { node "Runtime" { artifact "x.jar" } }`.
- Cạnh: `-->` kèm nhãn giao thức + cổng.

```plantuml
@startuml
title Deployment - production
actor "Trình duyệt" as br
node "Load Balancer (nginx)" as lb
node "App Server x2" as app {
  node "Node.js 20" as rt {
    artifact "order-api.zip" as art
  }
}
node "DB Server" as dbs {
  database "PostgreSQL 16" as pg
}
cloud "Cổng thanh toán (bên ngoài)" as pay
br --> lb : HTTPS 443
lb --> rt : HTTP 8080
rt --> pg : TCP 5432
rt --> pay : HTTPS 443
@enduml
```

## C4 (C4-PlantUML)

- Dùng thư viện chuẩn, không cần mạng: `!include <C4/C4_Context>`, `<C4/C4_Container>`, `<C4/C4_Component>`, `<C4/C4_Deployment>`, `<C4/C4_Dynamic>`. Mỗi diagram include đúng một mức.
- Macro: `Person`, `Person_Ext`, `System`, `System_Ext`, `SystemDb`, `Container(id, "Tên", "Công nghệ", "Mô tả")`, `ContainerDb`, `Component`, `System_Boundary`, `Container_Boundary`, `Rel(từ, đến, "Nhãn", "Công nghệ")`.
- `LAYOUT_WITH_LEGEND()` thêm legend (C4 yêu cầu mỗi diagram có key). `LAYOUT_LEFT_RIGHT()` đổi hướng.

```plantuml
@startuml
!include <C4/C4_Container>
LAYOUT_WITH_LEGEND()
title Container diagram - Cửa hàng online
Person(kh, "Khách hàng", "Mua hàng online")
System_Ext(pay, "Cổng thanh toán", "Xử lý thanh toán thẻ")
System_Boundary(sys, "Cửa hàng online") {
  Container(spa, "Web SPA", "React", "Giao diện người dùng")
  Container(api, "Order API", "Node.js", "Xử lý đơn hàng")
  ContainerDb(db, "Database", "PostgreSQL", "Lưu đơn hàng")
}
Rel(kh, spa, "Duyệt và đặt hàng", "HTTPS")
Rel(spa, api, "Gọi API", "JSON/HTTPS")
Rel(api, db, "Đọc/ghi đơn hàng", "SQL/TCP")
Rel(api, pay, "Gửi yêu cầu thu tiền", "HTTPS/REST")
@enduml
```

`!include https://raw.githubusercontent.com/...` chỉ dùng khi bắt buộc: cần mạng lúc render và có thể thay đổi nội dung.

## DFD (xấp xỉ)

PlantUML không có DFD gốc. Dùng `rectangle` cho external entity, `circle` cho process (Yourdon) hoặc `rectangle` bo góc (Gane-Sarson, qua `skinparam rectangle { roundCorner 20 }`), `database` cho data store. Mọi mũi tên mang **danh từ dữ liệu**.

```plantuml
@startuml
title DFD mức 0 (Yourdon) - Đặt hàng và thanh toán
left to right direction
rectangle "Khách hàng" as kh
rectangle "Cổng thanh toán" as cong
circle "1\nNhận đơn" as p1
circle "2\nXử lý thanh toán" as p2
database "D1 Đơn hàng" as d1
kh --> p1 : Yêu cầu đặt hàng
p1 --> d1 : Bản ghi đơn
d1 --> p2 : Đơn cần thanh toán
p2 --> cong : Yêu cầu thanh toán
cong --> p2 : Kết quả thanh toán
p2 --> kh : Biên nhận
@enduml
```

## Lỗi hay gặp

| Triệu chứng | Nguyên nhân | Cách sửa |
|---|---|---|
| Không ra gì | thiếu `@startuml`/`@enduml` | luôn bọc đầy đủ |
| Activity lỗi/gộp hành động | thiếu `;` sau `:hành động` | mọi hành động kết thúc bằng `;` |
| Activity sai hoàn toàn | dùng cú pháp cũ `(*) -->` | dùng `start`/`stop`/`:...;` |
| Hình dạng actor/use case sai | nhầm `:x:` (actor) với `(x)` (use case) | dùng khai báo tường minh `actor`/`usecase` kèm alias |
| Hai participant bị gộp | trùng alias | alias duy nhất |
| Lifeline kéo dài mãi | `++` không có `--` tương ứng | cân bằng activation |
| Lỗi `!include` khi offline | include qua URL | dùng `!include <C4/...>` (stdlib) |
| Mũi tên crow's foot bị xiên | layout mặc định | `skinparam linetype ortho` |
| Lỗi layout/Graphviz | thiếu `dot` | cài Graphviz hoặc đặt đường dẫn `dot` |
| Generic hiện sai | dùng `~T~` kiểu Mermaid | PlantUML dùng `<T>` |

## Render

- Jar: `java -jar plantuml.jar diagram.puml` (PNG), `java -jar plantuml.jar --format svg diagram.puml`, thư mục đầu ra `--output-dir out`.
- Kiểm tra cú pháp (CI): `java -jar plantuml.jar --check-syntax thư_mục`. `scripts/check_diagrams.py` tự gọi nếu có `plantuml` hoặc `PLANTUML_JAR` + `java`.
- VS Code: extension "PlantUML" (cần Java; cần Graphviz cho một số loại).
- **Cảnh báo riêng tư:** server `plantuml.com` nhận cả mã nguồn diagram qua URL. Không dán nội dung nghiệp vụ nhạy cảm của dự án lên server công cộng khi chưa được người dùng đồng ý; ưu tiên render cục bộ.
