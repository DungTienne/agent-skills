# Use Case Diagram

Mục lục: Mục đích · Ký hiệu · Quy tắc vẽ · Cách suy ra từ yêu cầu · Lỗi thường gặp · Checklist · Ví dụ. Cú pháp code: `syntax-plantuml.md#use-case` (ưu tiên) hoặc `syntax-mermaid.md#use-case-xấp-xỉ`.

## Mục đích và phạm vi

Use case diagram trả lời **"ai dùng hệ thống để đạt mục tiêu gì, và ranh giới hệ thống ở đâu"**. Nó là mục lục của yêu cầu chức năng, không phải bản đặc tả.

- Dùng ở đầu phân tích, để thống nhất phạm vi với khách hàng/stakeholder.
- Không dùng để thể hiện **thứ tự bước** hay rẽ nhánh (→ activity/sequence), cấu trúc dữ liệu (→ class/ERD), kiến trúc nội bộ (→ component), quy tắc nghiệp vụ hay yêu cầu phi chức năng (ghi ở tài liệu yêu cầu, link tới use case).
- Mức trừu tượng: mục tiêu của người dùng ("Đặt hàng"), không phải thao tác giao diện ("Bấm nút Lưu") hay bước nội bộ ("Ghi DB"). Khoảng ≤ 20 use case trên một diagram là heuristic của Visual Paradigm; vượt thì tách theo actor/phân hệ.

## Ký hiệu

| Phần tử | Ký hiệu | Ý nghĩa |
|---|---|---|
| Actor | **người que** cho actor là người; actor là hệ thống/thiết bị có thể vẽ người que hoặc hộp `«actor»`/`«system»`, nhưng phải nhất quán cả bộ | **vai trò** của người/hệ thống ngoài/thiết bị/đồng hồ tương tác với hệ thống. Nằm **ngoài** ranh giới |
| Use case | hình elip, tên là cụm động từ | một mục tiêu có giá trị với actor |
| System boundary | hình chữ nhật có tên hệ thống | phạm vi hệ thống; use case nằm trong |
| Association | đường liền, không mũi tên | actor tham gia use case |
| `<<include>>` | mũi tên đứt, đầu mở, **trỏ vào use case được include** | use case gốc **luôn** gọi hành vi chung này |
| `<<extend>>` | mũi tên đứt, đầu mở, **trỏ vào use case gốc** | hành vi tùy chọn, chỉ xảy ra khi có điều kiện (extension point) |
| Generalization | đường liền, tam giác rỗng ở phía **cha** | use case con là một cách cụ thể để đạt mục tiêu của cha; hoặc actor con kế thừa actor cha |

Mẹo nhớ hướng: mũi tên trỏ vào use case **được gọi** (include) hoặc **được bổ sung** (extend). Luôn kiểm tra lại nhãn `<<include>>`/`<<extend>>` vì đây là chỗ bị vẽ ngược nhiều nhất.

## Quy tắc vẽ

1. Actor đặt tên theo **vai trò** ("Khách hàng", "Nhân viên kho", "Cổng thanh toán", "Bộ lập lịch"), không đặt tên người hay chức danh. Một người có nhiều vai trò thì thành nhiều actor.
2. Actor không phải người (hệ thống ngoài, thiết bị, thời gian) vẫn là actor hợp lệ. Use case do "thời gian" kích hoạt (báo cáo tự động) gắn với actor "Bộ lập lịch".
3. Use case = **cụm động từ + danh từ** ("Đặt hàng", "Hủy đơn"). Không dùng danh từ trơn ("Đơn hàng") hay tên hàm ("validateInput").
4. Mỗi use case cấp cao phải có actor hoặc sự kiện kích hoạt; mỗi actor nối ít nhất một use case.
5. Quan hệ giữa các use case chỉ gồm include / extend / generalization. **Không** vẽ mũi tên thể hiện thứ tự bước giữa các use case.
6. `include` chỉ cho phần chung **luôn** xảy ra, và có nghĩa độc lập (đăng nhập, xác thực). `extend` chỉ cho phần **tùy chọn có điều kiện**; ghi điều kiện bằng ghi chú.
7. Không vòng lặp include/extend/generalization; một use case không include/extend chính nó.
7b. **Việc hệ thống tự làm cho xong một mục tiêu không phải use case**: gửi SMS/email thông báo, gợi ý khung giờ gần nhất, kiểm tra hợp lệ, ghi log, tính toán. Đó là bước nội bộ của use case cha; ghi vào mô tả use case hoặc activity diagram, và nối hệ thống ngoài (Cổng SMS) vào chính use case cha. Chỉ giữ thành use case khi có một actor *chủ động muốn* nó (ví dụ "Nhắc lịch khám" do Bộ lập lịch kích hoạt vì chủ phòng khám cần điều đó, hoặc "Xem lịch sử thông báo"). Thử nhanh: hỏi "actor nào sẽ nói 'tôi cần cái này' ?" và "nó có đứng độc lập có giá trị không?"; nếu không thì không phải use case.
8. Actor không nối trực tiếp với actor, ngoại trừ generalization giữa actor.
9. Dùng quan điểm thực dụng: Fowler khuyên hạn chế `extend`; nhiều đội chỉ dùng association + include. Nếu dùng extend thì phải rõ điều kiện.
10. Mỗi use case quan trọng nên có mô tả văn bản (tiền điều kiện, luồng chính, luồng thay thế) hoặc activity/sequence diagram đi kèm.

## Cách suy ra từ yêu cầu / code

1. **Phạm vi:** hệ thống nào đang vẽ? Cái gì do dự án xây (trong ranh giới) và cái gì là hệ thống ngoài (actor)?
2. **Actor:** quét danh từ "người/hệ thống" trong yêu cầu, user story, phân quyền (role/permission trong code), tích hợp bên ngoài (HTTP client, webhook, queue), job định kỳ (cron). Gộp từ đồng nghĩa; gom theo vai trò.
3. **Mục tiêu:** với mỗi actor, liệt kê "họ muốn đạt được gì". Từ code: mỗi nhóm endpoint/màn hình có ý nghĩa nghiệp vụ trọn vẹn là một ứng viên (đừng đếm từng endpoint CRUD; gom thành "Quản lý sản phẩm" trừ khi nghiệp vụ khác nhau rõ).
4. **Kiểm tra mức chi tiết:** quá nhỏ (một cú click, một bước nội bộ) thì gộp lên; quá lớn (nhiều mục tiêu độc lập) thì tách.
5. **Vẽ association**, rồi tìm phần dùng chung → `include`; phần tùy chọn có điều kiện → `extend`; các cách khác nhau đạt cùng mục tiêu → generalization.
6. **Hỏi lại** khi mơ hồ: Ai kích hoạt? Bước này luôn xảy ra hay chỉ đôi khi? Đây là mục tiêu riêng hay bước nội bộ? Có nằm trong phạm vi bản phát hành này không?

## Lỗi thường gặp

| Lỗi | Sửa |
|---|---|
| Actor là tên người/chức danh | đổi thành vai trò, gộp trùng |
| Use case là hàm/bước nội bộ ("Validate", "Insert row", "Gửi SMS thông báo", "Gợi ý khung giờ") | nâng lên mục tiêu của người dùng, hoặc bỏ và ghi vào use case cha / activity diagram |
| Use case đặt tên danh từ | đổi thành cụm động từ |
| Mũi tên include/extend ngược | include → trỏ vào cái được include; extend → trỏ vào use case gốc |
| Dùng include cho việc tùy chọn / extend cho việc luôn xảy ra | đổi lại theo "luôn" vs "tùy điều kiện" |
| Mũi tên giữa use case thể hiện thứ tự | xóa; dùng activity diagram |
| Actor nằm trong ranh giới / actor nối actor | đưa actor ra ngoài; xóa liên kết |
| Nhét quy tắc nghiệp vụ, NFR vào tên/ghi chú | chuyển sang tài liệu yêu cầu |
| Vòng lặp include/extend | phá vòng |
| Quá nhiều use case (> ~20) | tách theo actor/phân hệ hoặc nâng mức trừu tượng |
| Thiếu ranh giới hệ thống | vẽ ranh giới (hoặc ghi chú rõ là không có) |

## Checklist

- [ ] Có ranh giới hệ thống có tên; mọi actor nằm ngoài?
- [ ] Mọi actor là vai trò (không phải tên người/chức danh) và nối ít nhất một use case?
- [ ] Mọi use case là cụm động từ ở cùng một mức trừu tượng, và là mục tiêu một actor muốn (không có "Gửi SMS", "Gợi ý...", "Kiểm tra..." đứng riêng)?
- [ ] Mọi use case cấp cao có actor/sự kiện kích hoạt?
- [ ] include trỏ vào use case được include; extend trỏ vào use case gốc; điều kiện extend được ghi?
- [ ] Generalization có tam giác rỗng ở phía cha?
- [ ] Không có mũi tên chỉ thứ tự, không có vòng lặp quan hệ?
- [ ] Không chứa quy tắc nghiệp vụ/NFR/chi tiết giao diện?
- [ ] Số use case đủ đọc (≈ 20 hoặc ít hơn), nếu không thì đã tách?
- [ ] Mỗi use case chính đã có mô tả hoặc activity/sequence đi kèm (hoặc ghi vào danh sách "chưa có")?

## Ví dụ (cửa hàng online)

Hệ thống "Cửa hàng online". Actor: Khách hàng, Cổng thanh toán (hệ thống ngoài), Đơn vị vận chuyển (hệ thống ngoài). Use case: Đặt hàng, Thanh toán (được `include` bởi Đặt hàng, vì đặt hàng luôn kèm thanh toán), Thanh toán bằng thẻ/COD (generalization của Thanh toán), Áp mã giảm giá (`extend` Đặt hàng, điều kiện: khách có mã hợp lệ), Theo dõi đơn hàng. Thứ tự "xem giỏ → kiểm kho → thu tiền → giao" **không** có trong diagram; nó thuộc activity diagram của "Đặt hàng". Code mẫu: `syntax-plantuml.md#use-case`.
