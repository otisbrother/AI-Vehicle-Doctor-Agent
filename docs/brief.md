# PROJECT BRIEF — AI VEHICLE DOCTOR

**Đề tài:** Trợ lý AI theo dõi và chẩn đoán sơ bộ sức khỏe xe điện cho tài xế

**Giai đoạn:** Gate G1 — chốt bài toán và phạm vi MVP 4 tuần

## Bối cảnh và vấn đề

Tài xế xe điện thường chỉ nhận ra bất thường qua cảm giác lái, đèn cảnh báo, sạc
chậm, hao pin, pin nóng hoặc mất công suất. Do thiếu kiến thức kỹ thuật, họ khó đánh
giá mức độ nguy hiểm và lựa chọn tiếp tục chạy, theo dõi hay đưa xe đi kiểm tra.

**Problem statement:** Tài xế xe điện khó nhận biết sớm mức độ nghiêm trọng của dấu
hiệu bất thường, dẫn đến xử lý sai, bỏ qua cảnh báo hoặc kiểm tra không cần thiết.
AI Vehicle Doctor tổng hợp triệu chứng, dữ liệu xe và tài liệu kỹ thuật để đưa ra
đánh giá sơ bộ có căn cứ và hành động phù hợp.

## Người dùng mục tiêu và pain point

- Chính: tài xế/chủ xe điện cá nhân, không có nhiều kiến thức kỹ thuật.
- Mở rộng sau MVP: tài xế và người quản lý đội xe doanh nghiệp.
- Pain point: không biết nguyên nhân có thể xảy ra, mức độ rủi ro và hành động tiếp
  theo khi xe có dấu hiệu bất thường.

## Giải pháp

AI Vehicle Doctor kết hợp triệu chứng văn bản với dữ liệu xe giả lập, lịch sử bảo
dưỡng, mã lỗi và tài liệu kỹ thuật. Agent hỏi thêm khi thiếu dữ liệu, dùng RAG tìm
căn cứ, đưa ra giả thuyết sơ bộ, phân loại **Xanh/Vàng/Đỏ** và đề xuất hành động.
Tài xế xác nhận trước khi đặt lịch; mỗi lượt chạy được ghi AI Log để truy vết.

**Luồng chính:** `Đăng nhập → Chọn xe → Nhập triệu chứng → Hỏi thêm nếu thiếu →
RAG + quy tắc an toàn → Kết quả Xanh/Vàng/Đỏ → Tài xế xác nhận → Hướng dẫn/Đặt
lịch → Lưu lịch sử + AI Log`.

## Giá trị mang lại

- Phát hiện và xử lý sớm dấu hiệu bất thường của pin/hệ thống sạc.
- Giúp tài xế hiểu mức độ rủi ro và hành động tiếp theo.
- Giảm nguy cơ vận hành không an toàn và hạn chế kiểm tra không cần thiết.
- Hình thành lịch sử sức khỏe xe để theo dõi theo thời gian.

## Phạm vi MVP

**Trong phạm vi:** pin và hệ thống sạc; triệu chứng văn bản; dữ liệu xe giả lập;
RAG từ tài liệu kỹ thuật hợp lệ; hỏi đáp bổ sung; giả thuyết và căn cứ; phân loại
Xanh/Vàng/Đỏ; hướng dẫn hoặc xác nhận đặt lịch; lịch sử chẩn đoán sơ bộ và AI Log.

**Ngoài phạm vi:** kết nối xe thật; chẩn đoán/sửa chữa thay kỹ thuật viên; hướng dẫn
sửa điện cao áp; dự báo tuổi thọ pin; thanh toán, tối ưu gara, điều phối kỹ thuật
viên và ứng dụng mobile native.

## Chỉ số thành công

- 100% ca kiểm thử mức Đỏ khuyến nghị dừng/hạn chế vận hành và liên hệ kiểm tra.
- 100% kết quả có căn cứ từ dữ liệu xe hoặc tài liệu tham chiếu.
- 100% ca thiếu dữ liệu thiết yếu được hỏi thêm, không kết luận chắc chắn.
- 0 kết quả hướng dẫn người dùng tự sửa hệ thống điện cao áp.
- Tối thiểu 90% ca kiểm thử MVP trả về đúng mức rủi ro đã được nhóm duyệt.
- 100% lượt chạy Agent có log input, hành động, tool call và output, không lộ secret.

## Nguyên tắc an toàn

Sản phẩm chỉ **đánh giá sơ bộ**, không thay thế kỹ thuật viên. Agent không khẳng
định nguyên nhân khi chưa đủ bằng chứng; phải hỏi thêm khi thiếu thông tin và gắn
khuyến nghị quan trọng với căn cứ. Trường hợp Đỏ phải ưu tiên cảnh báo an toàn,
không khuyến khích tiếp tục vận hành.
