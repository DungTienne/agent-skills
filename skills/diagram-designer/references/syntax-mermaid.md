# Cú pháp Mermaid theo loại diagram

Mọi ví dụ bên dưới đã được parse thành công bằng parser của Mermaid (`scripts/check_diagrams.py`). Parse đúng không có nghĩa là layout đẹp: vẫn nên xem bản render nếu có thể.

Mục lục: [Quy tắc chung](#quy-tắc-chung) · [Use case (xấp xỉ)](#use-case-xấp-xỉ) · [Activity](#activity) · [Sequence](#sequence) · [Class](#class) · [ER](#er-erd) · [State](#state) · [Component/Deployment (xấp xỉ)](#component--deployment-xấp-xỉ) · [C4](#c4-thử-nghiệm) · [DFD (xấp xỉ)](#dfd-xấp-xỉ) · [Lỗi hay gặp](#lỗi-cú-pháp-hay-gặp)

## Quy tắc chung

- Hiển thị tự động trên GitHub/GitLab/VS Code khi để trong khối ` ```mermaid `. Không cần cài gì để xem.
- **ID ASCII, nhãn tiếng Việt đặt trong dấu nháy**: `dh["Đơn hàng"]`. ID có dấu hoặc khoảng trắng hay gây lỗi.
- Nhãn chứa `( ) [ ] { } : ; # "` phải đặt trong `"..."`. Ký tự `#` viết là `#35;`, `;` viết là `#59;`.
- Từ `end` viết thường làm hỏng flowchart/sequence → viết `End` hoặc `"end"`.
- Mỗi diagram có tiêu đề bằng front-matter:
  ```
  ---
  title: Đặt hàng - luồng chính
  ---
  ```
- Chú thích: dòng bắt đầu bằng `%%`.
- Loại còn thử nghiệm (`architecture-beta`, `C4*`, `block-beta`...) có thể đổi cú pháp giữa các phiên bản: ghi rõ phiên bản Mermaid khi dùng.

## Use case (xấp xỉ)

Mermaid **không có use case diagram**. Nếu người dùng chỉ có Mermaid (ví dụ README GitHub), xấp xỉ bằng flowchart và ghi rõ trong chú thích rằng đây là xấp xỉ. Nếu có thể, dùng PlantUML (xem `syntax-plantuml.md`).

```mermaid
flowchart LR
    kh["«actor»<br/>Khách hàng"]
    cong["«actor»<br/>Cổng thanh toán"]
    subgraph he_thong["Hệ thống Cửa hàng online"]
        direction TB
        uc1(["Đặt hàng"])
        uc2(["Thanh toán"])
        uc3(["Áp mã giảm giá"])
    end
    kh --- uc1
    cong --- uc2
    uc1 -. "«include»" .-> uc2
    uc3 -. "«extend»" .-> uc1
```

Quy ước xấp xỉ: Mermaid không có hình người que, nên tác nhân là **hình chữ nhật có nhãn `«actor»`** nằm **ngoài** `subgraph` (ranh giới hệ thống); tuyệt đối không dùng cùng hình bầu dục với use case vì người xem sẽ không phân biệt được. Use case là hình stadium (bầu dục) trong `subgraph`, association là đường liền không mũi tên, include/extend là mũi tên đứt có nhãn. Hướng mũi tên: include đi từ use case gốc tới use case được include; extend đi từ use case mở rộng tới use case gốc.

## Activity

Mermaid không có activity diagram UML; dùng `flowchart` cho luồng có rẽ nhánh/vòng lặp, và `stateDiagram-v2` khi cần fork/join thật. Cần swimlane hoặc fork/join rõ ràng → PlantUML.

Flowchart (start/end = stadium, action = chữ nhật, decision = thoi):

```mermaid
flowchart TD
    bat_dau([Bắt đầu]) --> kiem_tra[Kiểm tra giỏ hàng]
    kiem_tra --> con_hang{Còn hàng?}
    con_hang -- "Không" --> bao_het["Thông báo hết hàng"]
    con_hang -- "Có" --> thanh_toan[Thanh toán]
    thanh_toan --> ok{Thành công?}
    ok -- "Có" --> xac_nhan[Gửi xác nhận]
    ok -- "Không, thử lại" --> thanh_toan
    xac_nhan --> ket_thuc([Kết thúc])
    bao_het --> ket_thuc
```

Song song (fork/join) bằng `stateDiagram-v2` (hiểu là "activity" xấp xỉ):

```mermaid
stateDiagram-v2
    [*] --> KiemTra
    KiemTra --> chia
    state chia <<fork>>
    chia --> TinhPhi
    chia --> GiuHang
    state gop <<join>>
    TinhPhi --> gop
    GiuHang --> gop
    gop --> XacNhan
    XacNhan --> [*]
```

Swimlane: có thể dùng `subgraph` mỗi làn, nhưng Mermaid không ép thứ tự làn; chấp nhận hoặc chuyển PlantUML.

## Sequence

Mũi tên: `->>` gọi đồng bộ (đầu đặc), `-->>` trả về (đứt), `-)` bất đồng bộ (đầu mở), `-x` message mất. `+`/`-` sau mũi tên bật/tắt activation.

```mermaid
sequenceDiagram
    autonumber
    actor KH as Khách hàng
    participant UI as Trang đặt hàng
    participant API as OrderController
    participant SV as OrderService
    participant DB as Database
    KH->>UI: bấm "Đặt hàng"
    UI->>+API: POST /orders
    API->>+SV: createOrder(cart)
    SV->>+DB: insert(order)
    DB-->>-SV: orderId
    alt thanh toán thành công
        SV-->>API: Order(PAID)
        API-->>UI: 201 Created
    else thanh toán thất bại
        SV-->>API: PaymentError
        API-->>UI: 402 Payment Required
    end
    deactivate SV
    API-->>-UI: (xong)
    loop mỗi 5 giây tối đa 3 lần
        UI-)API: pollStatus(orderId)
    end
    Note over UI,API: Polling dừng khi status = PAID
```

- Khối: `alt/else/end`, `opt/end`, `loop/end`, `par/and/end`, `critical/option/end`, `break/end`, `rect rgb(...)/end`.
- Khai báo participant theo thứ tự muốn hiển thị trái → phải. Tên có khoảng trắng dùng `participant X as "Tên dài"`.
- Từ `end` trong nội dung message phải viết `(end)` hoặc `"end"`.
- Mỗi `+` phải có `-` tương ứng, nếu không activation treo mãi.

## Class

Quan hệ: `<|--` kế thừa · `*--` composition · `o--` aggregation · `-->` association có hướng · `--` association · `..>` dependency · `..|>` realization. Đầu hình thoi/tam giác nằm ở phía **lớp cha/lớp toàn thể**.

```mermaid
classDiagram
    direction LR
    class KhachHang {
        +Long id
        +String email
    }
    class DonHang {
        +Long id
        +Date ngayDat
        +total() Money
    }
    class DongDonHang {
        +int soLuong
        +Money donGia
    }
    class SanPham {
        +String sku
        +String ten
    }
    class PhuongThucThanhToan {
        <<interface>>
        +charge(amount) bool
    }
    class TheTinDung
    KhachHang "1" --> "0..*" DonHang : đặt
    DonHang "1" *-- "1..*" DongDonHang : gồm
    DongDonHang "0..*" --> "1" SanPham : tham chiếu
    PhuongThucThanhToan <|.. TheTinDung
    DonHang ..> PhuongThucThanhToan : dùng
```

- Đa trị (multiplicity) viết trong nháy kép cạnh đầu quan hệ: `A "1" --> "0..*" B`.
- Generic dùng dấu `~`: `List~DongDonHang~` (không dùng `<>`, không hỗ trợ dấu phẩy trong generic).
- `<<interface>>`, `<<abstract>>`, `<<enumeration>>` đặt trong thân lớp.
- Enum: `class TrangThai { <<enumeration>> MOI DA_TRA }`.
- Quan hệ dùng tên lớp trần (không kèm generic).

## ER (ERD)

Dùng crow's foot. Đọc ký hiệu: `||` đúng một · `|o`/`o|` không hoặc một · `}o`/`o{` không hoặc nhiều · `}|`/`|{` một hoặc nhiều. `--` = identifying (liền), `..` = non-identifying (đứt).

```mermaid
erDiagram
    KHACH_HANG ||--o{ DON_HANG : "đặt"
    DON_HANG ||--|{ CHI_TIET_DON : "gồm"
    SAN_PHAM ||--o{ CHI_TIET_DON : "xuất hiện trong"
    DANH_MUC ||--o{ SAN_PHAM : "phân loại"
    DANH_MUC |o--o{ DANH_MUC : "cha của"
    KHACH_HANG {
        bigint khach_hang_id PK
        varchar email UK "Không null"
        varchar ho_ten
    }
    DON_HANG {
        bigint don_hang_id PK
        bigint khach_hang_id FK
        timestamp ngay_dat
        varchar trang_thai
    }
    CHI_TIET_DON {
        bigint don_hang_id PK, FK
        bigint san_pham_id PK, FK
        int so_luong
        decimal don_gia "Giá tại thời điểm bán"
    }
    SAN_PHAM {
        bigint san_pham_id PK
        bigint danh_muc_id FK
        varchar sku UK
        decimal gia
    }
    DANH_MUC {
        int danh_muc_id PK
        int danh_muc_cha_id FK
        varchar ten
    }
```

- Tên entity: chữ, số, `_`, `-`; không dấu cách. Nhãn quan hệ có dấu cách phải trong nháy kép.
- Ngoài PK/FK/UK, comment đặt trong `"..."` và không chứa dấu `"`.
- Mermaid không có Chen và không vẽ được supertype/subtype: dùng PlantUML (`@startchen`) hoặc ghi chú.
- `ERD` trong Mermaid không phân biệt cấp conceptual/logical/physical: tự quyết định có ghi kiểu dữ liệu hay không.

## State

```mermaid
stateDiagram-v2
    direction LR
    [*] --> ChoThanhToan
    ChoThanhToan --> DaThanhToan : thanhToan(soTien) [soTien == tong] / ghiNhanThanhToan()
    ChoThanhToan --> DaHuy : huy()
    DaThanhToan --> DangGiao : giaoHang() / taoVanDon()
    DaThanhToan --> HoanTien : huy() [chua giao]
    state HoanTien <<choice>>
    DangGiao --> DaNhan : xacNhanNhan()
    DaNhan --> [*]
    DaHuy --> [*]
    state DangGiao {
        [*] --> DongGoi
        DongGoi --> VanChuyen
        VanChuyen --> [*]
    }
    note right of DaThanhToan
        entry / guiMailXacNhan()
    end note
```

- Nhãn chuyển tiếp: `sự_kiện [điều_kiện] / hành_động`. Mermaid không có ngăn `entry/exit/do` trong state: đặt vào `note`.
- `<<choice>>`, `<<fork>>`, `<<join>>` khai báo bằng `state ten <<loai>>`.
- Mermaid không có history state (`[H]`) → dùng PlantUML nếu cần.
- ID composite state phải duy nhất toàn diagram.

## Component / Deployment (xấp xỉ)

Mermaid không có component/deployment UML. Dùng flowchart với `subgraph` (xấp xỉ), hoặc dùng PlantUML cho bản đúng chuẩn.

```mermaid
flowchart LR
    kh(["Trình duyệt"]) -- "HTTPS 443" --> lb
    subgraph prod["Môi trường production"]
        lb["Load Balancer<br/>nginx"]
        subgraph app["App Server x2 - Node.js 20"]
            api["order-api<br/>artifact: order-api.zip"]
        end
        subgraph dbn["DB Server - PostgreSQL 16"]
            db[("orders_db")]
        end
        lb -- "HTTP 8080" --> api
        api -- "TCP 5432" --> db
    end
    api -- "HTTPS 443" --> pay(["Cổng thanh toán<br/>(bên ngoài)"])
```

Quy ước xấp xỉ deployment: `subgraph` = node/host/môi trường chạy, nhãn ghi công nghệ; hình chữ nhật bên trong = artifact/component; cạnh ghi giao thức + cổng.

## C4 (thử nghiệm)

`C4Context`, `C4Container`, `C4Component`, `C4Dynamic`, `C4Deployment` còn thử nghiệm: không hỗ trợ legend, sprite, tag; layout khó chỉnh. Ưu tiên PlantUML + C4-PlantUML; chỉ dùng Mermaid C4 khi bắt buộc chỉ có Mermaid.

```mermaid
C4Container
    title Container diagram - Cửa hàng online
    Person(kh, "Khách hàng", "Mua hàng online")
    System_Ext(pay, "Cổng thanh toán", "Xử lý thẻ")
    Container_Boundary(sys, "Cửa hàng online") {
        Container(spa, "Web SPA", "React", "Giao diện người dùng")
        Container(api, "Order API", "Node.js", "Xử lý đơn hàng")
        ContainerDb(db, "Database", "PostgreSQL", "Lưu đơn hàng")
    }
    Rel(kh, spa, "Duyệt và đặt hàng", "HTTPS")
    Rel(spa, api, "Gọi API", "JSON/HTTPS")
    Rel(api, db, "Đọc/ghi đơn hàng", "SQL/TCP")
    Rel(api, pay, "Thu tiền qua", "HTTPS")
```

Quy tắc C4 (nhãn quan hệ cụ thể, một chiều, có công nghệ/giao thức) xem `architecture.md`.

## DFD (xấp xỉ)

Không có DFD gốc. Xấp xỉ bằng flowchart; ghi chú ký hiệu dùng (Yourdon: process tròn; Gane-Sarson: process chữ nhật bo góc) và cho người dùng biết đây là xấp xỉ.

```mermaid
flowchart LR
    kh[Khách hàng]:::ext -- "Yêu cầu đặt hàng" --> p1(("1<br/>Nhận đơn"))
    p1 -- "Bản ghi đơn" --> d1[("D1 Đơn hàng")]
    d1 -- "Đơn cần thanh toán" --> p2(("2<br/>Xử lý thanh toán"))
    p2 -- "Yêu cầu thanh toán" --> cong[Cổng thanh toán]:::ext
    cong -- "Kết quả thanh toán" --> p2
    p2 -- "Biên nhận" --> kh
    classDef ext fill:#fff,stroke:#333,stroke-width:2px;
```

Quy ước: external entity = chữ nhật (class `ext`), process = hình tròn `(( ))` có số, data store = hình trụ `[( )]` có mã `D1`, mọi mũi tên mang **tên dữ liệu** (danh từ).

## Lỗi cú pháp hay gặp

| Triệu chứng | Nguyên nhân | Cách sửa |
|---|---|---|
| Cả flowchart hỏng | node tên/nhãn là `end` viết thường | `End` hoặc `["end"]` |
| Parse error ở nhãn | `( ) [ ] { } :` trong nhãn không có nháy | `id["Nhãn (có ngoặc)"]` |
| Sequence hỏng ở chữ "end" | `end` trong nội dung message/note | `(end)` |
| Class generic sai | dùng `<T>` | dùng `~T~`; không dấu phẩy trong generic |
| ER lỗi ở attribute | comment chứa `"`; tên có dấu cách | bỏ `"`; dùng `_` |
| Diagram trống trên GitHub | sai fence hoặc bản Mermaid của GitHub cũ hơn | đúng ` ```mermaid `, tránh cú pháp beta |
| Mũi tên ngược nghĩa | đọc nhầm hướng `A <\|-- B` | `A <\|-- B` = B kế thừa A |

## Render cục bộ

- Xem nhanh: dán vào https://mermaid.live. Lưu ý: dán nội dung nghiệp vụ nhạy cảm lên dịch vụ ngoài là gửi dữ liệu ra ngoài; với dự án nội bộ, ưu tiên xem cục bộ.
- Cục bộ: `npx -p @mermaid-js/mermaid-cli mmdc -i in.mmd -o out.svg` (cần Chromium qua Puppeteer, tải lần đầu).
- Chỉ kiểm tra cú pháp: `python scripts/check_diagrams.py <file-hoặc-thư-mục>`.
