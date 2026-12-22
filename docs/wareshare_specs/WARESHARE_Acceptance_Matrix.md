# WARESHARE — Ma trận nghiệm thu

Trích tiêu chí từ FR/NFR gốc; tất cả NOT RUN cho tới khi Codex có bằng chứng. Không dùng trạng thái PASS của môi trường làm PASS nghiệp vụ.

| ID | Yêu cầu / ưu tiên | Tiêu chí nghiệm thu / phép đo | Truy vết UC/AD/DFD/D hoặc nhóm kiểm thử | Trạng thái |
|---|---|---|---|---|
| FR-001 | Đăng ký tổ chức  [Must] | Thiếu trường hoặc trùng mã bị từ chối; hồ sơ hợp lệ chưa được đăng tin/đặt chỗ. | UC-01 / AD-001 / 1.1 / D1,D11 | NOT RUN |
| FR-002 | Đăng nhập và đăng xuất  [Must] | Sai mật khẩu không cấp phiên; sau đăng xuất phiên cũ không còn quyền. | UC-02 / AD-002 / 1.1 / D1,D11 | NOT RUN |
| FR-003 | Nộp và bổ sung hồ sơ xác minh  [Must] | Hồ sơ bị từ chối có thể bổ sung; chưa duyệt thì không giao dịch. | UC-01 / AD-003 / 1.1 / D1,D11 | NOT RUN |
| FR-004 | Xét duyệt tổ chức  [Must] | Admin duyệt hợp lệ mới kích hoạt quyền Host/Renter; từ chối có lý do. | UC-03 / AD-004 / 1.2 / D1,D11 | NOT RUN |
| FR-005 | Quản lý thành viên tổ chức  [Should] | Nhân sự kho không được ký hợp đồng nếu không được cấp quyền ký; không sửa thành viên tổ chức khác. | UC-04 / AD-005 / 1.1 / D1,D11 | NOT RUN |
| FR-006 | Quản lý hồ sơ kho  [Must] | Host chỉ sửa kho của mình; tài liệu thiếu không đủ điều kiện H8. | UC-05 / AD-006 / 2.1 / D2,D1,D11 | NOT RUN |
| FR-007 | Tạo tin đăng không gian  [Must] | Không tạo tin diện tích âm, ngày đảo, giá không hợp lệ; Draft không xuất hiện tìm kiếm. | UC-05 / AD-007 / 2.1 / D2,D1,D11 | NOT RUN |
| FR-008 | Gửi và xét duyệt tin đăng  [Must] | Chỉ Active và Host Verified được tìm thấy; từ chối phải ghi lý do. | UC-06 / AD-008 / 2.1 / D2,D1,D11 | NOT RUN |
| FR-009 | Sửa, tạm dừng và đóng tin đăng  [Must] | Không đóng tin đang có chỗ giữ; hợp đồng cũ không bị đổi khi sửa giá. | UC-07 / AD-009 / 2.1 / D2,D1,D11 | NOT RUN |
| FR-010 | Kiểm tra hết hạn tài liệu kho  [Must] | Hồ sơ hết hạn không còn cho đặt mới; giao dịch cũ vẫn truy cập được. | UC-07 / AD-010 / 2.1 / D2,D1,D11 | NOT RUN |
| FR-011 | Nhập nhu cầu và kiểm tra khai báo  [Must] | Nhóm loại trừ bị từ chối; không chạy xếp hạng với đầu vào sai. | UC-08 / AD-011 / 2.2 / D2,D3,D4,D9 | NOT RUN |
| FR-012 | Lọc kho theo trạng thái và thời gian  [Must] | Tin Paused, hết thời gian hoặc tự thuê bị loại. | UC-08 / AD-012 / 2.2 / D2,D3,D4,D9 | NOT RUN |
| FR-013 | Tính diện tích khả dụng  [Must] | Kho 100m², hai booking 60m² không đồng thời: còn 40m², không phải -20m². | UC-08 / AD-013 / 2.2 / D2,D3,D4,D9 | NOT RUN |
| FR-014 | Lọc điều kiện hàng và tương thích  [Must] | G2 và G4 không tương thích theo ma trận mặc định; không cho bỏ qua. | UC-08 / AD-014 / 2.2 / D2,D3,D4,D9 | NOT RUN |
| FR-015 | Lọc nhiệt độ và chứng nhận  [Must] | Giấy tờ hết hạn trước end bị loại; nhiệt độ không bao trùm bị loại. | UC-08 / AD-015 / 2.2 / D2,D3,D4,D9 | NOT RUN |
| FR-016 | Lọc địa lý  [Must] | Kho ngoài bán kính bị loại; tìm theo khu vực không bắt buộc điểm tham chiếu. | UC-08 / AD-016 / 2.2 / D2,D3,D4,D9 | NOT RUN |
| FR-017 | Xếp hạng kết quả  [Must] | Đồng giá/đồng khoảng cách không chia cho 0; trọng số tổng 100%; kết quả ổn định. | UC-08 / AD-017 / 2.3 / D2,D3,D4,D9 | NOT RUN |
| FR-018 | Giải thích kết quả và không có kho phù hợp  [Must] | Không có kho đạt thì danh sách rỗng; không nới H5–H8; không tự chia booking. | UC-08 / AD-018 / 2.3 / D2,D3,D4,D9 | NOT RUN |
| FR-019 | Gửi yêu cầu đặt chỗ  [Must] | Booking Requested chưa giữ chỗ; tự thuê hoặc không đạt filter bị từ chối. | UC-09 / AD-019 / 3.1 / D4,D5,D6,D11 | NOT RUN |
| FR-020 | Xem và theo dõi booking  [Must] | Tổ chức khác không xem được booking; liên hệ chỉ hiển thị sau Confirmed. | UC-10 / AD-020 / 3.1 / D4,D5,D6,D11 | NOT RUN |
| FR-021 | Host chấp nhận và giữ chỗ  [Must] | Hai yêu cầu 60m² cạnh tranh kho 100m²: chỉ một được Accepted nếu chồng thời gian. | UC-11 / AD-021 / 3.1 / D4,D5,D6,D11 | NOT RUN |
| FR-022 | Từ chối hoặc rút yêu cầu  [Must] | Renter không rút theo thao tác này sau Accepted; không giữ chỗ. | UC-11, UC-12 / AD-022 / 3.1 / D4,D5,D6,D11 | NOT RUN |
| FR-023 | Hết hạn phản hồi và giữ chỗ  [Must] | Callback muộn không hồi sinh Booking; thu muộn được chuyển xử lý hoàn. | UC-09, UC-11 / AD-023 / 3.1 / D4,D5,D6,D11 | NOT RUN |
| FR-024 | Sinh và xem hợp đồng  [Must] | Thay đổi mẫu sau Accepted không làm đổi hợp đồng đã sinh. | UC-11, UC-13 / AD-024 / 3.2 / D5,D11 | NOT RUN |
| FR-025 | Gửi ký và nhận kết quả ký  [Must] | Một bên ký chưa đủ; callback trùng không tạo chữ ký thứ hai; lỗi có thể thử lại trong hạn. | UC-14 / AD-025 / 3.2 / D5,D11 | NOT RUN |
| FR-026 | Lưu và tải hợp đồng đã ký  [Must] | Tải bản đã ký trùng hash; không chỉnh sửa PDF đã ký. | UC-13, UC-14 / AD-026 / 3.2 / D5,D11 | NOT RUN |
| FR-027 | Lưu tham chiếu bảo hiểm  [Could] | Không tự phát hành bảo hiểm, không ảnh hưởng điều kiện ký nếu không yêu cầu. | UC-15 / AD-027 / 3.2 / D5,D11 | NOT RUN |
| FR-028 | Tạo và xem lịch thanh toán  [Must] | Thuê 35 ngày có 2 kỳ 30 và 5 ngày; không tính tròn lên 60 ngày. | UC-11, UC-16 / AD-028 / 3.2 / D6,D4,D5,D11 | NOT RUN |
| FR-029 | Khởi tạo yêu cầu thu  [Must] | Không thanh toán trước đủ chữ ký; không tạo yêu cầu mới nếu lệnh cũ chưa rõ kết quả. | UC-17 / AD-029 / 4.1 / D6,D4,D5,D11 | NOT RUN |
| FR-030 | Nhận kết quả thu tiền  [Must] | Callback trùng không cộng tiền hai lần; sai số tiền chuyển đối soát. | UC-17 / AD-030 / 4.1 / D6,D4,D5,D11 | NOT RUN |
| FR-031 | Xác nhận booking  [Must] | Thiếu cọc, kỳ đầu hoặc chữ ký thì không Confirmed; hết hạn không hồi sinh. | UC-14, UC-17 / AD-031 / 3.2 / D6,D4,D5,D11 | NOT RUN |
| FR-032 | Theo dõi kỳ đến hạn và quá hạn  [Must] | Sau ngưỡng chỉ thông báo, không tự Terminated. | UC-16 / AD-032 / 4.1 / D6,D4,D5,D11 | NOT RUN |
| FR-033 | Đề nghị và xác nhận lịch check-in  [Must] | Không tạo check-in cho Requested hoặc trước ngày bắt đầu. | UC-18 / AD-033 / 5.1 / D7,D4,D8,D11 | NOT RUN |
| FR-034 | Cấp và cấp lại mã phiên  [Must] | Cấp lại không tạo phiên thứ hai; mã cũ không mở được phiên. | UC-18, UC-25 / AD-034 / 5.1 / D7,D4,D8,D11 | NOT RUN |
| FR-035 | Xác thực và mở phiên bàn giao  [Must] | Mã hết hạn, đã dùng hoặc sai booking bị từ chối. | UC-19, UC-26 / AD-035 / 5.1 / D7,D4,D8,D11 | NOT RUN |
| FR-036 | Ghi nhận số liệu và bằng chứng bàn giao  [Must] | Thiếu ảnh hoặc dòng bắt buộc thì chưa cho xác nhận; không quản lý tồn kho. | UC-20, UC-26 / AD-036 / 5.2 / D7,D4,D8,D11 | NOT RUN |
| FR-037 | Hai bên xác nhận bàn giao  [Must] | Một bên xác nhận chưa chuyển trạng thái cuối; hai bản khác phiên bản không hợp lệ. | UC-20, UC-26 / AD-037 / 5.2 / D7,D4,D8,D11 | NOT RUN |
| FR-038 | Cập nhật trạng thái sau check-in  [Must] | Không In Storage khi phiên Discrepancy hoặc bị từ chối. | UC-20 / AD-038 / 5.2 / D7,D4,D8,D11 | NOT RUN |
| FR-039 | Xử lý bất đồng bàn giao  [Must] | Từ chối nhận không giải ngân; mở lại cùng phiên nếu có thỏa thuận. | UC-21, UC-26 / AD-039 / 5.2 / D7,D4,D8,D11 | NOT RUN |
| FR-040 | Đề nghị và phản hồi gia hạn  [Should] | Không đủ chỗ thì giữ thời hạn cũ; không sửa capacity đang thuê. | UC-22 / AD-040 / 3.3 / D4,D5,D6,D11 | NOT RUN |
| FR-041 | Ký và thực hiện phụ lục gia hạn  [Should] | Không đủ chữ ký thì ngày cũ và lịch cũ không đổi. | UC-22 / AD-041 / 3.3 / D4,D5,D6,D11 | NOT RUN |
| FR-042 | Yêu cầu hủy trước check-in  [Must] | Accepted hủy hoàn 100%; Renter hủy trước 5 ngày dùng f2; không hủy trực tiếp In Storage. | UC-23 / AD-042 / 3.3 / D4,D5,D6,D11 | NOT RUN |
| FR-043 | Chấm dứt sớm khi đang lưu kho  [Should] | Terminated vẫn chiếm chỗ; không hoàn cọc trước check-out và hết claim. | UC-24 / AD-043 / 3.3 / D4,D5,D6,D11 | NOT RUN |
| FR-044 | Đặt lịch check-out  [Must] | Không đặt check-out khi chưa check-in; chỉ một phiên loại check-out. | UC-25 / AD-044 / 5.1 / D7,D4,D11 | NOT RUN |
| FR-045 | Đối chiếu bản ghi check-in khi check-out  [Must] | Không sửa check-in khi ghi check-out; hiển thị chênh lệch số lượng. | UC-26 / AD-045 / 5.2 / D7,D4,D11 | NOT RUN |
| FR-046 | Hoàn tất check-out và mở claim window  [Must] | Không giải phóng chỗ nếu chưa đủ xác nhận; claim tính từ lúc xác nhận. | UC-20, UC-26 / AD-046 / 5.3 / D7,D4,D11 | NOT RUN |
| FR-047 | Xử lý quá hạn chưa trả kho  [Should] | Qua end không tự trả chỗ hoặc Completed. | UC-27 / AD-047 / 5.3 / D7,D4,D11 | NOT RUN |
| FR-048 | Đánh giá điều kiện giải ngân  [Must] | Paid trước check-in không chi; có dispute chặn liên quan không chi. | UC-28 / AD-048 / 4.2 / D6,D8,D4,D11 | NOT RUN |
| FR-049 | Tính hoa hồng và tiền chi Host  [Must] | 20 triệu, r=10% → phí 2 triệu, Host 18 triệu; cọc không tính phí. | UC-28 / AD-049 / 4.2 / D6,D8,D4,D11 | NOT RUN |
| FR-050 | Gửi lệnh chi và ghi nhận kết quả  [Must] | Callback thất bại không Settled; trùng không chi hai lần. | UC-28 / AD-050 / 4.2 / D6,D8,D4,D11 | NOT RUN |
| FR-051 | Tính và thực hiện hoàn tiền khi hủy  [Must] | Ví dụ 20 triệu thuê + 20 triệu cọc, f2=20%: hoàn 36 triệu, Host 3,6 triệu, phí 0,4 triệu. | UC-23, UC-24, UC-29 / AD-051 / 4.2 / D6,D8,D4,D11 | NOT RUN |
| FR-052 | Hoàn cọc sau claim window  [Must] | Incident không chặn; cọc 20 triệu giữ 5 triệu → hoàn tối đa 15 triệu trước giải tỏa. | UC-29 / AD-052 / 4.2 / D6,D8,D4,D11 | NOT RUN |
| FR-053 | Điều chỉnh hoa hồng sau hoàn tiền  [Should] | Hoàn 5 triệu trên kỳ 20 triệu, r=10%: thu hồi Host 4,5 triệu, phí 0,5 triệu. | UC-30 / AD-053 / 4.2 / D6,D8,D4,D11 | NOT RUN |
| FR-054 | Đối soát và xử lý ngoại lệ tài chính  [Must] | Không tạo lệnh mới khi trạng thái chưa biết; sai số tiền không tự ghi thành công. | UC-30 / AD-054 / 4.3 / D6,D8,D4,D11 | NOT RUN |
| FR-055 | Hoàn tất booking  [Must] | Lệnh hoàn Pending hoặc Escalated Externally còn nghĩa vụ thì chưa Completed. | UC-29, UC-30, UC-35 / AD-055 / 4.3 / D6,D8,D4,D11 | NOT RUN |
| FR-056 | Tra cứu sao kê và hoa hồng  [Must] | Host thấy phí của mình; người ngoài không truy cập sao kê. | UC-31 / AD-056 / 4.3 / D6,D8,D4,D11 | NOT RUN |
| FR-057 | Ghi nhận incident  [Must] | Tạo incident đơn thuần không làm thay đổi số tiền giữ. | UC-32 / AD-057 / 6.1 / D8,D6,D11 | NOT RUN |
| FR-058 | Mở dispute hợp lệ  [Must] | Yêu cầu sau hạn không tự giữ tiền; có thể mở trong thời gian lưu kho. | UC-21, UC-33 / AD-058 / 6.1 / D8,D6,D11 | NOT RUN |
| FR-059 | Phân công và ghi nhận khoản giữ  [Must] | Hai dispute không giữ vượt tổng cọc còn khả dụng; chỉ Support ghi nhận khoản có căn cứ. | UC-33 / AD-059 / 6.1 / D8,D6,D11 | NOT RUN |
| FR-060 | Phản hồi và bổ sung bằng chứng  [Must] | Quá hạn không tự Closed; tệp bổ sung không ghi đè bằng chứng cũ. | UC-34 / AD-060 / 6.2 / D8,D6,D11 | NOT RUN |
| FR-061 | Hòa giải và xác nhận kết quả  [Must] | Một bên đồng ý chưa Resolved; không cho Support đơn phương phán quyết. | UC-34 / AD-061 / 6.2 / D8,D6,D11 | NOT RUN |
| FR-062 | Chuyển tranh chấp ra ngoài hoặc rút  [Should] | Escalated Externally không mặc định giải tỏa tiền hoặc Completed. | UC-34 / AD-062 / 6.2 / D8,D6,D11 | NOT RUN |
| FR-063 | Giải tỏa và phân bổ khoản giữ  [Must] | Không chi vượt số giữ; thất bại chưa coi đã giải tỏa. | UC-35 / AD-063 / 4.3 / D8,D6,D11 | NOT RUN |
| FR-064 | Tra cứu và đóng incident  [Should] | Đóng Incident không giải tỏa khoản giữ của Dispute. | UC-32 / AD-064 / 6.1 / D8,D6,D11 | NOT RUN |
| FR-065 | Đánh giá đối tác  [Should] | Booking chưa Completed hoặc review thứ hai bị từ chối. | UC-36 / AD-065 / 7.1 / D9,D4,D11 | NOT RUN |
| FR-066 | Tính và hiển thị uy tín  [Should] | 2 review với N_review=3 → 0,5; đủ 3 review dùng trung bình/5. | UC-36, UC-37 / AD-066 / 7.1 / D9,D4,D11 | NOT RUN |
| FR-067 | Gỡ đánh giá vi phạm  [Should] | Review bị gỡ không làm thay đổi lịch sử điểm gốc đã lưu của match. | UC-37 / AD-067 / 7.1 / D9,D4,D11 | NOT RUN |
| FR-068 | Tạo thông báo nghiệp vụ  [Must] | Host nhận yêu cầu mới; người ngoài không nhận thông báo booking. | UC-38 / AD-068 / 7.2 / D10,D11 | NOT RUN |
| FR-069 | Gửi qua cổng và thử lại  [Should] | Cổng lỗi không rollback Booking; vẫn xem thông báo trong app. | UC-39 / AD-069 / 7.2 / D10,D11 | NOT RUN |
| FR-070 | Đình chỉ và khôi phục tổ chức/tin đăng  [Must] | Suspended không tạo booking mới; bên cũ vẫn hoàn tất giao dịch. | UC-40 / AD-070 / 1.2 / D1,D2,D3,D6,D8,D9,D11 | NOT RUN |
| FR-071 | Quản lý danh mục và ma trận  [Must] | Ma trận mới không sửa Match Check Result đã lưu; cặp thiếu bị loại. | UC-41 / AD-071 / 1.3 / D1,D2,D3,D6,D8,D9,D11 | NOT RUN |
| FR-072 | Cấu hình tham số và trọng số  [Must] | r ngoài 0–100% hoặc trọng số tổng khác 100% bị từ chối; booking cũ giữ tham số. | UC-41 / AD-072 / 1.3 / D1,D2,D3,D6,D8,D9,D11 | NOT RUN |
| FR-073 | Quản lý mẫu hợp đồng  [Should] | Mẫu mới không đổi hợp đồng cũ; mẫu thiếu trường giá/hạn không công bố. | UC-41 / AD-073 / 1.3 / D1,D2,D3,D6,D8,D9,D11 | NOT RUN |
| FR-074 | Ghi và tra cứu lịch sử trạng thái  [Must] | Mỗi chuyển trạng thái có log; không có chức năng sửa/xóa log thông thường. | UC-42 / AD-074 / 1.3 / D1,D2,D3,D6,D8,D9,D11 | NOT RUN |
| FR-075 | Báo cáo vận hành và doanh thu  [Should] | Doanh thu không tính cọc hay lệnh Pending; số liệu khớp sao kê. | UC-43 / AD-075 / 7.3 / D1,D2,D3,D6,D8,D9,D11 | NOT RUN |
| NFR-001 | Thời gian phản hồi tìm kho  [Must] | p95 ≤ 2 giây, 500 listing, 2.000 reservation, 20 người dùng đồng thời, 100 truy vấn sau warm-up; không tính mạng Internet bên ngoài; Chạy load test, lưu p95 và dataset; kiểm đúng kết quả H1–H9. | NFR test | NOT RUN |
| NFR-002 | Thao tác nghiệp vụ thông thường  [Must] | p95 ≤ 1,5 giây cho đọc/ghi không upload, 20 phiên đồng thời, 100 lượt; không tính thời gian chờ PSP/ký; Đo API và kiểm mã lỗi, không gộp thời gian đối tác. | NFR test | NOT RUN |
| NFR-003 | Xử lý tệp  [Should] | Ảnh ≤ 5 MB/tệp, PDF ≤ 10 MB/tệp, số ảnh tối thiểu theo N_photo (mặc định 3); p95 upload 5 MB ≤ 5 giây trên LAN demo; Thử 20 tệp hợp lệ và tệp vượt hạn; kiểm thời gian và thông báo. | NFR test | NOT RUN |
| NFR-004 | Tác vụ theo hạn  [Must] | Các tác vụ đến hạn được bắt đầu xử lý trong 60 giây khi app và worker hoạt động; kiểm điều kiện deadline ngay khi nhận thao tác; Tạo 20 deadline; đo độ trễ; thử callback đúng thời điểm hết hạn. | NFR test | NOT RUN |
| NFR-005 | Giao dịch nguyên tử  [Must] | 0 trường hợp giữ vượt diện tích do cạnh tranh; thay đổi booking/reservation/snapshot/log đồng thành công hoặc rollback; Chạy 20 lần hai request đồng thời vào vùng 100m², mỗi request 60m²; gây lỗi giữa transaction. | NFR test | NOT RUN |
| NFR-006 | Tính lặp an toàn  [Must] | Cùng mã nghiệp vụ/callback không tạo hiệu ứng thu/chi/hoàn/giữ/ký lặp; 0 sai lệch khi lặp 10 lần; Replay cùng callback và callback đến muộn; so sánh tiền, trạng thái, số bản ghi. | NFR test | NOT RUN |
| NFR-007 | Khôi phục sau gián đoạn  [Must] | Sau restart, giao dịch Pending, deadline và thông báo chưa xử lý còn tồn tại; worker đánh giá lại trong 60 giây sau khi sẵn sàng; Tắt app sau ghi lệnh trước callback; bật lại và kiểm không chi trùng. | NFR test | NOT RUN |
| NFR-008 | Sao lưu và phục hồi  [Should] | RPO ≤ 24 giờ, RTO ≤ 30 phút trên môi trường demo; sao lưu database và tệp liên quan ít nhất mỗi ngày khi demo vận hành; Phục hồi từ bản sao trên máy thử, kiểm số dòng, hash tệp và thời gian. | NFR test | NOT RUN |
| NFR-009 | Xác thực mật khẩu  [Must] | Không lưu mật khẩu plaintext; hash mật khẩu bằng Argon2id hoặc bcrypt (cost ≥ 12 nếu dùng bcrypt); giới hạn 5 lần sai/15 phút theo tài khoản; Kiểm cấu hình, DB mẫu, thử sai 6 lần; không log mật khẩu. | NFR test | NOT RUN |
| NFR-010 | Kiểm soát truy cập theo vai trò  [Must] | 100% API và tệp nghiệp vụ kiểm quyền phía server, từ chối mặc định; phân tách tổ chức, quyền nhân sự kho và quyền nội bộ; Thử từng actor truy cập trái quyền, thay ID booking/tệp, kiểm 401/403 hoặc 404 phù hợp. | NFR test | NOT RUN |
| NFR-011 | Phiên đăng nhập  [Must] | Phiên hết hiệu lực sau 30 phút không hoạt động, tối đa 12 giờ; đăng xuất vô hiệu phiên; xác thực lại khi xác nhận bàn giao; Dùng đồng hồ kiểm thử, thử token cũ, xác nhận khi chưa xác thực lại. | NFR test | NOT RUN |
| NFR-012 | Bảo vệ dữ liệu truyền tải và bí mật  [Must] | HTTPS khi triển khai qua mạng ngoài localhost; bí mật qua biến môi trường, không commit vào Git; dữ liệu demo giả lập; Kiểm cấu hình triển khai, quét repository và thử kết nối; localhost chỉ phục vụ demo cục bộ. | NFR test | NOT RUN |
| NFR-013 | Kiểm tra đầu vào và tệp  [Must] | Server kiểm kiểu, giới hạn, quyền và chữ ký định dạng ảnh/PDF; tên lưu không do client quyết định; không thực thi tệp tải lên; Thử tệp giả đuôi, path traversal, input injection, tệp quá cỡ; không truy cập trái quyền. | NFR test | NOT RUN |
| NFR-014 | Xác thực nguồn kết quả đối tác  [Must] | 100% callback kiểm nguồn mô phỏng bằng bí mật/chữ ký, mã nghiệp vụ và dữ liệu khớp; từ chối callback giả; Gửi callback thiếu/sai chữ ký hoặc mã/số tiền; trạng thái không bị cập nhật sai. | NFR test | NOT RUN |
| NFR-015 | Toàn vẹn bằng chứng  [Must] | PDF/ảnh có SHA-256; bản xác nhận cuối không sửa/xóa qua API; bản ghi bổ sung tách biệt; Sửa một byte phát hiện hash sai; thử ghi đè ảnh, hợp đồng đã ký, log. | NFR test | NOT RUN |
| NFR-016 | Tối thiểu hóa và thời hạn dữ liệu  [Must] | Không thu dữ liệu ngoài trường nghiệp vụ; liên hệ trực tiếp ẩn trước Confirmed; hồ sơ demo dùng dữ liệu giả, thời hạn giữ dữ liệu cấu hình 365 ngày (không tự xóa hồ sơ còn nghĩa vụ); Kiểm API trước/sau Confirmed, cấu hình thời hạn và hồ sơ đang tranh chấp; xóa dữ liệu chỉ theo quy trình có quyền, không áp dụng như chuẩn pháp lý. | NFR test | NOT RUN |
| NFR-017 | Tính đầy đủ các quy tắc nghiệp vụ  [Must] | 100% quy tắc có truy vết đến FR hoặc constraint và test; không bỏ qua hard filter, xác nhận 2 bên hoặc điều kiện Completed; Rà ma trận truy vết và chạy acceptance test trên chức năng đã triển khai; phần chưa triển khai ghi rõ. | NFR test | NOT RUN |
| NFR-018 | Tính chính xác tiền  [Must] | VND số nguyên; tính theo snapshot và quy tắc làm tròn half-up; 0 chênh lệch giữa tổng các khoản thu/chi/hoàn/giữ và số dư ghi nhận trong kịch bản demo; Đối chiếu ví dụ §5.4, số tiền lẻ, hoàn nhiều lần, thu hồi sau chi. | NFR test | NOT RUN |
| NFR-019 | Giao diện thích ứng  [Must] | Luồng chính sử dụng được ở chiều rộng 360 px và desktop 1280 px; không cuộn ngang toàn trang, nút xác nhận và thông báo lỗi nhìn thấy được; Thử trên trình duyệt hai viewport, bàn giao trên điện thoại mô phỏng. | NFR test | NOT RUN |
| NFR-020 | Thông báo lỗi và ngăn thao tác nhầm  [Must] | 100% lỗi nghiệp vụ đã mô hình hóa có thông báo dễ hiểu, mã/lý do và hành động tiếp theo nếu có; hủy/chi/đồng ý hòa giải yêu cầu xác nhận; Chạy kịch bản lỗi và kiểm nội dung; không hiển thị stack trace. | NFR test | NOT RUN |
| NFR-021 | Khả năng sử dụng luồng chính  [Should] | Ít nhất 4/5 người thử hoàn tất tìm–đặt–xác nhận giao dịch mô phỏng không cần người hướng dẫn thao tác; ≤ 10 phút/luồng, dữ liệu seed; Kiểm thử 5 người, ghi thời gian, lỗi, tỷ lệ thành công; không coi là nghiên cứu đại diện thị trường. | NFR test | NOT RUN |
| NFR-022 | Khả năng tiếp cận cơ bản  [Should] | Form có nhãn, điều khiển chính dùng bàn phím, focus rõ; không chỉ dùng màu để thể hiện trạng thái; Thử tab/enter và kiểm tương phản chữ thông thường ≥ 4,5:1 ở màn hình chính. | NFR test | NOT RUN |
| NFR-023 | Tương tác đối tác mô phỏng  [Must] | Mỗi interface PSP/ký/thông báo có cấu trúc request/response, mã giao dịch, lỗi và trạng thái được định nghĩa; không dùng tiền/chữ ký thật; Contract test thành công, lỗi, trùng, sai mã, timeout trên từng interface. | NFR test | NOT RUN |
| NFR-024 | Khả năng truy vết và kiểm thử  [Must] | 100% FR có ID ổn định, nguồn, IPO, tiêu chí nghiệm thu và ánh xạ UC/Activity; code/test ghi ID FR hoặc mapping; NFR có phép đo; Rà ma trận và repository; không có FR mất liên kết; trạng thái chưa chạy được đánh dấu. | NFR test | NOT RUN |
| NFR-025 | Cấu hình và phân tách nghiệp vụ  [Must] | Tham số nghiệp vụ cấu hình được, lưu lịch sử; thay đổi r/trọng số không sửa code; tính tiền và capacity có test độc lập; Đổi r trong cấu hình, kiểm booking mới/cũ; chạy test hai module. | NFR test | NOT RUN |
| NFR-026 | Khả năng sửa đổi và triển khai  [Should] | README hướng dẫn cài, seed, chạy và reset demo; từ repository sạch chạy được bằng hướng dẫn trên một máy khác trong ≤ 30 phút nếu đã có runtime; Một thành viên khác thực hiện cài đặt, ghi bước và thời gian. | NFR test | NOT RUN |
| NFR-027 | Môi trường và trình duyệt  [Should] | Chạy trên 1 môi trường máy phát triển và 1 môi trường demo độc lập; luồng chính hoạt động trên Chrome và Edge bản đang dùng của nhóm; Kiểm chạy seed cùng cấu hình mẫu, ghi phiên bản thực tế khi test. | NFR test | NOT RUN |
| NFR-028 | Không kích hoạt hậu quả thực tế  [Must] | 100% thao tác ký, thu/chi/giữ, thông báo ngoài app ở chế độ mô phỏng; UI ghi rõ; không gửi tiền, email/SMS thật hay phán quyết tự động; Kiểm adapter và cấu hình không có credential thật; thử giao dịch và dispute. | NFR test | NOT RUN |
