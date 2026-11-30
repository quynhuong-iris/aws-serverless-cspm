---
title: "Worklog Tuần 10"
date: 2026-11-16
weight: 10
chapter: false
pre: " <b> 1.10. </b> "
---

### Mục tiêu tuần 10:

- Thực thi bộ kịch bản kiểm thử toàn diện (QA Test Cases) cho cả 4 Custom Rules, bao gồm kiểm thử chuyển đổi trạng thái gửi mail và cơ chế miễn trừ `Exempt=true`.
- Siết chặt phân quyền IAM tối thiểu cho từng hàm Lambda và kiểm tra chi phí vận hành thực tế qua AWS Budgets.

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Xây dựng bộ kịch bản kiểm thử chi tiết cho 4 nhóm quy tắc (`TC-EC2`, `TC-RDS`, `TC-S3`, `TC-SG`), bao phủ các trạng thái `COMPLIANT`, `NON_COMPLIANT`, khôi phục cấu hình và miễn trừ `Exempt=true` | 16/11/2026 | 16/11/2026 | |
| 3 | - Thực thi kiểm thử thực tế trên `us-east-1`: quy chuẩn hóa quy trình đưa tài nguyên về `COMPLIANT` trước khi tạo lỗi mới để kích hoạt đúng sự kiện `ComplianceChangeNotification` gửi mail | 17/11/2026 | 17/11/2026 | |
| 4 | - Rà soát và tách biệt IAM Execution Role cho hai hàm Lambda: <br>&emsp; + `Lambda: Rule Evaluator` chỉ có quyền đọc cấu hình và `config:PutEvaluations` <br>&emsp; + `Lambda: Alert Formatter` chỉ có quyền `sns:Publish` trên ARN của topic `cspm-security-alerts` | 18/11/2026 | 18/11/2026 | |
| 5 | - **Thực hành:** <br>&emsp; + Kiểm tra nhật ký tập trung trên **Amazon CloudWatch Logs** của cả hai hàm Lambda, đảm bảo không rò rỉ dữ liệu nhạy cảm trong log <br>&emsp; + Đối chiếu số lượng Configuration Items ghi nhận với cảnh báo **AWS Budgets** | 19/11/2026 | 19/11/2026 | |
| 6 | - **Thực hành:** <br>&emsp; + Chạy kiểm thử hồi quy toàn bộ 4 rule sau khi siết quyền IAM <br>&emsp; + Khắc phục triệt để các lỗi biên và chốt phiên bản mã nguồn ổn định | 20/11/2026 | 20/11/2026 | |

### Kết quả đạt được tuần 10:

- Hoàn tất kiểm thử thực tế và xác nhận 100% các kịch bản vi phạm đều gửi cảnh báo chính xác về Gmail, trong khi các tài nguyên gắn `Exempt=true` được miễn trừ an toàn mà không gây nhiễu hộp thư.
- Áp dụng triệt để nguyên tắc Least Privilege cho từng thành phần Serverless, loại bỏ các quyền mặc định dư thừa.
- Hệ thống vận hành ổn định, chi phí ghi nhận của AWS Config nằm gọn trong ngưỡng kiểm soát của AWS Budgets.