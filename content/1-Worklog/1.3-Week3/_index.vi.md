---
title: "Worklog Tuần 3"
date: 2026-09-28
weight: 3
chapter: false
pre: " <b> 1.3. </b> "
---

### Mục tiêu tuần 3:

- Nắm vững kiến trúc mạng ảo Amazon VPC và cơ chế kiểm soát lưu lượng ở cấp độ Subnet lẫn Instance.
- Phân tích chuyên sâu các rủi ro mở cổng mạng trên Security Group (`0.0.0.0/0`), làm tiền đề xây dựng quy tắc kiểm tra tự động sau này.

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Nghiên cứu kiến trúc Amazon VPC: quy hoạch dải IP CIDR, phân tách Public/Private Subnet <br> - Tìm hiểu cơ chế định tuyến qua Route Tables, Internet Gateway và NAT Gateway | 28/09/2026 | 28/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 3 | - So sánh cơ chế lọc gói tin của Security Groups (Stateful) và Network ACLs (Stateless) <br> - Phân tích các kịch bản lộ dịch vụ nguy hiểm khi mở cổng SSH (`22`), RDP (`3389`) hoặc cổng cơ sở dữ liệu ra `0.0.0.0/0` | 29/09/2026 | 29/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 4 | - Tìm hiểu VPC Endpoints (Gateway & Interface) giúp giữ lưu lượng truy cập nội bộ AWS trong mạng riêng <br> - Khảo sát VPC Flow Logs phục vụ giám sát lưu lượng kết nối mạng | 30/09/2026 | 30/09/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 5 | - **Thực hành:** <br>&emsp; + Dựng kiến trúc VPC đa tầng (Public & Private Subnet) trên `us-east-1` <br>&emsp; + Cấu hình Route Table và triển khai EC2 vào đúng phân vùng mạng | 01/10/2026 | 01/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 6 | - **Thực hành:** <br>&emsp; + Mô phỏng cấu hình Security Group mở cổng sai quy định (`0.0.0.0/0`) và thu hẹp về dải IP an toàn <br>&emsp; + Truy xuất cấu hình JSON của Security Group qua lệnh `aws ec2 describe-security-groups` | 02/10/2026 | 02/10/2026 | <https://cloudjourney.awsstudygroup.com/> |

### Kết quả đạt được tuần 3:

- Thiết kế và triển khai thành công mô hình VPC phân lớp rõ ràng giữa vùng công cộng và vùng nội bộ.
- Hiểu sâu cấu trúc thuộc tính `IpPermissions` của Security Group khi truy vấn qua API/CLI, nhận diện chính xác các mẫu cấu hình mở cổng trái phép ra toàn Internet.
- Phân biệt rõ phạm vi bảo vệ của Security Group bao bọc quanh EC2 Instance so với NACL ở cấp Subnet.