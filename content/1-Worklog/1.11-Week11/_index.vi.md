---
title: "Worklog Tuần 11"
date: 2026-11-23
weight: 11
chapter: false
pre: " <b> 1.11. </b> "
---

### Mục tiêu tuần 11:

- Hoàn thiện sơ đồ kiến trúc kỹ thuật chuẩn AWS (Draw.io), chuỗi tài liệu kỹ thuật/blog chia sẻ kinh nghiệm và kịch bản kiểm thử.
- Quay và dựng hoàn chỉnh video demo thực tế quá trình phát hiện lỗi cấu hình và gửi cảnh báo về Gmail.

### Các công việc cần triển khai trong tuần này:

| Thứ | Công việc | Ngày bắt đầu | Ngày hoàn thành | Nguồn tài liệu |
| --- | --- | --- | --- | --- |
| 2 | - Chuẩn hóa sơ đồ kiến trúc trên Draw.io theo đúng chuẩn biểu tượng AWS: phân tách 5 khung vùng (`AWS Cloud`, `Region us-east-1`, `Monitoring & Logging`, `Security & Identity`, `FinOps & Cost`), đánh số luồng `1`–`9` và phân biệt nét liền/nét đứt | 23/11/2026 | 23/11/2026 | |
| 3 | - Biên soạn tài liệu kỹ thuật chuyên sâu và bài viết tổng quan về kiến trúc **Event-Driven Serverless CSPM trên AWS**, kèm hướng dẫn triển khai và bộ test case kiểm thử | 24/11/2026 | 24/11/2026 | |
| 4 | - Xây dựng kịch bản quay video demo chi tiết: chuẩn bị tài nguyên mẫu sạch, sắp xếp bố cục màn hình đối chiếu trực tiếp AWS Config, CloudWatch Logs và Gmail | 25/11/2026 | 25/11/2026 | |
| 5 | - **Thực hành:** <br>&emsp; + Quay video demo thực tế các tình huống mở sai port Security Group (`0.0.0.0/0`), tắt Block Public Access S3, bật Public RDS và chứng minh cơ chế miễn trừ `Exempt=true` <br>&emsp; + Biên tập video, tối ưu nhịp độ và kiểm tra chất lượng hiển thị | 26/11/2026 | 26/11/2026 | |
| 6 | - **Thực hành:** <br>&emsp; + Rà soát bảo mật kho mã nguồn và hình ảnh sơ đồ (che/ẩn thông tin nhạy cảm như Account ID thật trước khi công khai) <br>&emsp; + Hoàn thiện tài liệu `README.md` và cấu trúc thư mục bàn giao | 27/11/2026 | 27/11/2026 | |

### Kết quả đạt được tuần 11:

- Hoàn tất bản vẽ kiến trúc hệ thống sắc nét, chuẩn xác về mặt logic luồng dữ liệu đồng bộ/bất đồng bộ và phân vùng dịch vụ.
- Hoàn thành bộ tài liệu kỹ thuật, bài viết chia sẻ kiến trúc và bảng kịch bản kiểm thử đầy đủ.
- Xuất bản thành công video demo chứng minh hệ thống phát hiện sai lệch cấu hình và gửi cảnh báo về Gmail theo thời gian thực.