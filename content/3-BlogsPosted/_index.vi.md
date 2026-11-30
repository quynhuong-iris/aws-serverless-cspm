---
title: "Các bài blogs đã đăng"
date: 2026-11-30
weight: 3
chapter: false
pre: " <b> 3. </b> "
---

Dưới đây là tổng hợp các bài viết chia sẻ kiến thức và kinh nghiệm triển khai thực tế về bảo mật đám mây AWS mà mình đã đăng tải trên cộng đồng [AWS Study Group](https://www.facebook.com/groups/awsstudygroupfcj):

### [Blog 1 - TRUY CẬP EC2 PRIVATE BẰNG AWS SSM SESSION MANAGER](3.1-Blog1/)
Bài viết giới thiệu giải pháp kết nối trực tiếp vào các EC2 Instance nằm trong Private Subnet thông qua AWS Systems Manager (SSM) Session Manager mà không cần dựng Bastion Host, không mở cổng SSH `22` và không phải quản lý khóa `.pem`. Giải pháp tận dụng cơ chế đảo ngược kết nối qua cổng Outbound HTTPS (`443`), hỗ trợ mạng kín với VPC Interface Endpoints và lưu vết kiểm toán tập trung lên S3/CloudWatch Logs theo mô hình Zero Trust.

### [Blog 2 - TỰ DỰNG HỆ THỐNG CSPM SERVERLESS TRÊN AWS CẢNH BÁO VỀ SLACK](3.2-Blog2/)
Bài viết chia sẻ cách tự xây dựng hệ thống giám sát sai lệch cấu hình hướng sự kiện (Event-Driven Serverless CSPM) bằng CloudTrail, EventBridge và AWS Lambda để phát hiện các thay đổi rủi ro như mở cổng SSH `22`/`3389` ra `0.0.0.0/0`, tắt Block Public Access trên S3 hay bật Public RDS và gửi cảnh báo về Slack chỉ sau 5–15 giây với chi phí tối ưu.

### [Blog 3 - TỐI ƯU CHI PHÍ AWS: TỰ ĐỘNG HÓA VÒNG ĐỜI EBS SNAPSHOT VỚI AWS DLM](3.3-Blog3/)
Bài viết chia sẻ cách kiểm soát tình trạng phình to chi phí lưu trữ âm thầm từ các bản sao lưu hằng ngày không được dọn dẹp và các bản sao lưu mồ côi (Orphaned Snapshots) bằng dịch vụ miễn phí Amazon Data Lifecycle Manager (DLM). Nội dung hướng dẫn quy trình thiết lập tự động hóa gồm 3 bước: gắn thẻ tài nguyên (ví dụ `Backup: Daily`), cấu hình lịch tạo và quy tắc lưu giữ snapshot (như giữ lại `7` bản gần nhất), và tự động chuyển các bản sao lưu phục vụ kiểm toán (`6`–`12` tháng) sang gói EBS Snapshots Archive sau `30` ngày.
