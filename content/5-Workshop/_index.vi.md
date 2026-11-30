---
title: "Workshop"
date: 2026-11-30
weight: 5
chapter: false
pre: " <b> 5. </b> "
---

# Hệ thống Quản lý Tư thế Bảo mật Đám mây Hướng sự kiện không máy chủ trên AWS

#### Overview

**Event-Driven Serverless CSPM (Cloud Security Posture Management)** là giải pháp tự động hóa việc giám sát cấu hình và phát hiện sai lệch bảo mật theo thời gian thực trên AWS mà không cần duy trì máy chủ chạy 24/7.

Trong bài thực hành này, bạn sẽ từng bước xây dựng, cấu hình và kiểm thử một đường ống giám sát tuân thủ hoàn toàn bằng các dịch vụ Serverless gốc của AWS (`AWS Config`, `AWS Lambda`, `Amazon EventBridge`, `Amazon SNS`) nhằm bảo vệ 4 nhóm tài nguyên hạ tầng trọng yếu (**Amazon S3**, **Amazon EC2**, **Security Groups**, **Amazon RDS**) và gửi cảnh báo chi tiết về Gmail chỉ sau khoảng 30–90 giây kể từ lúc phát sinh thay đổi cấu hình.

Hệ thống kết hợp hai lớp đánh giá và định tuyến sự kiện chính để đảm bảo tính chính xác và tối ưu chi phí:
+ **AWS Config & Lambda Rule Evaluator** - Ghi nhận có chọn lọc các thay đổi cấu hình tài nguyên, lưu lịch sử vào Amazon S3 và chạy 9 quy tắc kiểm tra (bao gồm AWS Managed Rules và 4 Custom Python Rules có hỗ trợ cơ chế miễn trừ theo thẻ `Exempt=true`).
+ **Amazon EventBridge & Lambda Alert Formatter** - Lọc chính xác các sự kiện chuyển sang trạng thái `NON_COMPLIANT` để loại bỏ nhiễu thông báo hợp lệ, định dạng nội dung cảnh báo dễ đọc và phân phối tức thì qua Amazon SNS tới hộp thư của quản trị viên bảo mật.

#### Nội dung

1. [Tổng quan kiến trúc & Chi phí ước tính](5.1-Workshop-overview/)
2. [Chuẩn bị hạ tầng nền tảng (S3, SNS & IAM)](5.2-Prerequisite/)
3. [Cấu hình AWS Config & Quy tắc quản lý sẵn](5.3-Config-and-Managed-Rules/)
4. [Triển khai Hàm đánh giá quy tắc và Luồng cảnh báo](5.4-Lambda-and-Alerting/)
5. [Tạo tài nguyên kiểm thử và Xác minh toàn trình](5.5-Testing-and-Validation/)
6. [Dọn dẹp tài nguyên](5.6-Cleanup/)