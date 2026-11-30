---
title : "Triển khai Hàm đánh giá quy tắc và Luồng cảnh báo"
date : 2026-11-30
weight : 4
chapter : false
pre : " <b> 5.4. </b> "
---

Trong phần này, bạn sẽ triển khai hai hàm xử lý không máy chủ (**AWS Lambda**), thiết lập 4 quy tắc kiểm tra tùy chỉnh trong **AWS Config** và cấu hình bộ định tuyến sự kiện **Amazon EventBridge** để tự động gửi thông báo cảnh báo qua **Amazon SNS** ngay khi phát hiện tài nguyên vi phạm tuân thủ.

#### 5.4.1. Triển khai Hàm đánh giá quy tắc (`cspm-config-rule-evaluator`) và 4 Quy tắc tùy chỉnh

Hàm **`cspm-config-rule-evaluator`** đóng vai trò tiếp nhận dữ liệu cấu hình tài nguyên từ AWS Config, kiểm tra các điều kiện bảo mật đặc thù của tổ chức (bao gồm cơ chế bỏ qua đánh giá nếu tài nguyên được gắn thẻ miễn trừ `Exempt=true`) và trả kết quả `COMPLIANT` hoặc `NON_COMPLIANT` về lại AWS Config.

1. **Khởi tạo hàm Lambda `cspm-config-rule-evaluator`:**
   + Mở giao diện quản trị **AWS Lambda** tại vùng **`us-east-1`**, chọn **Tạo hàm (Create function)** → **Author from scratch**.
   + **Tên hàm (Function name):** `cspm-config-rule-evaluator`
   + **Môi trường thực thi (Runtime):** Python
   + **Vai trò phân quyền (Execution role):** Chọn **Use an existing role** và gắn vai trò **`cspm-config-rule-lambda-role`** đã tạo ở bước chuẩn bị.
   + Nhấn **Tạo hàm (Create function)**, dán mã nguồn kiểm tra tuân thủ vào trình soạn thảo và nhấn **Triển khai (Deploy)**.

![Triển khai hàm Lambda cspm-config-rule-evaluator](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.4-Lambda-and-Alerting/lambda1.png)

2. **Tạo 4 Quy tắc tùy chỉnh (Custom Config Rules) liên kết với hàm Lambda:**
   + Mở giao diện quản trị **AWS Config** → chọn **Quy tắc (Rules)** → nhấn **Thêm quy tắc (Add rule)**.
   + Chọn **Tạo quy tắc tùy chỉnh bằng Lambda (Create custom Lambda rule)**, nhập thông tin của hàm **`cspm-config-rule-evaluator`** và lần lượt khởi tạo đủ 4 quy tắc sau:

| STT | Tên quy tắc (`Rule name`) | Tài nguyên phạm vi (`Scope`) | Điều kiện kiểm tra tuân thủ |
| :-: | :--- | :--- | :--- |
| 1 | `check-ec2-tags` | `AWS::EC2::Instance` | Kiểm tra máy chủ ảo EC2 có gắn đầy đủ các thẻ bắt buộc theo quy định |
| 2 | `check-rds-public` | `AWS::RDS::DBInstance` | Kiểm tra cơ sở dữ liệu RDS không bật tùy chọn truy cập công khai (`PubliclyAccessible`) |
| 3 | `check-s3-public` | `AWS::S3::Bucket` | Kiểm tra kho lưu trữ S3 đã bật đầy đủ cấu hình chặn truy cập công khai |
| 4 | `check-sg-ports` | `AWS::EC2::SecurityGroup` | Kiểm tra nhóm bảo mật không mở các cổng quản trị nhạy cảm (như cổng 22) ra `0.0.0.0/0` |

![Danh sách 4 quy tắc tùy chỉnh trong AWS Config](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.4-Lambda-and-Alerting/lambda2.png)

---

#### 5.4.2. Triển khai Hàm định dạng cảnh báo (`cspm-alert-formatter`) và Quy tắc EventBridge

Khi một quy tắc (trong tổng số 9 quy tắc gồm 5 quy tắc quản lý sẵn và 4 quy tắc tùy chỉnh) phát hiện tài nguyên vi phạm, **Amazon EventBridge** sẽ bắt sự kiện chuyển trạng thái và kích hoạt hàm **`cspm-alert-formatter`** để tổng hợp nội dung chi tiết trước khi gửi tới chủ đề thông báo **`cspm-security-alerts`**.

1. **Khởi tạo hàm Lambda `cspm-alert-formatter`:**
   + Trong giao diện **AWS Lambda**, chọn **Tạo hàm (Create function)**.
   + **Tên hàm (Function name):** `cspm-alert-formatter`
   + **Môi trường thực thi (Runtime):** Python
   + **Vai trò phân quyền (Execution role):** Chọn **Use an existing role** và gắn vai trò **`cspm-alert-formatter-role-wq23y298`**.
   + Cấu hình biến môi trường trỏ tới ARN của chủ đề thông báo **`cspm-security-alerts`**, cập nhật mã nguồn định dạng nội dung cảnh báo và nhấn **Triển khai (Deploy)**.

![Triển khai hàm Lambda cspm-alert-formatter](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.4-Lambda-and-Alerting/lambda3.png)

2. **Tạo quy tắc định tuyến sự kiện `cspm-config-noncompliant-alert` trên Amazon EventBridge:**
   + Mở giao diện quản trị **Amazon EventBridge** tại vùng **`us-east-1`**, chọn **Quy tắc (Rules)** → nhấn **Tạo quy tắc (Create rule)**.
   + **Tên quy tắc (Name):** `cspm-config-noncompliant-alert`
   + **Loại quy tắc (Rule type):** Rule with an event pattern.
   + **Mẫu sự kiện (Event pattern):** Cấu hình lọc sự kiện từ nguồn **`aws.config`** với loại sự kiện **`Config Rules Compliance Change`** khi giá trị trạng thái tuân thủ mới (`newEvaluationResult.complianceType`) là **`NON_COMPLIANT`**:

```json
{
  "source": ["aws.config"],
  "detail-type": ["Config Rules Compliance Change"],
  "detail": {
    "messageType": ["ComplianceChangeNotification"],
    "newEvaluationResult": {
      "complianceType": ["NON_COMPLIANT"]
    }
  }
}
