---
title : "Giới thiệu"
date : 2026-11-30
weight : 1
chapter : false
pre : " <b> 5.1. </b> "
---

#### Giới thiệu về Hệ thống Quản lý Tư thế Bảo mật Đám mây Hướng sự kiện

+ Quản lý Tư thế Bảo mật Đám mây Hướng sự kiện không máy chủ là kiến trúc tự động hóa việc giám sát cấu hình và phát hiện sai lệch bảo mật theo thời gian thực trên nền tảng AWS. Hệ thống vận hành theo cơ chế phản ứng ngay khi có thay đổi tài nguyên mà không cần duy trì máy chủ kiểm tra chạy liên tục 24/7.
+ Giải pháp kết hợp bộ ghi nhận cấu hình tài nguyên của AWS với các hàm xử lý mã nguồn Python và bộ định tuyến sự kiện để phát hiện kịp thời 4 nhóm rủi ro cấu hình phổ biến trên **Amazon S3**, **Amazon EC2**, **Nhóm bảo mật mạng** và **Amazon RDS**, đồng thời gửi cảnh báo chi tiết tới hộp thư của quản trị viên bảo mật trong khoảng 30–90 giây.

#### Tổng quan về bài thực hành

Trong bài thực hành này, bạn sẽ xây dựng một kiến trúc không máy chủ gồm 5 phân vùng chức năng hoạt động khép kín trên vùng dịch vụ `us-east-1`:

+ **Lớp ghi nhận và đánh giá tuân thủ** sử dụng bộ ghi nhận cấu hình của AWS để theo dõi có chọn lọc các tài nguyên trọng yếu, lưu trữ lịch sử cấu hình vào kho lưu trữ đối tượng và kích hoạt hàm đánh giá quy tắc tùy chỉnh (kiểm tra thẻ bắt buộc trên máy chủ ảo, cổng mở công khai trên nhóm bảo mật, quyền truy cập công khai trên kho lưu trữ và cơ sở dữ liệu, kèm cơ chế miễn trừ theo thẻ `Exempt=true`).
+ **Lớp định tuyến và cảnh báo thời gian thực** sử dụng bộ định tuyến sự kiện để lọc duy nhất các trạng thái vi phạm tuân thủ, chuyển tiếp dữ liệu sang hàm biên soạn thông báo dễ đọc và gửi thư cảnh báo qua dịch vụ thông báo của AWS tới hộp thư quản trị viên. Toàn bộ quá trình được giám sát nhật ký thực thi, phân quyền theo nguyên tắc đặc quyền tối thiểu và theo dõi ngưỡng chi tiêu tự động.

![Tổng quan kiến trúc hệ thống](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/5-Workshop/5.1-Workshop-overview/cspm-architecture.jpg)
