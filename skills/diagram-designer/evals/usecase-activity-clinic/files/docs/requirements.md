# Yêu cầu: Hệ thống đặt lịch khám - Phòng khám Đa khoa An Tâm

Trạng thái: Đã chốt (2026-11-20)

## Vai trò
- **Bệnh nhân**: người đến khám, tự đặt lịch qua web/app.
- **Lễ tân**: tiếp nhận, hỗ trợ đặt lịch hộ khi bệnh nhân gọi điện, xác nhận bệnh nhân đến.
- **Bác sĩ**: xem lịch trong ngày, ghi nhận kết quả khám.
- **Kế toán**: thu phí, xuất hóa đơn, đối soát cuối ngày.
- Hệ thống ngoài: **Cổng SMS** (gửi tin nhắn), **Cổng thanh toán** (thanh toán online).

## Chức năng
- **F01 Đặt lịch khám**: bệnh nhân chọn chuyên khoa, bác sĩ (hoặc "bất kỳ"), ngày giờ còn trống. Nếu khung giờ đã đầy thì hệ thống gợi ý 3 khung giờ gần nhất, bệnh nhân chọn lại hoặc thoát. Sau khi chọn xong, hệ thống giữ chỗ 15 phút. Bệnh nhân có thể đặt cọc online (tùy chọn); nếu không đặt cọc thì lịch ở trạng thái "chờ xác nhận" và lễ tân gọi xác nhận. Khi hoàn tất, hệ thống gửi SMS xác nhận. Nếu bệnh nhân chưa có hồ sơ thì phải tạo hồ sơ (họ tên, ngày sinh, SĐT) trước khi đặt.
- **F02 Hủy/đổi lịch**: bệnh nhân hoặc lễ tân hủy/đổi lịch.
- **F03 Nhắc lịch**: hệ thống tự động gửi SMS nhắc lịch trước 24 giờ.
- **F04 Tiếp nhận bệnh nhân**: lễ tân xác nhận bệnh nhân đến, chuyển cho bác sĩ.
- **F05 Khám và ghi kết quả**: bác sĩ ghi chẩn đoán, đơn thuốc.
- **F06 Thu phí & hóa đơn**: kế toán thu phí; nếu bệnh nhân có bảo hiểm y tế thì tính theo mức hưởng bảo hiểm (tùy chọn, chỉ khi có thẻ hợp lệ).
- **F07 Báo cáo cuối ngày**: kế toán xem doanh thu, số ca.

## Ghi chú
- Việc hủy lịch: chưa quy định hạn chót hủy, ai được hủy lịch của ai.
- Chưa nói rõ khi thanh toán cọc online thất bại thì làm gì.
