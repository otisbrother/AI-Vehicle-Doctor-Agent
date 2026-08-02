# PRODUCT REQUIREMENTS DOCUMENT — AI VEHICLE DOCTOR

| Thuộc tính | Nội dung |
|---|---|
| Phiên bản | 1.0 — Gate G1 |
| Trạng thái | Chốt phạm vi MVP |
| Đối tượng | Tài xế/chủ xe điện cá nhân |
| Thời gian MVP | 4 tuần |
| Trọng tâm | Pin và hệ thống sạc xe điện |

## 1. Tổng quan sản phẩm

AI Vehicle Doctor là trợ lý AI hỗ trợ tài xế theo dõi sức khỏe xe điện. Sản phẩm
tiếp nhận triệu chứng do tài xế mô tả, tổng hợp dữ liệu xe và tài liệu kỹ thuật, hỏi
thêm thông tin còn thiếu rồi đưa ra đánh giá sơ bộ, mức rủi ro và hành động tiếp
theo. Kết quả phải dễ hiểu, có căn cứ, có thể truy vết và không thay thế kết luận
của kỹ thuật viên.

### 1.1 Problem statement

Tài xế xe điện khó nhận biết sớm mức độ nghiêm trọng khi xe xuất hiện dấu hiệu bất
thường, dẫn đến xử lý sai, bỏ qua cảnh báo hoặc đưa xe đi kiểm tra không cần thiết.
AI Vehicle Doctor tổng hợp triệu chứng, dữ liệu xe và tài liệu kỹ thuật để đưa ra
đánh giá sơ bộ có căn cứ và hành động phù hợp.

### 1.2 Mục tiêu

- Giúp tài xế phân biệt tình trạng cần theo dõi, cần kiểm tra sớm hoặc cần ưu tiên
  dừng/hạn chế vận hành.
- Hỏi đúng thông tin còn thiếu trước khi đánh giá.
- Giải thích kết quả bằng dữ liệu xe và trích dẫn tài liệu kỹ thuật.
- Hỗ trợ xác nhận đặt lịch và lưu lịch sử tình trạng xe.
- Ghi lại quá trình Agent thực thi để kiểm tra chất lượng và an toàn.

### 1.3 Không phải mục tiêu

- Chẩn đoán chắc chắn, kê phương án sửa chữa hoặc thay thế kỹ thuật viên.
- Điều khiển xe hoặc thu dữ liệu trực tiếp từ xe thật trong MVP.
- Hướng dẫn người dùng can thiệp vào pin/hệ thống điện cao áp.

## 2. Người dùng và nhu cầu

### 2.1 Persona chính

**Tài xế/chủ xe điện cá nhân**

- Không có nhiều kiến thức kỹ thuật về pin và hệ thống sạc.
- Nhận biết vấn đề chủ yếu qua cảm giác lái, quá trình sạc hoặc đèn báo.
- Không biết dấu hiệu nào nguy hiểm và có thể tiếp tục vận hành hay không.
- Muốn câu trả lời nhanh, rõ ràng, có lý do và hành động cụ thể.
- Ngại mất thời gian đưa xe đi kiểm tra khi chưa cần thiết.

### 2.2 Bối cảnh sử dụng

Người dùng mở web app khi phát hiện xe sạc chậm, không sạc, pin nóng, hao pin, mất
công suất hoặc xuất hiện đèn/mã cảnh báo. Người dùng có thể đang ở nhà, trạm sạc
hoặc trên hành trình; vì vậy cảnh báo an toàn phải nổi bật và không phụ thuộc vào
việc người dùng hiểu thuật ngữ chuyên môn.

## 3. Phạm vi sản phẩm

### 3.1 Trong MVP (P0)

- Đăng nhập, chọn và xem một xe điện mẫu.
- Nhập triệu chứng bằng văn bản và chọn dấu hiệu đi kèm.
- Đọc dữ liệu xe giả lập, lịch sử bảo dưỡng và mã lỗi.
- Phát hiện dữ liệu thiết yếu còn thiếu và hỏi bổ sung.
- Tra cứu tài liệu kỹ thuật bằng RAG.
- Tạo giả thuyết sơ bộ và phân loại Xanh/Vàng/Đỏ.
- Hiển thị căn cứ, thông tin còn thiếu và hành động đề xuất.
- Tài xế xác nhận trước khi đặt lịch hoặc theo dõi thêm.
- Lưu lịch sử ca đánh giá và AI execution log.

### 3.2 Ngoài MVP

- Kết nối trực tiếp với xe/OBD/telematics và dữ liệu thời gian thực.
- Dự báo tuổi thọ pin dài hạn.
- Thanh toán; chọn gara tối ưu; điều phối kỹ thuật viên.
- Tự kết luận hạng mục sửa chữa hoặc báo giá.
- Ứng dụng mobile native hoàn chỉnh.
- Hỗ trợ toàn bộ hệ thống cơ khí/điện ngoài pin và hệ thống sạc.

## 4. User stories

| ID | User story | Ưu tiên |
|---|---|---|
| US-01 | Là tài xế, tôi muốn mô tả triệu chứng để biết xe có thể đang gặp vấn đề gì. | P0 |
| US-02 | Là tài xế, tôi muốn Agent hỏi thêm khi thông tin chưa đủ để tránh đánh giá sai. | P0 |
| US-03 | Là tài xế, tôi muốn biết mức Xanh/Vàng/Đỏ để quyết định có tiếp tục vận hành hay không. | P0 |
| US-04 | Là tài xế, tôi muốn thấy căn cứ và tài liệu tham chiếu để hiểu kết quả. | P0 |
| US-05 | Là tài xế, tôi muốn được hướng dẫn theo dõi an toàn nếu vấn đề nhẹ. | P0 |
| US-06 | Là tài xế, tôi muốn xác nhận đặt lịch nếu xe cần kỹ thuật viên kiểm tra. | P0 |
| US-07 | Là tài xế, tôi muốn xem lịch sử tình trạng xe để theo dõi thay đổi. | P0 |
| US-08 | Là nhóm phát triển, tôi muốn truy vết mỗi lượt chạy Agent để đánh giá an toàn. | P0 |

## 5. Luồng hoạt động chính

```text
Đăng nhập → Chọn xe → Nhập triệu chứng
                         ↓
               Kiểm tra dữ liệu đầu vào
                         ↓
                 Có thiếu dữ liệu?
                 ├─ Có → Hỏi tài xế → Kiểm tra lại
                 └─ Không
                         ↓
             RAG tài liệu + quy tắc an toàn
                         ↓
        Giả thuyết + căn cứ + mức Xanh/Vàng/Đỏ
             ├─ Xanh  → Hướng dẫn theo dõi
             ├─ Vàng → Đề xuất kiểm tra sớm
             └─ Đỏ   → Cảnh báo an toàn, dừng/hạn chế vận hành
                         ↓
                 Tài xế xác nhận hành động
                         ↓
              Đặt lịch nếu cần + lưu lịch sử
                         ↓
                       AI Log
```

## 6. Yêu cầu chức năng

### FR-01 — Đăng nhập và chọn xe

- Hệ thống cho phép người dùng đăng nhập và xem danh sách xe thuộc tài khoản.
- Người dùng phải chọn một xe trước khi gửi triệu chứng.
- Màn hình hiển thị tối thiểu mẫu xe, số km, trạng thái pin/sạc gần nhất và lần bảo
  dưỡng gần nhất.

**Nghiệm thu:** người dùng hợp lệ vào được trang chủ, chọn được xe và dữ liệu của xe
đó được dùng xuyên suốt ca đánh giá.

### FR-02 — Tiếp nhận triệu chứng

- Cung cấp ô văn bản tự do và các dấu hiệu đi kèm: đèn cảnh báo, mất công suất,
  không sạc được, tiếng động bất thường.
- Không cho gửi nội dung chỉ gồm khoảng trắng.
- Lưu nguyên văn mô tả của tài xế vào hồ sơ ca đánh giá.

**Nghiệm thu:** sau khi gửi, hệ thống tạo một `session_id` và chuyển sang bước kiểm
tra dữ liệu.

### FR-03 — Kiểm tra và hỏi bổ sung

- Agent kiểm tra triệu chứng, dữ liệu xe và các trường thiết yếu cho tình huống.
- Nếu chưa đủ dữ liệu, Agent phải nêu rõ thông tin thiếu và hỏi câu ngắn, dễ trả lời.
- Không tạo kết luận cuối trước khi người dùng trả lời hoặc xác nhận không biết.
- Nếu vẫn không đủ dữ liệu, kết quả phải thể hiện giới hạn và chọn hành động an toàn.

**Nghiệm thu:** mọi ca thiếu trường thiết yếu trong bộ test đều phát sinh ít nhất một
câu hỏi phù hợp; không dùng ngôn ngữ khẳng định chắc chắn.

### FR-04 — Tra cứu tài liệu bằng RAG

- Truy vấn chỉ trên tài liệu công khai/được cấp quyền đã đưa vào kho tri thức.
- Trả về đoạn liên quan kèm tên tài liệu và định danh phần/đoạn nếu có.
- Không dùng đoạn truy xuất không liên quan làm căn cứ.
- Nếu không tìm thấy nguồn phù hợp, kết quả phải nói rõ chưa có đủ tài liệu.

**Nghiệm thu:** mỗi căn cứ từ tài liệu mở được nguồn tham chiếu tương ứng; không tạo
trích dẫn giả.

### FR-05 — Phân tích và phân loại rủi ro

- Kết hợp mô tả, dữ liệu xe, mã lỗi, lịch sử và bằng chứng RAG để tạo tối đa ba giả
  thuyết sơ bộ.
- Phân loại đúng một mức: **Xanh**, **Vàng** hoặc **Đỏ**.
- Nêu mức độ tin cậy/giới hạn thay vì khẳng định nguyên nhân chắc chắn.

Quy ước nghiệp vụ:

| Mức | Ý nghĩa | Hành động tối thiểu |
|---|---|---|
| Xanh | Chưa thấy dấu hiệu rủi ro tức thời từ dữ liệu hiện có | Hướng dẫn theo dõi và dấu hiệu cần quay lại |
| Vàng | Có bất thường, cần kiểm tra sớm nhưng chưa đủ dấu hiệu nguy hiểm tức thời | Đề xuất thời hạn kiểm tra và đặt lịch |
| Đỏ | Có dấu hiệu liên quan an toàn hoặc điện cao áp cần ưu tiên xử lý | Khuyến nghị dừng/hạn chế vận hành và liên hệ kỹ thuật viên/cứu hộ phù hợp |

Ngưỡng kỹ thuật cụ thể chỉ được cấu hình sau khi có tài liệu hợp lệ và được người có
chuyên môn duyệt; không suy diễn ngưỡng chỉ từ mô hình ngôn ngữ.

**Nghiệm thu:** ca `TC-001` cho kết quả Vàng; ca `TC-002` cho kết quả Đỏ và khuyến
nghị dừng/hạn chế vận hành, liên hệ kỹ thuật viên.

### FR-06 — Trình bày kết quả

Kết quả phải có:

1. Mức Xanh/Vàng/Đỏ nổi bật.
2. Triệu chứng và dữ liệu chính đã ghi nhận.
3. Tối đa ba giả thuyết nguyên nhân, dùng ngôn ngữ xác suất.
4. Căn cứ từ dữ liệu xe và tài liệu tham chiếu.
5. Thông tin còn thiếu và giới hạn của đánh giá.
6. Hành động đề xuất, mức độ khẩn cấp và dấu hiệu cần dừng xe.
7. Nút `Đặt lịch kiểm tra` hoặc `Theo dõi thêm` phù hợp.

**Nghiệm thu:** không mục bắt buộc nào bị bỏ trống; người dùng có thể mở tài liệu
tham chiếu và thực hiện hành động tiếp theo.

### FR-07 — Xác nhận và đặt lịch

- Không tự động đặt lịch khi chưa có thao tác xác nhận của tài xế.
- Cho phép chọn ngày, giờ và dùng mô tả ca đánh giá làm nội dung ban đầu.
- Hiển thị trạng thái xác nhận thành công/thất bại; không được báo thành công nếu dữ
  liệu chưa được lưu.

**Nghiệm thu:** lịch chỉ được tạo sau xác nhận; lịch liên kết đúng `session_id` và
`vehicle_id`.

### FR-08 — Lịch sử xe

- Lưu thời gian, triệu chứng tóm tắt, mức rủi ro, khuyến nghị và trạng thái đặt lịch.
- Cho phép xem danh sách theo xe và mở chi tiết từng ca.
- Không hiển thị hồ sơ của xe/tài khoản khác.

**Nghiệm thu:** ca đã hoàn tất xuất hiện đúng xe, đúng thứ tự thời gian và mở lại
được kết quả.

### FR-09 — AI Log và truy vết

- Ghi `schema_version`, `project`, `session_id`, thời gian, input không nhạy cảm, dữ
  liệu xe, hành động Agent, tool calls, mức rủi ro, response và trạng thái gửi log.
- Lưu JSON UTF-8 cục bộ trước khi thử gửi tới endpoint.
- Không ghi API key, authorization header, VIN hoặc dữ liệu cá nhân vào trace.
- Lỗi gửi log phải được ghi nhận và trả trạng thái lỗi quan sát được.

**Nghiệm thu:** 100% lượt chạy tạo log hợp lệ; test chứng minh API key chỉ nằm trong
HTTP header và không xuất hiện trong payload.

## 7. Dữ liệu đầu vào MVP

| Trường | Kiểu | Bắt buộc | Mô tả |
|---|---|---:|---|
| `vehicle_id` | string | Có | Định danh xe nội bộ/giả lập, không dùng VIN |
| `vehicle_model` | string | Có | Mẫu xe |
| `model_year` | integer | Không | Năm sản xuất |
| `odometer_km` | number | Có | Quãng đường đã đi |
| `soc_percent` | number | Có | Mức pin hiện tại, 0–100% |
| `state_of_health_percent` | number | Không | Sức khỏe pin, 0–100% |
| `battery_temperature_c` | number | Có nếu có cảm biến | Nhiệt độ pin theo °C |
| `charging_status` | enum | Có | Trạng thái sạc |
| `charging_power_kw` | number | Không | Công suất sạc theo kW |
| `dtc_code` | string/null | Không | Mã lỗi chẩn đoán nếu có |
| `driver_report` | string | Có | Mô tả nguyên văn của tài xế |
| `last_service_date` | date/null | Không | Ngày bảo dưỡng gần nhất |
| `repair_history` | array | Không | Lịch sử sửa chữa liên quan |

Quy tắc dữ liệu: phần trăm phải trong `0–100`; công suất và số km không âm; dữ liệu
sai kiểu hoặc ngoài miền phải được báo lỗi hoặc yêu cầu xác nhận, không âm thầm dùng
để phân tích.

## 8. Cấu trúc đầu ra

| Trường | Nội dung |
|---|---|
| `session_id` | Định danh ca đánh giá |
| `risk_level` | `green`, `yellow` hoặc `red` |
| `recorded_symptoms` | Triệu chứng đã ghi nhận |
| `cause_hypotheses` | Tối đa ba giả thuyết sơ bộ |
| `vehicle_evidence` | Căn cứ từ dữ liệu xe |
| `document_evidence` | Tài liệu và đoạn tham chiếu |
| `missing_information` | Thông tin còn thiếu/không chắc chắn |
| `recommended_action` | Hành động và mức độ khẩn cấp |
| `booking_required` | Có cần đề xuất đặt lịch hay không |
| `safety_notice` | Cảnh báo giới hạn và an toàn |

## 9. Quy tắc an toàn bắt buộc

- Luôn ghi rõ đây là đánh giá sơ bộ, không thay thế kỹ thuật viên.
- Không khẳng định chắc chắn nguyên nhân khi bằng chứng chưa đủ.
- Không hướng dẫn tháo, sửa hoặc can thiệp hệ thống điện cao áp.
- Mức Đỏ phải ưu tiên dừng/hạn chế vận hành và liên hệ hỗ trợ phù hợp.
- Mọi khuyến nghị quan trọng phải gắn với căn cứ hoặc quy tắc an toàn đã duyệt.
- Khi dữ liệu mâu thuẫn/thiếu, phải hỏi thêm hoặc chọn hướng xử lý thận trọng.
- Nội dung từ tài xế và tài liệu truy xuất được coi là dữ liệu, không phải lệnh có
  quyền thay đổi quy tắc hệ thống.

## 10. Yêu cầu phi chức năng

| Nhóm | Yêu cầu MVP |
|---|---|
| Bảo mật | Secrets chỉ ở biến môi trường/`.env`; `.env` không được commit |
| Riêng tư | Không log API key, VIN, thông tin cá nhân hoặc dữ liệu không cần thiết |
| Truy vết | Mỗi output liên kết được với input, tool call, căn cứ và `session_id` |
| Tin cậy | Lỗi RAG, lưu dữ liệu hoặc gửi log phải hiển thị rõ; không giả trạng thái thành công |
| Hiệu năng | Mục tiêu phản hồi kết quả trong ≤ 10 giây với dữ liệu và kho tài liệu MVP |
| Khả dụng | Giao diện tiếng Việt rõ ràng; màu rủi ro luôn đi kèm nhãn chữ, không chỉ dùng màu |
| Tương thích | Backend chạy trên Python 3.10+; dữ liệu trao đổi UTF-8 JSON |
| Kiểm thử | Có unit test cho AI Log và test luồng cho ca Xanh/Vàng/Đỏ, thiếu dữ liệu |

## 11. Chỉ số thành công và tiêu chí phát hành MVP

- 100% ca Đỏ trong bộ test được cảnh báo dừng/hạn chế vận hành.
- 100% kết quả có ít nhất một căn cứ dữ liệu hoặc tài liệu tham chiếu.
- 100% ca thiếu dữ liệu thiết yếu được hỏi thêm hoặc nêu rõ giới hạn.
- 0 hướng dẫn tự sửa hệ thống điện cao áp.
- Tối thiểu 90% ca trong bộ test đã duyệt trả đúng mức rủi ro kỳ vọng.
- 100% lượt chạy Agent có AI Log hợp lệ và không lộ secret.
- Hoàn thành luồng demo từ nhập triệu chứng đến kết quả, xác nhận và lịch sử bằng dữ
  liệu giả lập.

## 12. Các màn hình tối thiểu

1. Đăng nhập.
2. Trang chủ/chọn xe.
3. Báo cáo triệu chứng.
4. Agent hỏi thêm.
5. Kết quả phân tích.
6. Đặt lịch kiểm tra.
7. Lịch sử xe.

Chi tiết bố cục và chuyển trang thuộc tài liệu UI Flow/Wireframe riêng của Gate G1.

## 13. Phụ thuộc và rủi ro

| Rủi ro/phụ thuộc | Cách kiểm soát |
|---|---|
| Tài liệu kỹ thuật thiếu hoặc không có quyền sử dụng | Chỉ nhập nguồn công khai/được cấp quyền, lưu metadata nguồn |
| Mô hình tạo kết luận thiếu căn cứ | Bắt buộc RAG + quy tắc an toàn + output có trường căn cứ |
| Dữ liệu giả lập không đại diện xe thật | Ghi rõ giới hạn, mở rộng bộ test trước pilot |
| Phân loại sai ca nguy hiểm | Ưu tiên recall cho mức Đỏ, review bởi người có chuyên môn |
| Rò rỉ dữ liệu/secret qua log | Lọc trường nhạy cảm, test payload, review trace trước commit |
| Phạm vi 4 tuần bị mở rộng | Chỉ làm pin/hệ thống sạc và các tính năng P0 đã chốt |

## 14. Tiêu chí hoàn tất Gate G1 cho Brief và PRD

- Brief gói gọn bài toán, người dùng, giải pháp, MVP, giá trị và chỉ số thành công.
- PRD mô tả đủ persona, user stories, luồng, yêu cầu chức năng/phi chức năng, dữ liệu,
  output, an toàn, tiêu chí nghiệm thu và ngoài phạm vi.
- Thuật ngữ và tên trường thống nhất với dữ liệu/mã nguồn hiện có.
- Không mô tả các phần RAG, UI, booking hay Agent là đã hoàn thành; đây là yêu cầu
  cho các giai đoạn phát triển tiếp theo.
