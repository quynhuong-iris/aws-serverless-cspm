---
title: "Worklog Tuần 7"
date: 2026-10-26
weight: 7
chapter: false
pre: " <b> 1.7. </b> "
---

### Mục tiêu tuần 7:

- Chốt thiết kế kiến trúc tổng thể cho dự án **Event-Driven Serverless CSPM trên AWS** theo mô hình 5 phân vùng và luồng xử lý 9 bước.
- Xây dựng khung mã nguồn chuẩn (project skeleton) cho hàm `Lambda: Rule Evaluator` (`CSPM-CONFIG-RULE-EVALUATOR`) với cấu trúc module hóa từng quy tắc.

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Thiết kế kiến trúc 5 lớp cho hệ thống CSPM: `AWS Cloud`, `Region us-east-1`, `Monitoring & Logging`, `Security & Identity` và `FinOps & Cost` <br> - Phân định rõ luồng xử lý đồng bộ (nét liền) và bất đồng bộ (nét đứt) từ bước `1` đến bước `9` | 26/10/2026 | 26/10/2026 | |
| 3 | - Phân tích chi tiết payload `invokingEvent` và `resultToken` mà AWS Config truyền sang Custom Lambda Rule khi kích hoạt đánh giá (`Invoke Custom Rules`) <br> - Thiết kế cơ chế định tuyến tự động theo `configRuleName` bên trong `lambda_function.py` | 27/10/2026 | 27/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| 4 | - Thiết kế cơ chế miễn trừ linh hoạt bằng thẻ tài nguyên (`Exempt=true`) áp dụng thống nhất trước khi chấm lỗi vi phạm <br> - Quy hoạch 4 module quy tắc độc lập trong thư mục `rules/` | 28/10/2026 | 28/10/2026 | |
| 5 | - **Thực hành:** <br>&emsp; + Khởi tạo cấu trúc thư mục mã nguồn `CSPM-CONFIG-RULE-EVALUATOR` gồm `lambda_function.py` và package `rules/` <br>&emsp; + Viết hàm điều phối chính và hàm gọi `config.put_evaluations()` trả kết quả về AWS Config | 29/10/2026 | 29/10/2026 | |
| 6 | - **Thực hành:** <br>&emsp; + Đóng gói và triển khai bản dựng đầu tiên lên AWS Lambda, kết nối thử nghiệm với một Custom Config Rule <br>&emsp; + Xác minh nhật ký thực thi (`Execution Logs`) đổ về Amazon CloudWatch Logs | 30/10/2026 | 30/10/2026 | |

### Kết quả đạt được tuần 7:

- Hoàn thiện bản thiết kế kiến trúc hệ thống CSPM Serverless hoàn chỉnh, tách bạch rạch ròi dịch vụ cấp vùng (`Region`) và dịch vụ cấp tài khoản (`Global`).
- Xây dựng xong bộ khung mã nguồn `CSPM-CONFIG-RULE-EVALUATOR` sạch sẽ, dễ mở rộng thêm rule mới chỉ bằng cách bổ sung file vào thư mục `rules/`.
- Kết nối thành công vòng lặp hai chiều giữa AWS Config và Lambda (`4a: Invoke Custom Rules` và `4b: put_evaluations`).