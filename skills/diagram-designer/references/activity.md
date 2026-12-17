# Activity Diagram

Cú pháp code: `syntax-plantuml.md#activity-cú-pháp-mới` (khi cần swimlane, fork/join) hoặc `syntax-mermaid.md#activity` (luồng rẽ nhánh đơn giản, nhúng README).

## Mục đích và phạm vi

Activity diagram mô tả **một quy trình hoặc thuật toán dưới dạng dòng công việc**: bước nào, rẽ nhánh nào, song song ở đâu, ai làm. Nó trả lời "quy trình diễn ra thế nào và các trường hợp rẽ nhánh ra sao".

- Dùng cho: các bước của một use case có nhánh/vòng lặp; quy trình nghiệp vụ liên quan nhiều vai trò (swimlane); thuật toán/xử lý phức tạp của một chức năng; chỗ có song song.
- Không dùng cho: tương tác giữa các đối tượng theo thời gian (→ sequence); vòng đời của một thực thể (→ state machine); danh sách ai làm gì (→ use case); chỉ một dãy tuyến tính không rẽ nhánh (một danh sách đánh số rõ hơn).
- Quy trình nghiệp vụ liên tổ chức, người đọc là nghiệp vụ → cân nhắc BPMN (`dfd-bpmn.md`).
- Mức chi tiết: vài hành động chính; bước phức tạp tách thành activity con (call behavior), không nhét hết vào một sơ đồ.

## Ký hiệu

| Phần tử | Ký hiệu | Ý nghĩa |
|---|---|---|
| Initial node | chấm tròn đặc | điểm bắt đầu |
| Action | hình chữ nhật bo góc, động từ | một bước công việc |
| Control flow | mũi tên liền | chuyển điều khiển |
| Decision | hình thoi: 1 vào, ≥2 ra, mỗi nhánh có guard `[...]` | **chọn một** nhánh |
| Merge | hình thoi: ≥2 vào, 1 ra | hợp các nhánh **thay thế** |
| Fork | thanh dày: 1 vào, nhiều ra | tách thành các luồng **song song** (tất cả cùng chạy) |
| Join | thanh dày: nhiều vào, 1 ra | **đợi tất cả** luồng song song về đủ |
| Activity final | chấm tròn trong vòng tròn | kết thúc **toàn bộ** activity |
| Flow final | vòng tròn có dấu X | kết thúc **một nhánh**, các nhánh khác vẫn chạy |
| Swimlane/partition | dải dọc/ngang có tên | gom hành động theo người/hệ thống chịu trách nhiệm |
| Object node / pin | hình chữ nhật trên luồng | dữ liệu đi qua giữa các hành động (dùng khi dữ liệu quan trọng) |
| Send signal / Accept event | hình lệnh có tên sự kiện | gửi/chờ tín hiệu, timer, callback |

Phân biệt cốt lõi: **thoi = HOẶC** (chọn một), **thanh = VÀ** (chạy cả hai). Nhầm hai thứ này là lỗi phổ biến nhất.

## Quy tắc vẽ

1. Một initial node cho một điểm vào của quy trình (nhiều initial chỉ khi có các trigger độc lập thật sự).
2. Tên hành động: cụm động từ ngắn nêu kết quả ("Kiểm tra tồn kho", "Gửi email xác nhận"). Không dùng "Xử lý", "Handle".
3. Mọi hành động có ít nhất một luồng vào và một luồng ra (trừ khi dẫn thẳng tới final).
4. Mỗi nhánh của decision phải có guard, các guard **loại trừ nhau** và **phủ hết** các trường hợp (thêm `[else]`/"không" khi cần).
5. Hợp các nhánh thay thế bằng **merge** trước khi vào hành động tiếp theo; không nối trực tiếp hai nhánh vào một hành động (hành động chỉ chạy khi mọi luồng vào đã tới, nên điều đó gây kẹt).
6. **Join chỉ dùng cho luồng song song.** Đưa nhánh của decision vào join sẽ chờ mãi một luồng không bao giờ tới. Nếu decision nằm trong một nhánh song song, hãy hợp các lựa chọn của nó bằng merge trước khi vào join, hoặc cho nhánh lỗi kết thúc hẳn.
7. Mỗi fork có join tương ứng, hoặc mỗi nhánh con kết thúc bằng flow final.
8. Vòng lặp phải có nhánh thoát có guard. Vòng lặp vẽ bằng decision + mũi tên quay lại; trong PlantUML dùng `while`/`repeat`.
9. Activity final khi cả quy trình dừng (kể cả nhánh lỗi nghiêm trọng); flow final khi chỉ một nhánh song song dừng.
10. Swimlane chỉ dùng khi có bàn giao giữa các vai trò; giữ số làn nhỏ (≤ 4-5). Làn đặt tên theo actor/hệ thống, khớp với actor trong use case.
11. Không dùng fork/join để trang trí khi thực tế tuần tự. Chỉ song song khi yêu cầu nói rõ.
11b. **Tài nguyên đã giữ phải được nhả trên mọi đường kết thúc.** Nếu quy trình giữ chỗ/khóa/giao dịch/đặt trước (giữ chỗ 15 phút, khóa bản ghi, hold tiền), hãy duyệt từng nhánh kết thúc (thất bại, hủy, thoát, hết hạn) và vẽ hành động nhả ("Nhả chỗ giữ") hoặc ghi rõ cơ chế tự hết hạn. Một nhánh lỗi kết thúc mà tài nguyên vẫn bị giữ là lỗi thiết kế, và yêu cầu thường không nói tới nên phải tự hỏi.
12. Đừng mô tả cấu trúc dữ liệu hay đối tượng chi tiết ở đây; object node chỉ cho dữ liệu quan trọng với luồng.
13. Đặt tên activity theo use case hoặc quy trình mà nó mô tả.

## Cách suy ra từ yêu cầu / code

1. **Phạm vi:** chọn một use case/quy trình; đặt tên activity theo nó.
2. **Trigger và điểm vào:** ai/cái gì bắt đầu (người dùng, sự kiện, timer)?
3. **Liệt kê hành động theo thứ tự**, mỗi dòng một cụm động từ; xác định **ai làm** (→ swimlane).
4. **Tìm từ khóa rẽ nhánh:** "nếu", "khi", "trừ khi", "ngược lại", "tùy" → decision + guard; **hỏi ngay trường hợp còn lại**.
5. **Tìm vòng lặp:** "lặp lại", "cho đến khi", "với mỗi", "thử lại" → nhánh quay lại + điều kiện thoát.
6. **Tìm song song:** "đồng thời", "trong khi đó", "cả hai" → fork/join.
7. **Tìm lỗi/hủy/timeout:** với mỗi hành động có thể thất bại, hỏi "thất bại thì sao" và vẽ nhánh đó (thử lại, báo lỗi, kết thúc).
8. **Từ code:** mỗi `if/else` → decision; `for/while` → vòng lặp; `try/catch` → nhánh lỗi; gọi bất đồng bộ/`Promise.all` → fork/join; ném ngoại lệ chưa bắt → nhánh kết thúc.
9. Thêm final node đúng loại; rà checklist.

## Lỗi thường gặp

| Lỗi | Sửa |
|---|---|
| Dùng thoi khi muốn song song (hoặc ngược lại) | thoi = một trong, thanh = tất cả |
| Fork không có join | thêm join hoặc kết thúc từng nhánh bằng flow final |
| Nhánh decision đi vào join | merge các nhánh trước, hoặc tách decision ra khỏi nhánh song song |
| Nhánh decision nối thẳng vào hành động | thêm merge |
| Guard thiếu, chồng chéo hoặc không phủ hết | làm guard loại trừ nhau, thêm else |
| Nhánh decision không có nhãn | ghi guard cho mọi nhánh ra |
| Nhầm activity final và flow final | toàn bộ dừng → activity final; một nhánh dừng → flow final |
| Hành động là danh từ/mơ hồ ("Xử lý") | cụm động từ cụ thể |
| Hành động cụt (không có luồng ra) | nối tiếp hoặc nối tới final |
| Vòng lặp không có lối thoát | thêm guard thoát |
| Quá nhiều làn hoặc quá nhiều chi tiết | giảm, tách activity con |
| Bỏ qua đường lỗi/hủy mà yêu cầu có nhắc | thêm nhánh lỗi/hủy |

## Checklist

- [ ] Một initial node (hoặc nhiều có lý do)?
- [ ] Mọi hành động là cụm động từ và có luồng vào/ra?
- [ ] Mọi decision có guard loại trừ và phủ hết?
- [ ] Nhánh thay thế hợp lại bằng merge; không nhánh decision nào đi vào join?
- [ ] Mỗi fork có join (hoặc flow final cho từng nhánh)?
- [ ] Mọi vòng lặp có lối thoát?
- [ ] Final node đúng loại; có đường kết thúc cho mọi nhánh?
- [ ] Swimlane (nếu có) khớp với actor và chỉ dùng khi có bàn giao?
- [ ] Đường lỗi/hủy/timeout đã có chỗ yêu cầu nhắc tới?
- [ ] Mọi tài nguyên được giữ (chỗ, khóa, tiền) đều được nhả hoặc tự hết hạn trên mọi đường kết thúc?
- [ ] Cùng một mức chi tiết; bước phức tạp đã tách?
- [ ] Tên activity khớp với use case/quy trình nguồn?

## Ví dụ ngắn (Đặt hàng)

Làn: Khách hàng | Hệ thống | Cổng thanh toán. Xem giỏ → [có mã?] nhập mã (merge) → Kiểm tồn kho → [còn hàng?] không: báo hết hàng, **activity final**. Có: **fork** {Thu tiền (Cổng thanh toán) | Giữ hàng (Hệ thống)} → **join** → Gửi email xác nhận → final. Nhánh "thu tiền bị từ chối" kết thúc hẳn (activity final) thay vì đi vào join. Code: `syntax-plantuml.md#activity-cú-pháp-mới`.
