---
title : "Tạo tài nguyên kiểm thử và Xác minh toàn trình"
date : 2026-11-30
weight : 5
chapter : false
pre : " <b> 5.5. </b> "
---

{{% notice warning %}}
Các tài nguyên khởi tạo trong mục này đều được cấu hình **vi phạm bảo mật có chủ đích** (mở truy cập công khai, mở cổng quản trị ra Internet, thiếu thẻ định danh) để kiểm thử khả năng phát hiện và cảnh báo của hệ thống. Toàn bộ các tài nguyên này sẽ được xóa bỏ ngay sau khi hoàn tất kiểm thử ở **Mục 5.6**.
{{% /notice %}}

#### 5.5.1. Khởi tạo 4 tài nguyên vi phạm có chủ đích

Tại vùng dịch vụ **Bắc Virginia (`us-east-1`)**, tiến hành tạo lần lượt 4 tài nguyên kiểm thử tương ứng với 4 quy tắc kiểm tra tùy chỉnh đã thiết lập:

| STT | Dịch vụ | Tên tài nguyên | Cấu hình vi phạm có chủ đích | Quy tắc bị vi phạm |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Amazon EC2** | `demo-cspm-ec2` | Khởi tạo máy chủ ảo nhưng không gắn các thẻ định danh bắt buộc | `check-ec2-tags` |
| 2 | **Amazon RDS** | `database-1-instance-1` | Bật tùy chọn cho phép truy cập công khai (**Public access: Yes**) | `check-rds-public` |
| 3 | **Amazon S3** | `demo-cspm-s3` | Tắt cấu hình chặn truy cập công khai (**Block all public access: Off**) | `check-s3-public` |
| 4 | **Security Group** | `demo-cspm-ssh-open` | Mở quy tắc chiều vào cổng SSH (**TCP 22**) cho mọi địa chỉ **`0.0.0.0/0`** | `check-sg-ports` |

1. **Tạo máy chủ ảo `demo-cspm-ec2`:**
   + Truy cập dịch vụ **Amazon EC2** → chọn **Khởi chạy máy chủ ảo (Launch instance)**.
   + Đặt tên là **`demo-cspm-ec2`**, chọn gói miễn phí (Free tier), không bổ sung các thẻ quản trị bắt buộc và nhấn **Launch instance**.

![Khởi tạo máy chủ ảo demo-cspm-ec2](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test1.png)

2. **Tạo cơ sở dữ liệu `database-1-instance-1`:**
   + Truy cập dịch vụ **Amazon RDS** → chọn **Tạo cơ sở dữ liệu (Create database)**.
   + Đặt định danh cơ sở dữ liệu là **`database-1-instance-1`**, tại mục **Kết nối (Connectivity)** chọn **Public access: Yes**, giữ các thông số khác ở mức cơ bản và nhấn **Create database**.

![Khởi tạo cơ sở dữ liệu database-1-instance-1 bật Public access](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test2.png)

3. **Tạo kho lưu trữ `demo-cspm-s3`:**
   + Truy cập dịch vụ **Amazon S3** → chọn **Tạo kho lưu trữ (Create bucket)** với tên **`demo-cspm-s3`**.
   + Bỏ chọn **Block all public access**, xác nhận cảnh báo rủi ro truy cập công khai và nhấn **Create bucket**.

![Khởi tạo kho lưu trữ demo-cspm-s3 mở truy cập công khai](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test3.png)

4. **Tạo nhóm bảo mật `demo-cspm-ssh-open`:**
   + Truy cập **Amazon EC2** → **Nhóm bảo mật (Security Groups)** → nhấn **Create security group**.
   + Đặt tên là **`demo-cspm-ssh-open`**, thêm quy tắc chiều vào (**Inbound rule**) cho phép giao thức **SSH (TCP port 22)** từ nguồn **`0.0.0.0/0`** và nhấn **Create security group**.

![Khởi tạo nhóm bảo mật demo-cspm-ssh-open mở cổng 22](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test4.png)

---

#### 5.5.2. Kiểm tra kết quả hoạt động toàn trình (End-to-End)

Sau khi hoàn tất khởi tạo 4 tài nguyên trên, chờ khoảng **3–5 phút** để bộ ghi nhận cấu hình thu thập dữ liệu, kích hoạt hàm đánh giá quy tắc và đẩy cảnh báo qua luồng sự kiện. Thực hiện xác minh lần lượt qua 3 lớp sau:

1. **Xác nhận trạng thái vi phạm trên bảng điều khiển AWS Config:**
   + Mở giao diện quản trị **AWS Config** tại vùng **`us-east-1`**, chọn mục **Quy tắc (Rules)** ở thanh điều hướng bên trái.
   + Kiểm tra lần lượt 4 quy tắc tùy chỉnh (`check-ec2-tags`, `check-rds-public`, `check-s3-public`, `check-sg-ports`) và xác nhận cả 4 tài nguyên kiểm thử đều được tự động gắn nhãn trạng thái **`NON_COMPLIANT`** (Vi phạm tuân thủ).

![AWS Config ghi nhận 4 tài nguyên ở trạng thái NON_COMPLIANT](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test5.png)

2. **Kiểm tra nhật ký thực thi trên Amazon CloudWatch Logs:**
   + Mở giao diện quản trị **Amazon CloudWatch** → chọn **Nhóm nhật ký (Log groups)**.
   + Kiểm tra nhóm nhật ký của hàm **`/aws/lambda/cspm-config-rule-evaluator`** để xác nhận hàm đã nhận sự kiện cấu hình, đánh giá đúng logic vi phạm và gọi API báo cáo kết quả thành công.
   + Kiểm tra nhóm nhật ký của hàm **`/aws/lambda/cspm-alert-formatter`** để xác nhận hàm đã được kích hoạt từ **Amazon EventBridge**, định dạng thông điệp cảnh báo và gửi dữ liệu tới chủ đề thông báo **`cspm-security-alerts`** không phát sinh lỗi.

![Nhật ký thực thi thành công của các hàm Lambda trên CloudWatch Logs](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test6_evaluator.png)

3. **Xác nhận thư cảnh báo gửi về hộp thư Gmail:**
   + Mở hộp thư **Gmail** đã đăng ký nhận thông báo từ chủ đề **`cspm-security-alerts`**.
   + Xác nhận hệ thống đã gửi đầy đủ các thư cảnh báo chi tiết, hiển thị rõ tên quy tắc vi phạm, mã định danh tài nguyên, thời điểm phát hiện và trạng thái **`NON_COMPLIANT`**.

![Thư cảnh báo bảo mật được gửi tự động về hộp thư Gmail](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.5-Testing-and-Validation/test6_mail.png)
