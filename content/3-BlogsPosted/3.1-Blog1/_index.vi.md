---
title: "Truy cập EC2 Private bằng AWS SSM Session Manager"
date: 2026-11-30
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
---

# TRUY CẬP EC2 PRIVATE BẰNG AWS SSM SESSION MANAGER

AWS Systems Manager (SSM) Session Manager cho phép bạn truy cập trực tiếp vào các EC2 Instance nằm trong Private Subnet mà không cần dựng Bastion Host, không cần mở Port 22 và không cần quản lý khóa SSH `.pem`. Đây là giải pháp chuẩn AWS giúp đóng kín bề mặt tấn công, cắt giảm chi phí vận hành và quản lý quyền truy cập tập trung theo mô hình Zero Trust.

### Các điểm chính cần nắm:

- Hoạt động theo cơ chế đảo ngược kết nối: SSM Agent trên EC2 chủ động kết nối Outbound HTTPS (Port 443) tới AWS SSM Service thay vì mở cổng Inbound chờ kết nối từ bên ngoài.
- EC2 nằm hoàn toàn trong Private Subnet, không cần Public IP và bảng Inbound Rules của Security Group có thể để trống hoàn toàn (0 rules).
- Loại bỏ hoàn toàn rủi ro lộ hoặc xoay vòng file khóa `.pem`; mọi phiên truy cập đều được xác thực và phân quyền tập trung qua AWS IAM hoặc SSO.
- Hỗ trợ kết nối mạng kín 100% không cần NAT Gateway thông qua 3 VPC Interface Endpoints (`ssm`, `ssmmessages`, `ec2messages`).
- Đáp ứng tiêu chuẩn Audit (ISO 27001, SOC 2) nhờ tính năng Session Logging đẩy toàn bộ câu lệnh đã thực thi về Amazon S3 hoặc CloudWatch Logs (mã hóa bằng AWS KMS).
- Triển khai nhanh gọn bằng cách gắn IAM Role chứa policy `AmazonSSMManagedInstanceCore` cho EC2 và kết nối trực tiếp qua AWS Management Console hoặc AWS CLI (`aws ssm start-session`).

Giải pháp này đặc biệt hữu ích khi đội ngũ kỹ thuật cần truy cập thường xuyên vào hạ tầng Private mà vẫn đảm bảo bảo mật tối đa (ví dụ: debug trực tiếp trên server backend, hoặc dùng tính năng Port Forwarding để kết nối DBeaver/TablePlus vào RDS Private thay thế hoàn toàn SSH Tunnel qua Bastion Host).

---

### Hình ảnh minh họa

![Sơ đồ kiến trúc truy cập EC2 Private qua AWS SSM Session Manager](https://quynhuong-iris.github.io/aws-serverless-cspm/images/Blog_1.png)

---

### Link bài đăng
- **Link bài đăng:** [Xem bài viết gốc trên Facebook](https://www.facebook.com/photo?fbid=2585332211963449&set=gm.2354467278651564&idorvanity=660548818043427)

---

### Hướng dẫn triển khai
- **Tóm tắt các bước thực hiện nhanh:**
  1. Tạo IAM Role cho EC2 và gắn policy **`AmazonSSMManagedInstanceCore`**.
  2. Gắn IAM Role vừa tạo vào EC2 Instance nằm trong **Private Subnet** (không cần Public IP, Inbound Security Group để trống).
  3. Cấu hình NAT Gateway hoặc tạo 3 VPC Interface Endpoints (`com.amazonaws.<region>.ssm`, `ssmmessages`, `ec2messages`).
  4. Mở **AWS Systems Manager → Session Manager → Start session** (hoặc chạy lệnh `aws ssm start-session --target <instance-id>`) để truy cập.
