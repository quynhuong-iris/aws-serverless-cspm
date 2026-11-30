---
title: "Worklog Tuần 8"
date: 2026-11-02
weight: 8
chapter: false
pre: " <b> 1.8. </b> "
---

### Mục tiêu tuần 8:

- Lập trình hoàn chỉnh hai quy tắc kiểm tra tùy chỉnh đầu tiên cho lớp Tính toán & Mạng: `check_ec2_required_tags.py` và `check_sg_open_ports.py`.
- Đấu nối và kiểm thử hoạt động thực tế của cả hai rule trên AWS Config (`check-ec2-tags` và `check-sg-ports`).

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Phân tích cấu trúc `configurationItem` của `AWS::EC2::Instance` (trường `tags`, `configurationItemStatus`) <br> - Lập trình `rules/check_ec2_required_tags.py` kiểm tra bộ thẻ bắt buộc và xử lý ngoại lệ khi instance đã bị xóa (`ResourceDeleted`) | 02/11/2026 | 02/11/2026 | |
| 3 | - Phân tích cấu trúc `configurationItem` của `AWS::EC2::SecurityGroup` (mảng `configuration.ipPermissions`, `fromPort`, `toPort`, `ipRanges`) <br> - Lập trình `rules/check_sg_open_ports.py` phát hiện các cổng nhạy cảm mở cho `0.0.0.0/0` (kể cả trường hợp mở dải cổng rộng bao trùm port cấm) | 03/11/2026 | 03/11/2026 | |
| 4 | - Tích hợp kiểm tra thẻ miễn trừ `Exempt=true` vào cả hai module `check_ec2_required_tags.py` và `check_sg_open_ports.py` <br> - Viết thông báo giải thích (`Annotation`) rõ ràng cho từng lý do vi phạm | 04/11/2026 | 04/11/2026 | |
| 5 | - **Thực hành:** <br>&emsp; + Cập nhật gói mã nguồn lên `Lambda: Rule Evaluator` <br>&emsp; + Tạo hai Custom Config Rules `check-ec2-tags` và `check-sg-ports` trên AWS Config với đúng Scope tài nguyên | 05/11/2026 | 05/11/2026 | |
| 6 | - **Thực hành:** <br>&emsp; + Chạy thử nghiệm thay đổi tag trên EC2 và mở cổng SSH `22` (`0.0.0.0/0`) trên Security Group <br>&emsp; + Kiểm tra kết quả trả về `COMPLIANT` / `NON_COMPLIANT` trên bảng điều khiển AWS Config | 06/11/2026 | 06/11/2026 | |

### Kết quả đạt được tuần 8:

- Hoàn thiện mã nguồn và triển khai thành công hai Custom Rules `check-ec2-tags` và `check-sg-ports`.
- Xử lý chính xác các tình huống biên như tài nguyên đã xóa (`NOT_APPLICABLE`), dải cổng bao trùm port cấm và ngoại lệ miễn trừ theo thẻ `Exempt=true`.
- Chuỗi thông báo `Annotation` trả về mô tả cụ thể thẻ bị thiếu hoặc cổng/CIDR vi phạm, hỗ trợ đội vận hành xử lý nhanh.