# Project Brief – AI Vehicle Doctor

## Project

AI Vehicle Doctor – Trợ lý AI theo dõi và chẩn đoán sơ bộ sức khỏe xe điện cho tài
xế.

## Problem

Tài xế xe điện thường khó nhận biết sớm các dấu hiệu như sạc chậm, hao pin, pin nóng,
mất công suất hoặc đèn cảnh báo. Do thiếu kiến thức kỹ thuật, họ khó đánh giá mức độ
nghiêm trọng và quyết định tiếp tục chạy, tự theo dõi hay đưa xe tới gara.

## Goal

Xây dựng AI Agent tiếp nhận triệu chứng và dữ liệu xe, hỏi thêm thông tin còn thiếu,
tra cứu tài liệu kỹ thuật, đưa ra giả thuyết sơ bộ, phân loại xanh/vàng/đỏ và đề xuất
hành động. Mỗi lần thực thi phải được ghi log để kiểm tra.

## Users

- Tài xế và chủ xe điện cá nhân.
- Có thể mở rộng cho tài xế thuộc đội xe doanh nghiệp.

## Giá trị

- Phát hiện sớm dấu hiệu bất thường và giảm nguy cơ hỏng xe bất ngờ.
- Giúp tài xế hiểu tình trạng xe và hạn chế kiểm tra không cần thiết.
- Lưu lịch sử sức khỏe xe theo thời gian.

## Phạm vi MVP

- Pin và hệ thống sạc xe điện.
- Triệu chứng văn bản và dữ liệu xe giả lập.
- RAG từ tài liệu kỹ thuật.
- Phân loại xanh, vàng, đỏ.
- Hướng dẫn hoặc đề xuất đặt lịch và một bước xác nhận từ tài xế.

## Chỉ số thành công

- 100% trường hợp đỏ được khuyến nghị dừng hoặc hạn chế vận hành.
- 100% kết quả có lý do hoặc tài liệu tham chiếu.
- Agent hỏi thêm khi thiếu dữ liệu và không khẳng định khi chưa đủ bằng chứng.

## Gate G1 scope

- Establish the GitHub repository structure.
- Document the problem, intended workflow and architecture.
- Configure secret-safe environment files.
- Create, store and optionally send a structured AI execution log.
- Add an automated test for local logging and HTTP delivery.

Code chẩn đoán, đặt lịch và giao diện production nằm ngoài task setup này.
