# Diagram kiến trúc: C4, Component, Deployment, Package, Object

Cú pháp code: C4/Component/Deployment → `syntax-plantuml.md` (ổn định, đúng chuẩn); Mermaid chỉ xấp xỉ (`syntax-mermaid.md#component--deployment-xấp-xỉ`, `#c4-thử-nghiệm`).

Mục lục: [Chọn loại](#chọn-loại) · [C4](#c4-model) · [Component](#uml-component) · [Deployment](#uml-deployment) · [Package](#uml-package) · [Object](#uml-object)

## Chọn loại

| Câu hỏi | Diagram | Người đọc |
|---|---|---|
| Hệ thống nằm đâu trong bức tranh lớn, ai dùng, nối với hệ thống nào? | C4 **Context** | mọi người, kể cả phi kỹ thuật |
| Gồm những ứng dụng/kho dữ liệu nào, dùng công nghệ gì, nói chuyện thế nào? | C4 **Container** (mặc định cho kiến trúc) | kỹ thuật |
| Một container bên trong gồm thành phần nào? | C4 **Component** (chỉ khi thêm giá trị) | dev, kiến trúc sư |
| Module nào cung cấp/yêu cầu interface nào (hợp đồng, plug-in)? | UML **Component** | dev, kiến trúc sư |
| Chạy ở đâu (server, container, mạng, cổng)? | UML **Deployment** / C4 Deployment | vận hành, DevOps |
| Các package/namespace/tầng phụ thuộc nhau thế nào? | UML **Package** | dev |
| Một snapshot dữ liệu cụ thể trông ra sao? | UML **Object** | minh họa/kiểm thử |

Đừng trộn: một diagram một mức trừu tượng. Mặc định cho dự án mới: C4 Context + Container; Deployment cho mỗi môi trường khi cần; Component chỉ cho container phức tạp.

## C4 model

Bốn mức phóng to dần: Context → Container → Component → Code. Ký pháp tự do nhưng **bắt buộc có tiêu đề và legend**.

### Quy tắc (theo c4model.com)

1. **Tiêu đề** nêu loại và phạm vi ("Container diagram cho Cửa hàng online"). **Legend/key** giải thích hình, màu, kiểu đường, đầu mũi tên.
2. Mỗi phần tử có **loại** (Person / Software System / Container / Component), **tên**, **mô tả ngắn trách nhiệm**; Container và Component có **công nghệ** (`React SPA`, `Spring Boot`).
3. Mỗi đường là quan hệ **một chiều** và **có nhãn cụ thể** theo chiều và mục đích ("Đọc đơn hàng từ", "Gửi email qua"). Tránh nhãn mơ hồ "Dùng". Giữa container, ghi **giao thức/công nghệ** (`JSON/HTTPS`, `SQL/TCP`). Hai chiều → hai đường.
4. **Context:** chỉ người và hệ thống; không công nghệ. **Container:** thể hiện công nghệ và cách giao tiếp; **không** đưa chi tiết triển khai (server, cluster) — việc của Deployment. **Component/Code:** chỉ khi thêm giá trị; Code nên sinh từ IDE.
5. Container = ứng dụng hoặc kho dữ liệu có thể chạy/triển khai riêng (web app, API, DB, message broker, job), **không** phải Docker container hay class.
6. Màu nhất quán, đọc được khi in đen trắng; viết tắt phải giải thích.

### Cách suy ra

1. **Context:** liệt kê người dùng (actor trong use case) và hệ thống ngoài (tích hợp trong code, webhook, SMTP...). Vẽ hệ thống là một hộp.
2. **Container:** từ cấu trúc repo/đơn vị build (`apps/`, `services/`), Dockerfile/compose, cấu hình DB/queue/cache. Mỗi cái chạy riêng = một container. Ghi công nghệ + giao thức từ code/config.
3. **Component (tùy chọn):** từ module/package chính trong một container (controller, service, repository, adapter).
4. Rà checklist C4.

### Lỗi thường gặp

| Lỗi | Sửa |
|---|---|
| Vẽ cả bốn mức cho mọi hệ thống | Context + Container là đủ trừ khi mức khác thêm giá trị |
| Công nghệ trong Context | chỉ người/hệ thống |
| Server/cluster trong Container | chuyển sang Deployment theo môi trường |
| Nhãn "Uses" mơ hồ, mũi tên hai chiều | nhãn cụ thể, tách hai đường một chiều |
| Container thiếu công nghệ; thiếu tiêu đề/legend | bổ sung |
| Component bị vẽ như class | component = nhóm chức năng; class thuộc mức Code |

### Checklist C4

- [ ] Tiêu đề (loại + phạm vi) và legend?
- [ ] Mọi phần tử có loại, mô tả, (container/component) công nghệ?
- [ ] Mọi đường một chiều, nhãn cụ thể; giữa container có giao thức?
- [ ] Không công nghệ ở Context; không chi tiết triển khai ở Container?
- [ ] Component/Code chỉ có khi thêm giá trị?

## UML Component

Cho thấy **module, interface cung cấp/yêu cầu và cách nối**. Không dùng cho topology chạy thật (→ Deployment), thứ tự thông điệp (→ Sequence), chi tiết lớp (→ Class).

| Phần tử | Ký hiệu | Nghĩa |
|---|---|---|
| Component | hộp `<<component>>` | đơn vị module có thể thay thế |
| Provided interface | "lollipop" (hình que kẹo) | interface component **cung cấp** |
| Required interface | "socket" (nửa vòng) | interface component **cần** |
| Assembly connector | lollipop khớp socket | nối **required → provided** |
| Port | ô vuông nhỏ trên biên | điểm tương tác có kiểu |
| Delegation connector | từ port ở biên vào phần tử bên trong | chuyển tiếp interface ra ngoài vào thành phần trong |
| Dependency | mũi tên đứt `<<use>>` | phụ thuộc chung khi chưa có interface |
| Artifact | `<<artifact>>` | tệp triển khai hiện thực component |

Quy tắc: component là module có thể triển khai/gắn kết (không phải lớp); **đặt tên mọi interface**; assembly đi từ required tới provided; delegation chỉ qua biên component, không nối hai component ngang hàng; hệ thống ngoài vẽ là **stub có nhãn**; không trộn node triển khai hay thông điệp tuần tự; mỗi quan hệ phụ thuộc là cái có thật, không vẽ từng phương thức. **Xung đột nguồn:** vài công cụ (draw.io) vẽ ngược lollipop/socket; skill dùng quy ước UML (lollipop = cung cấp, socket = yêu cầu) và luôn thêm legend.

Cách suy ra: module = thư mục/dự án build riêng; interface cung cấp = API công khai, controller, hàm export; interface yêu cầu = thứ module import/gọi (HTTP client, service được inject); ghép required → provided giữa các module; phần không ghép được là hệ thống ngoài.

Lỗi: vẽ lớp thành component · đảo socket/lollipop · lộ lớp nội bộ · trộn node triển khai · interface không tên · mũi tên không qua interface · delegation giữa component ngang hàng · không legend.

## UML Deployment

Cho thấy **topology chạy**: node, artifact trên node, đường truyền thông. Một diagram **một môi trường** (production, staging).

| Phần tử | Ký hiệu | Nghĩa |
|---|---|---|
| Node | hộp 3D | tài nguyên tính toán lúc chạy |
| Device | `<<device>>` | phần cứng (máy chủ, điện thoại) |
| Execution environment | `<<executionEnvironment>>` | phần mềm chạy mã khác (JVM, Node.js, container runtime, DB engine) |
| Artifact | `<<artifact>>` | tệp triển khai (`.jar`, image, bundle, script migration) |
| Communication path | đường liền | nối node; ghi **giao thức + cổng** |
| Deploy / manifest | `<<deploy>>` / `<<manifest>>` | triển khai artifact lên node / artifact hiện thực phần tử mô hình |

Quy tắc: đặt tên node theo vai trò + công nghệ (`App Server x2 - Node.js 20`); artifact nằm **trong** node chạy nó; nhãn mọi đường truyền; ghi số lượng khi là cụm; dịch vụ ngoài vẽ là node/stub **không sở hữu**; tuyệt đối **không** ghi bí mật (mật khẩu, khóa) vào tên/thuộc tính.

Cách suy ra: đọc Dockerfile, docker-compose, manifest Kubernetes, Terraform, CI/CD; mỗi host/VM/dịch vụ quản lý = node; runtime chứa mã = execution environment lồng trong node; output build = artifact; liên kết mạng (LB → app → DB) = communication path.

Lỗi: module logic vẽ thành node · artifact không nằm trong node · đường không giao thức · trộn môi trường · container thiếu host · nhầm device với execution environment · lộ bí mật.

## UML Package

Gom phần tử thành namespace và cho thấy **phụ thuộc giữa package** (phân tầng, module hóa). Phụ thuộc `<<import>>` (mặc định khi không nhãn), `<<access>>`; tránh `<<merge>>` (UML 2.5.1 không còn dùng). Quy tắc: package = namespace/module khớp thư mục code; phụ thuộc theo hướng tầng (UI → Application → Domain ← Infrastructure); **chỉ ra và gỡ phụ thuộc vòng**; không vẽ lớp thành package.

## UML Object

Snapshot **instance và liên kết tại một thời điểm**, dùng để minh họa class diagram hoặc kiểm tra bất biến. Ký hiệu: `tên : Lớp` (thường gạch chân), slot `thuộc_tính = giá_trị`, liên kết là instance của association. Quy tắc: object phải khớp lớp (tên thuộc tính, kiểu), liên kết phải khớp association; ghi rõ kịch bản (ghi chú). Không dùng làm thiết kế chung.
