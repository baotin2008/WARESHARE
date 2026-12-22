# WARESHARE_FR_NFR — bản trích văn bản cho Codex

Bản DOCX cùng tên là tài liệu gốc. Bản trích giữ thứ tự đoạn và ô bảng, không giữ định dạng hình ảnh.

FUNCTIONAL & NON-FUNCTIONAL REQUIREMENTS

Đặc tả yêu cầu hệ thống

Nền tảng giao dịch chia sẻ không gian kho bãi giữa doanh nghiệp (B2B)

1. Phạm vi và cách sử dụng

Nguồn nghiệp vụ duy nhất: WARESHARE_Project_Definition.docx, đặc biệt §3, §4, §5 và §6. Tài liệu này không mở rộng sang WMS, AI, blockchain, IoT, thanh toán thật, tích hợp bảo hiểm hoặc bản đồ. Các quy tắc BR, ER, E giữ nguyên mã. Tham chiếu ISO/IEC/IEEE 29148:2018 và ISO/IEC 25010:2023 theo phạm vi mô tả công khai; không tuyên bố phù hợp toàn văn tiêu chuẩn.

FR mô tả hành vi hệ thống phải cung cấp, với actor/kích hoạt, tiền điều kiện, Input–Process–Output, nguồn và tiêu chí nghiệm thu. “Tác vụ nội bộ” và “kích hoạt nội bộ” không phải actor UML hoặc external entity DFD. NFR mô tả chất lượng/ràng buộc có điều kiện đo và phương pháp kiểm thử. Quy tắc nghiệp vụ BR/ER và tham số không mặc nhiên là NFR.

Ưu tiên MoSCoW trong phạm vi đồ án: Must = phải có để demo an toàn; Should = triển khai nếu đủ thời gian nhưng vẫn phải phân tích/mô hình hóa; Could = tùy chọn. Không có FR Won’t trong tài liệu này; các chức năng ngoài phạm vi nằm trong Definition. Tất cả FR có mục tiêu và tiêu chí nghiệm thu; chưa được đánh dấu đã triển khai hoặc đã kiểm thử. Mọi FR phải được ánh xạ sang Use Case và Activity ở giai đoạn tiếp theo, kể cả hành vi nội bộ; một UC có thể hiện thực nhiều FR, và FR dùng chung có thể xuất hiện trong nhiều Activity.

Cách đọc nguồn: BR-01,04–06 nghĩa là BR-01 và BR-04 đến BR-06; tương tự ER, E, P. Mỗi mục Process là hành vi bắt buộc nếu chức năng được triển khai; khi điều kiện không đạt, không chuyển trạng thái hoặc sinh tác dụng phụ trái quy tắc, trả mã/lý do tương ứng. Các ngoại lệ nguồn được liệt kê trong dòng Nguồn; xem Definition §6.5 để biết tình huống.

2. Danh mục nhóm yêu cầu

| Quy trình | Nhóm | Dải mã | Số FR |
| --- | --- | --- | --- |
| P01 | Đăng ký và xác minh tổ chức | FR-001 – FR-005 | 5 |
| P02 | Kho và tin đăng | FR-006 – FR-010 | 5 |
| P03 | Tìm kiếm và ghép nối | FR-011 – FR-018 | 8 |
| P04 | Yêu cầu đặt chỗ | FR-019 – FR-023 | 5 |
| P05 | Hợp đồng điện tử | FR-024 – FR-027 | 4 |
| P06 | Thanh toán và đặt cọc | FR-028 – FR-032 | 5 |
| P07 | Bàn giao nhập kho | FR-033 – FR-039 | 7 |
| P08 | Gia hạn và hủy | FR-040 – FR-043 | 4 |
| P09 | Bàn giao xuất kho | FR-044 – FR-047 | 4 |
| P10 | Giải ngân và đối soát | FR-048 – FR-056 | 9 |
| P11 | Sự cố và tranh chấp | FR-057 – FR-064 | 8 |
| P12 | Đánh giá và uy tín | FR-065 – FR-067 | 3 |
| P13 | Thông báo | FR-068 – FR-069 | 2 |
| P14 | Quản trị và báo cáo | FR-070 – FR-075 | 6 |

Tổng: 75 FR (60 Must, 14 Should, 1 Could); 28 NFR (22 Must, 6 Should).

3. Functional Requirements (FR)

P01 – Đăng ký và xác minh tổ chức

FR-001  Đăng ký tổ chức  [Must]

Actor / kích hoạt:  Đại diện doanh nghiệp

Tiền điều kiện:  Chưa có hồ sơ tổ chức

Input:  Mã số doanh nghiệp, tên, địa chỉ, đại diện, email, mật khẩu, vai trò đăng ký

Process:  Kiểm tra bắt buộc, mã doanh nghiệp và email không trùng; tạo tài khoản và tổ chức Pending Verification

Output:  Hồ sơ và tài khoản; thông báo tiếp nhận

Nguồn / ngoại lệ:  P01; BR-01,04,34; E-01

Nghiệm thu:  Thiếu trường hoặc trùng mã bị từ chối; hồ sơ hợp lệ chưa được đăng tin/đặt chỗ.

FR-002  Đăng nhập và đăng xuất  [Must]

Actor / kích hoạt:  Người dùng

Tiền điều kiện:  Có tài khoản

Input:  Thông tin xác thực; yêu cầu kết thúc phiên

Process:  Xác thực, tạo phiên theo vai trò; đăng xuất hủy phiên

Output:  Phiên truy cập hoặc lỗi xác thực

Nguồn / ngoại lệ:  P01; §2.4, §6.2; BR-34

Nghiệm thu:  Sai mật khẩu không cấp phiên; sau đăng xuất phiên cũ không còn quyền.

FR-003  Nộp và bổ sung hồ sơ xác minh  [Must]

Actor / kích hoạt:  Đại diện doanh nghiệp

Tiền điều kiện:  Tổ chức Pending Verification hoặc Rejected

Input:  Tài liệu pháp nhân, người đại diện, quyền cho thuê nếu có

Process:  Lưu hồ sơ và metadata, cho nộp lại hồ sơ bị từ chối; chuyển Pending Verification

Output:  Hồ sơ chờ xét duyệt

Nguồn / ngoại lệ:  P01; BR-01,34; E-01

Nghiệm thu:  Hồ sơ bị từ chối có thể bổ sung; chưa duyệt thì không giao dịch.

FR-004  Xét duyệt tổ chức  [Must]

Actor / kích hoạt:  Admin

Tiền điều kiện:  Hồ sơ Pending Verification

Input:  Hồ sơ, quyết định, lý do

Process:  Kiểm tra tài liệu; duyệt và cấp vai trò đã đăng ký hoặc từ chối; ghi lịch sử

Output:  Verified hoặc Rejected; thông báo

Nguồn / ngoại lệ:  P01; BR-01,04,32; E-01

Nghiệm thu:  Admin duyệt hợp lệ mới kích hoạt quyền Host/Renter; từ chối có lý do.

FR-005  Quản lý thành viên tổ chức  [Should]

Actor / kích hoạt:  Đại diện được ủy quyền

Tiền điều kiện:  Tổ chức đã xác minh

Input:  Tài khoản thành viên, vai trò, quyền, trạng thái

Process:  Thêm, thay đổi hoặc thu hồi quyền thuộc tổ chức; chỉ cấp quyền trong phạm vi được ủy quyền

Output:  Danh sách thành viên, quyền cập nhật

Nguồn / ngoại lệ:  P01; §2.4, §4.1; BR-04,34

Nghiệm thu:  Nhân sự kho không được ký hợp đồng nếu không được cấp quyền ký; không sửa thành viên tổ chức khác.

P02 – Kho và tin đăng

FR-006  Quản lý hồ sơ kho  [Must]

Actor / kích hoạt:  Host

Tiền điều kiện:  Verified có quyền Host

Input:  Tên kho, địa chỉ, tọa độ, tài liệu, thời hạn, quyền cho thuê

Process:  Tạo/cập nhật Warehouse thuộc Host; kiểm tra tọa độ và hồ sơ

Output:  Warehouse và tài liệu

Nguồn / ngoại lệ:  P02; BR-01,34; E-01

Nghiệm thu:  Host chỉ sửa kho của mình; tài liệu thiếu không đủ điều kiện H8.

FR-007  Tạo tin đăng không gian  [Must]

Actor / kích hoạt:  Host

Tiền điều kiện:  Kho thuộc Host đã xác minh

Input:  Vùng vật lý, m², [start,end), min/max ngày, giá, cọc, nhiệt độ, nhóm hàng, dịch vụ

Process:  Kiểm tra dữ liệu và khai báo vùng không chồng lấn; tạo Draft

Output:  Listing Draft

Nguồn / ngoại lệ:  P02; BR-02,03,05; E-01

Nghiệm thu:  Không tạo tin diện tích âm, ngày đảo, giá không hợp lệ; Draft không xuất hiện tìm kiếm.

FR-008  Gửi và xét duyệt tin đăng  [Must]

Actor / kích hoạt:  Host; Admin

Tiền điều kiện:  Draft hoặc hồ sơ sửa sau Rejected

Input:  Listing, tài liệu, quyết định/lý do

Process:  Host gửi Pending Review; Admin kiểm tra hồ sơ, vùng và điều kiện; chuyển Active hoặc Rejected

Output:  Kết quả xét duyệt

Nguồn / ngoại lệ:  P02; BR-01,02,03,32; E-01

Nghiệm thu:  Chỉ Active và Host Verified được tìm thấy; từ chối phải ghi lý do.

FR-009  Sửa, tạm dừng và đóng tin đăng  [Must]

Actor / kích hoạt:  Host

Tiền điều kiện:  Listing thuộc Host

Input:  Dữ liệu sửa, lệnh pause/resume/close

Process:  Sửa điều khoản/an toàn phải duyệt lại; pause/resume theo §3.8; đóng khi không còn booking chiếm chỗ

Output:  Trạng thái và nội dung mới

Nguồn / ngoại lệ:  P02; BR-02,03,33; E-02

Nghiệm thu:  Không đóng tin đang có chỗ giữ; hợp đồng cũ không bị đổi khi sửa giá.

FR-010  Kiểm tra hết hạn tài liệu kho  [Must]

Actor / kích hoạt:  Tác vụ định kỳ nội bộ

Tiền điều kiện:  Có tài liệu đã duyệt

Input:  Ngày hiện tại, hạn hồ sơ, listing liên quan

Process:  Đình chỉ tin Active/Paused nếu hồ sơ cần thiết hết hạn; không tự hủy booking cũ

Output:  Suspended, cảnh báo

Nguồn / ngoại lệ:  P02; BR-02,32; E-01,02

Nghiệm thu:  Hồ sơ hết hạn không còn cho đặt mới; giao dịch cũ vẫn truy cập được.

P03 – Tìm kiếm và ghép nối

FR-011  Nhập nhu cầu và kiểm tra khai báo  [Must]

Actor / kích hoạt:  Renter

Tiền điều kiện:  Verified có quyền Renter

Input:  Khoảng thuê, diện tích, vị trí, nhóm hàng, nhiệt độ, dịch vụ, ngân sách, ưu tiên

Process:  Kiểm tra C0, dữ liệu bắt buộc, G3 cần nhiệt độ; HS Code chỉ tham khảo

Output:  Nhu cầu hợp lệ hoặc X-EXCL/lỗi trường

Nguồn / ngoại lệ:  P03; BR-05,06; C0

Nghiệm thu:  Nhóm loại trừ bị từ chối; không chạy xếp hạng với đầu vào sai.

FR-012  Lọc kho theo trạng thái và thời gian  [Must]

Actor / kích hoạt:  Renter

Tiền điều kiện:  Nhu cầu hợp lệ

Input:  Nhu cầu, Listing, Host, ngày khả dụng, min/max ngày

Process:  Áp dụng H1,H2,H4 và loại tin của chính Renter (BR-04)

Output:  Ứng viên đạt hoặc mã loại

Nguồn / ngoại lệ:  P03; BR-01,02,04,06; H1,H2,H4

Nghiệm thu:  Tin Paused, hết thời gian hoặc tự thuê bị loại.

FR-013  Tính diện tích khả dụng  [Must]

Actor / kích hoạt:  Renter; Host (tái kiểm)

Tiền điều kiện:  Khoảng thuê hợp lệ

Input:  Diện tích vùng, reservation, trạng thái, ngày thuê

Process:  Tính min diện tích còn trống từng ngày theo BR-03; xét quá hạn chưa trả và hold gia hạn

Output:  Diện tích khả dụng; kết quả H3/X-CAP

Nguồn / ngoại lệ:  P03; BR-03,06; H3; E-04,16

Nghiệm thu:  Kho 100m², hai booking 60m² không đồng thời: còn 40m², không phải -20m².

FR-014  Lọc điều kiện hàng và tương thích  [Must]

Actor / kích hoạt:  Renter

Tiền điều kiện:  C0 đạt

Input:  Nhóm hàng yêu cầu, chính sách Host, ma trận, booking giao thời gian

Process:  Áp dụng H5/H6 cho mọi cặp nhóm cần kiểm tra, kể cả trong yêu cầu và nhóm đang lưu gần; thiếu quy tắc thì loại

Output:  Đạt hoặc X-CARGO/X-COMPAT

Nguồn / ngoại lệ:  P03; BR-05,06,07; H5,H6

Nghiệm thu:  G2 và G4 không tương thích theo ma trận mặc định; không cho bỏ qua.

FR-015  Lọc nhiệt độ và chứng nhận  [Must]

Actor / kích hoạt:  Renter

Tiền điều kiện:  C0 đạt

Input:  Nhiệt độ yêu cầu, khả năng kho, tài liệu được duyệt, ngày hết hạn

Process:  H7/H8: bao trùm nhiệt độ, kiểm tra hồ sơ đến hết kỳ thuê

Output:  Đạt hoặc X-TEMP/X-CERT

Nguồn / ngoại lệ:  P03; BR-06; H7,H8; E-01

Nghiệm thu:  Giấy tờ hết hạn trước end bị loại; nhiệt độ không bao trùm bị loại.

FR-016  Lọc địa lý  [Must]

Actor / kích hoạt:  Renter

Tiền điều kiện:  Nhu cầu vị trí hợp lệ

Input:  Khu vực hoặc điểm tham chiếu và bán kính; tọa độ Host

Process:  Kiểm H9; tính Haversine khi có tọa độ; không gọi dịch vụ bản đồ

Output:  Đạt hoặc X-GEO, khoảng cách nếu có

Nguồn / ngoại lệ:  P03; BR-06; H9; §7.2

Nghiệm thu:  Kho ngoài bán kính bị loại; tìm theo khu vực không bắt buộc điểm tham chiếu.

FR-017  Xếp hạng kết quả  [Must]

Actor / kích hoạt:  Renter

Tiền điều kiện:  Có ứng viên đạt toàn bộ H1–H9

Input:  Tổng giá, khoảng cách, diện tích trống, dịch vụ, review, bộ trọng số

Process:  Tính điểm theo §3.3.3; chuẩn hóa, xử lý thiếu dữ liệu; sắp xếp điểm, uy tín, mã Listing

Output:  Danh sách có điểm thành phần và tổng

Nguồn / ngoại lệ:  P03; BR-06,07; §3.3.3; BO1

Nghiệm thu:  Đồng giá/đồng khoảng cách không chia cho 0; trọng số tổng 100%; kết quả ổn định.

FR-018  Giải thích kết quả và không có kho phù hợp  [Must]

Actor / kích hoạt:  Renter

Tiền điều kiện:  Đã chạy lọc

Input:  Kết quả H1–H9, mã loại, điểm, ngân sách

Process:  Hiển thị lý do khớp, cảnh báo vượt ngân sách, thống kê mã loại; gợi ý đổi ngày/bán kính/diện tích nếu rỗng

Output:  Kết quả giải thích hoặc thông báo không phù hợp

Nguồn / ngoại lệ:  P03; BR-06; E-03; BO1

Nghiệm thu:  Không có kho đạt thì danh sách rỗng; không nới H5–H8; không tự chia booking.

P04 – Yêu cầu đặt chỗ

FR-019  Gửi yêu cầu đặt chỗ  [Must]

Actor / kích hoạt:  Renter

Tiền điều kiện:  Verified; chọn Listing hợp lệ

Input:  Listing, khoảng thuê, diện tích, dòng hàng/bao bì/số lượng/khối lượng/giá trị

Process:  Kiểm C0, H1–H9, BR-04; lưu kết quả kiểm tra, phiên bản ma trận và tạo Requested với hạn phản hồi

Output:  Booking Requested, thông báo Host

Nguồn / ngoại lệ:  P04; BR-01,04–08; E-04

Nghiệm thu:  Booking Requested chưa giữ chỗ; tự thuê hoặc không đạt filter bị từ chối.

FR-020  Xem và theo dõi booking  [Must]

Actor / kích hoạt:  Host; Renter

Tiền điều kiện:  Là bên tham gia

Input:  Bộ lọc, mã booking

Process:  Tra cứu trạng thái, hồ sơ, lịch sử, deadline; ẩn liên hệ trực tiếp trước Confirmed

Output:  Chi tiết và danh sách booking

Nguồn / ngoại lệ:  P04; BR-30,32; §6.2

Nghiệm thu:  Tổ chức khác không xem được booking; liên hệ chỉ hiển thị sau Confirmed.

FR-021  Host chấp nhận và giữ chỗ  [Must]

Actor / kích hoạt:  Host

Tiền điều kiện:  Requested còn T_response

Input:  Quyết định, booking, điều kiện hiện hành

Process:  Tái kiểm C0/H1–H9/BR-04; transaction giữ chỗ, snapshot giá/r/tham số, sinh hợp đồng và lịch tiền; lưu Match Check Result

Output:  Accepted hoặc từ chối do điều kiện thay đổi

Nguồn / ngoại lệ:  P04; BR-03,07,09,21,33; ER-01; E-04

Nghiệm thu:  Hai yêu cầu 60m² cạnh tranh kho 100m²: chỉ một được Accepted nếu chồng thời gian.

FR-022  Từ chối hoặc rút yêu cầu  [Must]

Actor / kích hoạt:  Host; Renter

Tiền điều kiện:  Requested chưa hết hạn

Input:  Quyết định Host hoặc Renter rút, lý do

Process:  Kiểm quyền và trạng thái; chuyển Rejected hoặc Withdrawn

Output:  Kết quả và thông báo

Nguồn / ngoại lệ:  P04; BR-08,32; §3.8

Nghiệm thu:  Renter không rút theo thao tác này sau Accepted; không giữ chỗ.

FR-023  Hết hạn phản hồi và giữ chỗ  [Must]

Actor / kích hoạt:  Tác vụ định kỳ nội bộ

Tiền điều kiện:  Requested hoặc Accepted

Input:  Deadline, trạng thái, khoản đã thu

Process:  Hết T_response → Expired; hết T_hold chưa Confirmed → Expired, nhả chỗ, hủy hợp đồng/nghĩa vụ chưa thu, kích hoạt hoàn

Output:  Booking Expired, yêu cầu hoàn nếu có

Nguồn / ngoại lệ:  P04; BR-08,09,10; ER-02; E-05,06

Nghiệm thu:  Callback muộn không hồi sinh Booking; thu muộn được chuyển xử lý hoàn.

P05 – Hợp đồng điện tử

FR-024  Sinh và xem hợp đồng  [Must]

Actor / kích hoạt:  Host; Renter; kích hoạt ER-01

Tiền điều kiện:  Accepted

Input:  Snapshot booking, mẫu hợp đồng, giá và điều khoản

Process:  Sinh đúng một Contract Draft khi Accepted; hiển thị điều khoản thuê không gian, lịch tiền và phiên bản

Output:  Contract Draft và bản xem

Nguồn / ngoại lệ:  P05; BR-13,15,21,33; ER-01

Nghiệm thu:  Thay đổi mẫu sau Accepted không làm đổi hợp đồng đã sinh.

FR-025  Gửi ký và nhận kết quả ký  [Must]

Actor / kích hoạt:  Host; Renter; E-signature Provider

Tiền điều kiện:  Contract Draft/Awaiting Signatures; còn hạn

Input:  Mã hợp đồng, người ký được ủy quyền, tài liệu, kết quả đối tác

Process:  Gửi ký mô phỏng; lưu sự kiện ký theo bên; kiểm đúng hợp đồng, không xử lý trùng; đủ hai bên chuyển Fully Executed

Output:  Trạng thái ký, dấu vết ký

Nguồn / ngoại lệ:  P05; BR-13,14; E-06,07

Nghiệm thu:  Một bên ký chưa đủ; callback trùng không tạo chữ ký thứ hai; lỗi có thể thử lại trong hạn.

FR-026  Lưu và tải hợp đồng đã ký  [Must]

Actor / kích hoạt:  Host; Renter; E-signature Provider

Tiền điều kiện:  Có tài liệu ký

Input:  PDF ký mô phỏng, hash, mã tham chiếu

Process:  Lưu PDF và dấu vết; khóa nội dung đã ký; cho bên có quyền tải

Output:  Tài liệu và thông tin kiểm tra toàn vẹn

Nguồn / ngoại lệ:  P05; BR-13,14,34

Nghiệm thu:  Tải bản đã ký trùng hash; không chỉnh sửa PDF đã ký.

FR-027  Lưu tham chiếu bảo hiểm  [Could]

Actor / kích hoạt:  Host; Renter

Tiền điều kiện:  Có booking/hợp đồng liên quan

Input:  Số chứng nhận, thời hạn, giá trị, tệp

Process:  Lưu thông tin tự khai và tệp; không xác nhận bảo hiểm hay tích hợp bên ngoài

Output:  Insurance Reference

Nguồn / ngoại lệ:  P05; §3.6, §7.2; BR-34

Nghiệm thu:  Không tự phát hành bảo hiểm, không ảnh hưởng điều kiện ký nếu không yêu cầu.

P06 – Thanh toán và đặt cọc

FR-028  Tạo và xem lịch thanh toán  [Must]

Actor / kích hoạt:  Host; Renter; kích hoạt ER-01

Tiền điều kiện:  Accepted

Input:  Giá VND/m²/ngày, diện tích, ngày thuê, cọc, kỳ 30 ngày

Process:  Tính kỳ đầu và kỳ cuối theo số ngày thực, cọc riêng; lưu snapshot và ngày đến hạn

Output:  Payment Schedule Items

Nguồn / ngoại lệ:  P06; BR-10,16,33; §3.9; ER-01

Nghiệm thu:  Thuê 35 ngày có 2 kỳ 30 và 5 ngày; không tính tròn lên 60 ngày.

FR-029  Khởi tạo yêu cầu thu  [Must]

Actor / kích hoạt:  Renter; PSP

Tiền điều kiện:  Khoản đầu: Fully Executed, Accepted còn hạn; kỳ sau Confirmed/In Storage đến hạn

Input:  Khoản phải trả, mã nghiệp vụ, số tiền

Process:  Kiểm trạng thái/số dư; tạo Pending và gửi PSP mô phỏng; không thu trùng khoản đang Pending

Output:  Payment Transaction Pending

Nguồn / ngoại lệ:  P06; BR-10,16; E-08

Nghiệm thu:  Không thanh toán trước đủ chữ ký; không tạo yêu cầu mới nếu lệnh cũ chưa rõ kết quả.

FR-030  Nhận kết quả thu tiền  [Must]

Actor / kích hoạt:  PSP

Tiền điều kiện:  Có lệnh thu tương ứng

Input:  Mã nghiệp vụ, mã PSP, số tiền, trạng thái

Process:  Kiểm nguồn và đối chiếu; ghi Succeeded/Failed, cập nhật Paid nếu đủ; trùng bỏ qua, chưa rõ giữ Pending; thu muộn chuyển hoàn

Output:  Khoản tiền và giao dịch cập nhật

Nguồn / ngoại lệ:  P06; BR-10,16; ER-02,03; E-08

Nghiệm thu:  Callback trùng không cộng tiền hai lần; sai số tiền chuyển đối soát.

FR-031  Xác nhận booking  [Must]

Actor / kích hoạt:  Kích hoạt nội bộ từ kết quả ký/thu

Tiền điều kiện:  Accepted còn T_hold

Input:  Trạng thái hợp đồng, hai khoản Paid, hạn giữ

Process:  Kiểm đủ 3 điều kiện; chuyển Booking Confirmed, Contract Active, giữ reservation; cho phép check-in

Output:  Confirmed hoặc giữ Accepted/Expired

Nguồn / ngoại lệ:  P06; BR-10; ER-03; BO2

Nghiệm thu:  Thiếu cọc, kỳ đầu hoặc chữ ký thì không Confirmed; hết hạn không hồi sinh.

FR-032  Theo dõi kỳ đến hạn và quá hạn  [Must]

Actor / kích hoạt:  Tác vụ định kỳ nội bộ; Host; Renter

Tiền điều kiện:  Có lịch thanh toán

Input:  Ngày hạn, trạng thái, T_overdue

Process:  Chuyển Due/Overdue; nhắc thanh toán; quá T_overdue thông báo quyền chấm dứt cho Host

Output:  Trạng thái lịch và thông báo

Nguồn / ngoại lệ:  P06; BR-19; ER-05; E-08

Nghiệm thu:  Sau ngưỡng chỉ thông báo, không tự Terminated.

P07 – Bàn giao nhập kho

FR-033  Đề nghị và xác nhận lịch check-in  [Must]

Actor / kích hoạt:  Renter; Host

Tiền điều kiện:  Booking Confirmed

Input:  Khung giờ không trước ngày bắt đầu, phản hồi Host

Process:  Kiểm booking và thời gian; ghi đề nghị và xác nhận; hỗ trợ đổi lịch khi vắng mặt

Output:  Khung giờ đã thống nhất

Nguồn / ngoại lệ:  P07; BR-11,12; E-10

Nghiệm thu:  Không tạo check-in cho Requested hoặc trước ngày bắt đầu.

FR-034  Cấp và cấp lại mã phiên  [Must]

Actor / kích hoạt:  Host; Renter; hệ thống khi lịch được xác nhận

Tiền điều kiện:  Có lịch đã xác nhận; chưa có phiên cuối

Input:  Booking, loại Check-in/Check-out, T_qr

Process:  Tạo hoặc tiếp tục một phiên mỗi loại; sinh QR/mã một lần, gắn phiên, hạn và vô hiệu mã cũ khi cấp lại

Output:  Session Issued và mã

Nguồn / ngoại lệ:  P07; BR-12,24; E-09

Nghiệm thu:  Cấp lại không tạo phiên thứ hai; mã cũ không mở được phiên.

FR-035  Xác thực và mở phiên bàn giao  [Must]

Actor / kích hoạt:  Nhân sự kho Host; Renter

Tiền điều kiện:  Session Issued, đúng lịch và booking

Input:  QR/mã, xác nhận hiện diện, thông tin người quét/thiết bị

Process:  Kiểm quyền, hạn, mã chưa dùng; ghi dấu vết mở và tiêu thụ mã

Output:  Session Opened hoặc lỗi

Nguồn / ngoại lệ:  P07; BR-24,32; E-09,10

Nghiệm thu:  Mã hết hạn, đã dùng hoặc sai booking bị từ chối.

FR-036  Ghi nhận số liệu và bằng chứng bàn giao  [Must]

Actor / kích hoạt:  Nhân sự kho Host; Renter

Tiền điều kiện:  Session Opened hoặc đang sửa Discrepancy

Input:  Dòng hàng, số lượng, khối lượng, checklist, ghi chú, ảnh

Process:  Kiểm đúng dòng hàng của booking, đủ N_photo; lưu metadata/hash và phiên bản; chuyển Pending Confirmation

Output:  Bản ghi bàn giao

Nguồn / ngoại lệ:  P07; BR-25,26,27; E-11

Nghiệm thu:  Thiếu ảnh hoặc dòng bắt buộc thì chưa cho xác nhận; không quản lý tồn kho.

FR-037  Hai bên xác nhận bàn giao  [Must]

Actor / kích hoạt:  Host/nhân sự kho được ủy quyền; Renter

Tiền điều kiện:  Pending Confirmation

Input:  Xác thực lại, phiên bản, xác nhận/bảo lưu/từ chối

Process:  Lưu xác nhận riêng; nếu sửa hủy xác nhận cũ; đủ hai bên cùng phiên bản → Confirmed hoặc Confirmed with Reservation; bất đồng → Discrepancy

Output:  Kết quả phiên

Nguồn / ngoại lệ:  P07; BR-11,25–27; ER-04; E-11

Nghiệm thu:  Một bên xác nhận chưa chuyển trạng thái cuối; hai bản khác phiên bản không hợp lệ.

FR-038  Cập nhật trạng thái sau check-in  [Must]

Actor / kích hoạt:  Kích hoạt nội bộ từ xác nhận

Tiền điều kiện:  Check-in đã xác nhận hai bên, không còn bất đồng về việc bàn giao

Input:  Kết quả phiên và booking

Process:  Chuyển In Storage, giữ bằng chứng bất biến; đánh giá ER-06

Output:  Booking In Storage

Nguồn / ngoại lệ:  P07; BR-11,25,27; ER-04; BO3

Nghiệm thu:  Không In Storage khi phiên Discrepancy hoặc bị từ chối.

FR-039  Xử lý bất đồng bàn giao  [Must]

Actor / kích hoạt:  Host; Renter; Support

Tiền điều kiện:  Phiên Discrepancy hoặc từ chối nhận

Input:  Lý do, bằng chứng, thống nhất sửa/bảo lưu/từ chối

Process:  Sửa cùng phiên và yêu cầu xác nhận lại; nếu Host từ chối check-in giữ Confirmed, mở Dispute; không tự kết luận

Output:  Phiên cập nhật, Dispute nếu cần

Nguồn / ngoại lệ:  P07; BR-25–29; E-11,12,20

Nghiệm thu:  Từ chối nhận không giải ngân; mở lại cùng phiên nếu có thỏa thuận.

P08 – Gia hạn và hủy

FR-040  Đề nghị và phản hồi gia hạn  [Should]

Actor / kích hoạt:  Host; Renter

Tiền điều kiện:  Confirmed hoặc In Storage

Input:  Ngày kết thúc mới, phản hồi

Process:  Kiểm điều kiện H1–H9 và capacity phần kéo dài; khi cả hai đồng ý giữ bổ sung nguyên tử trong T_hold

Output:  Amendment Draft/giữ bổ sung hoặc từ chối

Nguồn / ngoại lệ:  P08; BR-03,12,13,33; E-15

Nghiệm thu:  Không đủ chỗ thì giữ thời hạn cũ; không sửa capacity đang thuê.

FR-041  Ký và thực hiện phụ lục gia hạn  [Should]

Actor / kích hoạt:  Host; Renter; E-signature Provider

Tiền điều kiện:  Có đề nghị được chấp nhận và hold còn hạn

Input:  Phụ lục, chữ ký hai bên, ngày kết thúc mới

Process:  Ký như P05; khi đủ chữ ký còn hạn cập nhật end, reservation và lịch khoản tăng thêm; hết hạn nhả phần bổ sung

Output:  Amendment Executed hoặc Expired

Nguồn / ngoại lệ:  P08; BR-03,12–14,33; E-07,15

Nghiệm thu:  Không đủ chữ ký thì ngày cũ và lịch cũ không đổi.

FR-042  Yêu cầu hủy trước check-in  [Must]

Actor / kích hoạt:  Host; Renter; Support khi cần

Tiền điều kiện:  Accepted hoặc Confirmed chưa check-in

Input:  Bên hủy, thời điểm, lý do, thỏa thuận nếu đã bắt đầu

Process:  Kiểm BR-23; tính phần giữ lại/hoàn theo snapshot; sau ngày bắt đầu cần thỏa thuận; hủy hợp đồng/nghĩa vụ chưa thu và nhả chỗ nếu hợp lệ

Output:  Cancelled; lệnh tài chính theo ER-10

Nguồn / ngoại lệ:  P08; BR-23; ER-10; E-13,14

Nghiệm thu:  Accepted hủy hoàn 100%; Renter hủy trước 5 ngày dùng f2; không hủy trực tiếp In Storage.

FR-043  Chấm dứt sớm khi đang lưu kho  [Should]

Actor / kích hoạt:  Host; Renter; Support

Tiền điều kiện:  In Storage; có căn cứ hợp đồng hoặc thỏa thuận

Input:  Yêu cầu chấm dứt, lý do, căn cứ, khoản kỳ chưa bắt đầu

Process:  Ghi thỏa thuận/điều kiện, chuyển Terminated; giữ capacity đến check-out; xử lý kỳ chưa bắt đầu, không tự tính bồi thường

Output:  Terminated và nghĩa vụ tiền

Nguồn / ngoại lệ:  P08; BR-12,19,23; ER-10; E-14,16

Nghiệm thu:  Terminated vẫn chiếm chỗ; không hoàn cọc trước check-out và hết claim.

P09 – Bàn giao xuất kho

FR-044  Đặt lịch check-out  [Must]

Actor / kích hoạt:  Renter; Host

Tiền điều kiện:  In Storage hoặc Terminated; trước hạn phải chấm dứt theo P08

Input:  Khung giờ trả toàn bộ, xác nhận Host

Process:  Kiểm điều kiện, tạo lịch; dùng FR cấp/mở mã bàn giao chung

Output:  Lịch check-out xác nhận

Nguồn / ngoại lệ:  P09; BR-12,24; E-09,10,16

Nghiệm thu:  Không đặt check-out khi chưa check-in; chỉ một phiên loại check-out.

FR-045  Đối chiếu bản ghi check-in khi check-out  [Must]

Actor / kích hoạt:  Nhân sự kho Host; Renter

Tiền điều kiện:  Phiên Check-out Opened

Input:  Bản ghi check-in đã xác nhận, số liệu/ảnh/checklist hiện tại

Process:  Hiển thị dữ liệu gốc; ghi bản mới và chênh lệch; dùng chức năng ghi bằng chứng, xác nhận và xử lý bất đồng chung

Output:  Handover Check-out và chênh lệch

Nguồn / ngoại lệ:  P09; BR-25–27; E-11

Nghiệm thu:  Không sửa check-in khi ghi check-out; hiển thị chênh lệch số lượng.

FR-046  Hoàn tất check-out và mở claim window  [Must]

Actor / kích hoạt:  Kích hoạt nội bộ từ xác nhận

Tiền điều kiện:  Check-out đủ xác nhận, toàn bộ không gian đã trả

Input:  Kết quả xác nhận, thời điểm

Process:  Chuyển Checked-out, kết thúc chiếm chỗ, mở T_claim theo snapshot

Output:  Booking Checked-out; deadline claim

Nguồn / ngoại lệ:  P09; BR-03,12,18,28; ER-07; BO3

Nghiệm thu:  Không giải phóng chỗ nếu chưa đủ xác nhận; claim tính từ lúc xác nhận.

FR-047  Xử lý quá hạn chưa trả kho  [Should]

Actor / kích hoạt:  Tác vụ định kỳ nội bộ; Support

Tiền điều kiện:  In Storage hoặc Terminated quá end

Input:  Ngày hiện tại, reservation, booking kế tiếp

Process:  Tiếp tục chặn diện tích, cảnh báo booking xung đột; Support ghi xử lý theo hợp đồng

Output:  Cảnh báo và trạng thái giữ nguyên

Nguồn / ngoại lệ:  P09; BR-03; E-16

Nghiệm thu:  Qua end không tự trả chỗ hoặc Completed.

P10 – Giải ngân và đối soát

FR-048  Đánh giá điều kiện giải ngân  [Must]

Actor / kích hoạt:  Kích hoạt nội bộ theo sự kiện/kỳ

Tiền điều kiện:  Có kỳ thuê hoặc khoản phí hủy

Input:  Check-in, kỳ bắt đầu, Paid, Discrepancy/Dispute, phí hủy

Process:  Áp dụng ER-06 hoặc ngoại lệ ER-10; tránh phát lệnh trùng

Output:  Kỳ đủ điều kiện hoặc lý do chặn

Nguồn / ngoại lệ:  P10; BR-17,27; ER-06,10

Nghiệm thu:  Paid trước check-in không chi; có dispute chặn liên quan không chi.

FR-049  Tính hoa hồng và tiền chi Host  [Must]

Actor / kích hoạt:  Kích hoạt nội bộ

Tiền điều kiện:  Kỳ đủ điều kiện

Input:  Tiền thuê đã thu/hoàn, snapshot r

Process:  Tính doanh thu thuê thực nhận, làm tròn VND, khấu trừ phí, không tính cọc/bồi thường

Output:  Commission Record Calculated; số phải chi

Nguồn / ngoại lệ:  P10; BR-20,21,22; §5.4; BO5

Nghiệm thu:  20 triệu, r=10% → phí 2 triệu, Host 18 triệu; cọc không tính phí.

FR-050  Gửi lệnh chi và ghi nhận kết quả  [Must]

Actor / kích hoạt:  PSP; Finance

Tiền điều kiện:  Đủ điều kiện giải ngân

Input:  Mã nghiệp vụ duy nhất, số tiền, người nhận, callback

Process:  Tạo lệnh Pending; gửi PSP mô phỏng; ghi thành công/thất bại, không lặp hiệu ứng; Settled khi đối soát đủ

Output:  Payment Transaction và Commission Record

Nguồn / ngoại lệ:  P10; BR-16,17,20–22; ER-06; E-19

Nghiệm thu:  Callback thất bại không Settled; trùng không chi hai lần.

FR-051  Tính và thực hiện hoàn tiền khi hủy  [Must]

Actor / kích hoạt:  Kích hoạt nội bộ; PSP

Tiền điều kiện:  Expired/Cancelled hoặc Terminated có khoản phải hoàn

Input:  Khoản đã thu, f, snapshot, bên hủy, kỳ chưa bắt đầu

Process:  Áp dụng ER-02/10, BR-23; hoàn qua PSP; phần phí hủy tính hoa hồng riêng; cập nhật khi thành công

Output:  Lệnh hoàn và kết quả, nghĩa vụ tài chính

Nguồn / ngoại lệ:  P10; BR-16,20–23; ER-02,10; E-08,13,14,19

Nghiệm thu:  Ví dụ 20 triệu thuê + 20 triệu cọc, f2=20%: hoàn 36 triệu, Host 3,6 triệu, phí 0,4 triệu.

FR-052  Hoàn cọc sau claim window  [Must]

Actor / kích hoạt:  Tác vụ định kỳ nội bộ; PSP

Tiền điều kiện:  Checked-out; hết T_claim

Input:  Cọc đã thu, đã hoàn, khoản giữ còn hiệu lực

Process:  Tính phần khả dụng chưa hoàn và không bị giữ; gửi lệnh duy nhất; cập nhật khi PSP thành công; đánh giá lại khi giải tỏa

Output:  Lệnh hoàn cọc và trạng thái

Nguồn / ngoại lệ:  P10; BR-18; ER-08,09; E-19

Nghiệm thu:  Incident không chặn; cọc 20 triệu giữ 5 triệu → hoàn tối đa 15 triệu trước giải tỏa.

FR-053  Điều chỉnh hoa hồng sau hoàn tiền  [Should]

Actor / kích hoạt:  Finance; PSP

Tiền điều kiện:  Đã chi kỳ thuê và có khoản hoàn được xác lập

Input:  Số hoàn, r, số đã chi Host/phí

Process:  Tính phần thu hồi Host và phí; gửi lệnh điều chỉnh qua PSP; lưu lịch sử và chỉ Adjusted khi đối soát đủ

Output:  Khoản thu hồi/hoàn, Commission Adjusted

Nguồn / ngoại lệ:  P10; BR-20,22; ER-10; E-19

Nghiệm thu:  Hoàn 5 triệu trên kỳ 20 triệu, r=10%: thu hồi Host 4,5 triệu, phí 0,5 triệu.

FR-054  Đối soát và xử lý ngoại lệ tài chính  [Must]

Actor / kích hoạt:  Finance; PSP

Tiền điều kiện:  Có giao dịch hoặc lệnh chưa rõ kết quả

Input:  Mã PSP, trạng thái, số tiền, sao kê mô phỏng

Process:  So sánh lệnh với kết quả; ghi chênh lệch, phân loại Pending/Failed; chỉ thử lại khi biết lệnh cũ thất bại, lưu liên kết

Output:  Kết quả đối soát và lệnh xử lý

Nguồn / ngoại lệ:  P10; BR-16,22; E-08,19

Nghiệm thu:  Không tạo lệnh mới khi trạng thái chưa biết; sai số tiền không tự ghi thành công.

FR-055  Hoàn tất booking  [Must]

Actor / kích hoạt:  Kích hoạt nội bộ từ đối soát/claim/dispute

Tiền điều kiện:  Checked-out

Input:  Claim deadline, Dispute, số dư và đối soát

Process:  Kiểm hết T_claim, không tranh chấp mở, mọi nghĩa vụ đã hoàn tất; chuyển Completed

Output:  Booking Completed hoặc lý do chưa đủ

Nguồn / ngoại lệ:  P10; BR-18,29; ER-08; BO4,5

Nghiệm thu:  Lệnh hoàn Pending hoặc Escalated Externally còn nghĩa vụ thì chưa Completed.

FR-056  Tra cứu sao kê và hoa hồng  [Must]

Actor / kích hoạt:  Host; Renter; Finance

Tiền điều kiện:  Có quyền đối với giao dịch

Input:  Khoảng ngày, booking, kỳ

Process:  Tổng hợp thu/chi/hoàn/cọc/phí, trạng thái và mã đối tác; giới hạn theo tổ chức

Output:  Sao kê giao dịch

Nguồn / ngoại lệ:  P10; BR-16,20–22,34; §5.2

Nghiệm thu:  Host thấy phí của mình; người ngoài không truy cập sao kê.

P11 – Sự cố và tranh chấp

FR-057  Ghi nhận incident  [Must]

Actor / kích hoạt:  Host; Renter; Support

Tiền điều kiện:  Có booking liên quan

Input:  Mô tả, thời điểm, loại, bằng chứng

Process:  Lưu Incident và liên kết booking; ngoài hạn ghi hỗ trợ; không tự giữ/chặn tiền

Output:  Incident Opened hoặc hồ sơ hỗ trợ

Nguồn / ngoại lệ:  P11; BR-28,34; E-17,18

Nghiệm thu:  Tạo incident đơn thuần không làm thay đổi số tiền giữ.

FR-058  Mở dispute hợp lệ  [Must]

Actor / kích hoạt:  Host; Renter; Support

Tiền điều kiện:  Confirmed đến hết T_claim, hoặc bất đồng bàn giao

Input:  Yêu cầu, giá trị, lý do, bằng chứng, incident nếu có

Process:  Kiểm thời hạn/quyền, tạo Dispute Opened, liên kết hồ sơ; ngoài hạn chỉ hỗ trợ

Output:  Dispute hoặc hồ sơ ngoài hạn

Nguồn / ngoại lệ:  P11; BR-28,29; ER-09; E-11,17,18

Nghiệm thu:  Yêu cầu sau hạn không tự giữ tiền; có thể mở trong thời gian lưu kho.

FR-059  Phân công và ghi nhận khoản giữ  [Must]

Actor / kích hoạt:  Support; PSP

Tiền điều kiện:  Dispute hợp lệ

Input:  Người xử lý, chứng cứ, giá trị xác minh, cọc khả dụng

Process:  Ghi hạn phản hồi T_dispute; giữ min(giá trị, cọc chưa giữ/chưa hoàn), chống giữ trùng; ghi lệnh giữ

Output:  Under Review/Awaiting Response, Dispute Hold

Nguồn / ngoại lệ:  P11; BR-18,29; ER-09; E-20

Nghiệm thu:  Hai dispute không giữ vượt tổng cọc còn khả dụng; chỉ Support ghi nhận khoản có căn cứ.

FR-060  Phản hồi và bổ sung bằng chứng  [Must]

Actor / kích hoạt:  Host; Renter; Support

Tiền điều kiện:  Dispute đang xử lý

Input:  Nội dung, ảnh/tệp, yêu cầu bổ sung, metadata

Process:  Lưu trao đổi, bằng chứng và thời gian; nhắc khi quá hạn; không tự quyết thắng thua

Output:  Hồ sơ phản hồi, Mediation khi đưa hòa giải

Nguồn / ngoại lệ:  P11; BR-29,34; E-20,23

Nghiệm thu:  Quá hạn không tự Closed; tệp bổ sung không ghi đè bằng chứng cũ.

FR-061  Hòa giải và xác nhận kết quả  [Must]

Actor / kích hoạt:  Support; Host; Renter

Tiền điều kiện:  Dispute đang hòa giải

Input:  Đề xuất, xác nhận độc lập hai bên hoặc căn cứ quyết định ngoài

Process:  Lưu kết quả, chỉ Resolved khi có đủ căn cứ; kích hoạt giải tỏa/xử lý tiền theo kết quả

Output:  Resolved hoặc tiếp tục xử lý

Nguồn / ngoại lệ:  P11; BR-29; ER-09; E-22

Nghiệm thu:  Một bên đồng ý chưa Resolved; không cho Support đơn phương phán quyết.

FR-062  Chuyển tranh chấp ra ngoài hoặc rút  [Should]

Actor / kích hoạt:  Support; bên yêu cầu

Tiền điều kiện:  Dispute chưa giải quyết

Input:  Lý do, yêu cầu rút, căn cứ chuyển ngoài

Process:  Escalated Externally khi không thỏa thuận; giữ nghĩa vụ liên quan; Closed khi rút hợp lệ và giải tỏa hoàn tất

Output:  Escalated Externally/Closed

Nguồn / ngoại lệ:  P11; BR-29; E-22,23

Nghiệm thu:  Escalated Externally không mặc định giải tỏa tiền hoặc Completed.

FR-063  Giải tỏa và phân bổ khoản giữ  [Must]

Actor / kích hoạt:  Support; Finance; PSP

Tiền điều kiện:  Có kết quả hợp lệ hoặc rút hợp lệ

Input:  Dispute Hold, kết quả phân bổ, số còn giữ

Process:  Gửi lệnh giải tỏa/chi/hoàn trong giới hạn khoản giữ; nhận kết quả, đối soát, đánh giá ER-08

Output:  Khoản giữ cập nhật, lệnh tiền liên quan

Nguồn / ngoại lệ:  P11; BR-18,29; ER-08,09; E-19

Nghiệm thu:  Không chi vượt số giữ; thất bại chưa coi đã giải tỏa.

FR-064  Tra cứu và đóng incident  [Should]

Actor / kích hoạt:  Support; Host; Renter

Tiền điều kiện:  Có Incident và quyền

Input:  Mã incident, ghi chú xử lý, liên kết dispute

Process:  Tra cứu hồ sơ; Support ghi kết quả/đóng hoặc liên kết Dispute

Output:  Incident Closed hoặc liên kết

Nguồn / ngoại lệ:  P11; BR-28,29; E-17,18

Nghiệm thu:  Đóng Incident không giải tỏa khoản giữ của Dispute.

P12 – Đánh giá và uy tín

FR-065  Đánh giá đối tác  [Should]

Actor / kích hoạt:  Host; Renter

Tiền điều kiện:  Booking Completed

Input:  Điểm 1–5, nhận xét

Process:  Kiểm mỗi bên một review/booking, đúng đối tác; ghi đánh giá

Output:  Review

Nguồn / ngoại lệ:  P12; BR-31; E-24

Nghiệm thu:  Booking chưa Completed hoặc review thứ hai bị từ chối.

FR-066  Tính và hiển thị uy tín  [Should]

Actor / kích hoạt:  Host; Renter; kích hoạt từ review

Tiền điều kiện:  Có hồ sơ Host

Input:  Review hợp lệ, số phản hồi/chấp nhận/tranh chấp

Process:  Tính trung bình điểm, thống kê theo §3.3.3; dưới N_review dùng 0,5 cho ranking và gắn nhãn

Output:  Chỉ số uy tín

Nguồn / ngoại lệ:  P12; BR-31; §3.3.3; E-24

Nghiệm thu:  2 review với N_review=3 → 0,5; đủ 3 review dùng trung bình/5.

FR-067  Gỡ đánh giá vi phạm  [Should]

Actor / kích hoạt:  Admin

Tiền điều kiện:  Review tồn tại

Input:  Review, lý do

Process:  Ẩn/gỡ khỏi tập hợp lệ, lưu lý do, tính lại chỉ số

Output:  Review không còn tính điểm

Nguồn / ngoại lệ:  P12; BR-31,32; E-24

Nghiệm thu:  Review bị gỡ không làm thay đổi lịch sử điểm gốc đã lưu của match.

P13 – Thông báo

FR-068  Tạo thông báo nghiệp vụ  [Must]

Actor / kích hoạt:  Kích hoạt nội bộ

Tiền điều kiện:  Có sự kiện nghiệp vụ

Input:  Sự kiện, đối tượng, người nhận

Process:  Tạo Notification theo người nhận, chống tạo lặp cùng sự kiện; hiển thị trong ứng dụng

Output:  Thông báo và trạng thái đọc

Nguồn / ngoại lệ:  P13; §3.2 P13; BR-08,19; E-25

Nghiệm thu:  Host nhận yêu cầu mới; người ngoài không nhận thông báo booking.

FR-069  Gửi qua cổng và thử lại  [Should]

Actor / kích hoạt:  Cổng thông báo mô phỏng

Tiền điều kiện:  Có thông báo cần gửi ngoài app

Input:  Nội dung, người nhận, mã gửi, kết quả

Process:  Gửi mô phỏng email/SMS; ghi kết quả; lỗi thử lại có giới hạn, không chặn nghiệp vụ

Output:  Trạng thái gửi

Nguồn / ngoại lệ:  P13; §4.5, §7.2; E-25

Nghiệm thu:  Cổng lỗi không rollback Booking; vẫn xem thông báo trong app.

P14 – Quản trị và báo cáo

FR-070  Đình chỉ và khôi phục tổ chức/tin đăng  [Must]

Actor / kích hoạt:  Admin

Tiền điều kiện:  Có hồ sơ/tin đăng

Input:  Đối tượng, quyết định, lý do

Process:  Kiểm quyền; chuyển Suspended hoặc duyệt lại; chặn giao dịch mới, bảo toàn nghĩa vụ cũ

Output:  Trạng thái và log

Nguồn / ngoại lệ:  P14; BR-01,02,32; E-02

Nghiệm thu:  Suspended không tạo booking mới; bên cũ vẫn hoàn tất giao dịch.

FR-071  Quản lý danh mục và ma trận  [Must]

Actor / kích hoạt:  Admin

Tiền điều kiện:  Đăng nhập quyền quản trị

Input:  Nhóm G1–G4, cặp tương thích, phiên bản, ngày hiệu lực

Process:  Kiểm đủ cặp đối xứng, đường chéo; công bố phiên bản; giữ lịch sử, không mở nhóm ngoài phạm vi

Output:  Ma trận hiệu lực

Nguồn / ngoại lệ:  P14; BR-05–07,33; §3.3

Nghiệm thu:  Ma trận mới không sửa Match Check Result đã lưu; cặp thiếu bị loại.

FR-072  Cấu hình tham số và trọng số  [Must]

Actor / kích hoạt:  Admin

Tiền điều kiện:  Có quyền cấu hình

Input:  T_hold, T_response, T_qr, T_claim, T_overdue, N_photo, r, f, mốc, N_review, T_dispute, bộ trọng số

Process:  Kiểm miền giá trị và thứ tự mốc; tổng trọng số 100%; ngày hiệu lực và phiên bản; dùng snapshot Accepted

Output:  Cấu hình hiệu lực

Nguồn / ngoại lệ:  P14; BR-21,33; §3.9

Nghiệm thu:  r ngoài 0–100% hoặc trọng số tổng khác 100% bị từ chối; booking cũ giữ tham số.

FR-073  Quản lý mẫu hợp đồng  [Should]

Actor / kích hoạt:  Admin

Tiền điều kiện:  Có quyền cấu hình

Input:  Nội dung mẫu, phiên bản, ngày hiệu lực

Process:  Kiểm trường dữ liệu bắt buộc, công bố bản mới; không sửa bản đã dùng

Output:  Mẫu hợp đồng hiệu lực

Nguồn / ngoại lệ:  P14; BR-13,15,33

Nghiệm thu:  Mẫu mới không đổi hợp đồng cũ; mẫu thiếu trường giá/hạn không công bố.

FR-074  Ghi và tra cứu lịch sử trạng thái  [Must]

Actor / kích hoạt:  Admin; kích hoạt nội bộ

Tiền điều kiện:  Có đổi trạng thái hoặc yêu cầu tra cứu

Input:  Đối tượng, trạng thái trước/sau, người thực hiện, thời gian, lý do

Process:  Ghi log cùng giao dịch thay đổi; Admin truy vấn theo quyền

Output:  Status Change Log

Nguồn / ngoại lệ:  P14; BR-32,34

Nghiệm thu:  Mỗi chuyển trạng thái có log; không có chức năng sửa/xóa log thông thường.

FR-075  Báo cáo vận hành và doanh thu  [Should]

Actor / kích hoạt:  Admin; Finance

Tiền điều kiện:  Có quyền báo cáo

Input:  Khoảng thời gian, trạng thái, tổ chức

Process:  Tổng hợp booking, tranh chấp, tỷ lệ phản hồi, khoản phí thực nhận và điều chỉnh; phân biệt Pending/Settled

Output:  Báo cáo có bộ lọc và số liệu

Nguồn / ngoại lệ:  P14; BO5,6; §5.5, §6.2; E-21

Nghiệm thu:  Doanh thu không tính cọc hay lệnh Pending; số liệu khớp sao kê.

4. Non-Functional Requirements (NFR)

Các ngưỡng dưới đây là quyết định thiết kế đồ án, không phải số liệu thị trường hoặc yêu cầu mặc định của ISO. Môi trường đo tham chiếu: máy 4 lõi logic, RAM 8 GB trở lên, cơ sở dữ liệu cục bộ, mạng LAN/localhost; seed và kịch bản đo lưu cùng mã nguồn. Nếu môi trường khác, ghi rõ cấu hình và đo lại. Không coi mục tiêu là kết quả đã đạt. Nhóm chất lượng dùng thuật ngữ ISO/IEC 25010:2023.

Performance efficiency

NFR-001  Thời gian phản hồi tìm kho  [Must]

Nguồn / phạm vi:  P03; BO1

Yêu cầu đo được:  p95 ≤ 2 giây, 500 listing, 2.000 reservation, 20 người dùng đồng thời, 100 truy vấn sau warm-up; không tính mạng Internet bên ngoài

Kiểm chứng:  Chạy load test, lưu p95 và dataset; kiểm đúng kết quả H1–H9.

NFR-002  Thao tác nghiệp vụ thông thường  [Must]

Nguồn / phạm vi:  P01–P14

Yêu cầu đo được:  p95 ≤ 1,5 giây cho đọc/ghi không upload, 20 phiên đồng thời, 100 lượt; không tính thời gian chờ PSP/ký

Kiểm chứng:  Đo API và kiểm mã lỗi, không gộp thời gian đối tác.

NFR-003  Xử lý tệp  [Should]

Nguồn / phạm vi:  P01,P02,P05,P07,P09,P11

Yêu cầu đo được:  Ảnh ≤ 5 MB/tệp, PDF ≤ 10 MB/tệp, số ảnh tối thiểu theo N_photo (mặc định 3); p95 upload 5 MB ≤ 5 giây trên LAN demo

Kiểm chứng:  Thử 20 tệp hợp lệ và tệp vượt hạn; kiểm thời gian và thông báo.

NFR-004  Tác vụ theo hạn  [Must]

Nguồn / phạm vi:  ER-02,05,08; BR-08

Yêu cầu đo được:  Các tác vụ đến hạn được bắt đầu xử lý trong 60 giây khi app và worker hoạt động; kiểm điều kiện deadline ngay khi nhận thao tác

Kiểm chứng:  Tạo 20 deadline; đo độ trễ; thử callback đúng thời điểm hết hạn.

Reliability

NFR-005  Giao dịch nguyên tử  [Must]

Nguồn / phạm vi:  BR-03,09,32; ER-01

Yêu cầu đo được:  0 trường hợp giữ vượt diện tích do cạnh tranh; thay đổi booking/reservation/snapshot/log đồng thành công hoặc rollback

Kiểm chứng:  Chạy 20 lần hai request đồng thời vào vùng 100m², mỗi request 60m²; gây lỗi giữa transaction.

NFR-006  Tính lặp an toàn  [Must]

Nguồn / phạm vi:  BR-10,16,22; E-08,19

Yêu cầu đo được:  Cùng mã nghiệp vụ/callback không tạo hiệu ứng thu/chi/hoàn/giữ/ký lặp; 0 sai lệch khi lặp 10 lần

Kiểm chứng:  Replay cùng callback và callback đến muộn; so sánh tiền, trạng thái, số bản ghi.

NFR-007  Khôi phục sau gián đoạn  [Must]

Nguồn / phạm vi:  P06,P10,P13; E-08,19,25

Yêu cầu đo được:  Sau restart, giao dịch Pending, deadline và thông báo chưa xử lý còn tồn tại; worker đánh giá lại trong 60 giây sau khi sẵn sàng

Kiểm chứng:  Tắt app sau ghi lệnh trước callback; bật lại và kiểm không chi trùng.

NFR-008  Sao lưu và phục hồi  [Should]

Nguồn / phạm vi:  BR-25,32,34

Yêu cầu đo được:  RPO ≤ 24 giờ, RTO ≤ 30 phút trên môi trường demo; sao lưu database và tệp liên quan ít nhất mỗi ngày khi demo vận hành

Kiểm chứng:  Phục hồi từ bản sao trên máy thử, kiểm số dòng, hash tệp và thời gian.

Security

NFR-009  Xác thực mật khẩu  [Must]

Nguồn / phạm vi:  P01; BR-34

Yêu cầu đo được:  Không lưu mật khẩu plaintext; hash mật khẩu bằng Argon2id hoặc bcrypt (cost ≥ 12 nếu dùng bcrypt); giới hạn 5 lần sai/15 phút theo tài khoản

Kiểm chứng:  Kiểm cấu hình, DB mẫu, thử sai 6 lần; không log mật khẩu.

NFR-010  Kiểm soát truy cập theo vai trò  [Must]

Nguồn / phạm vi:  BR-01,04,30,34; §4.1

Yêu cầu đo được:  100% API và tệp nghiệp vụ kiểm quyền phía server, từ chối mặc định; phân tách tổ chức, quyền nhân sự kho và quyền nội bộ

Kiểm chứng:  Thử từng actor truy cập trái quyền, thay ID booking/tệp, kiểm 401/403 hoặc 404 phù hợp.

NFR-011  Phiên đăng nhập  [Must]

Nguồn / phạm vi:  P01,P07,P09

Yêu cầu đo được:  Phiên hết hiệu lực sau 30 phút không hoạt động, tối đa 12 giờ; đăng xuất vô hiệu phiên; xác thực lại khi xác nhận bàn giao

Kiểm chứng:  Dùng đồng hồ kiểm thử, thử token cũ, xác nhận khi chưa xác thực lại.

NFR-012  Bảo vệ dữ liệu truyền tải và bí mật  [Must]

Nguồn / phạm vi:  BR-34; P05,P06

Yêu cầu đo được:  HTTPS khi triển khai qua mạng ngoài localhost; bí mật qua biến môi trường, không commit vào Git; dữ liệu demo giả lập

Kiểm chứng:  Kiểm cấu hình triển khai, quét repository và thử kết nối; localhost chỉ phục vụ demo cục bộ.

NFR-013  Kiểm tra đầu vào và tệp  [Must]

Nguồn / phạm vi:  P01,P02,P07,P09,P11

Yêu cầu đo được:  Server kiểm kiểu, giới hạn, quyền và chữ ký định dạng ảnh/PDF; tên lưu không do client quyết định; không thực thi tệp tải lên

Kiểm chứng:  Thử tệp giả đuôi, path traversal, input injection, tệp quá cỡ; không truy cập trái quyền.

NFR-014  Xác thực nguồn kết quả đối tác  [Must]

Nguồn / phạm vi:  P05,P06,P10,P13

Yêu cầu đo được:  100% callback kiểm nguồn mô phỏng bằng bí mật/chữ ký, mã nghiệp vụ và dữ liệu khớp; từ chối callback giả

Kiểm chứng:  Gửi callback thiếu/sai chữ ký hoặc mã/số tiền; trạng thái không bị cập nhật sai.

NFR-015  Toàn vẹn bằng chứng  [Must]

Nguồn / phạm vi:  BR-13,14,25,32

Yêu cầu đo được:  PDF/ảnh có SHA-256; bản xác nhận cuối không sửa/xóa qua API; bản ghi bổ sung tách biệt

Kiểm chứng:  Sửa một byte phát hiện hash sai; thử ghi đè ảnh, hợp đồng đã ký, log.

NFR-016  Tối thiểu hóa và thời hạn dữ liệu  [Must]

Nguồn / phạm vi:  BR-30,34

Yêu cầu đo được:  Không thu dữ liệu ngoài trường nghiệp vụ; liên hệ trực tiếp ẩn trước Confirmed; hồ sơ demo dùng dữ liệu giả, thời hạn giữ dữ liệu cấu hình 365 ngày (không tự xóa hồ sơ còn nghĩa vụ)

Kiểm chứng:  Kiểm API trước/sau Confirmed, cấu hình thời hạn và hồ sơ đang tranh chấp; xóa dữ liệu chỉ theo quy trình có quyền, không áp dụng như chuẩn pháp lý.

Functional suitability

NFR-017  Tính đầy đủ các quy tắc nghiệp vụ  [Must]

Nguồn / phạm vi:  BO1–BO6; BR-01–34; ER-01–10

Yêu cầu đo được:  100% quy tắc có truy vết đến FR hoặc constraint và test; không bỏ qua hard filter, xác nhận 2 bên hoặc điều kiện Completed

Kiểm chứng:  Rà ma trận truy vết và chạy acceptance test trên chức năng đã triển khai; phần chưa triển khai ghi rõ.

NFR-018  Tính chính xác tiền  [Must]

Nguồn / phạm vi:  BR-16–23

Yêu cầu đo được:  VND số nguyên; tính theo snapshot và quy tắc làm tròn half-up; 0 chênh lệch giữa tổng các khoản thu/chi/hoàn/giữ và số dư ghi nhận trong kịch bản demo

Kiểm chứng:  Đối chiếu ví dụ §5.4, số tiền lẻ, hoàn nhiều lần, thu hồi sau chi.

Interaction capability

NFR-019  Giao diện thích ứng  [Must]

Nguồn / phạm vi:  §2.4; P07,P09

Yêu cầu đo được:  Luồng chính sử dụng được ở chiều rộng 360 px và desktop 1280 px; không cuộn ngang toàn trang, nút xác nhận và thông báo lỗi nhìn thấy được

Kiểm chứng:  Thử trên trình duyệt hai viewport, bàn giao trên điện thoại mô phỏng.

NFR-020  Thông báo lỗi và ngăn thao tác nhầm  [Must]

Nguồn / phạm vi:  E-01–25; BO1

Yêu cầu đo được:  100% lỗi nghiệp vụ đã mô hình hóa có thông báo dễ hiểu, mã/lý do và hành động tiếp theo nếu có; hủy/chi/đồng ý hòa giải yêu cầu xác nhận

Kiểm chứng:  Chạy kịch bản lỗi và kiểm nội dung; không hiển thị stack trace.

NFR-021  Khả năng sử dụng luồng chính  [Should]

Nguồn / phạm vi:  BO1–BO4

Yêu cầu đo được:  Ít nhất 4/5 người thử hoàn tất tìm–đặt–xác nhận giao dịch mô phỏng không cần người hướng dẫn thao tác; ≤ 10 phút/luồng, dữ liệu seed

Kiểm chứng:  Kiểm thử 5 người, ghi thời gian, lỗi, tỷ lệ thành công; không coi là nghiên cứu đại diện thị trường.

NFR-022  Khả năng tiếp cận cơ bản  [Should]

Nguồn / phạm vi:  §2.4

Yêu cầu đo được:  Form có nhãn, điều khiển chính dùng bàn phím, focus rõ; không chỉ dùng màu để thể hiện trạng thái

Kiểm chứng:  Thử tab/enter và kiểm tương phản chữ thông thường ≥ 4,5:1 ở màn hình chính.

Compatibility

NFR-023  Tương tác đối tác mô phỏng  [Must]

Nguồn / phạm vi:  §4.5; §7.2

Yêu cầu đo được:  Mỗi interface PSP/ký/thông báo có cấu trúc request/response, mã giao dịch, lỗi và trạng thái được định nghĩa; không dùng tiền/chữ ký thật

Kiểm chứng:  Contract test thành công, lỗi, trùng, sai mã, timeout trên từng interface.

Maintainability

NFR-024  Khả năng truy vết và kiểm thử  [Must]

Nguồn / phạm vi:  §6.7

Yêu cầu đo được:  100% FR có ID ổn định, nguồn, IPO, tiêu chí nghiệm thu và ánh xạ UC/Activity; code/test ghi ID FR hoặc mapping; NFR có phép đo

Kiểm chứng:  Rà ma trận và repository; không có FR mất liên kết; trạng thái chưa chạy được đánh dấu.

NFR-025  Cấu hình và phân tách nghiệp vụ  [Must]

Nguồn / phạm vi:  BR-21,33; §3.9

Yêu cầu đo được:  Tham số nghiệp vụ cấu hình được, lưu lịch sử; thay đổi r/trọng số không sửa code; tính tiền và capacity có test độc lập

Kiểm chứng:  Đổi r trong cấu hình, kiểm booking mới/cũ; chạy test hai module.

NFR-026  Khả năng sửa đổi và triển khai  [Should]

Nguồn / phạm vi:  §6.7; §7.2

Yêu cầu đo được:  README hướng dẫn cài, seed, chạy và reset demo; từ repository sạch chạy được bằng hướng dẫn trên một máy khác trong ≤ 30 phút nếu đã có runtime

Kiểm chứng:  Một thành viên khác thực hiện cài đặt, ghi bước và thời gian.

Flexibility

NFR-027  Môi trường và trình duyệt  [Should]

Nguồn / phạm vi:  §7.2

Yêu cầu đo được:  Chạy trên 1 môi trường máy phát triển và 1 môi trường demo độc lập; luồng chính hoạt động trên Chrome và Edge bản đang dùng của nhóm

Kiểm chứng:  Kiểm chạy seed cùng cấu hình mẫu, ghi phiên bản thực tế khi test.

Safety

NFR-028  Không kích hoạt hậu quả thực tế  [Must]

Nguồn / phạm vi:  BR-16,26,29; §7.2

Yêu cầu đo được:  100% thao tác ký, thu/chi/giữ, thông báo ngoài app ở chế độ mô phỏng; UI ghi rõ; không gửi tiền, email/SMS thật hay phán quyết tự động

Kiểm chứng:  Kiểm adapter và cấu hình không có credential thật; thử giao dịch và dispute.

5. Ma trận truy vết quy tắc và ngoại lệ

Ma trận được sinh từ các tham chiếu nguồn trong thẻ FR; kiểm tra bao phủ mã không thay thế kiểm định ngữ nghĩa. E-21 là rủi ro ngoài hệ thống: chỉ báo cáo gián tiếp, không tự phát hiện hay ngăn giao dịch ngoài.

BR

| Mã nguồn | FR liên quan |
| --- | --- |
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

ER

| Mã nguồn | FR liên quan |
| --- | --- |
| ER-01 | FR-021, FR-024, FR-028 |
| ER-02 | FR-023, FR-030, FR-051 |
| ER-03 | FR-030, FR-031 |
| ER-04 | FR-037, FR-038 |
| ER-05 | FR-032 |
| ER-06 | FR-048, FR-050 |
| ER-07 | FR-046 |
| ER-08 | FR-052, FR-055, FR-063 |
| ER-09 | FR-052, FR-058, FR-059, FR-061, FR-063 |
| ER-10 | FR-042, FR-043, FR-048, FR-051, FR-053 |

E

| Mã nguồn | FR liên quan |
| --- | --- |
| E-01 | FR-001, FR-003, FR-004, FR-006, FR-007, FR-008, FR-010, FR-015 |
| E-02 | FR-009, FR-010, FR-070 |
| E-03 | FR-018 |
| E-04 | FR-013, FR-019, FR-021 |
| E-05 | FR-023 |
| E-06 | FR-023, FR-025 |
| E-07 | FR-025, FR-041 |
| E-08 | FR-029, FR-030, FR-032, FR-051, FR-054 |
| E-09 | FR-034, FR-035, FR-044 |
| E-10 | FR-033, FR-035, FR-044 |
| E-11 | FR-036, FR-037, FR-039, FR-045, FR-058 |
| E-12 | FR-039 |
| E-13 | FR-042, FR-051 |
| E-14 | FR-042, FR-043, FR-051 |
| E-15 | FR-040, FR-041 |
| E-16 | FR-013, FR-043, FR-044, FR-047 |
| E-17 | FR-057, FR-058, FR-064 |
| E-18 | FR-057, FR-058, FR-064 |
| E-19 | FR-050, FR-051, FR-052, FR-053, FR-054, FR-063 |
| E-20 | FR-039, FR-059, FR-060 |
| E-21 | FR-075 |
| E-22 | FR-061, FR-062 |
| E-23 | FR-060, FR-062 |
| E-24 | FR-065, FR-066, FR-067 |
| E-25 | FR-068, FR-069 |

6. Handoff cho DFD, UML, ERD và ứng dụng

Context/DFD: 9 đối tượng tương tác: Host, nhân sự kho Host, Renter, Admin, Support, Finance, PSP, E-signature Provider, cổng thông báo. Không đưa tác vụ định kỳ, bảo hiểm, dịch vụ bản đồ vào thực thể ngoài. DFD dùng luồng thông tin, không dùng luồng điều khiển. UML: nhóm theo mục tiêu actor, dùng chung luồng bàn giao FR-034–037 và FR-039 ở cả P07/P09; FR-038 chỉ cập nhật sau Check-in, FR-046 chỉ cập nhật sau Check-out; quan hệ include/extend chỉ khi đúng ngữ nghĩa. ERD dùng yêu cầu và quy tắc, không ánh xạ 1:1 data store thành bảng. Code: thực hiện đúng các snapshot, transaction giữ chỗ, callback lặp an toàn và quyền theo tổ chức. Phần Should/Could chưa chạy phải công bố rõ trong báo cáo. Có thể dùng tài khoản nhân sự được seed nếu FR-005 chưa hoàn thành; xếp hạng Must vẫn dùng điểm trung tính cho Host chưa đủ Review nếu P12 chưa chạy. Quy tắc không tự nhả chỗ khi quá hạn (BR-03/FR-013) vẫn là bắt buộc, dù màn hình cảnh báo/hỗ trợ FR-047 chưa hoàn thành. FR-024 và FR-028 là các xử lý con của FR-021, không sinh trùng hợp đồng hoặc lịch tiền.

7. Nguồn chuyên môn

ISO/IEC/IEEE 29148:2018 — https://www.iso.org/standard/72089.html

ISO/IEC 25010:2023 — https://www.iso.org/standard/78176.html

Project Definition — WARESHARE_Project_Definition.docx (nguồn nghiệp vụ nội bộ).
