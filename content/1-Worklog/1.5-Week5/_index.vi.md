---
title: "Worklog Tuần 5"
date: 2026-10-12
weight: 5
chapter: false
pre: " <b> 1.5. </b> "
---

### Mục tiêu tuần 5:

- Làm chủ hệ sinh thái giám sát, ghi nhật ký kiểm toán và đánh giá tuân thủ cấu hình trên AWS (AWS Config, CloudTrail, CloudWatch).
- Triển khai thành công AWS Config Recorder kèm kho lưu trữ lịch sử cấu hình trên S3 và kích hoạt bộ AWS Managed Rules nền tảng.

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Nghiên cứu cơ chế hoạt động của **AWS Config**: Configuration Recorder, Configuration Items (CI), Delivery Channel và lịch sử thay đổi (Config History) <br> - Phân tích bài toán tối ưu chi phí Config bằng cách ghi nhận có chọn lọc theo loại tài nguyên | 12/10/2026 | 12/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 3 | - Tìm hiểu **AWS CloudTrail** và **Amazon CloudWatch Logs**: phân biệt nhật ký gọi API (Audit Log) với nhật ký thay đổi trạng thái cấu hình (Configuration Snapshot) | 13/10/2026 | 13/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 4 | - Khảo sát danh mục AWS Managed Config Rules phục vụ kiểm tra tuân thủ cơ bản trên tài khoản | 14/10/2026 | 14/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 5 | - **Thực hành:** <br>&emsp; + Khởi tạo `S3 Config Bucket` và bật AWS Config Recorder trên Region `us-east-1` giới hạn trong nhóm tài nguyên mục tiêu <br>&emsp; + Kiểm tra các tệp Snapshot/History được AWS Config đẩy vào S3 | 15/10/2026 | 15/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 6 | - **Thực hành:** <br>&emsp; + Kích hoạt các AWS Managed Rules chuẩn (`iam-password-policy`, `root-account-mfa-enabled`, `s3-bucket-versioning-enabled`, `db-instance-backup-enabled`, `ec2-instance-no-public-ip`) <br>&emsp; + Quan sát trạng thái `Compliant` và `Noncompliant` đầu tiên trên bảng điều khiển | 16/10/2026 | 16/10/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Kết quả đạt được tuần 5:

- Hiểu rõ vòng đời của một `ConfigurationItem` khi tài nguyên thay đổi trên AWS và cách AWS Config lưu vết bất đồng bộ vào S3.
- Cấu hình thành công AWS Config Recorder theo hướng tiết kiệm chi phí (chỉ ghi nhận đúng nhóm tài nguyên cần giám sát thay vì toàn bộ dịch vụ).
- Triển khai và đọc hiểu kết quả đánh giá của các AWS Managed Rules, tạo nền tảng để kết hợp thêm Custom Lambda Rules.