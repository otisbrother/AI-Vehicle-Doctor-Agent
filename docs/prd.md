# Product Requirements Document

## Product objective

AI Vehicle Doctor hỗ trợ tài xế theo dõi sức khỏe xe điện, phân tích triệu chứng và
đề xuất hành động phù hợp theo một quy trình có thể truy vết.

## User persona

Tài xế xe điện không có nhiều kiến thức kỹ thuật, thường chỉ nhận biết vấn đề qua
cảm giác lái hoặc đèn báo, không biết lỗi có nghiêm trọng hay không và muốn nhận
hướng dẫn ngắn gọn, dễ hiểu.

## User stories

- Là tài xế, tôi muốn mô tả triệu chứng để biết xe có thể gặp vấn đề gì.
- Tôi muốn biết mức độ rủi ro để quyết định có tiếp tục vận hành hay không.
- Tôi muốn được hướng dẫn theo dõi nếu vấn đề nhẹ.
- Tôi muốn đặt lịch kiểm tra nếu cần kỹ thuật viên.
- Tôi muốn xem lịch sử tình trạng xe.

## Functional requirements

1. Đăng nhập và chọn xe.
2. Nhập triệu chứng và dữ liệu xe.
3. Agent hỏi thêm thông tin còn thiếu.
4. Tra cứu tài liệu kỹ thuật bằng RAG và áp dụng quy tắc an toàn.
5. Hiển thị giả thuyết, căn cứ, mức xanh/vàng/đỏ và hành động đề xuất.
6. Xác nhận đặt lịch khi cần và lưu lịch sử chẩn đoán sơ bộ.
7. Ghi input, agent action, tool calls và response vào AI trace.
8. Lưu log cục bộ và hỗ trợ gửi tới HTTP endpoint được cấu hình.

## Dữ liệu đầu vào MVP

`vehicle_id`, `vehicle_model`, `odometer_km`, `soc_percent`, `soh_percent`,
`battery_temperature`, `charging_status`, `charging_power`, `dtc_code`,
`driver_report`, `last_service_date` và `repair_history`.

## Kết quả

- Mức độ xanh, vàng hoặc đỏ.
- Triệu chứng ghi nhận và giả thuyết nguyên nhân.
- Căn cứ từ dữ liệu và tài liệu kỹ thuật.
- Thông tin còn thiếu và hành động đề xuất.
- Xác định có cần đặt lịch hay không.

## Quy tắc an toàn

- Không khẳng định chắc chắn nguyên nhân và không thay thế kỹ thuật viên.
- Không hướng dẫn tài xế tự sửa hệ thống điện cao áp.
- Trường hợp đỏ phải đề xuất dừng hoặc hạn chế vận hành.
- Khuyến nghị quan trọng phải có căn cứ.
- Khi thiếu dữ liệu, Agent phải hỏi thêm.

## Gate G1 acceptance criteria

- The required repository folders and configuration files exist.
- README documents the problem, users, solution, workflow, stack, installation and
  team assignment.
- `.env.example` contains variable names but no secret value.
- `.env` is ignored by Git.
- `python -m src.ai_log --demo` creates a valid JSON log.
- Automated tests verify local persistence and HTTP delivery.
- A real remote delivery can be verified after the service endpoint and API key are
  placed in the local `.env` file.

## Non-functional requirements

- API keys must not be stored in code, Git history or trace files.
- Log failures must be visible and must return a non-zero process status.
- Log files must be UTF-8 JSON and suitable for audit.
- The setup must run on Python 3.10 or newer without third-party runtime packages.

## Ngoài phạm vi MVP

Kết nối xe thật, dự báo tuổi thọ pin dài hạn, thanh toán, tự chọn gara, điều phối kỹ
thuật viên, kết luận sửa chữa tự động và ứng dụng mobile native hoàn chỉnh.
