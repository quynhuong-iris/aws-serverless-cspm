---
title: "Event 3"
date: 2026-11-14
weight: 3
chapter: false
pre: " <b> 4.3. </b> "
---

# Bài thu hoạch “Cloud Mastery”

### Mục Đích Của Sự Kiện

- Tạo không gian giao lưu học thuật và chia sẻ kiến thức thực tế về kiến trúc hạ tầng đám mây AWS dành riêng cho sinh viên Đại học FPT.
- Giúp sinh viên hệ thống hóa bức tranh tổng thể về cách thiết kế, vận hành và tối ưu hóa hạ tầng Cloud trong môi trường doanh nghiệp.
- Rèn luyện tác phong kỷ luật, tính chuyên nghiệp thông qua hoạt động chính thức của nhà trường (tham dự đầy đủ, đúng giờ và tương tác trực tiếp với diễn giả).
- Kết nối cộng đồng sinh viên yêu thích hạ tầng đám mây, DevOps và An toàn thông tin tại TP.HCM.

### Danh Sách Diễn Giả & Điều Phối

- **Đội ngũ kỹ sư, kiến trúc sư giải pháp và các anh chị mentor từ cộng đồng AWS / First Cloud AI Journey:** Chia sẻ kiến thức chuyên sâu về hạ tầng AWS và giải đáp thắc mắc kỹ thuật.
- **Đại diện ban tổ chức chương trình dành cho sinh viên FPT:** Điều phối hoạt động tại Tầng 26, Tòa nhà Bitexco.
*(Ghi chú: Bạn có thể bổ sung thêm họ tên cụ thể của diễn giả trình bày chính trong buổi nếu có ghi chú lại).*

### Nội Dung Nổi Bật

#### Tổng quan kiến trúc hạ tầng cốt lõi trên AWS

- Hệ thống hóa các thành phần nền tảng của một hạ tầng Cloud chuẩn chỉnh: quy hoạch mạng ảo **Amazon VPC** (Public/Private Subnets, Route Tables, NAT Gateway), lớp tính toán (**Amazon EC2**, kiến trúc **Serverless** với AWS Lambda) và lớp lưu trữ/cơ sở dữ liệu (**Amazon S3**, **Amazon RDS**).
- Phân tích cách các dịch vụ giao tiếp với nhau an toàn trong mạng nội bộ thay vì phơi bày trực tiếp ra Internet công cộng.

#### Thiết kế hạ tầng có tính sẵn sàng cao và tối ưu chi phí

- Thảo luận về cách phân bổ tài nguyên qua nhiều Availability Zones (AZ) để giảm thiểu rủi ro gián đoạn dịch vụ khi xảy ra sự cố cục bộ.
- Chia sẻ kinh nghiệm quản lý tài nguyên hiệu quả, tận dụng các dịch vụ quản lý sẵn (Managed Services) và theo dõi chi phí để tránh lãng phí ngân sách vận hành.

#### Bảo mật hạ tầng và quản trị truy cập trên đám mây

- Nhấn mạnh tầm quan trọng của **AWS IAM** (nguyên tắc đặc quyền tối thiểu – Least Privilege), phân lớp tường lửa với **Security Groups / Network ACLs** và mã hóa dữ liệu.
- Chỉ ra những lỗi cấu hình hạ tầng phổ biến mà người mới thường mắc phải như mở cổng quản trị rộng (`0.0.0.0/0`), lưu cứng khóa truy cập trong mã nguồn hoặc quên bật cơ chế ghi nhật ký giám sát.

#### Kinh nghiệm thực chiến và lộ trình phát triển năng lực Cloud

- Chia sẻ các tình huống xử lý sự cố thực tế trong quá trình triển khai dự án trên AWS.
- Gợi ý lộ trình học tập từ kiến thức nền tảng đến thực hành xây dựng các dự án thực tế dành cho sinh viên công nghệ thông tin và an toàn thông tin.

### Những Gì Học Được

#### Tư Duy Thiết Kế Hạ Tầng & Bảo Mật

- **Hiểu sâu cách hạ tầng vận hành trước khi bảo vệ:** Là sinh viên ngành An toàn thông tin, buổi chia sẻ giúp mình nhận ra rằng muốn cấu hình phòng thủ hay viết quy tắc giám sát tuân thủ chính xác thì trước hết phải nắm vững kiến trúc mạng, định tuyến và luồng dữ liệu của từng dịch vụ AWS.
- **Phòng thủ theo chiều sâu (Defense in Depth):** Bảo mật hạ tầng Cloud không chỉ dựa vào một lớp duy nhất mà là sự kết hợp đồng bộ giữa phân quyền định danh (IAM), cô lập mạng (VPC/Security Group) và giám sát cấu hình liên tục.

#### Kiến Thức Kỹ Thuật Thực Tế

- Củng cố cách lựa chọn mô hình triển khai phù hợp giữa máy chủ ảo truyền thống (EC2) và kiến trúc hướng sự kiện không máy chủ (Serverless) tùy theo bài toán thực tế.
- Nắm thêm nhiều lưu ý thực hành quan trọng giúp hạn chế lỗi cấu hình sai ngay từ bước khởi tạo tài nguyên.

#### Tác Phong Chuyên Nghiệp & Định Hướng Nghề Nghiệp

- Việc tham gia một hoạt động chính thức yêu cầu đăng ký qua portal, điểm danh đúng giờ và tham dự trọn vẹn giúp mình rèn luyện sự nghiêm túc, tôn trọng thời gian của diễn giả và ban tổ chức.
- Thêm tự tin khi trao đổi chuyên môn và nhận thấy sự giao thoa rất lớn giữa kiến trúc hạ tầng AWS với chuyên ngành An toàn thông tin mà mình đang theo đuổi.

### Ứng Dụng Vào Học Tập Và Công Việc

- **Hoàn thiện dự án thực tập CSPM Serverless:** Đối chiếu trực tiếp các lưu ý về cấu hình mạng, phân quyền IAM và quản trị tài nguyên được chia sẻ tại buổi học để rà soát, gia cố lại hệ thống giám sát cấu hình AWS đang triển khai.
- **Áp dụng vào đồ án môn học tại trường:** Thiết kế kiến trúc mạng tách bạch Public/Private Subnet và áp dụng nguyên tắc Least Privilege cho các bài tập lớn có sử dụng dịch vụ đám mây.
- **Duy trì thói quen kiểm tra cấu hình và chi phí:** Chủ động thiết lập cảnh báo ngân sách, gắn thẻ phân loại tài nguyên (Tagging) và thu hồi tài nguyên thử nghiệm sau mỗi buổi thực hành.

### Trải Nghiệm Trong Sự Kiện

Tham gia buổi **“Cloud Mastery”** vào thứ Bảy ngày **14/11/2026** tại **Tầng 26, Tòa Bitexco** là một trải nghiệm học tập rất nghiêm túc và giàu năng lượng đối với mình. Dù lịch học năm 3 khá bận rộn, việc sắp xếp thời gian tham dự đầy đủ từ đầu đến cuối buổi đã mang lại cho mình nhiều giá trị thiết thực:

#### Không gian học thuật tập trung và chất lượng

- Địa điểm tổ chức tại Tầng 26 tòa Bitexco với quy mô giới hạn chỗ ngồi giúp không khí buổi chia sẻ rất tập trung, dễ theo dõi nội dung trên màn hình và thuận tiện đặt câu hỏi trực tiếp.
- Các diễn giả trình bày rõ ràng, đi từ kiến trúc tổng thể đến các tình huống thực tế dễ gặp khi làm dự án.

#### Kết nối với cộng đồng sinh viên FPT cùng đam mê

- Buổi giao lưu quy tụ nhiều bạn sinh viên FPT ở các khóa và chuyên ngành khác nhau (Kỹ thuật phần mềm, Trí tuệ nhân tạo, An toàn thông tin), tạo cơ hội để mình trao đổi góc nhìn đa chiều giữa người xây dựng hệ thống và người bảo vệ hệ thống.
- Qua phần thảo luận, mình học hỏi được thêm kinh nghiệm tự học, cách đọc tài liệu AWS và phương pháp gỡ lỗi hạ tầng từ các anh chị đi trước.

#### Bài học rút ra

- **Kỷ luật và sự chủ động tạo nên khác biệt:** Tham gia nghiêm túc các hoạt động chuyên môn của trường và cộng đồng giúp tích lũy kiến thức thực tế nhanh hơn nhiều so với chỉ tự đọc tài liệu rời rạc.
- **Nắm chắc nền tảng hạ tầng là bàn đạp cho Cloud Security:** Khi hiểu rõ cách một hệ thống AWS được dựng lên và vận hành, việc phát hiện điểm yếu cấu hình và đề xuất giải pháp khắc phục sẽ trở nên logic và hiệu quả hơn.

#### Một số hình ảnh khi tham gia sự kiện

![Check-in tại sự kiện Cloud Mastery](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/event3_1.jpg)

![Không khí chia sẻ kiến thức hạ tầng AWS tại Cloud Mastery](https://github.com/quynhuong-iris/aws-serverless-cspm/blob/main/static/images/event3_2.jpg)

> Tổng thể, buổi **“Cloud Mastery”** đã mang lại cho mình cái nhìn hệ thống và thực tế hơn về kiến trúc hạ tầng AWS, đồng thời củng cố thêm nền tảng tư duy để mình tự tin phát triển chuyên sâu theo hướng bảo mật đám mây.
