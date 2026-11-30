---
title: "Worklog Tuần 2"
date: 2026-09-21
weight: 2
chapter: false
pre: " <b> 1.2. </b> "
---

### Mục tiêu tuần 2:

- Thiết lập nền tảng quản trị định danh và phân quyền chặt chẽ với AWS IAM theo nguyên tắc Đặc quyền tối thiểu (Least Privilege).
- Chủ động thiết lập lớp phòng vệ chi phí (FinOps) ngay từ đầu bằng AWS Budgets để giám sát mức tiêu thụ dịch vụ toàn tài khoản.

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Gia cố bảo mật tài khoản Root: kích hoạt MFA và loại bỏ hoàn toàn Access Key của Root <br> - Phân tích cấu trúc định danh IAM: Users, Groups, Roles và các loại Policies | 21/09/2026 | 21/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 3 | - Nghiên cứu cấu trúc JSON của IAM Policy (`Effect`, `Action`, `Resource`, `Condition`) <br> - Phân tích rủi ro khi lạm dụng quyền đại diện (`*`) trong môi trường vận hành thực tế | 22/09/2026 | 22/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 4 | - Tìm hiểu cơ chế cấp quyền tạm thời qua IAM Roles và AWS STS (`AssumeRole`) <br> - Tìm hiểu công cụ IAM Access Analyzer để phát hiện tài nguyên chia sẻ ngoài ý muốn | 23/09/2026 | 23/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 5 | - **Thực hành:** <br>&emsp; + Tạo tài khoản quản trị ngày thường thay thế Root và thiết lập Password Policy <br>&emsp; + Viết custom IAM Policy giới hạn quyền theo từng dịch vụ và kiểm thử bằng IAM Policy Simulator | 24/09/2026 | 24/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 6 | - **Thực hành:** <br>&emsp; + Cấu hình **AWS Budgets** thiết lập ngưỡng cảnh báo chi phí tự động gửi về Gmail <br>&emsp; + Kích hoạt IAM Access Analyzer và rà soát báo cáo phân quyền ban đầu | 25/09/2026 | 25/09/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Kết quả đạt được tuần 2:

- Khóa chặt tài khoản Root bằng MFA và chuyển toàn bộ thao tác thực hành sang tài khoản IAM có phân quyền rõ ràng.
- Đọc hiểu và tự viết được IAM Policy dạng JSON có điều kiện ràng buộc, biết dùng IAM Policy Simulator để xác minh quyền trước khi áp dụng.
- Thiết lập thành công **AWS Budgets** theo dõi dữ liệu chi phí (`Cost & Usage Data`), tạo rào chắn an toàn tài chính cho toàn bộ quá trình phát triển dự án sau này.