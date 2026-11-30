---
title: "Bản đề xuất"
date: 2026-09-14
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

# Event-Driven Serverless CSPM on AWS
### Giải pháp quản lý tư thế bảo mật đám mây hướng sự kiện và tối ưu chi phí theo thời gian thực

---

### 1. Tóm tắt điều hành

Hệ thống **Event-Driven Serverless CSPM (Cloud Security Posture Management)** được thiết kế nhằm tự động hóa việc giám sát cấu hình và phát hiện sai lệch bảo mật trên môi trường AWS theo thời gian thực. Giải pháp tập trung bảo vệ 4 nhóm tài nguyên hạ tầng trọng yếu gồm **Amazon S3**, **Amazon EC2**, **Security Groups** và **Amazon RDS**, đồng thời có khả năng mở rộng sang nhiều tài khoản AWS thông qua AWS Config Aggregator. Bằng cách tận dụng các dịch vụ Serverless gốc của AWS (`AWS Config`, `Amazon EventBridge`, `AWS Lambda`, `Amazon SNS`), hệ thống hạn chế sự phụ thuộc vào máy chủ chạy 24/7 và các công cụ thương mại đắt đỏ, giúp gửi cảnh báo vi phạm chi tiết tới hộp thư Gmail của quản trị viên bảo mật (`Security Admin`) chỉ sau khoảng 30–90 giây kể từ lúc phát sinh thay đổi cấu hình.

---

### 2. Tuyên bố vấn đề

#### Vấn đề hiện tại
- **Độ trễ trong kiểm tra thủ công:** Việc rà soát cấu hình bằng tay hoặc chạy script quét định kỳ theo giờ tạo ra khoảng trống rủi ro lớn giữa thời điểm kỹ sư DevOps thay đổi hạ tầng và lúc đội ngũ bảo mật phát hiện sự cố (ví dụ mở nhầm cổng SSH `22` ra `0.0.0.0/0` hoặc tắt Block Public Access trên S3).
- **Chi phí công cụ thương mại cao:** Các nền tảng CSPM bên thứ ba thường yêu cầu chi phí bản quyền lớn, vượt quá ngân sách của các đội ngũ kỹ thuật quy mô nhỏ, startup hoặc môi trường nghiên cứu/thực tập.
- **Tình trạng bội thực cảnh báo (Alert Fatigue):** Các hệ thống giám sát thông thường dễ gửi tràn lan cả thông báo hợp lệ lẫn bản tin JSON kỹ thuật khó đọc, khiến quản trị viên bỏ sót các cảnh báo nghiêm trọng.

#### Giải pháp
Hệ thống sử dụng **AWS Config** làm lớp ghi nhận và kiểm toán cấu hình có chọn lọc (9 rules tổng cộng gồm các AWS Managed Rules và Custom Rules), kết hợp với **AWS Lambda (`Rule Evaluator`)** để chấm điểm tuân thủ theo 4 bộ quy tắc tùy chỉnh (`check-ec2-tags`, `check-sg-ports`, `check-s3-public`, `check-rds-public`) có hỗ trợ cơ chế miễn trừ theo thẻ (`Exempt=true`). Khi phát hiện tài nguyên chuyển sang trạng thái vi phạm, **Amazon EventBridge** lọc chính xác các sự kiện `NON_COMPLIANT` và kích hoạt **AWS Lambda (`Alert Formatter`)** biên soạn nội dung cảnh báo mạch lạc, sau đó xuất bản qua **Amazon SNS (`cspm-security-alerts`)** tới Gmail. Toàn bộ nhật ký thực thi được gom tập trung về **Amazon CloudWatch Logs**, phân quyền chặt chẽ bằng **AWS IAM** và giám sát ngân sách qua **AWS Budgets**.

#### Lợi ích và hoàn vốn đầu tư (ROI)
- **Giá trị vận hành & bảo mật:** Rút ngắn thời gian phát hiện sai lệch cấu hình từ hàng giờ/ngày xuống dưới 2 phút; cung cấp đầy đủ thông tin định danh tài nguyên và chi tiết vi phạm ngay trong email cảnh báo.
- **Hiệu quả chi phí:** Chi phí vận hành ước tính khoảng **$1,42/tháng** (**~$17,04/năm**) trong năm đầu tiên có Free Tier, và khoảng **$1,60/tháng** (**~$19,20/năm**) từ năm thứ 2 trở đi. Khi mở rộng quy mô giám sát (ví dụ thêm 100 EC2 instance chỉ tăng thêm khoảng **$0,30/tháng** cho AWS Config), hệ thống vẫn duy trì mức chi phí rất thấp so với các giải pháp thương mại, giúp tối ưu ngân sách và tiết kiệm đáng kể thời gian rà soát thủ công.

---

### 3. Kiến trúc giải pháp

![Kiến trúc hệ thống Event-Driven Serverless CSPM trên AWS](https://quynhuong-iris.github.io/aws-serverless-cspm/images/2-Proposal/cspm-architecture.jpg)

Hệ thống áp dụng kiến trúc **Serverless hướng sự kiện 5 phân vùng** (`AWS Cloud`, `Region us-east-1`, `Monitoring & Logging`, `Security & Identity`, `FinOps & Cost`) với luồng dữ liệu khép kín gồm **9 bước**:

#### Dịch vụ AWS sử dụng
- **AWS Config (Regional):** Ghi nhận thay đổi cấu hình có chọn lọc, chạy 9 rules (bao gồm AWS Managed Rules và 4 Custom Lambda Rules) trên nhóm tài nguyên mục tiêu.
- **Amazon S3 — `S3 Config Bucket` (Regional):** Lưu trữ bất đồng bộ các bản chụp lịch sử cấu hình (`Config History`) phục vụ truy vết và kiểm toán lâu dài.
- **AWS Lambda (Regional — 2 hàm):**
  - `Lambda: Rule Evaluator` (`CSPM-CONFIG-RULE-EVALUATOR`): Phân tích `ConfigurationItem`, kiểm tra thẻ miễn trừ `Exempt=true` và trả kết quả đánh giá qua `config:PutEvaluations`.
  - `Lambda: Alert Formatter`: Trích xuất thông tin vi phạm từ payload EventBridge, định dạng bản tin dễ đọc và gọi `sns:Publish`.
- **Amazon EventBridge (Regional):** Tiếp nhận `Compliance Change Event` từ AWS Config và lọc duy nhất các sự kiện có trạng thái `NON_COMPLIANT`.
- **Amazon SNS — `cspm-security-alerts` (Regional):** Phân phối thông báo cảnh báo qua giao thức Email tới `Security Admin (Gmail)`.
- **Amazon CloudWatch Logs (Regional):** Thu thập `Execution Logs` bất đồng bộ từ cả hai hàm Lambda để giám sát và gỡ lỗi.
- **AWS IAM (Global):** Quản lý phân quyền tối thiểu (Least Privilege) tách biệt Execution Role cho từng hàm Lambda và dịch vụ AWS Config.
- **AWS Budgets (Global):** Theo dõi `Cost & Usage Data` toàn tài khoản và gửi cảnh báo sớm khi chi tiêu chạm ngưỡng dự kiến.

#### Thiết kế thành phần
- **Lớp phát hiện & lưu vết:** Khi `DevOps / Cloud Engineer` thay đổi hạ tầng, AWS Config ghi nhận trạng thái mới, lưu lịch sử vào `S3 Config Bucket` và kích hoạt đánh giá tuân thủ.
- **Lớp đánh giá tùy chỉnh:** `Lambda: Rule Evaluator` điều phối tới 4 module kiểm tra độc lập trong gói `rules/` (`check_ec2_required_tags.py`, `check_sg_open_ports.py`, `check_s3_public.py`, `check_rds_public.py`) trước khi gửi kết quả về lại AWS Config.
- **Lớp định tuyến & cảnh báo:** EventBridge bỏ qua các sự kiện `COMPLIANT`, chuyển sự kiện vi phạm sang `Lambda: Alert Formatter` để gửi email cảnh báo qua SNS.
- **Lớp quản trị & giám sát:** CloudWatch Logs, IAM và Budgets bao bọc toàn bộ vòng đời vận hành, đảm bảo tính minh bạch, an toàn phân quyền và kiểm soát ngân sách.

---

### 4. Triển khai kỹ thuật

#### Các giai đoạn triển khai
1. **Nghiên cứu nền tảng & thiết kế kiến trúc (Tuần 1–7):** Nắm vững dịch vụ AWS cốt lõi (EC2, IAM, VPC, S3, RDS, Config, EventBridge, Lambda, SNS), thiết kế sơ đồ kiến trúc 5 lớp và khung mã nguồn module hóa.
2. **Ước tính chi phí & tối ưu phạm vi ghi nhận (Tuần 2 & Tuần 5):** Thiết lập AWS Budgets, cấu hình AWS Config Recorder chỉ theo dõi nhóm tài nguyên trọng yếu thay vì bật toàn bộ dịch vụ để kiểm soát số lượng Configuration Items (CIs).
3. **Phát triển mã nguồn & phân quyền bảo mật (Tuần 7–9):** Lập trình 4 Custom Rules bằng Python (`boto3`), tích hợp cơ chế miễn trừ `Exempt=true`, xây dựng hàm `Alert Formatter` và tách riêng IAM Execution Role theo nguyên tắc Least Privilege.
4. **Kiểm thử kịch bản thực tế & đóng gói tài liệu (Tuần 10–12):** Chạy bộ kiểm thử QA (`TC-EC2`, `TC-SG`, `TC-S3`, `TC-RDS`), quay video demo thực tế, hoàn thiện tài liệu kỹ thuật trên Hugo và dọn dẹp tài nguyên lab.

#### Yêu cầu kỹ thuật
- **Môi trường triển khai:** Tài khoản AWS hoạt động trên Region `us-east-1`, cài đặt AWS CLI v2 và Python 3.12+ kèm thư viện `boto3`.
- **Cấu trúc mã nguồn:** Tổ chức theo mô hình module hóa (`lambda_function.py` điều phối gói `rules/`) giúp dễ dàng bổ sung quy tắc mới mà không ảnh hưởng luồng xử lý chung.
- **Bảo mật vận hành:** Không lưu cứng thông tin xác thực hoặc ARN nhạy cảm trong mã nguồn (sử dụng biến môi trường Lambda và IAM Role); ẩn thông tin định danh tài khoản thật trên tài liệu công khai.

---

### 5. Lộ trình & Mốc triển khai

- **Tháng 1 (Tuần 1–4 | 14/09/2026 – 09/10/2026):** Làm quen môi trường FCAJ, thiết lập AWS CLI, gia cố IAM & AWS Budgets, thực hành mạng VPC, Security Group và bảo mật lưu trữ S3/RDS.
- **Tháng 2 (Tuần 5–8 | 12/10/2026 – 06/11/2026):** Triển khai AWS Config Recorder, kết nối đường ống EventBridge → Lambda → SNS → Gmail, chốt kiến trúc 5 lớp và hoàn thiện 2 Custom Rules đầu tiên (`EC2 Tags`, `SG Open Ports`).
- **Tháng 3 (Tuần 9–12 | 09/11/2026 – 14/12/2026):** Hoàn thiện 2 Custom Rules còn lại (`S3 Public`, `RDS Public`) và `Alert Formatter`, thực thi kiểm thử toàn diện, siết chặt quyền IAM, quay video demo và nộp báo cáo hoàn chỉnh trước mốc **14/12/2026**.

---

### 6. Ước tính ngân sách

Chi phí vận hành được ước tính dựa trên mức sử dụng dự kiến của hệ thống (9 Config rules, ~500 CIs/tháng, 2 hàm Lambda 128 MB) cùng chính sách AWS Free Tier:

#### Chi tiết từng dịch vụ
- **AWS Config (Regional):** `~$1,40/tháng` | `~$16,80/năm` — Ước tính `9 rules × 500 CIs = 4.500 evaluations/tháng` (Free Tier miễn phí 1.000 CIs/tháng trong 12 tháng đầu).
- **AWS Lambda (Regional):** `$0,00/tháng` | `$0,00/năm` — Ước tính `2 functions × 10.000 invocations` (`128 MB × 3s`), nằm trong mức miễn phí vĩnh viễn (`1M requests + 400.000 GB-s/tháng`).
- **Amazon EventBridge (Regional):** `$0,00/tháng` | `$0,00/năm` — Ước tính `~10.000 custom events/tháng`, nằm trong mức miễn phí vĩnh viễn (`1M events/tháng`).
- **Amazon SNS (Regional):** `$0,00/tháng` | `$0,00/năm` — Ước tính `~500 email notifications/tháng`, nằm trong mức miễn phí vĩnh viễn (`1.000 email/tháng`).
- **Amazon S3 (Regional):** `~$0,02/tháng` | `~$0,24/năm` — Ước tính `~1 GB lưu trữ + 10.000 PUT/GET requests` (Free Tier 12 tháng đầu miễn phí `5 GB + 20.000 GET + 2.000 PUT`).
- **Amazon CloudWatch Logs (Regional):** `~$0,00/tháng` (năm 1) | `~$1,50/năm` (từ năm 2) — Ước tính `~5 GB ingest + 5 GB lưu trữ/tháng` (miễn phí 12 tháng đầu trong ngưỡng `5 GB ingest + 5 GB lưu trữ`).
- **AWS IAM (Global):** `$0,00/tháng` | `$0,00/năm` — Execution Roles và Resource Policies được cung cấp miễn phí.
- **AWS Budgets (Global):** `$0,00/tháng` | `$0,00/năm` — Sử dụng `1 budget alert`, nằm trong mức miễn phí vĩnh viễn (`2 budgets/tháng`).

#### Tổng hợp chi phí theo kịch bản
- **Năm 1 (có Free Tier):** **`~$1,42/tháng`** (**`~$17,04/năm`**) — AWS Config chiếm phần lớn chi phí vận hành.
- **Từ năm 2 (hết Free Tier S3 & CloudWatch Logs):** **`~$1,60/tháng`** (**`~$19,20/năm`**) — Tăng nhẹ do phát sinh phí lưu trữ S3 và nạp/lưu log trên CloudWatch Logs.
- **Kịch bản mở rộng (`×5` tài nguyên):** **`~$5,00 – $8,00/tháng`** (**`~$60 – $96/năm`**) — Chi phí AWS Config tăng tuyến tính theo số lượng CIs ghi nhận.

#### Chi phí biên khi mở rộng quy mô tài nguyên (EC2)
- **Thêm 1 EC2 instance:** phát sinh thêm `~1 Config CI/tháng` → **`+$0,003/tháng`**.
- **Thêm 10 EC2 instances:** **`+$0,03/tháng`**.
- **Thêm 100 EC2 instances:** **`+$0,30/tháng`**.

---

### 7. Đánh giá rủi ro

#### Ma trận rủi ro
- **Tăng đột biến chi phí AWS Config do vòng lặp thay đổi cấu hình:** Ảnh hưởng trung bình, xác suất thấp.
- **Bội thực cảnh báo (Alert Fatigue) hoặc gửi trùng thông báo:** Ảnh hưởng trung bình, xác suất trung bình.
- **Lỗi phân quyền IAM khiến Lambda không thể gọi `PutEvaluations` hoặc `sns:Publish`:** Ảnh hưởng cao, xác suất thấp.

#### Chiến lược giảm thiểu
- **Kiểm soát chi phí:** Giới hạn AWS Config Recorder chỉ ghi nhận đúng nhóm tài nguyên trọng yếu thay vì toàn bộ tài khoản, kết hợp cảnh báo ngưỡng chi tiêu tự động qua **AWS Budgets**.
- **Chống nhiễu cảnh báo:** Cấu hình bộ lọc `Filter: NON_COMPLIANT` ngay tại tầng **Amazon EventBridge** và tích hợp cơ chế miễn trừ theo thẻ `Exempt=true` cho các tài nguyên thử nghiệm hợp lệ.
- **Đảm bảo phân quyền & gỡ lỗi:** Kiểm thử IAM Policy bằng IAM Policy Simulator trước khi áp dụng và ghi log chi tiết toàn bộ luồng xử lý về **Amazon CloudWatch Logs**.

#### Kế hoạch dự phòng
- Tạm dừng AWS Config Recorder thông qua AWS CLI (`aws configservice stop-configuration-recorder`) nếu phát hiện bất thường chi phí từ AWS Budgets.
- Lưu trữ toàn bộ mã nguồn Python, cấu hình Event Pattern và IAM Policy trên GitHub để có thể tái triển khai nhanh chóng sang Region hoặc tài khoản AWS khác khi cần.

---

### 8. Kết quả kỳ vọng

- **Cải tiến kỹ thuật:** Xây dựng hệ thống CSPM Serverless gọn nhẹ, phát hiện và cảnh báo tự động theo thời gian thực 4 nhóm rủi ro cấu hình phổ biến trên AWS (`EC2 Tags`, `Security Group Open Ports`, `S3 Public Access`, `RDS Public Access`) với độ trễ thông báo dưới 2 phút.
- **Giá trị dài hạn:** Tạo nền tảng kiến trúc chuẩn hóa, dễ dàng mở rộng thêm các quy tắc kiểm tra mới trong thư mục `rules/`, tích hợp cơ chế tự động khắc phục (Auto-Remediation) bằng AWS Systems Manager Automation hoặc mở rộng giám sát đa tài khoản qua AWS Config Aggregator trong tương lai.
