---
title: "Worklog"
date: 2026-09-14
weight: 1
chapter: false
pre: " <b> 1. </b> "
---

Trang này tổng hợp toàn bộ nhật ký học tập, nghiên cứu và triển khai thực tế trong suốt kỳ thực tập tại **First Cloud AI Journey (FCAJ)**.

- **Cách thức hoàn thành:** Kết hợp giữa nghiên cứu tài liệu kiến trúc AWS, thực hành phòng lab theo từng lớp dịch vụ, lập trình tự động hóa bằng Python (`boto3`), kiểm thử kịch bản bảo mật thực tế trên môi trường `us-east-1` và ghi chép tiến độ hàng tuần.
- **Thời gian thực hiện:** Chương trình kéo dài **12 tuần** (từ ngày **14/09/2026** đến ngày **14/12/2026**).
- **Nội dung chính:** Đi từ nền tảng hạ tầng AWS, quản trị danh tính IAM, mạng VPC, bảo mật lưu trữ S3/RDS, giám sát tuân thủ với AWS Config cho đến thiết kế, lập trình, kiểm thử và hoàn thiện hệ thống **CSPM (Cloud Security Posture Management) Serverless hướng sự kiện** gửi cảnh báo thời gian thực về Gmail.

Chi tiết công việc và kết quả đạt được theo từng tuần được trình bày dưới đây:

**Tuần 1:** [Làm quen môi trường FCAJ, hạ tầng AWS cốt lõi và AWS CLI](1.1-week1/)

**Tuần 2:** [Quản trị định danh IAM theo nguyên tắc Least Privilege và thiết lập AWS Budgets](1.2-week2/)

**Tuần 3:** [Thiết kế mạng ảo Amazon VPC và phân tích rủi ro mở cổng Security Group](1.3-week3/)

**Tuần 4:** [Bảo vệ dữ liệu trên Amazon S3 và cơ sở dữ liệu Amazon RDS](1.4-week4/)

**Tuần 5:** [Triển khai AWS Config Recorder, lưu trữ lịch sử S3 và bật AWS Managed Rules](1.5-week5/)

**Tuần 6:** [Xây dựng đường ống cảnh báo hướng sự kiện với EventBridge, Lambda và SNS](1.6-week6/)

**Tuần 7:** [Thiết kế kiến trúc CSPM 5 lớp và khởi tạo khung mã nguồn Rule Evaluator](1.7-week7/)

**Tuần 8:** [Lập trình và triển khai Custom Rules cho EC2 Tags và Security Group Open Ports](1.8-week8/)

**Tuần 9:** [Hoàn thiện Custom Rules cho S3/RDS Public Access và hàm Alert Formatter](1.9-week9/)

**Tuần 10:** [Kiểm thử toàn diện 4 nhóm quy tắc, cơ chế miễn trừ Exempt=true và siết quyền IAM](1.10-week10/)

**Tuần 11:** [Chuẩn hóa sơ đồ kiến trúc Draw.io, viết tài liệu kỹ thuật và quay video demo](1.11-week11/)

**Tuần 12:** [Tổng rà soát sản phẩm, dọn dẹp tài nguyên và nộp báo cáo hoàn chỉnh](1.12-week12/)