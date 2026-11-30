---
title: "Worklog Tuần 1"
date: 2026-09-14
weight: 1
chapter: false
pre: " <b> 1.1. </b> "
---

### Mục tiêu tuần 1:

- Hòa nhập môi trường thực tập tại First Cloud AI Journey (FCAJ) và nắm bắt quy trình làm việc nhóm.
- Làm quen kiến trúc cốt lõi của AWS, thiết lập công cụ dòng lệnh (CLI) và tiếp cận tư duy Mô hình Trách nhiệm Chia sẻ (Shared Responsibility Model).

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Tham gia buổi định hướng đầu khóa cùng mentor và các thành viên FCAJ <br> - Tìm hiểu quy định báo cáo tiến độ, quy chuẩn đặt tên tài nguyên và bảo mật tài khoản thực tập | 14/09/2026 | 14/09/2026 | |
| 3 | - Nghiên cứu hạ tầng toàn cầu của AWS (Regions, Availability Zones, Edge Locations) <br> - Phân tích Mô hình Trách nhiệm Chia sẻ giữa AWS và khách hàng đối với cấu hình hạ tầng | 15/09/2026 | 15/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 4 | - Khởi tạo tài khoản AWS phục vụ thực hành <br> - Cài đặt AWS CLI v2 và cấu hình profile làm việc trên máy cá nhân <br> - **Thực hành:** <br>&emsp; + Tạo profile CLI bằng `aws configure` <br>&emsp; + Kiểm tra danh tính phiên làm việc qua `aws sts get-caller-identity` | 16/09/2026 | 16/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 5 | - Khảo sát nhóm dịch vụ hạ tầng trọng yếu dưới góc độ vận hành & bảo mật: <br>&emsp; + Amazon EC2 (Instance, AMI, EBS, Key Pair) <br>&emsp; + Amazon S3 & Amazon RDS ở mức tổng quan <br> - Tìm hiểu cơ chế gắn thẻ tài nguyên (Resource Tagging) phục vụ quản trị | 17/09/2026 | 17/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 6 | - **Thực hành:** <br>&emsp; + Khởi chạy máy ảo EC2 thử nghiệm trên Region `us-east-1` <br>&emsp; + Truy cập từ xa qua SSH và kiểm tra thông tin cấu hình qua AWS CLI <br>&emsp; + Dọn dẹp tài nguyên sau bài lab để tránh phát sinh chi phí ngoài ý muốn | 18/09/2026 | 18/09/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Kết quả đạt được tuần 1:

- Nắm vững ranh giới trách nhiệm bảo mật trên đám mây, đặc biệt là trách nhiệm của người dùng trong việc kiểm soát cấu hình dịch vụ (Security *in* the Cloud).
- Hoàn tất thiết lập tài khoản AWS và môi trường dòng lệnh AWS CLI v2 để thao tác song song với giao diện AWS Management Console.
- Thành thạo các lệnh CLI cơ bản phục vụ kiểm tra danh tính tài khoản, truy vấn thông tin Region và quản lý vòng đời máy ảo EC2.
- Hình thành thói quen gắn thẻ phân loại và thu hồi tài nguyên ngay sau mỗi phiên thực hành.