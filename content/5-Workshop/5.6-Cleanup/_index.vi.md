---
title : "Dọn dẹp tài nguyên"
date : 2026-11-30
weight : 6
chapter : false
pre : " <b> 5.6. </b> "
---

#### Dọn dẹp tài nguyên

Xin chúc mừng bạn đã hoàn thành xong bài thực hành xây dựng hệ thống giám sát tuân thủ bảo mật đám mây không máy chủ (**Event-Driven Serverless CSPM**)!

Trong bài thực hành này, bạn đã triển khai thành công quy trình tự động phát hiện và cảnh báo sai lệch cấu hình theo thời gian thực trên vùng dịch vụ **Bắc Virginia (`us-east-1`)**:

+ Kích hoạt **AWS Config** ghi nhận liên tục 4 nhóm tài nguyên trọng yếu và đánh giá đồng thời 9 quy tắc tuân thủ (gồm 5 quy tắc quản lý sẵn của AWS và 4 quy tắc tùy chỉnh bằng Python).
+ Xây dựng luồng định tuyến sự kiện tự động từ **AWS Config** qua **Amazon EventBridge**, xử lý định dạng bằng **AWS Lambda** và gửi cảnh báo chi tiết tới hộp thư quản trị viên qua **Amazon SNS**.

{{% notice note %}}
Để tránh phát sinh chi phí duy trì ngoài ý muốn (đặc biệt là máy chủ ảo EC2 và cơ sở dữ liệu RDS) và đảm bảo không gặp lỗi ràng buộc phụ thuộc giữa các dịch vụ, cần thực hiện dọn dẹp theo đúng 3 giai đoạn dưới đây.
{{% /notice %}}

#### Danh mục tài nguyên cần dọn dẹp (JSON Manifest)

Dưới đây là cấu trúc dữ liệu JSON tổng hợp toàn bộ định danh tài nguyên thực tế đã khởi tạo trong suốt bài thực hành để đối chiếu trong quá trình xóa:

```json
{
  "region": "us-east-1",
  "cleanup_phases": {
    "phase_1_test_resources": {
      "ec2_instances": ["demo-cspm-ec2"],
      "rds_instances": ["database-1-instance-1"],
      "s3_buckets": ["demo-cspm-s3"],
      "security_groups": ["demo-cspm-ssh-open"]
    },
    "phase_2_cspm_pipeline": {
      "lambda_functions": [
        "cspm-config-rule-evaluator",
        "cspm-alert-formatter"
      ],
      "config_rules": [
        "ec2-instance-no-public-ip",
        "db-instance-backup-enabled",
        "s3-bucket-versioning-enabled",
        "iam-password-policy",
        "root-account-mfa-enabled",
        "check-ec2-tags",
        "check-rds-public",
        "check-s3-public",
        "check-sg-ports"
      ],
      "aws_config": ["default-recorder", "default-delivery-channel"],
      "eventbridge_rules": ["cspm-config-noncompliant-alert"],
      "sns_topics": ["cspm-security-alerts"]
    },
    "phase_3_base_infrastructure": {
      "s3_buckets": ["config-bucket-293280994984"],
      "iam_roles": [
        "cspm-config-rule-lambda-role",
        "cspm-alert-formatter-role-wq23y298"
      ]
    }
  }
}