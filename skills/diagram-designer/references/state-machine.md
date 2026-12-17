# State Machine Diagram

Cú pháp code: `syntax-mermaid.md#state` hoặc `syntax-plantuml.md#state` (có history state, đầy đủ hơn).

## Mục đích và phạm vi

State machine mô tả **hành vi của MỘT thực thể/thành phần theo các trạng thái** và các sự kiện làm nó chuyển trạng thái. Trả lời: "đối tượng này có những trạng thái nào, sự kiện nào hợp lệ ở mỗi trạng thái, và chuyển sang đâu".

- Dùng khi: thực thể có vòng đời (Đơn hàng: chờ thanh toán → đã thanh toán → đang giao → đã nhận/hủy); cùng một sự kiện xử lý khác nhau tùy trạng thái (hủy được khi chưa giao, không khi đã giao); component/giao thức có các chế độ (Idle, Connecting, Connected, Error); có timer/timeout đổi trạng thái.
- Không dùng khi: chỉ có cờ boolean hoặc phép tính thuần; mô tả chuỗi lời gọi giữa nhiều đối tượng (→ sequence); quy trình nhiều vai trò (→ activity).
- **Một diagram một thực thể.** Đừng trộn hai thực thể.

## Ký hiệu

| Phần tử | Ký hiệu | Ý nghĩa |
|---|---|---|
| Initial | chấm đặc, đúng một transition ra, không trigger/guard | trạng thái bắt đầu mặc định (một cái mỗi region) |
| State | hình chữ nhật bo góc | điều kiện kéo dài của đối tượng |
| Final | chấm tròn trong vòng tròn | vòng đời kết thúc |
| Transition | mũi tên có nhãn `trigger [guard] / effect` | chuyển trạng thái khi sự kiện xảy ra và guard đúng |
| `entry / ...`, `exit / ...`, `do / ...` | ngăn trong state | hành động khi vào / khi ra / hoạt động liên tục khi ở trong |
| Internal transition | dòng `sự_kiện [guard] / effect` trong state | **không** chạy exit/entry |
| Self transition | mũi tên từ state về chính nó | **có** chạy exit rồi entry lại |
| Composite state | state chứa state con | gom vòng đời con |
| Orthogonal regions | composite có ≥2 vùng ngăn bằng nét đứt | các vòng đời **độc lập, song song** |
| Choice | thoi nhỏ | rẽ nhánh **động** (guard đánh giá lúc tới đó); cần `[else]` |
| Junction | chấm đặc nhỏ | rẽ/hợp **tĩnh** |
| Fork / Join | thanh dày | tách/hợp vào các vùng song song; **không** guard/trigger trên các đoạn ra của fork, vào của join |
| History `H` / `H*` | vòng `H` / `H*` | khôi phục trạng thái con gần nhất (nông) / toàn bộ cấu hình (sâu) |
| Terminate | dấu X | dừng hẳn máy trạng thái |

Thứ tự khi một transition chạy: **exit** của state nguồn → **effect** của transition → **entry** của state đích. Guard sai thì sự kiện bị bỏ qua tại transition đó (không chạy gì).

## Quy tắc vẽ

1. Tên state là **danh từ/tính từ chỉ điều kiện** (`ChoThanhToan`, `DaGiao`, `DangKetNoi`), không phải động từ.
2. Nhãn transition là **sự kiện/thao tác** khớp tên phương thức/sự kiện trong code: `thanhToan(soTien)`, `huy()`, `after(30 phút)`.
3. Dạng nhãn: `trigger [guard] / effect`; trigger có thể bỏ nếu là transition hoàn thành (completion). Guard là biểu thức boolean **không side-effect**. Effect ngắn; việc lặp lại ở nhiều transition vào cùng state → chuyển thành `entry /` của state.
4. Mỗi state phải **tới được** từ initial. Mỗi state không phải final phải có transition ra (hoặc ghi rõ là cuối). Không có state "chết".
5. **Tất định:** với một state và một sự kiện, tối đa một transition được phép. Các guard cạnh tranh phải loại trừ nhau.
6. Sự kiện không được vẽ ở một state tức là **bị bỏ qua/từ chối**: ghi điều này bằng bảng state/sự kiện hoặc ghi chú ("huy() bị từ chối khi đang giao"). Đừng vẽ transition cho mọi sự kiện chỉ cho đầy.
7. Choice phải có `[else]` hoặc guard phủ hết; junction tối đa một `[else]`.
8. Composite khi một state có vòng đời con ≥ ~4 state; orthogonal chỉ cho vòng đời thật sự độc lập (trạng thái thanh toán và trạng thái giao hàng).
9. History chỉ khi yêu cầu nói "tiếp tục từ chỗ dừng".
10. Final chỉ nơi thực thể thật sự kết thúc; vòng đời tuần hoàn không có final.
11. **[quy ước]** ≤ ~10-12 state ở cấp cao nhất; vượt thì gom bằng composite.
12. Mọi state, sự kiện phải truy được về yêu cầu, enum/trường trạng thái trong code, thao tác, timer, hoặc thông điệp ngoài.

## Cách suy ra từ yêu cầu / code

1. **Thực thể:** chọn một (Đơn hàng, Phiếu, Phiên đăng nhập...).
2. **State:** từ yêu cầu ("đang chờ duyệt", "đã đóng") hoặc từ code: `enum Status`, cột `status`, các cờ kết hợp thành trạng thái. Hỏi: "điều kiện nào làm đối tượng xử lý khác đi?" Giá trị dữ liệu thuần (số lần thử) không phải state.
3. **Initial/final:** trạng thái khi tạo; các kết cục cuối.
4. **Sự kiện:** thao tác người dùng, thông điệp, kết quả hệ thống ngoài, timer.
5. **Bảng state × sự kiện:** hàng = state, cột = sự kiện, ô = state đích hoặc "bỏ qua/lỗi". Bước này lộ ra transition thiếu, chồng chéo và state chết.
6. **Từ code:** tìm mọi chỗ gán trạng thái → mỗi chỗ là một transition: phương thức gán = trigger, `if` bao quanh = guard, side-effect trong phương thức = effect.
7. Thêm guard, effect, entry/exit/do; gom composite/orthogonal; rà checklist.

## Lỗi thường gặp

| Lỗi | Sửa |
|---|---|
| Mỗi giá trị dữ liệu thành một state (`isActive`, `retryCount`) | state chỉ là điều kiện đổi hành vi |
| Thiếu initial | thêm chấm đặc → state đầu |
| Nhãn transition không có sự kiện | thêm trigger hoặc coi là completion có chủ đích |
| Guard có side-effect/logic dài | guard thuần boolean; đưa việc làm vào effect |
| Transition không tất định (guard chồng nhau) | làm guard loại trừ |
| Choice thiếu `[else]` | thêm else |
| Nhầm choice (thoi) và junction (chấm) | thoi = động, chấm = tĩnh |
| State chết / state không tới được | thêm transition hoặc xóa/ghi final |
| Dùng state machine cho chuỗi lời gọi | dùng sequence |
| Entry/exit lặp trên mọi transition vào | gom vào `entry /` của state |
| Internal transition vẽ thành self transition (hoặc ngược) | nhớ: self chạy exit+entry, internal thì không |
| Guard trên fork/join | bỏ; đặt choice trước fork |
| History không có yêu cầu | bỏ |
| Sự kiện không có trong yêu cầu/code | truy nguồn hoặc xóa |

## Checklist

- [ ] Một thực thể; tiêu đề nêu rõ?
- [ ] Đúng một initial mỗi region, một transition ra, không guard?
- [ ] Mọi state tới được từ initial; mọi state không-final có transition ra?
- [ ] Mọi nhãn dạng `trigger [guard] / effect`; guard thuần?
- [ ] Với mỗi (state, sự kiện) tối đa một transition bật?
- [ ] Choice có else; fork/join không guard?
- [ ] Hành động chung dùng entry/exit/do?
- [ ] Sự kiện bị bỏ qua đã được ghi chú/bảng?
- [ ] Mọi state và sự kiện truy được về yêu cầu hoặc code?
- [ ] ≤ ~12 state ở cấp cao nhất, composite/orthogonal dùng đúng chỗ?

## Ví dụ ngắn (Đơn hàng)

State: `ChoThanhToan` → `DaThanhToan` → `DangGiao` → `DaNhan` (final); `DaHuy` (final). Transition: `thanhToan(soTien) [soTien == tong] / ghiNhanThanhToan()`; `huy()` từ `ChoThanhToan`; `huy() [chưa giao] / hoanTien()` từ `DaThanhToan`; `giaoHang() / taoVanDon()`; `xacNhanNhan()`. `DaThanhToan: entry / guiMailXacNhan()`. `huy()` khi đang giao: **không vẽ**, ghi chú "bị từ chối". Code: `syntax-plantuml.md#state`.
