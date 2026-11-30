---
title: "Worklog Tuần 4"
date: 2026-10-05
weight: 4
chapter: false
pre: " <b> 1.4. </b> "
---

### Mục tiêu tuần 4:

- Nắm vững các lớp phòng vệ dữ liệu trên Amazon S3 và cơ sở dữ liệu quan hệ Amazon RDS.
- Xác định rõ các thuộc tính cấu hình gây lộ dữ liệu công khai trên S3 Bucket và RDS DB Instance để đưa vào bộ quy tắc giám sát.

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Nghiên cứu cơ chế kiểm soát truy cập trên Amazon S3: Block Public Access (cấp Bucket & Account), Bucket Policy và ACLs <br> - Phân tích các sự cố rò rỉ dữ liệu thực tế do cấu hình sai quyền đọc/ghi công khai | 05/10/2026 | 05/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 3 | - Tìm hiểu mã hóa dữ liệu lưu trữ (SSE-S3, SSE-KMS) và bật S3 Versioning để chống xóa/ghi đè dữ liệu nhật ký <br> - Tìm hiểu thiết kế S3 Bucket chuyên dụng lưu trữ log kiểm toán | 06/10/2026 | 06/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 4 | - Nghiên cứu bảo mật cơ sở dữ liệu Amazon RDS: thuộc tính `PubliclyAccessible`, Subnet Group, mã hóa lưu trữ và Automated Backups <br> - Phân tích rủi ro khi đặt RDS ở trạng thái công khai trên Internet | 07/10/2026 | 07/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 5 | - **Thực hành:** <br>&emsp; + Tạo S3 Bucket bật đầy đủ 4 thiết lập Block Public Access và Bucket Versioning <br>&emsp; + Kiểm thử hành vi chặn truy cập khi thử gán Policy công khai | 08/10/2026 | 08/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 6 | - **Thực hành:** <br>&emsp; + Khởi tạo RDS DB Instance thử nghiệm ở chế độ Private (`PubliclyAccessible = false`) <br>&emsp; + Kiểm tra siêu dữ liệu cấu hình S3 và RDS qua AWS CLI để chuẩn bị cho bước tự động hóa | 09/10/2026 | 09/10/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Kết quả đạt được tuần 4:

- Hiểu rõ sự tương tác giữa S3 Block Public Access, Bucket Policy và ACL trong việc ngăn chặn truy cập trái phép.
- Nắm chắc cách cấu hình an toàn cho Amazon RDS, đặc biệt là việc giữ `PubliclyAccessible = false` và bật sao lưu tự động.
- Tổng hợp được bộ 4 nhóm tài nguyên mục tiêu cần giám sát liên tục: `AWS::S3::Bucket`, `AWS::EC2::Instance`, `AWS::EC2::SecurityGroup` và `AWS::RDS::DBInstance`.