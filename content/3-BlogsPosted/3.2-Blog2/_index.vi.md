---
title: "Tự dựng hệ thống CSPM Serverless trên AWS cảnh báo về Slack"
date: 2026-11-30
weight: 2
chapter: false
pre: " <b> 3.2. </b> "
---

# TỰ DỰNG HỆ THỐNG CSPM SERVERLESS TRÊN AWS CẢNH BÁO VỀ SLACK

Việc vô tình mở cổng SSH (`22`) ra `0.0.0.0/0` để debug hoặc tắt nhầm Block Public Access trên S3 Bucket có thể khiến hạ tầng bị bot quét phát hiện chỉ sau vài phút. Thay vì tốn kém chi phí cho các bộ CSPM thương mại hoặc bật toàn bộ AWS Config + Security Hub trên quy mô nhỏ, bạn có thể tự xây dựng hệ thống giám sát hướng sự kiện (Event-Driven) bằng các dịch vụ Serverless gốc của AWS để phát hiện và gửi cảnh báo về Slack chỉ sau 5–15 giây với chi phí vận hành rất thấp.

### Các điểm chính cần nắm:

- **Luồng xử lý hướng sự kiện (Event-Driven):** `[Thao tác trên AWS]` ➔ `[CloudTrail]` (ghi nhận API call) ➔ `[EventBridge]` (lọc đúng sự kiện rủi ro) ➔ `[AWS Lambda]` (phân tích chi tiết) ➔ `[Slack]` (gửi cảnh báo tức thì).
- **Lọc sự kiện chính xác trên EventBridge:** Dùng Custom Event Pattern bắt các hành động mở quyền Security Group (`AuthorizeSecurityGroupIngress`, `ModifySecurityGroupRules`) để tránh nhiễu và tiết kiệm chi phí gọi Lambda.
- **Phân tích định danh vi phạm bằng Lambda (Python):** Kiểm tra payload JSON từ CloudTrail xem có mở dải `0.0.0.0/0` hoặc `::/0` trên các cổng nhạy cảm (`22`, `3389`, hoặc `-1` toàn bộ port) không, đồng thời trích xuất ARN của IAM User/Role thao tác để định danh trực tiếp trên kênh Slack.
- **Dễ dàng mở rộng sang nhiều dịch vụ trọng yếu:** Bổ sung thêm Event Pattern cho S3 (`PutBucketPublicAccessBlock`, `PutBucketPolicy`), IAM (`CreateUser`, `AttachUserPolicy`), RDS (`ModifyDBInstance`) và CloudTrail (`StopLogging` nhằm phát hiện hành vi tắt log xóa dấu vết).

**Kinh nghiệm triển khai thực tế:** Dù Lambda có thể gọi ngược lại API để tự động thu hồi cấu hình sai (Auto-remediation), bạn nên vận hành ở chế độ chỉ cảnh báo trong 2–3 tuần đầu để lọc cảnh báo giả, sau đó chỉ bật tự động xử lý trên các tài nguyên gắn thẻ `Environment=Production` nhằm tránh ảnh hưởng đến đội ngũ phát triển đang thử nghiệm trên môi trường Sandbox.

---

### Hình ảnh minh họa

![Luồng hoạt động hệ thống CSPM Serverless cảnh báo về Slack](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/Blog_2.png)

---

### Link bài đăng

- **Link bài đăng:** [Xem bài viết gốc trên Facebook](https://www.facebook.com/photo?fbid=2585319618631375&set=gm.2354448235320135&idorvanity=660548818043427)

---

### Hướng dẫn triển khai

- **Tóm tắt các bước thực hiện nhanh:**
  1. **Bật AWS CloudTrail:** Đảm bảo tài khoản có ít nhất 1 Trail đang hoạt động và bật ghi nhận **Management Events** (chế độ `Write`).
  2. **Tạo Rule lọc trên Amazon EventBridge:** Cấu hình Custom Event Pattern lọc `source: ["aws.ec2"]` với các sự kiện `AuthorizeSecurityGroupIngress` và `ModifySecurityGroupRules`.
  3. **Viết hàm AWS Lambda & kết nối Slack:** Triển khai hàm Python kiểm tra dải IP `0.0.0.0/0` / `::/0`, các port nhạy cảm (`22`, `3389`, `-1`), trích xuất ARN người thực hiện và gửi thông báo qua Slack Webhook.
