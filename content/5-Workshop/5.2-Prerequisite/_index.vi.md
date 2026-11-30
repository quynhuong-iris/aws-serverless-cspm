---
title : "Các bước chuẩn bị"
date : 2026-11-30
weight : 2
chapter : false
pre : " <b> 5.2. </b> "
---

#### Phân quyền truy cập IAM

Gắn chính sách phân quyền dưới đây vào tài khoản người dùng của bạn để đủ quyền triển khai và dọn dẹp tài nguyên trong bài thực hành này.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "CSPMWorkshopDeploymentPolicy",
            "Effect": "Allow",
            "Action": [
                "budgets:CreateBudget",
                "budgets:DeleteBudget",
                "budgets:DescribeBudgets",
                "budgets:ModifyBudget",
                "cloudformation:CreateStack",
                "cloudformation:DeleteStack",
                "cloudformation:DescribeStackEvents",
                "cloudformation:DescribeStacks",
                "cloudformation:GetTemplate",
                "cloudformation:ValidateTemplate",
                "config:DeleteConfigRule",
                "config:DeleteConfigurationRecorder",
                "config:DeleteDeliveryChannel",
                "config:DescribeConfigRules",
                "config:DescribeConfigurationRecorders",
                "config:DescribeDeliveryChannels",
                "config:PutConfigRule",
                "config:PutConfigurationRecorder",
                "config:PutDeliveryChannel",
                "config:PutEvaluations",
                "config:StartConfigurationRecorder",
                "config:StopConfigurationRecorder",
                "ec2:AuthorizeSecurityGroupIngress",
                "ec2:CreateSecurityGroup",
                "ec2:CreateTags",
                "ec2:DeleteSecurityGroup",
                "ec2:DeleteTags",
                "ec2:DescribeInstances",
                "ec2:DescribeSecurityGroups",
                "ec2:DescribeSubnets",
                "ec2:DescribeVpcs",
                "ec2:RevokeSecurityGroupIngress",
                "ec2:RunInstances",
                "ec2:TerminateInstances",
                "events:DeleteRule",
                "events:DescribeRule",
                "events:PutRule",
                "events:PutTargets",
                "events:RemoveTargets",
                "iam:AttachRolePolicy",
                "iam:CreatePolicy",
                "iam:CreateRole",
                "iam:DeletePolicy",
                "iam:DeleteRole",
                "iam:DeleteRolePolicy",
                "iam:DetachRolePolicy",
                "iam:GetPolicy",
                "iam:GetRole",
                "iam:GetRolePolicy",
                "iam:PassRole",
                "iam:PutRolePolicy",
                "lambda:AddPermission",
                "lambda:CreateFunction",
                "lambda:DeleteFunction",
                "lambda:GetFunction",
                "lambda:InvokeFunction",
                "lambda:RemovePermission",
                "lambda:UpdateFunctionCode",
                "lambda:UpdateFunctionConfiguration",
                "logs:CreateLogGroup",
                "logs:DeleteLogGroup",
                "logs:DescribeLogGroups",
                "logs:PutRetentionPolicy",
                "rds:CreateDBInstance",
                "rds:DeleteDBInstance",
                "rds:DescribeDBInstances",
                "rds:ModifyDBInstance",
                "s3:CreateBucket",
                "s3:DeleteBucket",
                "s3:DeleteObject",
                "s3:GetBucketAcl",
                "s3:GetBucketPolicy",
                "s3:GetBucketPublicAccessBlock",
                "s3:GetObject",
                "s3:ListAllMyBuckets",
                "s3:ListBucket",
                "s3:PutBucketPolicy",
                "s3:PutBucketPublicAccessBlock",
                "s3:PutBucketTagging",
                "s3:PutLifecycleConfiguration",
                "s3:PutObject",
                "sns:ConfirmSubscription",
                "sns:CreateTopic",
                "sns:DeleteTopic",
                "sns:GetTopicAttributes",
                "sns:ListTopics",
                "sns:Publish",
                "sns:SetTopicAttributes",
                "sns:Subscribe",
                "sns:Unsubscribe"
            ],
            "Resource": "*"
        }
    ]
}

```

#### Khởi tạo hạ tầng nền tảng trên giao diện quản trị AWS

Trong giai đoạn phát triển và kiểm thử hiện tại, toàn bộ tài nguyên nền tảng của hệ thống được khởi tạo thủ công trực tiếp trên giao diện quản trị **AWS Management Console** tại vùng dịch vụ **Bắc Virginia (`us-east-1`)** nhằm thuận tiện cho việc theo dõi, tinh chỉnh cấu hình và gỡ lỗi từng thành phần.

Thực hiện khởi tạo lần lượt 3 thành phần nền tảng sau:

1. **Tạo kho lưu trữ lịch sử cấu hình (Amazon S3):**
   + Truy cập dịch vụ **Amazon S3**, chọn **Tạo kho lưu trữ (Create bucket)** với tên `cspm-config-history-<account-id>-us-east-1`.
   + Giữ nguyên tùy chọn **Chặn toàn bộ truy cập công khai** và cấu hình quy tắc vòng đời tự động xóa các bản ghi cấu hình cũ sau 30 ngày.

![Tạo kho lưu trữ S3 trên giao diện quản trị](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.2-Prerequisite/S3.png)

2. **Tạo chủ đề thông báo và xác nhận hộp thư nhận cảnh báo (Amazon SNS):**
   + Truy cập dịch vụ **Amazon SNS**, tạo một chủ đề loại **Tiêu chuẩn (Standard)** đặt tên là `cspm-security-alerts`.
   + Tạo gói đăng ký mới với giao thức **Email**, nhập địa chỉ Gmail của quản trị viên bảo mật, sau đó mở hộp thư Gmail và nhấn xác nhận đăng ký trong thư gửi từ AWS.

![Tạo chủ đề SNS và xác nhận Gmail](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.2-Prerequisite/SNStopic.png)

3. **Tạo các vai trò phân quyền thực thi (AWS IAM):**
   + Khởi tạo thủ công 3 vai trò định danh riêng biệt theo nguyên tắc đặc quyền tối thiểu gồm: vai trò cho bộ ghi nhận cấu hình (`CSPM-AWSConfig-Role`), vai trò cho hàm đánh giá quy tắc (`CSPM-RuleEvaluator-Role`) và vai trò cho hàm định dạng cảnh báo (`CSPM-AlertFormatter-Role`).

![Khởi tạo các vai trò phân quyền IAM](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.2-Prerequisite/IAMroles.png)
