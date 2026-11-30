---
title: "Tối ưu chi phí AWS: Tự động hóa vòng đời EBS Snapshot với AWS DLM"
date: 2026-11-30
weight: 3
chapter: false
pre: " <b> 3.3. </b> "
---

# TỐI ƯU CHI PHÍ AWS: TỰ ĐỘNG HÓA VÒNG ĐỜI EBS SNAPSHOT VỚI AWS DLM

Bên cạnh chi phí máy chủ EC2, dung lượng lưu trữ **EBS Snapshot** là một trong những nguyên nhân phổ biến khiến hóa đơn AWS hàng tháng phình to âm thầm. Việc tạo snapshot định kỳ nhưng quên cấu hình tự động xóa, hoặc xóa EC2/EBS Volume nhưng để sót các bản sao lưu mồ côi (**Orphaned Snapshots**), khiến doanh nghiệp phải trả phí lưu trữ liên tục cho dữ liệu không còn sử dụng. **Amazon Data Lifecycle Manager (DLM)** là dịch vụ miễn phí của AWS giúp tự động hóa hoàn toàn vòng đời tạo và dọn dẹp snapshot.

Các điểm chính cần nắm:

- **Ngăn chặn lãng phí lưu trữ âm thầm:** Loại bỏ tình trạng tồn đọng hàng trăm bản backup cũ và các snapshot mồ côi sau khi xóa tài nguyên gốc.
- **Bước 1 — Gắn Tag cho EBS Volume:** Quy ước nhãn phân loại rõ ràng cho các ổ đĩa cần sao lưu (ví dụ: `Backup: Daily`).
- **Bước 2 — Tạo Lifecycle Policy trong DLM:** Truy cập **EC2 Console → Elastic Block Store → Lifecycle Manager**, chọn đúng Target tags ở Bước 1, thiết lập lịch chạy (ví dụ `0h` hàng ngày) và quy tắc lưu giữ (**Retention**, chẳng hạn chỉ giữ `7` bản gần nhất hoặc giữ trong `7` ngày để tự động xóa bản quá hạn).
- **Bước 3 — Tối ưu lưu trữ dài hạn với Archive Tier:** Với dữ liệu cần giữ `6`–`12` tháng phục vụ kiểm toán (**Compliance**), cấu hình thêm quy tắc tự động chuyển snapshot sang gói **EBS Snapshots Archive** sau `30` ngày để giảm đáng kể chi phí so với gói Standard.

Chỉ với khoảng 15–30 phút cấu hình một lần, hệ thống sẽ vận hành nhất quán theo nguyên tắc **Backup tự động – Xóa tự động**, giúp kiểm soát chặt chẽ chi phí lưu trữ trên AWS.

- **Bài viết gốc:** [AWS Study Group - Tối ưu chi phí AWS: Đừng để EBS Snapshot "đốt tiền" âm thầm](https://www.facebook.com/photo/?fbid=2585541341942536&set=gm.2354693815295577&idorvanity=660548818043427)
- **Hình ảnh minh họa:** ![EBS Snapshot DLM](https://quynhuong-iris.github.io/aws-serverless-cspm/images/Blog_3.png)
