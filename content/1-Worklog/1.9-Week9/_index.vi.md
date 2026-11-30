---
title: "Worklog Tuần 9"
date: 2026-11-09
weight: 9
chapter: false
pre: " <b> 1.9. </b> "
---

### Mục tiêu tuần 9:

- Hoàn thiện hai quy tắc tùy chỉnh còn lại cho lớp Lưu trữ & Cơ sở dữ liệu: `check_s3_public.py` và `check_rds_public.py`.
- Xây dựng hàm `Lambda: Alert Formatter` để chuẩn hóa bản tin JSON thô của EventBridge thành email cảnh báo mạch lạc gửi qua SNS tới Gmail.

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Phân tích payload `supplementaryConfiguration` và `configuration` của `AWS::S3::Bucket` <br> - Lập trình `rules/check_s3_public.py` kiểm tra trạng thái `PublicAccessBlockConfiguration` và quyền truy cập công khai trên Bucket | 09/11/2026 | 09/11/2026 | |
| 3 | - Phân tích thuộc tính `configuration.publiclyAccessible` của `AWS::RDS::DBInstance` <br> - Lập trình `rules/check_rds_public.py` phát hiện khi RDS bị bật chế độ truy cập công khai (`true`), kèm hỗ trợ ngoại lệ `Exempt=true` | 10/11/2026 | 10/11/2026 | |
| 4 | - Lập trình hàm **`Lambda: Alert Formatter`** bằng Python: trích xuất `configRuleName`, `resourceType`, `resourceId`, `annotation`, `resultRecordedTime` từ sự kiện EventBridge và xuất bản bản tin qua `sns:Publish` | 11/11/2026 | 11/11/2026 | |
| 5 | - **Thực hành:** <br>&emsp; + Triển khai đủ bộ 4 Custom Rules (`check-ec2-tags`, `check-rds-public`, `check-s3-public`, `check-sg-ports`) trên AWS Config <br>&emsp; + Gắn `Lambda: Alert Formatter` làm Target của EventBridge Rule (`Filter: NON_COMPLIANT`) | 12/11/2026 | 12/11/2026 | |
| 6 | - **Thực hành:** <br>&emsp; + Kiểm thử tắt Block Public Access trên S3 Bucket và bật Public Access trên RDS Instance <br>&emsp; + Kiểm tra định dạng email cảnh báo gửi về hộp thư `Security Admin (Gmail)` | 13/11/2026 | 13/11/2026 | |

### Kết quả đạt được tuần 9:

- Hoàn thiện 100% logic xử lý cho cả 4 quy tắc tùy chỉnh trọng yếu (`EC2 Tags`, `Security Group Open Ports`, `S3 Public`, `RDS Public`) cùng các AWS Managed Rules bổ trợ.
- Triển khai thành công `Lambda: Alert Formatter`, biến chuỗi JSON phức tạp của AWS thành email cảnh báo dễ đọc, đầy đủ thông tin định danh tài nguyên và lý do vi phạm.
- Toàn bộ luồng từ bước `1` đến bước `9` của kiến trúc CSPM đã chạy thông suốt trên môi trường AWS thực tế.