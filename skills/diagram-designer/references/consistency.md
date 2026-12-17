# Thứ tự vẽ và đối chiếu chéo giữa các diagram

Một bộ diagram có giá trị khi các diagram **nói cùng một sự thật**. Mỗi diagram vẽ riêng lẻ có thể đúng mà cả bộ vẫn mâu thuẫn (actor một nơi gọi khác, bảng DB không có lớp tương ứng...). Dùng file này khi vẽ nhiều diagram cho một dự án hoặc khi thêm diagram vào bộ có sẵn.

## Thứ tự gợi ý theo giai đoạn

| Giai đoạn | Diagram | Mục tiêu |
|---|---|---|
| Yêu cầu | Use case → Activity (hoặc BPMN) cho use case chính → DFD context/Level 0 (hệ thống thông tin) | thống nhất phạm vi, vai trò, quy trình |
| Thiết kế | C4 Context + Container → Class (domain) → ERD → Sequence cho use case then chốt → State machine cho thực thể có vòng đời | chốt cấu trúc, dữ liệu, tương tác |
| Triển khai | Component (module + interface) → Deployment mỗi môi trường → Package → (C4 Component/Code khi cần) | chuẩn bị code và vận hành |

Không bắt buộc đủ bộ: dự án nhỏ chỉ cần use case + ERD + một vài sequence là đủ. Hỏi/đề xuất tập diagram phù hợp quy mô, đừng vẽ tất cả mặc định.

## Quy tắc đối chiếu (traceability)

Khi vẽ hoặc sửa một diagram, kiểm tra các cặp dưới đây và sửa hoặc ghi rõ khác biệt.

| Từ | Phải khớp với |
|---|---|
| Mỗi use case chính | ít nhất một activity hoặc sequence diagram mô tả nó (hoặc ghi "chưa có") |
| Actor trong use case | external entity (DFD), hệ thống/người ở C4 Context, pool BPMN, swimlane activity |
| Mỗi thông điệp trong sequence | một thao tác trên lớp nhận (class diagram) và một lời gọi thật trong code |
| Lifeline trong sequence | component/lớp ở class/component diagram, cùng tên |
| Mỗi thực thể ERD | một lớp domain (hoặc ghi rõ "bảng thuần lưu trữ"/value type) |
| Kho dữ liệu DFD | thực thể/bảng ERD |
| Process DFD | chức năng/use case, dịch vụ hoặc thao tác |
| Container C4 | node/artifact ở Deployment và component cấp cao |
| Interface cung cấp (component) | có ít nhất một nơi yêu cầu hoặc người dùng bên ngoài |
| Transition state machine | thao tác hoặc sự kiện trong class diagram / sequence diagram |
| Trạng thái trong state machine | giá trị enum/cột trạng thái ở class/ERD |
| Tên và thuật ngữ | cùng một glossary xuyên suốt (docs/requirements.md) |

## Cách thực hiện trong một phiên

1. Trước khi vẽ: đọc `docs/diagrams/README.md` (chỉ mục) và các diagram liên quan để lấy lại tên đã dùng.
2. Khi vẽ: dùng đúng tên actor/lớp/bảng đã có; tên mới phải được định nghĩa một lần ở nơi gốc (use case cho actor, class/ERD cho dữ liệu).
3. Sau khi vẽ: chạy bảng đối chiếu ở trên **chỉ với các diagram bị chạm tới**; liệt kê mâu thuẫn tìm thấy trong báo cáo cuối ("Sequence dùng `huyDon()` nhưng class `DonHang` chưa có thao tác này").
4. Khi mâu thuẫn xuất phát từ yêu cầu/code chứ không phải từ cách vẽ, **báo cho người dùng quyết định**; đừng im lặng sửa một diagram cho khớp rồi để diagram kia sai.
5. Khi code/yêu cầu thay đổi: cập nhật diagram liên quan trong cùng phiên và ghi ngày + lý do ở cuối file diagram.

## Mẫu `docs/diagrams/README.md` (chỉ mục)

```markdown
# Danh mục diagram

| # | Loại | Chủ đề | File | Mức/Phạm vi | Công cụ | Cập nhật |
|---|------|--------|------|-------------|---------|----------|
| 01 | Use case | Toàn hệ thống | 01-use-case-he-thong.md | MVP (F01-F08) | PlantUML | 2026-12-17 |
| 02 | ERD | Đơn hàng | 02-erd-don-hang.md | logical | Mermaid | 2026-12-17 |

## Thuật ngữ thống nhất
- Khách hàng (actor) ↔ `khach_hang` (bảng) ↔ `KhachHang` (lớp)

## Mâu thuẫn/câu hỏi còn mở
- (ghi ở đây các điểm lệch giữa diagram và yêu cầu/code chưa được người dùng quyết)
```
