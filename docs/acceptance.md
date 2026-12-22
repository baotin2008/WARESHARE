# WARESHARE · Ma trận nghiệm thu trên PostgreSQL

Mỗi ID liên kết đến [tiêu chí gốc](wareshare_specs/WARESHARE_Acceptance_Matrix.md), [IPO và nguồn](wareshare_specs/text/WARESHARE_FR_NFR.md) và [UML](wareshare_specs/WARESHARE_UML_Traceability.md). Không ghi đè ma trận bàn giao ban đầu. Mã tính từ src/ trừ scripts/ và tài liệu. Bài kiểm thử tính từ tests/. Xem kết quả trong [log](evidence/tests.txt), [đo tải](evidence/benchmark.txt) và [báo cáo](verification.md).

PASS áp dụng cho tiêu chí cụ thể trong ma trận và phạm vi đã kiểm. NOT RUN bao gồm trường hợp mới chạy được một phần tiêu chí. Không suy rộng kết quả sang vận hành sản xuất, dịch vụ thật hoặc những nhánh chưa có bằng chứng. Các view và template được bổ sung ở Gate E, kể cả cho dịch vụ A–D.

| ID | Yêu cầu | Gate | Mã | Bài kiểm thử hoặc bằng chứng | Kết quả | Phạm vi và giới hạn |
|---|---|---|---|---|---|---|
| FR-001 | Đăng ký tổ chức  [Must] | B | market/catalog.py, market/forms.py | test_ui.test_it01_registration | PASS |  |
| FR-002 | Đăng nhập và đăng xuất  [Must] | A | identity/auth.py | test_foundation.test_access, test_ui.test_sessions | PASS |  |
| FR-003 | Nộp và bổ sung hồ sơ xác minh  [Must] | B | market/catalog.py | test_ui.test_it01_registration | PASS |  |
| FR-004 | Xét duyệt tổ chức  [Must] | B | market/catalog.py | test_booking.test_registration, test_ui.test_it01_registration | PASS |  |
| FR-005 | Quản lý thành viên tổ chức  [Should] | D | market/support.py, market/core.py | test_support.test_staff_gateway, test_acceptance.test_guard, test_booking.test_it01 | PASS | Quản lý quyền bàn giao cho tài khoản đã có. Không có trình thiết kế vai trò. |
| FR-006 | Quản lý hồ sơ kho  [Must] | B | market/catalog.py, market/forms.py | test_acceptance.test_listing, test_booking.test_it02 | PASS |  |
| FR-007 | Tạo tin đăng không gian  [Must] | B | market/catalog.py, market/forms.py | test_acceptance.test_listing | PASS |  |
| FR-008 | Gửi và xét duyệt tin đăng  [Must] | B | market/catalog.py | test_acceptance.test_listing, test_acceptance.test_guard | PASS |  |
| FR-009 | Sửa, tạm dừng và đóng tin đăng  [Must] | B | market/catalog.py, market/booking.py | test_acceptance.test_listing | PASS |  |
| FR-010 | Kiểm tra hết hạn tài liệu kho  [Must] | B | market/jobs.py, market/matching.py | test_acceptance.test_listing, test_booking.test_it02 | PASS |  |
| FR-011 | Nhập nhu cầu và kiểm tra khai báo  [Must] | B | market/forms.py, market/matching.py | test_booking.test_it02, test_ui.test_http_journey | PASS |  |
| FR-012 | Lọc kho theo trạng thái và thời gian  [Must] | B | market/matching.py | test_acceptance.test_listing, test_booking.test_it02, test_acceptance.test_guard, probes.txt | PASS |  |
| FR-013 | Tính diện tích khả dụng  [Must] | B | market/matching.py | test_booking.test_it03, test_settlement.test_it05_08, test_booking.test_it04 | PASS |  |
| FR-014 | Lọc điều kiện hàng và tương thích  [Must] | B | market/matching.py | test_booking.test_it02, test_acceptance.test_versions | PASS |  |
| FR-015 | Lọc nhiệt độ và chứng nhận  [Must] | B | market/matching.py | test_booking.test_it02 | PASS |  |
| FR-016 | Lọc địa lý  [Must] | B | market/matching.py | test_booking.test_it02, test_acceptance.test_equal_ranking | PASS |  |
| FR-017 | Xếp hạng kết quả  [Must] | B | market/matching.py | test_acceptance.test_equal_ranking, test_acceptance.test_versions | PASS |  |
| FR-018 | Giải thích kết quả và không có kho phù hợp  [Must] | B | market/matching.py, market/views.py | test_acceptance.test_versions, test_ui.test_http_journey | PASS |  |
| FR-019 | Gửi yêu cầu đặt chỗ  [Must] | B | market/booking.py | test_booking.test_it01, test_booking.test_it02, test_acceptance.test_guard, test_booking.test_it04, probes.txt | PASS |  |
| FR-020 | Xem và theo dõi booking  [Must] | B | market/views.py, market/core.py | test_ui.test_http_journey | PASS |  |
| FR-021 | Host chấp nhận và giữ chỗ  [Must] | B | market/booking.py, market/matching.py | test_booking.test_it04 | PASS |  |
| FR-022 | Từ chối hoặc rút yêu cầu  [Must] | B | market/booking.py | test_acceptance.test_request | PASS |  |
| FR-023 | Hết hạn phản hồi và giữ chỗ  [Must] | B | market/booking.py, market/provider.py | test_booking.test_it07, test_acceptance.test_it07_cancel_pending, test_recovery.test_it14_process_restart | PASS |  |
| FR-024 | Sinh và xem hợp đồng  [Must] | B | market/booking.py | test_acceptance.test_request, test_booking.test_it06_and_09 | PASS |  |
| FR-025 | Gửi ký và nhận kết quả ký  [Must] | B | market/provider.py | test_acceptance.test_request, test_booking.test_it07 | PASS |  |
| FR-026 | Lưu và tải hợp đồng đã ký  [Must] | B | market/files.py, market/booking.py | test_ui.test_http_journey, test_support.test_it16 | PASS |  |
| FR-027 | Lưu tham chiếu bảo hiểm  [Could] | B/E | market/booking.py, market/forms.py | test_ui.test_http_journey | PASS | Đã kiểm lưu số chứng nhận và đính kèm. Bảo hiểm chỉ để tham khảo. |
| FR-028 | Tạo và xem lịch thanh toán  [Must] | B | market/booking.py | test_booking.test_it06_and_09, test_settlement.test_it09 | PASS |  |
| FR-029 | Khởi tạo yêu cầu thu  [Must] | B | market/provider.py | test_acceptance.test_request, test_booking.test_it07 | PASS |  |
| FR-030 | Nhận kết quả thu tiền  [Must] | B | market/provider.py | test_booking.test_it07, test_acceptance.test_it07_cancel_pending | PASS |  |
| FR-031 | Xác nhận booking  [Must] | B | market/provider.py | test_booking.test_it06_and_09, test_acceptance.test_request | PASS |  |
| FR-032 | Theo dõi kỳ đến hạn và quá hạn  [Must] | B | market/jobs.py, market/support.py | test_acceptance.test_late_period | PASS | Kiểm thông báo khi quá hạn, không tự chấm dứt. |
| FR-033 | Đề nghị và xác nhận lịch check-in  [Must] | C | market/handover.py | test_acceptance.test_request, test_acceptance.test_it08_reopen, test_ui.test_http_journey | PASS |  |
| FR-034 | Cấp và cấp lại mã phiên  [Must] | C | market/handover.py | test_settlement.test_it05_08 | PASS |  |
| FR-035 | Xác thực và mở phiên bàn giao  [Must] | C | market/handover.py | test_settlement.test_it05_08, probes.txt | PASS |  |
| FR-036 | Ghi nhận số liệu và bằng chứng bàn giao  [Must] | C | market/handover.py | test_settlement.test_it05_08, test_ui.test_http_journey | PASS |  |
| FR-037 | Hai bên xác nhận bàn giao  [Must] | C | market/handover.py | test_settlement.test_it05_08, test_ui.test_http_journey | PASS |  |
| FR-038 | Cập nhật trạng thái sau check-in  [Must] | C | market/handover.py | test_acceptance.test_it08_reopen, test_settlement.test_it05_08 | PASS |  |
| FR-039 | Xử lý bất đồng bàn giao  [Must] | C | market/handover.py, market/cases.py | test_acceptance.test_it08_reopen | PASS | Đã thử từ chối, hòa giải, mở lại đúng phiên. Nhánh chuyển hỗ trợ trực tiếp chưa kiểm riêng. |
| FR-040 | Đề nghị và phản hồi gia hạn  [Should] | D | market/changes.py | test_support.test_it15 | PASS |  |
| FR-041 | Ký và thực hiện phụ lục gia hạn  [Should] | D | market/changes.py, market/provider.py | test_support.test_it15 | PASS |  |
| FR-042 | Yêu cầu hủy trước check-in  [Must] | B | market/booking.py, market/changes.py | test_acceptance.test_request, test_booking.test_it10, test_settlement.test_it10, test_acceptance.test_termination, test_acceptance.test_it07_cancel_pending | PASS |  |
| FR-043 | Chấm dứt sớm khi đang lưu kho  [Should] | D | market/changes.py | test_acceptance.test_termination | PASS | Đã kiểm thỏa thuận hai bên. Chưa tự động xét căn cứ hợp đồng riêng lẻ. |
| FR-044 | Đặt lịch check-out  [Must] | C | market/handover.py | test_acceptance.test_it08_reopen, test_settlement.test_it05_08 | PASS |  |
| FR-045 | Đối chiếu bản ghi check-in khi check-out  [Must] | C/E | market/handover.py, market/views.py | test_ui.test_http_journey | PASS |  |
| FR-046 | Hoàn tất check-out và mở claim window  [Must] | C | market/handover.py | test_settlement.test_it05_08, test_ui.test_http_journey | PASS |  |
| FR-047 | Xử lý quá hạn chưa trả kho  [Should] | C/E | market/jobs.py, market/matching.py, market/support.py | test_acceptance.test_overdue_conflict, test_settlement.test_it05_08 | PASS | Xung đột 20 m², lưu ghi nhận Support, không hủy booking. |
| FR-048 | Đánh giá điều kiện giải ngân  [Must] | C | market/settlement.py | test_acceptance.test_payout, test_ui.test_http_journey | PASS |  |
| FR-049 | Tính hoa hồng và tiền chi Host  [Must] | C | market/settlement.py | test_acceptance.test_payout, test_settlement.test_it09, test_booking.test_it10, test_settlement.test_it10 | PASS |  |
| FR-050 | Gửi lệnh chi và ghi nhận kết quả  [Must] | C | market/provider.py, market/settlement.py | test_acceptance.test_payout | PASS |  |
| FR-051 | Tính và thực hiện hoàn tiền khi hủy  [Must] | C | market/booking.py, market/provider.py | test_booking.test_it10, test_settlement.test_it10 | PASS |  |
| FR-052 | Hoàn cọc sau claim window  [Must] | C | market/settlement.py, market/cases.py | test_settlement.test_it12, test_settlement.test_it13 | PASS |  |
| FR-053 | Điều chỉnh hoa hồng sau hoàn tiền  [Should] | C | market/settlement.py | test_settlement.test_it11, test_acceptance.test_payout | PASS | Đã chạy với yêu cầu hoàn ở tầng dịch vụ. UI không nhận lệnh tùy ý từ người dùng. |
| FR-054 | Đối soát và xử lý ngoại lệ tài chính  [Must] | C | market/provider.py, market/settlement.py | test_acceptance.test_request, test_booking.test_it07, test_acceptance.test_payout | PASS |  |
| FR-055 | Hoàn tất booking  [Must] | C | market/settlement.py | test_settlement.test_it13, test_acceptance.test_it12_external | PASS |  |
| FR-056 | Tra cứu sao kê và hoa hồng  [Must] | C/E | market/views.py, market/settlement.py | test_ui.test_http_journey, test_acceptance.test_dispute_reminder | PASS | Mã PSP, phí và lịch tiền theo booking. Không có xuất sao kê hàng loạt. |
| FR-057 | Ghi nhận incident  [Must] | C | market/cases.py | test_settlement.test_it12, test_acceptance.test_it12_external | PASS |  |
| FR-058 | Mở dispute hợp lệ  [Must] | C | market/cases.py | test_settlement.test_it12, test_acceptance.test_withdrawal | PASS |  |
| FR-059 | Phân công và ghi nhận khoản giữ  [Must] | C | market/cases.py | test_settlement.test_it12, test_acceptance.test_it12_external | PASS |  |
| FR-060 | Phản hồi và bổ sung bằng chứng  [Must] | C/E | market/cases.py, market/support.py | test_acceptance.test_it12_external, test_acceptance.test_dispute_reminder | PASS | Đã thử bổ sung ảnh, nhắc đúng hạn, không tự đóng. |
| FR-061 | Hòa giải và xác nhận kết quả  [Must] | C | market/cases.py | test_settlement.test_it13 | PASS |  |
| FR-062 | Chuyển tranh chấp ra ngoài hoặc rút  [Should] | C | market/cases.py | test_acceptance.test_it12_external, test_acceptance.test_withdrawal | PASS | Đã thử rút và căn cứ ngoài giả lập với file. |
| FR-063 | Giải tỏa và phân bổ khoản giữ  [Must] | C | market/cases.py, market/provider.py | test_settlement.test_it13, test_acceptance.test_it12_external | PASS |  |
| FR-064 | Tra cứu và đóng incident  [Should] | C | market/cases.py | test_acceptance.test_it12_external | PASS |  |
| FR-065 | Đánh giá đối tác  [Should] | D | market/support.py | test_acceptance.test_reviews, test_support.test_it16 | PASS |  |
| FR-066 | Tính và hiển thị uy tín  [Should] | D | market/matching.py, market/views.py | test_acceptance.test_reviews | PASS |  |
| FR-067 | Gỡ đánh giá vi phạm  [Should] | D | market/support.py | test_acceptance.test_reviews | PASS |  |
| FR-068 | Tạo thông báo nghiệp vụ  [Must] | D | market/support.py | test_support.test_it14, test_recovery.test_it14_process_restart | PASS |  |
| FR-069 | Gửi qua cổng và thử lại  [Should] | D | market/support.py | test_support.test_gateway_receipts, test_support.test_staff_gateway | PASS |  |
| FR-070 | Đình chỉ và khôi phục tổ chức/tin đăng  [Must] | D | market/catalog.py | test_acceptance.test_guard, test_acceptance.test_listing | PASS |  |
| FR-071 | Quản lý danh mục và ma trận  [Must] | D | market/support.py, market/matching.py | test_acceptance.test_versions, test_support.test_config | PASS | G1–G4 cố định. Công bố phiên bản có hiệu lực ngay. |
| FR-072 | Cấu hình tham số và trọng số  [Must] | D | market/support.py | test_acceptance.test_versions, test_booking.test_it06_and_09 | PASS | Phiên bản có hiệu lực ngay. Chưa có lịch công bố tương lai. |
| FR-073 | Quản lý mẫu hợp đồng  [Should] | D | market/support.py | test_acceptance.test_request, test_support.test_config | PASS |  |
| FR-074 | Ghi và tra cứu lịch sử trạng thái  [Must] | D | market/core.py, market/views.py | test_support.test_it16, test_booking.test_it04, probes.txt | PASS | Đối chiếu 83 log với 7 loại BR-32, quyền runtime và bộ lọc Admin. |
| FR-075 | Báo cáo vận hành và doanh thu  [Should] | D | market/support.py | test_acceptance.test_payout, test_acceptance.test_reviews | PASS | Tỷ lệ phản hồi dùng số yêu cầu có log Accepted/Rejected do người dùng xử lý chia tổng yêu cầu sau lọc. Cần Lead xác nhận cách tính này. |
| NFR-001 | Thời gian phản hồi tìm kho  [Must] | E | market/matching.py, market/views.py | benchmark.Load.test_load | PASS | HTTP 1,867 giây. 20 phiên, 100 lượt sau warm-up, 500 tin và 2.000 reservation. |
| NFR-002 | Thao tác nghiệp vụ thông thường  [Must] | E | market/views.py | benchmark.Load.test_load | PASS | HTTP 0,290 giây. 20 phiên, xem thông báo và đánh dấu đã đọc. |
| NFR-003 | Xử lý tệp  [Should] | E | market/files.py | benchmark.Load.test_upload | NOT RUN | 20 ảnh 5 MB trên loopback đạt 0,109 giây. Từ chối 5.000.001 byte. Chưa đo LAN trình bày. |
| NFR-004 | Tác vụ theo hạn  [Must] | E | market/jobs.py | test_recovery.test_it14_process_restart, test_booking.test_it07 | PASS | 20 hạn đến cùng lúc. Worker mới đã xử lý trong 2,799 giây. |
| NFR-005 | Giao dịch nguyên tử  [Must] | E | market/core.py, market/booking.py | test_booking.test_it04 | PASS | 20 cặp đồng thời, lỗi cưỡng bức giữa transaction. |
| NFR-006 | Tính lặp an toàn  [Must] | E | market/provider.py, market/cases.py | test_booking.test_it07, test_acceptance.test_it07_cancel_pending, test_acceptance.test_request, test_acceptance.test_payout, test_acceptance.test_it12_external | PASS | Lặp 10 lần ký, thu, giữ, chi và callback muộn. Kiểm thêm giải tỏa, hoàn và bồi thường trong probes.txt. |
| NFR-007 | Khôi phục sau gián đoạn  [Must] | E | market/jobs.py, market/support.py | test_recovery.test_it14_process_restart | PASS | Tiến trình kết thúc bằng os._exit sau commit. Worker mới xử lý một lần, không mất deadline. |
| NFR-008 | Sao lưu và phục hồi  [Should] | E | scripts/backup.py, scripts/verify_backup.py | verification.md | NOT RUN | Khôi phục thực tế, kiểm đếm và hash. Chưa theo dõi RPO liên tục trong 24 giờ. |
| NFR-009 | Xác thực mật khẩu  [Must] | E | identity/auth.py | test_foundation.test_access | PASS | Argon2id. Sau 5 lần sai, lần 6 dùng mật khẩu đúng vẫn bị từ chối. |
| NFR-010 | Kiểm soát truy cập theo vai trò  [Must] | E | market/core.py, market/views.py, market/files.py | test_foundation.test_access, test_acceptance.test_guard, test_ui.test_http_journey, test_booking.test_it01, test_support.test_it16 | PASS | 7 danh tính, 42 lượt đọc đối tượng và 23 lượt ghi bị từ chối trong probes.txt. Không khẳng định bao quát mọi tổ hợp trạng thái. |
| NFR-011 | Phiên đăng nhập  [Must] | E | identity/auth.py, market/handover.py | test_ui.test_sessions, test_settlement.test_it05_08 | PASS | Mốc 30 phút, 12 giờ, phiên logout và nhập sai mật khẩu khi xác nhận. |
| NFR-012 | Bảo vệ dữ liệu truyền tải và bí mật  [Must] | E | config/settings.py | config --quiet, kiểm ZIP | PASS | Chỉ localhost, bí mật qua env, không có triển khai ngoài localhost. |
| NFR-013 | Kiểm tra đầu vào và tệp  [Must] | E | market/files.py, market/forms.py | test_acceptance.test_files, test_ui.test_http_journey | PASS | Có giới hạn, kiểm chữ ký định dạng, giải mã ảnh, tên lưu ngẫu nhiên. probes.txt kiểm escape HTML và PDF sai chữ ký. Không phân tích nội dung bên trong PDF. |
| NFR-014 | Xác thực nguồn kết quả đối tác  [Must] | E | market/provider.py, market/support.py | test_booking.test_it07, test_acceptance.test_it07_cancel_pending, test_acceptance.test_request, test_support.test_gateway_receipts, test_acceptance.test_it12_external | PASS | HMAC, sai mã, bên nhận, số tiền và nguồn. |
| NFR-015 | Toàn vẹn bằng chứng  [Must] | E | market/files.py, market/handover.py | test_support.test_it16, test_ui.test_http_journey, test_settlement.test_it05_08 | PASS | Kiểm SHA, sửa byte, revision cũ, từ chối đọc trái quyền. Xem thêm docker/grants.sql. |
| NFR-016 | Tối thiểu hóa và thời hạn dữ liệu  [Must] | E | market/views.py, market/management/commands/seed_demo.py | test_ui.test_http_journey, test_settlement.test_it13 | PASS | Ẩn liên hệ trước Confirmed. Tham số lưu 365 ngày. Không có tự động xóa dữ liệu còn nghĩa vụ. |
| NFR-017 | Tính đầy đủ các quy tắc nghiệp vụ  [Must] | E | market/core.py, market/matching.py, market/settlement.py | acceptance.md, verification.md | PASS | Đã đối chiếu liên kết của 34 BR, 10 ER với FR và bài kiểm thử bên dưới. Kết quả đo khả năng truy vết. |
| NFR-018 | Tính chính xác tiền  [Must] | E | market/booking.py, market/settlement.py | test_settlement.test_it09, test_booking.test_it10, test_settlement.test_it10, test_settlement.test_it11, test_settlement.test_it12, test_settlement.test_it13, test_acceptance.test_payout | PASS | VND số nguyên, half-up, hai lần hoàn, thu hồi và hạn mức cọc trong kịch bản. |
| NFR-019 | Giao diện thích ứng  [Must] | E | market/views.py, templates | chromium.txt, transaction-ui.txt | PASS | Chromium 156, kiểm chiều ngang, tìm, đặt, hai phiên bàn giao và xác nhận tại 360 và 1280 px. |
| NFR-020 | Thông báo lỗi và ngăn thao tác nhầm  [Must] | E | market/views.py, templates | test_ui.test_http_journey, transaction-ui.txt | NOT RUN | Có lý do, mã lọc và hộp thoại. Chưa rà hết 100% thông báo lỗi và nội dung xác nhận. |
| NFR-021 | Khả năng sử dụng luồng chính  [Should] | E | templates | Chưa có nhóm người thử | NOT RUN | Cần 5 người thật và đo thời gian. |
| NFR-022 | Khả năng tiếp cận cơ bản  [Should] | E | templates, static | chromium.txt | NOT RUN | 6 màn hình không thiếu nhãn, Tab/Enter hoạt động, nền đơn sắc tối thiểu 5,17:1. Chưa đo chữ trên nền ảnh và gradient. Xem accessibility.txt. |
| NFR-023 | Tương tác đối tác mô phỏng  [Must] | E | market/provider.py, market/support.py | test_acceptance.test_request, test_booking.test_it07, test_support.test_gateway_receipts, test_support.test_staff_gateway | PASS | Có kiểm lỗi, trùng, sai mã. Mô phỏng mất phản hồi, gửi lại cùng khóa khi đang Pending và gateway trả None. Xem probes.txt. |
| NFR-024 | Khả năng truy vết và kiểm thử  [Must] | E | docs/acceptance.md | Đối chiếu 103 ID với ma trận gốc | PASS | Tham chiếu IPO trong FR_NFR và UC/Activity trong UML_Traceability theo cùng ID. |
| NFR-025 | Cấu hình và phân tách nghiệp vụ  [Must] | E | market/support.py, market/matching.py, market/settlement.py | test_acceptance.test_versions, test_booking.test_it03, test_booking.test_it06_and_09, test_acceptance.test_payout | PASS | Đổi cấu hình không sửa mã và kiểm booking cũ, mới. |
| NFR-026 | Khả năng sửa đổi và triển khai  [Should] | E | README.md | verification.md | NOT RUN | Đã khởi tạo sạch trên Cloud. Chưa có người thứ hai cài trên máy độc lập. |
| NFR-027 | Môi trường và trình duyệt  [Should] | E | compose.yaml | chromium.txt | NOT RUN | Đã kiểm Chromium Linux. Chưa có máy Windows, Chrome và Edge của nhóm. |
| NFR-028 | Không kích hoạt hậu quả thực tế  [Must] | E | market/provider.py, market/support.py, templates | test_settlement.test_it13, test_recovery.test_it14_process_restart, test_support.test_gateway_receipts | PASS | Dùng toàn bộ adapter trong tiến trình. Không kết nối đối tác thật. |

## Tổng hợp

- FR có 75 PASS, 0 FAIL và 0 NOT RUN.
- NFR có 21 PASS, 0 FAIL và 7 NOT RUN.

## Truy vết quy tắc và sự kiện

Mỗi ID FR trỏ lên hàng tương ứng trong bảng trên. Liên kết BR lấy từ FR_NFR. Liên kết ER đối chiếu theo sự kiện ở Project Definition.

| Quy tắc | Yêu cầu đã kiểm |
|---|---|
| BR-01 | FR-001, FR-003, FR-004, FR-006, FR-008, FR-012, FR-019, FR-070 |
| BR-02 | FR-007, FR-008, FR-009, FR-010, FR-012, FR-070 |
| BR-03 | FR-007, FR-008, FR-009, FR-013, FR-021, FR-040, FR-041, FR-046, FR-047 |
| BR-04 | FR-001, FR-004, FR-005, FR-012, FR-019 |
| BR-05 | FR-007, FR-011, FR-014, FR-019, FR-071 |
| BR-06 | FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-071 |
| BR-07 | FR-014, FR-017, FR-019, FR-021, FR-071 |
| BR-08 | FR-019, FR-022, FR-023, FR-068 |
| BR-09 | FR-021, FR-023 |
| BR-10 | FR-023, FR-028, FR-029, FR-030, FR-031 |
| BR-11 | FR-033, FR-037, FR-038 |
| BR-12 | FR-033, FR-034, FR-040, FR-041, FR-043, FR-044, FR-046 |
| BR-13 | FR-024, FR-025, FR-026, FR-040, FR-041, FR-073 |
| BR-14 | FR-025, FR-026, FR-041 |
| BR-15 | FR-024, FR-073 |
| BR-16 | FR-028, FR-029, FR-030, FR-050, FR-051, FR-054, FR-056 |
| BR-17 | FR-048, FR-050 |
| BR-18 | FR-046, FR-052, FR-055, FR-059, FR-063 |
| BR-19 | FR-032, FR-043, FR-068 |
| BR-20 | FR-049, FR-050, FR-051, FR-053, FR-056 |
| BR-21 | FR-021, FR-024, FR-049, FR-050, FR-051, FR-056, FR-072 |
| BR-22 | FR-049, FR-050, FR-051, FR-053, FR-054, FR-056 |
| BR-23 | FR-042, FR-043, FR-051 |
| BR-24 | FR-034, FR-035, FR-044 |
| BR-25 | FR-036, FR-037, FR-038, FR-039, FR-045 |
| BR-26 | FR-036, FR-037, FR-039, FR-045 |
| BR-27 | FR-036, FR-037, FR-038, FR-039, FR-045, FR-048 |
| BR-28 | FR-039, FR-046, FR-057, FR-058, FR-064 |
| BR-29 | FR-039, FR-055, FR-058, FR-059, FR-060, FR-061, FR-062, FR-063, FR-064 |
| BR-30 | FR-020 |
| BR-31 | FR-065, FR-066, FR-067 |
| BR-32 | FR-004, FR-008, FR-010, FR-020, FR-022, FR-035, FR-067, FR-070, FR-074 |
| BR-33 | FR-009, FR-021, FR-024, FR-028, FR-040, FR-041, FR-071, FR-072, FR-073 |
| BR-34 | FR-001, FR-002, FR-003, FR-005, FR-006, FR-026, FR-027, FR-056, FR-057, FR-060, FR-074 |
| ER-01 | FR-021, FR-019 |
| ER-02 | FR-023, FR-051 |
| ER-03 | FR-025, FR-030, FR-031 |
| ER-04 | FR-037, FR-038 |
| ER-05 | FR-032 |
| ER-06 | FR-048, FR-049, FR-050 |
| ER-07 | FR-045, FR-046 |
| ER-08 | FR-052, FR-055 |
| ER-09 | FR-058, FR-059, FR-063 |
| ER-10 | FR-042, FR-051 |
