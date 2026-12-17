# Sequence Diagram

Cú pháp code: `syntax-mermaid.md#sequence` (nhúng README/GitHub) hoặc `syntax-plantuml.md#sequence`.

Nhãn quy ước: **[chuẩn UML]** là ký hiệu theo UML 2.x; **[quy ước]** là phong cách thực hành tốt, đội có quy ước riêng thì theo đội.

## Mục đích và phạm vi

Sequence diagram cho thấy **các thành phần trao đổi thông điệp theo thứ tự thời gian trong MỘT kịch bản**. Trả lời "ai gọi ai, theo thứ tự nào, trả về gì".

- Dùng cho: luồng của một use case (đường chính, hoặc một đường lỗi), luồng xuyên các tầng của một API, giao thức/handshake (đăng nhập, callback thanh toán, thử lại), tích hợp hệ thống ngoài.
- Không dùng cho: vòng đời nhiều sự kiện của một đối tượng (→ state), quy trình nhiều nhánh nhiều vai trò (→ activity), cấu trúc tĩnh (→ class), liệt kê mọi phương thức.
- **[quy ước] Một diagram một kịch bản.** Biến thể ngắn dùng `alt`/`opt`; các kịch bản khác nhau thì tách diagram và nối bằng `ref`.

## Ký hiệu

| Phần tử | Ký hiệu | Ý nghĩa |
|---|---|---|
| Lifeline | hộp `tên : Kiểu` + đường đứt dọc | một thành phần/đối tượng tham gia |
| Actor | người que (cột ngoài cùng bên trái) | người/hệ thống ngoài khởi tạo |
| Boundary / Control / Entity | stereotype `<<boundary>>` (UI, API biên), `<<control>>` (điều phối), `<<entity>>` (dữ liệu) | **[quy ước]** theo phân tích robustness, không phải lõi UML |
| Activation | hình chữ nhật mảnh trên lifeline | khoảng đối tượng đang xử lý một thông điệp |
| Gọi đồng bộ | nét liền, đầu mũi tên **đặc** | bên gọi chờ kết quả **[chuẩn UML]** |
| Bất đồng bộ | nét liền, đầu mũi tên **mở** | bên gọi không chờ (queue, event) |
| Trả về | nét **đứt**, đầu mở | giá trị trả về cho bên gọi |
| Create | mũi tên tới đầu hộp lifeline (hộp xuất hiện thấp xuống), nhãn `«create»` | tạo đối tượng. UML gốc vẽ nét đứt; nhiều công cụ vẽ nét liền, đều chấp nhận được |
| Destroy | dấu X cuối lifeline | hủy đối tượng |
| Self-message | mũi tên quay về chính lifeline, kích hoạt lồng | tự gọi |
| Found / Lost | thông điệp bắt đầu từ chấm đặc / kết thúc ở chấm đặc | không rõ người gửi / không tới người nhận |
| Combined fragment | khung có nhãn toán tử ở góc, các operand ngăn bằng nét đứt, guard `[...]` | rẽ nhánh/lặp/song song |
| `ref` | khung `ref` tên diagram khác | tham chiếu tương tác con |

Toán tử fragment: `alt` (if/else; operand `[else]` cuối) · `opt` (if không else) · `loop(min,max)` hoặc `loop [guard]` (`*` = vô hạn) · `par` (song song) · `break` (thoát) · `critical` (vùng găng) · `neg`/`assert`/`ignore`/`consider`/`strict`/`seq` (hiếm dùng) · `ref`.

## Quy tắc vẽ

1. **[quy ước]** Tiêu đề nêu use case và đường: "Đăng nhập - thành công", "Đăng nhập - sai mật khẩu".
2. Thứ tự lifeline trái → phải theo lần tham gia đầu tiên; **kẻ khởi tạo ở ngoài cùng bên trái**. Thời gian chạy từ trên xuống; khoảng cách dọc chỉ thể hiện thứ tự, không phải thời lượng.
3. Tên thông điệp là **thao tác của bên nhận** kèm tham số: `findByEmail(email)`, `charge(orderId, amount)` — khớp tên phương thức trong code/class diagram. Không dùng "xử lý dữ liệu".
4. Mọi thông điệp đồng bộ cần có activation trên bên nhận. Trả về chỉ vẽ khi bên gọi dùng giá trị đó hoặc để rõ nghĩa; ghi giá trị/kiểu trả về (`user`, `token`).
5. Điều kiện không được viết chữ cạnh mũi tên; dùng `alt`/`opt` với guard, `alt` kết thúc `[else]`. Lặp dùng `loop`, không vẽ mũi tên quay ngược.
6. Gọi qua queue/event/webhook vẽ **bất đồng bộ** (đầu mở) và ghi tên queue/topic. Khi code `await queue.publish(...)` thì *việc đẩy lên broker* được chờ, nhưng *việc xử lý ở bên nhận* thì không: vẽ publish là thông điệp bất đồng bộ tới queue và không vẽ bên nhận nếu nó không có trong phạm vi. Nếu comment trong code nói "không chờ" mà code lại `await`, đó là chỗ lệch cần ghi vào báo cáo (lỗi publish sẽ làm request thất bại dù dữ liệu đã lưu), đừng lặng lẽ chọn một bên.
7. **[quy ước]** Web app theo tầng: Actor → UI (boundary) → Controller → Service → Repository → Database; gọi đi xuống, trả về đi lên. UI không gọi thẳng DB. Nếu **code thật** làm vậy, đó là phát hiện cần báo, không phải thứ để "vẽ cho đẹp".
8. **[quy ước]** Giữ ≤ 7 lifeline (tối đa ~10) và fragment lồng ≤ 2 cấp; vượt thì tách bằng `ref`.
9. Mỗi lifeline phải có ít nhất một thông điệp; lifeline không dùng thì bỏ.
10. Đối tượng được tạo giữa chừng cần thông điệp create; đối tượng bị hủy cần destroy do một thông điệp gây ra.
11. Tên lifeline khớp với thành phần ở class/component diagram (`tên : Kiểu`).
12. Không vẽ các hàm trợ giúp nội bộ trừ khi chúng quyết định kết quả kịch bản (khi đó dùng self-message).

## Cách suy ra từ use case / code

1. **Chọn kịch bản:** đường chính trước; mỗi luồng thay thế (A1, A2...) là diagram riêng hoặc `alt` nếu ngắn.
2. **Khởi tạo:** actor/sự kiện kích hoạt là lifeline ngoài cùng bên trái.
3. **Từ code:** bắt đầu ở điểm vào (controller action, message handler); theo từng lời gọi theo thứ tự; mỗi lời gọi sang lớp/dịch vụ khác là một thông điệp; `if` → `alt`/`opt`; vòng lặp → `loop`; `try/catch` có hành vi riêng → operand của `alt` hoặc `break`; `await Promise.all`/thread → `par`; publish/emit → bất đồng bộ. Dừng ở biên DB/hệ thống ngoài trừ khi chính nó là trọng tâm.
4. **Từ yêu cầu (chưa có code):** dùng các tầng của kiến trúc đã chốt (`docs/architecture.md`); đặt tên thao tác theo ngôn ngữ nghiệp vụ và đánh dấu "(đề xuất)" để được đối chiếu sau.
5. Thêm trả về, activation, fragment; rà checklist; đối chiếu thao tác với class diagram.

## Lỗi thường gặp

| Lỗi | Sửa |
|---|---|
| Nhiều kịch bản trong một diagram | tách; dùng `ref` |
| Tên thông điệp mơ hồ (`process()`) | dùng thao tác cụ thể của bên nhận |
| Trả về vẽ nét liền hoặc thiếu | nét đứt, đầu mở; chỉ bỏ khi không quan trọng |
| Dùng đồng bộ cho queue/event | đầu mở + tên queue |
| Thiếu activation | thêm khoảng xử lý trên bên nhận |
| Điều kiện viết chữ cạnh mũi tên | `alt`/`opt` với guard và `[else]` |
| Actor bên phải, thứ tự lifeline lộn xộn | actor ngoài cùng trái, theo thứ tự tham gia |
| > 10 lifeline | tách bằng `ref` |
| UI gọi thẳng DB (không có trong code) | vẽ đúng các tầng |
| Nhầm `loop` với `alt` | loop lặp một operand; alt chọn một operand |
| Khoảng cách dọc "ám chỉ" thời gian dài | dùng ràng buộc thời lượng nếu thật sự cần |
| Dùng sequence cho quy trình nhiều nhánh | dùng activity; sequence cho một đường |
| Lifeline xuất hiện giữa chừng không có create | thêm create hoặc cho tồn tại từ đầu |

## Checklist

- [ ] Tiêu đề nói rõ kịch bản; đúng một kịch bản?
- [ ] Kẻ khởi tạo ngoài cùng trái; mọi lifeline `tên : Kiểu` và có thông điệp?
- [ ] Mọi thông điệp là thao tác/sự kiện thật (khớp code hoặc class diagram)?
- [ ] Đồng bộ (đầu đặc), bất đồng bộ (đầu mở), trả về (nét đứt) đúng chỗ?
- [ ] Mọi đường điều kiện/lặp dùng `alt`/`opt`/`loop` có guard; `alt` có `[else]` khi cần?
- [ ] ≤ ~10 lifeline, fragment lồng ≤ 2?
- [ ] Tầng được tôn trọng (hoặc ghi rõ nơi code vi phạm)?
- [ ] Đường lỗi quan trọng (từ chối, hết hạn, thất bại thanh toán) có mặt hoặc có diagram riêng?
- [ ] Tên lifeline khớp component/class?

## Ví dụ ngắn (Đăng nhập)

Lifeline: `:Người dùng` → `:LoginPage <<boundary>>` → `:AuthController <<control>>` → `:AuthService` → `:UserRepository` → `:Database`. Thông điệp: `submit(email, pw)` → `login(email, pw)` → `authenticate(email, pw)` → `findByEmail(email)` → SQL; trả `user`; tự gọi `verifyPassword(pw, hash)`; `alt [khớp]` trả `token` … `[khóa]` trả `AccountLocked` … `[else]` trả `AuthFailed`. Code: `syntax-mermaid.md#sequence`.
