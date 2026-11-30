---
title : "Cấu hình AWS Config và Quy tắc quản lý sẵn"
date : 2026-11-30
weight : 3
chapter : false
pre : " <b> 5.3. </b> "
---

{{% notice note %}}
Hệ thống sử dụng kiến trúc **không máy chủ (Serverless)** hoàn toàn, các dịch vụ giao tiếp trực tiếp qua mạng quản lý nội bộ của AWS (**AWS managed network**). Thành phần **Gateway Endpoint** không được triển khai trong giai đoạn hiện tại.
{{% /notice %}}

#### 5.3.1. Kích hoạt Bộ ghi nhận cấu hình (AWS Config Recorder)

Trong bước này, bạn sẽ thiết lập bộ ghi nhận của **AWS Config** tại vùng dịch vụ **Bắc Virginia (`us-east-1`)** để theo dõi liên tục mọi thay đổi cấu hình trên 4 nhóm tài nguyên mục tiêu và lưu trữ lịch sử vào kho lưu trữ `config-bucket-293280994984`.

1. Mở giao diện quản trị **AWS Config** tại vùng **`us-east-1`**, chọn **Thiết lập (Settings)** ở thanh điều hướng bên trái (hoặc nhấn **Bắt đầu (Get started)** nếu kích hoạt lần đầu):

![Giao diện thiết lập AWS Config](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.3-Config-and-Managed-Rules/aws_config_settings_edit.png.png)

2. Tại màn hình cấu hình bộ ghi nhận và kênh lưu trữ, thiết lập các thông số sau:
+ **Phương thức ghi nhận (Recording strategy):** Chọn ghi nhận có chọn lọc (**Specific resource types**) cho 4 loại tài nguyên giám sát:
  - `AWS::EC2::Instance` (Amazon EC2)
  - `AWS::EC2::SecurityGroup` (Security Groups)
  - `AWS::S3::Bucket` (Amazon S3)
  - `AWS::RDS::DBInstance` (Amazon RDS)
+ **Tần suất ghi nhận (Recording frequency):** Chọn **Ghi nhận liên tục (Continuous recording)** để phát hiện ngay lập tức khi có thay đổi cấu hình.


+ **Vai trò phân quyền (IAM role):** Chọn vai trò dịch vụ của AWS Config để cấp quyền đọc cấu hình tài nguyên và ghi nhật ký.
+ **Kênh lưu trữ dữ liệu (Delivery channel):** Chọn kho lưu trữ có sẵn **`config-bucket-293280994984`** đã khởi tạo ở bước chuẩn bị.


3. Nhấn **Lưu (Save)** / **Xác nhận (Confirm)** và kiểm tra trạng thái bộ ghi nhận hiển thị **Đang ghi nhận (Recording is on)**.

---

#### 5.3.2. Kích hoạt 5 Quy tắc quản lý sẵn của AWS (AWS Managed Rules)

Sau khi bật bộ ghi nhận, tiến hành thêm 5 quy tắc bảo mật tiêu chuẩn do AWS cung cấp sẵn để kiểm tra tuân thủ cơ bản cho tài khoản và hạ tầng:

1. Trong thanh điều hướng bên trái của **AWS Config**, chọn **Quy tắc (Rules)** → nhấn **Thêm quy tắc (Add rule)**.
2. Chọn **Thêm quy tắc quản lý sẵn của AWS (Add AWS managed rule)**, lần lượt tìm kiếm, giữ nguyên cấu hình mặc định và thêm đủ 5 quy tắc sau:

| STT | Tên quy tắc (`Rule name`) | Mục đích kiểm tra tuân thủ |
| :-: | :--- | :--- |
| 1 | `ec2-instance-no-public-ip` | Kiểm tra các máy chủ ảo EC2 không được gắn địa chỉ IP công khai |
| 2 | `db-instance-backup-enabled` | Kiểm tra các cơ sở dữ liệu RDS đã bật tính năng sao lưu tự động |
| 3 | `s3-bucket-versioning-enabled` | Kiểm tra các kho lưu trữ S3 đã bật tính năng quản lý phiên bản đối tượng |
| 4 | `iam-password-policy` | Kiểm tra chính sách mật khẩu tài khoản IAM đáp ứng tiêu chuẩn độ mạnh |
| 5 | `root-account-mfa-enabled` | Kiểm tra tài khoản gốc (Root account) đã kích hoạt xác thực đa yếu tố (MFA) |


3. Kiểm tra danh sách **Quy tắc (Rules)** và xác nhận cả 5 quy tắc quản lý sẵn đã được kích hoạt thành công:

![Danh sách 5 quy tắc quản lý sẵn đã kích hoạt](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.3-Config-and-Managed-Rules/aws_config_rules.png)
