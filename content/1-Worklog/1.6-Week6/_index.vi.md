---
title: "Worklog Week 5"
date: 2026-10-12
weight: 5
chapter: false
pre: " <b> 1.5. </b> "
---

### Objectives for Week 5:

- Master AWS auditing, logging, and continuous configuration compliance services (AWS Config, CloudTrail, CloudWatch).
- Deploy an AWS Config Recorder with an S3 Config History bucket and enable baseline AWS Managed Config Rules.

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Study **AWS Config** internals: Configuration Recorder, Configuration Items (CIs), Delivery Channel, and Config History <br> - Analyze cost optimization strategies via selective resource type recording | 12/10/2026 | 12/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Tue | - Study **AWS CloudTrail** and **Amazon CloudWatch Logs**: differentiate API activity auditing from resource configuration state snapshots | 13/10/2026 | 13/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Wed | - Survey AWS Managed Config Rules for baseline account security hygiene | 14/10/2026 | 14/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Thu | - **Hands-on:** <br>&emsp; + Create the dedicated `S3 Config Bucket` and enable AWS Config Recorder in `us-east-1` scoped to target resource types <br>&emsp; + Verify configuration history files delivered to S3 | 15/10---
title: "Worklog Tuần 6"
date: 2026-10-19
weight: 6
chapter: false
pre: " <b> 1.6. </b> "
---

### Mục tiêu tuần 6:

- Nắm vững lập trình hướng sự kiện (Event-Driven Architecture) với bộ ba dịch vụ **AWS Lambda**, **Amazon EventBridge** và **Amazon SNS**.
- Xây dựng thành công đường ống chuyển tiếp sự kiện cảnh báo tự động từ AWS Config sang hộp thư Gmail của quản trị viên.

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Nghiên cứu **AWS Lambda** với runtime Python (`boto3`): cấu trúc `event`, `context`, biến môi trường và cơ chế ghi log tự động ra CloudWatch Logs <br> - Tìm hiểu luồng gọi hàm đồng bộ và bất đồng bộ | 19/10/2026 | 19/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 3 | - Nghiên cứu **Amazon EventBridge**: Event Bus mặc định, cấu trúc JSON của sự kiện `Config Rules Compliance Change` và cách viết Event Pattern lọc chính xác trạng thái `NON_COMPLIANT` | 20/10/2026 | 20/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 4 | - Nghiên cứu **Amazon SNS** (Simple Notification Service): tạo Topic chuẩn, cơ chế xác nhận Email Subscription và giới hạn độ dài tiêu đề email (`100` ký tự) | 21/10/2026 | 21/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 5 | - **Thực hành:** <br>&emsp; + Khởi tạo SNS Topic `cspm-security-alerts` và xác nhận địa chỉ Gmail nhận thông báo <br>&emsp; + Viết hàm Lambda thử nghiệm gọi `sns.publish()` bằng `boto3` | 22/10/2026 | 22/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 6 | - **Thực hành:** <br>&emsp; + Tạo EventBridge Rule bắt sự kiện thay đổi tuân thủ từ `aws.config` với bộ lọc `complianceType: ["NON_COMPLIANT"]` <br>&emsp; + Kiểm thử kích hoạt chuỗi EventBridge → Lambda → SNS → Gmail thành công | 23/10/2026 | 23/10/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Kết quả đạt được tuần 6:

- Làm chủ cách lọc sự kiện theo mẫu (Event Pattern) trên Amazon EventBridge để loại bỏ thông báo nhiễu (`COMPLIANT` / `NOT_APPLICABLE`), chống tình trạng "bội thực cảnh báo" (Alert Fatigue).
- Xây dựng và xác nhận hoạt động thông suốt của kênh gửi cảnh báo `Amazon SNS (cspm-security-alerts)` về Gmail.
- Sẵn sàng tích hợp hai hàm Lambda chuyên biệt: một hàm đánh giá quy tắc tùy chỉnh và một hàm định dạng bản tin cảnh báo./2026 | 15/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Fri | - **Hands-on:** <br>&emsp; + Enable baseline AWS Managed Rules (`iam-password-policy`, `root-account-mfa-enabled`, `s3-bucket-versioning-enabled`, `db-instance-backup-enabled`, `ec2-instance-no-public-ip`) <br>&emsp; + Inspect initial `Compliant` and `Noncompliant` findings in the AWS Config console | 16/10/2026 | 16/10/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Achievements in Week 5:

- Understood the lifecycle of a `ConfigurationItem` upon resource modification and how AWS Config asynchronously delivers history snapshots to S3.
- Deployed a cost-optimized AWS Config Recorder scoped strictly to critical resource types.
- Activated and interpreted baseline AWS Managed Rules, setting the stage for custom Python-based rule evaluation.