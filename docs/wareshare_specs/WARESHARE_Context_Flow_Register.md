# WARESHARE – Context Flow Register

Mỗi nhóm luồng phải xuất hiện tại ranh giới Diagram 0 với đúng nguồn/đích và chiều; nếu tách thành phần, bảng balancing phải chứng minh tương đương. Mã FR theo nhóm nghiệp vụ, không ngụ ý mọi FR trong khoảng đều tương tác trực tiếp với thực thể.

## EE-01 — Host
**EE-01-IN → Process 0:** Hồ sơ Host, kho, tin đăng; yêu cầu và phản hồi giao dịch
- Thành phần: Hồ sơ đăng ký, xác thực, xác minh, thành viên; kho, vùng, listing, sửa/duyệt; mã booking, quyết định nhận/từ chối, yêu cầu xem; ký, bảo hiểm, lịch, xác nhận/bảo lưu, gia hạn/hủy/chấm dứt; truy vấn sao kê; sự cố, khiếu nại, phản hồi, bằng chứng, hòa giải, đánh giá.
**EE-01-OUT ← Process 0:** Kết quả hồ sơ, tin đăng; hồ sơ và trạng thái giao dịch
- Thành phần: Kết quả đăng nhập/xác minh/thành viên, kết quả và trạng thái kho/listing; booking và liên hệ theo quyền, hợp đồng, lịch thanh toán, lịch/mã phiên, kết quả bàn giao, trạng thái gia hạn/hủy, sao kê, hồ sơ sự cố/tranh chấp, uy tín, thông báo.
- FR tham chiếu: FR-001–010,013,020–022,024–028,032–034,037,039–044,056–066,068

## EE-02 — Renter
**EE-02-IN → Process 0:** Hồ sơ Renter, nhu cầu thuê; yêu cầu và phản hồi giao dịch
- Thành phần: Hồ sơ đăng ký, xác thực, xác minh, thành viên; nhu cầu, khai báo hàng, lựa chọn, booking, truy vấn; chữ ký, bảo hiểm, khoản phải trả; lịch, mã, hiện diện, số liệu, ảnh, xác nhận, gia hạn/hủy/chấm dứt; truy vấn sao kê; incident/dispute, bằng chứng, hòa giải, đánh giá.
**EE-02-OUT ← Process 0:** Kết quả hồ sơ, ghép nối; hồ sơ và trạng thái giao dịch
- Thành phần: Kết quả đăng nhập/xác minh/thành viên; danh sách kho, điểm/lý do; booking, hợp đồng, lịch thanh toán, kết quả thu, lịch/mã phiên, bản ghi đối chiếu và kết quả bàn giao; sao kê; hồ sơ sự cố/tranh chấp; uy tín, thông báo.
- FR tham chiếu: FR-001–005,011–020,022,024–029,032–037,039–045,056–066,068

## EE-03 — Nhân sự kho Host
**EE-03-IN → Process 0:** Thông tin xác thực, mã phiên; số liệu, bằng chứng, xác nhận
- Thành phần: Thông tin đăng nhập/đăng xuất; mã QR, thông tin người quét/thiết bị; số liệu, checklist, ảnh, ghi chú, xác nhận phiên bản/bảo lưu theo ủy quyền.
**EE-03-OUT ← Process 0:** Kết quả xác thực phiên; hồ sơ và kết quả bàn giao
- Thành phần: Phiên truy cập; kết quả xác thực, bản ghi bàn giao, bản ghi check-in để đối chiếu, chênh lệch, trạng thái phiên và thông báo liên quan.
- FR tham chiếu: FR-002,035–037,045,068

## EE-04 — Platform Administrator
**EE-04-IN → Process 0:** Thông tin xác thực, quyết định duyệt; cấu hình và yêu cầu báo cáo
- Thành phần: Thông tin đăng nhập/đăng xuất; quyết định tổ chức/tin đăng; đình chỉ/khôi phục; gỡ review; nhóm hàng, ma trận, tham số, trọng số, mẫu hợp đồng; bộ lọc log/báo cáo.
**EE-04-OUT ← Process 0:** Hàng đợi xét duyệt, kết quả cấu hình; nhật ký và báo cáo vận hành
- Thành phần: Phiên truy cập, hàng đợi và hồ sơ duyệt, kết quả quyết định, cấu hình hiệu lực, nhật ký, báo cáo.
- FR tham chiếu: FR-002,004,008,067,070–075

## EE-05 — Customer Support
**EE-05-IN → Process 0:** Thông tin xác thực, hồ sơ xử lý; đề xuất và căn cứ hòa giải
- Thành phần: Thông tin xác thực; ghi chú, yêu cầu bổ sung, phân công, chứng cứ, giá trị xác minh, đề xuất hòa giải, căn cứ quyết định ngoài, lý do đóng/chuyển, phân bổ giữ, yêu cầu tra cứu.
**EE-05-OUT ← Process 0:** Hồ sơ sự cố, tranh chấp; kết quả và cảnh báo xử lý
- Thành phần: Phiên truy cập, hồ sơ bàn giao bất đồng, hồ sơ incident/dispute, bằng chứng, trạng thái/đồng thuận, khoản giữ, cảnh báo quá hạn và kết quả xử lý.
- FR tham chiếu: FR-002,039,042–043,047,057–064

## EE-06 — Finance / Platform Operations
**EE-06-IN → Process 0:** Thông tin xác thực, yêu cầu đối soát; quyết định xử lý ngoại lệ
- Thành phần: Thông tin xác thực; mã PSP/giao dịch, kiểm tra sao kê, yêu cầu xử lý ngoại lệ, điều chỉnh/giải tỏa, bộ lọc báo cáo.
**EE-06-OUT ← Process 0:** Sao kê, chênh lệch đối soát; kết quả xử lý và báo cáo
- Thành phần: Phiên truy cập, giao dịch, commission, sao kê, chênh lệch, kết quả xử lý và báo cáo.
- FR tham chiếu: FR-002,050,053–054,056,063,075

## EE-07 — Payment Service Provider (PSP)
**EE-07-IN → Process 0:** Kết quả giao dịch, mã PSP; sao kê đối tác
- Thành phần: Callback thu/giữ/chi/hoàn/giải tỏa, mã tham chiếu, số tiền, trạng thái; sao kê mô phỏng.
**EE-07-OUT ← Process 0:** Yêu cầu thu, giữ, chi, hoàn; yêu cầu đối soát/giải tỏa
- Thành phần: Mã nghiệp vụ, khoản phải trả, số tiền, người nhận, yêu cầu thu, giữ, chi, hoàn, giải tỏa, truy vấn đối soát.
- FR tham chiếu: FR-029–030,050–054,059,063

## EE-08 — E-signature Provider
**EE-08-IN → Process 0:** Kết quả ký, PDF đã ký; dấu vết ký
- Thành phần: Trạng thái ký, PDF ký mô phỏng, mã tham chiếu, dấu vết ký.
**EE-08-OUT ← Process 0:** Hợp đồng/phụ lục cần ký; thông tin người ký
- Thành phần: Mã hợp đồng/phụ lục, phiên bản tài liệu, người ký được ủy quyền, yêu cầu ký.
- FR tham chiếu: FR-025–026,041

## EE-09 — Notification Gateway
**EE-09-IN → Process 0:** Kết quả gửi và mã tham chiếu
- Thành phần: Mã gửi, kết quả thành công/thất bại, mã tham chiếu.
**EE-09-OUT ← Process 0:** Nội dung thông báo, người nhận; mã gửi
- Thành phần: Nội dung, người nhận, kênh, mã gửi.
- FR tham chiếu: FR-069
