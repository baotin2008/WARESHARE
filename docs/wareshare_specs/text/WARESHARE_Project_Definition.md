# WARESHARE_Project_Definition — bản trích văn bản cho Codex

Bản DOCX cùng tên là tài liệu gốc. Bản trích giữ thứ tự đoạn và ô bảng, không giữ định dạng hình ảnh.

PROJECT DEFINITION

Nền tảng giao dịch chia sẻ không gian kho bãi giữa doanh nghiệp (B2B)

Shared Warehousing Platform – A B2B Marketplace for Short-Term Warehouse Space

Môn học: Phân tích và thiết kế hệ thống thông tin
WARESHARE

Quy ước trình bày và mục lục

Quy ước ký hiệu

Bảng 1. Ký hiệu và mã sử dụng trong tài liệu

| Ký hiệu | Ý nghĩa |
| --- | --- |
| [GĐ] | Giả định thiết kế cho đồ án; nhóm có thể đổi nhưng phải đổi nhất quán trong toàn tài liệu. Không phải dữ liệu thị trường hay quy định pháp luật |
| [ĐXM] | Đã đối chiếu với nguồn nêu ở §8.2 vào ngày 09/12/2026; chưa đọc toàn văn, mức đối chiếu A hoặc B |
| [CXM] | Chưa xác minh; cần kiểm tra trước khi dùng làm căn cứ |
| P01–P14 | Quy trình nghiệp vụ |
| H1–H9, C0 | Điều kiện Hard Filter và kiểm tra khai báo hàng |
| BR-xx, ER-xx | Quy tắc nghiệp vụ; quy tắc thực thi hợp đồng |
| E-xx | Tình huống ngoại lệ |
| S01–S15, BO1–BO6 | Stakeholder; mục tiêu kinh doanh |

Tài liệu này là định nghĩa chính thức của đồ án và là căn cứ cho các mô hình tiếp theo. Các giá trị [GĐ] là quyết định thiết kế áp dụng cho đồ án; không phải chuẩn thị trường hay xác nhận tuân thủ pháp luật. Nội dung pháp lý là tham chiếu bối cảnh, không phải tư vấn pháp lý.

Mục lục

Phần 1. Giới thiệu đề tài

Phần 2. Tổng quan và định vị hệ thống

Phần 3. Phạm vi và quy trình nghiệp vụ (P01–P14, quy tắc ghép nối, hợp đồng, bàn giao, thanh toán, quy tắc nghiệp vụ, trạng thái, tham số)

Phần 4. Stakeholder và System Scope

Phần 5. Business Model

Phần 6. Cơ sở cho các giai đoạn phân tích và thiết kế

Phần 7. Giới hạn, giả định và định hướng phát triển

Phần 8. Nguồn tham khảo

Phần 1. Giới thiệu đề tài

1.1 Bối cảnh

Nhu cầu không gian kho của doanh nghiệp biến động theo mùa vụ, chiến dịch bán hàng và chu kỳ sản xuất. Có doanh nghiệp sở hữu hoặc thuê dài hạn không gian kho nhưng trong từng giai đoạn chưa sử dụng hết; ở phía ngược lại, doanh nghiệp vừa và nhỏ và nhà bán thương mại điện tử cần thêm không gian trong thời gian ngắn (khoảng 1–3 tháng) và khó tìm nguồn phù hợp về thời hạn và quy mô. Mức độ phổ biến của hiện tượng này và điều kiện thuê của các đơn vị cung cấp kho chưa được kiểm chứng bằng số liệu [CXM]; nhóm cần khảo sát trước khi dùng làm luận điểm chính thức.

Mô hình sàn kết nối kho theo yêu cầu đã được triển khai ở một số thị trường (ví dụ Flexe tại Hoa Kỳ). Đề tài không nhằm chứng minh tính mới của mô hình kinh doanh mà tập trung vào việc phân tích và mô hình hóa quy trình giao dịch (ghép nối, hợp đồng điện tử, thanh toán qua đối tác, bàn giao, tranh chấp) phù hợp bối cảnh pháp lý trong nước.

1.2 Vấn đề nghiệp vụ

Bảng 2. Vấn đề nghiệp vụ và nghiệp vụ đáp ứng

| # | Vấn đề | Biểu hiện | Đáp ứng của hệ thống |
| --- | --- | --- | --- |
| 1 | Thiếu kênh kết nối cung và cầu | Host khó tìm khách thuê ngắn hạn; Renter khó tìm kho đủ điều kiện | Tin đăng và ghép nối (P02, P03) |
| 2 | Điều kiện hàng hóa và an toàn kho | Hàng không tương thích đặt gần nhau; kho không đáp ứng nhiệt độ hoặc hồ sơ an toàn | Hard Filter và ma trận tương thích (P03, P04) |
| 3 | Chi phí giao kết hợp đồng ngắn hạn | Soạn thảo, ký kết thủ công cho giao dịch giá trị nhỏ | Hợp đồng điện tử từ mẫu (P05) |
| 4 | Bảo đảm thanh toán và tiền cọc | Thanh toán chậm, tranh chấp tiền cọc | Thanh toán qua PSP và quy tắc giải ngân (P06, P10) |
| 5 | Bàn giao thiếu bằng chứng | Không có ghi nhận thống nhất về số lượng và tình trạng hàng | Handover Session, checklist, ảnh (P07, P09) |
| 6 | Sự cố thiếu quy trình xử lý | Không có tiếp nhận, phản hồi, hòa giải có hạn xử lý | Incident và Dispute (P11) |
| 7 | Đối soát tiền thuê và phí | Khó đối chiếu tiền thuê, hoàn tiền, hoa hồng | Commission Record và đối soát (P10) |

1.3 Đối tượng và nhu cầu

Bảng 3. Đối tượng sử dụng và nhu cầu

| Nhóm | Mô tả | Nhu cầu chính |
| --- | --- | --- |
| Host | Doanh nghiệp có không gian kho chưa sử dụng hết trong một khoảng thời gian | Tìm khách thuê đủ điều kiện; hợp đồng và thanh toán rõ ràng; ghi nhận bàn giao; xử lý sự cố |
| Renter | Doanh nghiệp vừa và nhỏ, nhà bán thương mại điện tử, nhà phân phối cần kho ngắn hạn | Tìm kho phù hợp hàng hóa; biết lý do được đề xuất; tiền cọc và thanh toán được quản lý; có bằng chứng bàn giao |
| Nội bộ nền tảng | Platform Administrator, Customer Support, Finance/Platform Operations | Duyệt hồ sơ, cấu hình quy tắc, xử lý khiếu nại, đối soát và báo cáo |

1.4 Mục tiêu hệ thống

Rút ngắn và chuẩn hóa quá trình từ tìm kho đến giao kết hợp đồng cho giao dịch thuê ngắn hạn.

Bảo đảm mọi giao dịch có hợp đồng điện tử, thanh toán qua đối tác và bản ghi bàn giao thống nhất.

Cung cấp quy trình tiếp nhận và theo dõi sự cố, tranh chấp có hạn xử lý và hồ sơ bằng chứng.

Ghi nhận doanh thu của nền tảng theo một quy tắc hoa hồng duy nhất, minh bạch.

1.5 Giá trị mang lại

Host: nguồn cầu đã xác minh tổ chức, hợp đồng chuẩn, thanh toán qua đối tác, bản ghi bàn giao làm căn cứ khi có sự cố.

Renter: tìm kho đạt điều kiện bắt buộc với lý do đề xuất rõ ràng, tiền cọc đi qua đối tác thanh toán, có bằng chứng nhập và xuất.

Cả hai bên: hồ sơ giao dịch và chỉ số uy tín tích lũy trên nền tảng; có bên trung gian hòa giải trước khi chuyển sang cơ chế bên ngoài.

Hệ thống giảm rủi ro vận hành của giao dịch nhưng không loại bỏ rủi ro về hàng hóa, pháp lý hay thanh toán; trách nhiệm của các bên do hợp đồng và pháp luật xác định.

Phần 2. Tổng quan và định vị hệ thống

2.1 Tên đề tài

Tiếng Việt: Nền tảng giao dịch chia sẻ không gian kho bãi giữa doanh nghiệp (B2B)

Tiếng Anh: Shared Warehousing Platform – A B2B Marketplace for Short-Term Warehouse Space

2.2 System Vision

Một hệ thống thông tin để doanh nghiệp có không gian kho chưa sử dụng hết (Host) và doanh nghiệp cần thuê kho trong thời gian ngắn (Renter) tìm nhau theo điều kiện bắt buộc minh bạch, giao kết hợp đồng điện tử, thanh toán qua đối tác được cấp phép, bàn giao có bằng chứng số và xử lý sự cố theo quy trình. Hệ thống quản lý giao dịch thuê không gian, không quản lý hoạt động vận hành bên trong kho.

2.3 Business Objectives

Các chỉ số dưới đây đo ở mức hệ thống, dùng để kiểm tra thiết kế và demo; không phải chỉ tiêu thị trường.

Bảng 4. Business Objectives

| Mã | Mục tiêu | Chỉ số kiểm tra |
| --- | --- | --- |
| BO1 | Ghép nối minh bạch | Mọi kết quả tìm kiếm đều đi qua Hard Filter; mọi kho được đề xuất hoặc bị loại đều có mã lý do |
| BO2 | Chuẩn hóa giao kết | Mọi Booking Confirmed có Contract Active, đủ hai chữ ký và cọc cùng kỳ đầu đã Paid (ER-03). |
| BO3 | Bàn giao có bằng chứng | Mọi Booking In Storage đều có Handover Session Check-in được hai bên xác nhận; mọi Booking Checked-out có Check-out được hai bên xác nhận |
| BO4 | Thanh toán qua đối tác | Mọi khoản thu, chi, hoàn thành công có Payment Transaction và mã tham chiếu PSP. |
| BO5 | Doanh thu nhất quán | Mọi lần giải ngân tiền thuê/phí hủy có Commission Record theo cùng công thức và snapshot r. |
| BO6 | Sự cố có quy trình | Mọi Dispute có người xử lý, hạn xử lý và kết quả ghi nhận |

2.4 Target Users và vai trò trong hệ thống

Bảng 5. Người dùng hệ thống

| Vai trò | Đối tượng điển hình | Quyền chính trong hệ thống |
| --- | --- | --- |
| Host | Người đại diện hoặc nhân sự được ủy quyền của tổ chức cho thuê | Quản lý Warehouse và Space Listing; phản hồi yêu cầu; ký hợp đồng; xác nhận bàn giao; theo dõi thanh toán, hoa hồng; phản hồi khiếu nại |
| Nhân sự kho của Host | Người được Host ủy quyền tại kho | Quét mã phiên, ghi nhận và xác nhận bàn giao thay mặt Host |
| Renter | Người đại diện hoặc nhân sự được ủy quyền của tổ chức thuê | Tìm kho; khai báo hàng; gửi yêu cầu; ký hợp đồng; thanh toán; xác nhận bàn giao; khiếu nại; đánh giá |
| Platform Administrator | Quản trị viên nền tảng | Duyệt tổ chức và tin đăng; cấu hình danh mục, ma trận, mẫu hợp đồng, tham số; xem nhật ký |
| Customer Support | Nhân sự hỗ trợ | Tiếp nhận và xử lý Incident, Dispute; thu bằng chứng; hỗ trợ hòa giải |
| Finance / Platform Operations | Nhân sự tài chính vận hành | Đối soát với PSP; xử lý ngoại lệ giải ngân; báo cáo hoa hồng |

2.5 Mô hình hoạt động tổng quát

2.5.1 Vòng đời giao dịch

Bảng 6. Vòng đời giao dịch

| Bước | Nội dung | Bên thực hiện chính | Quy trình |
| --- | --- | --- | --- |
| 1 | Xác minh tổ chức | Doanh nghiệp, Admin | P01 |
| 2 | Đăng và duyệt tin đăng | Host, Admin | P02 |
| 3 | Tìm kiếm và ghép nối | Renter, hệ thống | P03 |
| 4 | Yêu cầu đặt chỗ và phản hồi | Renter, Host | P04 |
| 5 | Hợp đồng điện tử và ký | Host, Renter, E-signature Provider | P05 |
| 6 | Thanh toán cọc và kỳ đầu | Renter, PSP | P06 |
| 7 | Bàn giao nhập kho (Check-in) | Host, Renter | P07 |
| 8 | Lưu kho: theo dõi trạng thái, thanh toán các kỳ, gia hạn hoặc hủy | Hệ thống, Renter, Host | P06, P08, P10 |
| 9 | Bàn giao xuất kho (Check-out) | Host, Renter | P09 |
| 10 | Giải ngân, hoa hồng, hoàn cọc; đánh giá hoặc tranh chấp | Hệ thống, PSP, Support | P10, P11, P12 |

Trong giai đoạn lưu kho, hệ thống chỉ theo dõi trạng thái giao dịch và lịch thanh toán, không theo dõi hoạt động bên trong kho.

2.5.2 Nguyên tắc định vị

Nền tảng là sàn giao dịch và công cụ điều phối; không phải bên thuê, bên cho thuê hay bên lưu giữ hàng hóa.

Nền tảng không giữ tiền; mọi dòng tiền đi qua PSP hoặc ngân hàng đối tác.

Hệ thống tự động hóa theo quy tắc đã ký; các sự kiện đời thực (bàn giao, thiệt hại, bất khả kháng) do con người xác nhận.

Hệ thống không xác minh hàng hóa thực tế; chỉ kiểm tra dữ liệu khai báo và tài liệu.

Kết quả hòa giải chỉ có hiệu lực khi hai bên chấp nhận; nền tảng không đưa ra phán quyết.

2.5.3 Bản chất giao dịch

Giao dịch được xác định là thuê quyền sử dụng không gian kho trong thời hạn xác định, kèm các nghĩa vụ bàn giao và bảo quản trong khu vực thuê do hợp đồng quy định. Bộ luật Dân sự 2015 định nghĩa hợp đồng thuê tài sản (Điều 472) là việc bên cho thuê giao tài sản cho bên thuê sử dụng trong một thời hạn và bên thuê trả tiền thuê, và hợp đồng gửi giữ tài sản (Điều 554) là việc bên giữ nhận tài sản của bên gửi để bảo quản và trả lại [ĐXM]. V1 chọn mô hình thuê không gian và không giao cho Host nghĩa vụ trông giữ, kiểm đếm hay xuất nhập hàng thay Renter, nhằm giữ ranh giới với dịch vụ lưu giữ và với WMS.

Bảng 7. Nghĩa vụ chính trong hợp đồng mẫu V1

| Bên | Nghĩa vụ chính |
| --- | --- |
| Host | Bàn giao không gian đúng mô tả đã đăng; duy trì điều kiện đã công bố (an ninh, nhiệt độ, vệ sinh, hồ sơ an toàn) trong khu vực thuê; cho phép tiếp cận theo lịch; không sử dụng hoặc di chuyển hàng của Renter ngoài thỏa thuận; tham gia xác nhận bàn giao |
| Renter | Khai báo hàng trung thực; chỉ đưa vào hàng thuộc nhóm đã khai báo; tự quản lý hàng của mình trong khu vực thuê; thanh toán đúng hạn; trả lại không gian khi hết hạn; mua bảo hiểm hàng hóa nếu muốn (tùy chọn) |
| Nền tảng | Vận hành các chức năng mô tả trong tài liệu này theo điều khoản sử dụng; không phải bên của hợp đồng thuê [GĐ]; không bảo đảm chất lượng kho ngoài việc kiểm tra tài liệu |

Nếu hợp đồng thực tế giao cho Host nghĩa vụ bảo quản tương tự gửi giữ hoặc dịch vụ lưu kho thì tính chất pháp lý và mức trách nhiệm sẽ khác. Nội dung hợp đồng mẫu cần được luật sư rà soát trước khi áp dụng thực tế [CXM].

Phần 3. Phạm vi và quy trình nghiệp vụ

3.1 Danh mục quy trình

Bảng 8. Danh mục quy trình nghiệp vụ

| ID | Quy trình | Actor chính | Kết quả chính |
| --- | --- | --- | --- |
| P01 | Đăng ký và xác minh tổ chức | Doanh nghiệp, Admin | Organization Verified |
| P02 | Đăng và duyệt tin đăng | Host, Admin | Space Listing Active |
| P03 | Tìm kiếm và ghép nối | Renter | Danh sách kho xếp hạng có giải thích |
| P04 | Yêu cầu đặt chỗ | Renter, Host | Booking Accepted |
| P05 | Lập và ký hợp đồng | Host, Renter, E-signature Provider | Contract Fully Executed |
| P06 | Thanh toán và đặt cọc | Renter, PSP | Booking Confirmed |
| P07 | Bàn giao nhập kho | Renter, Host | Booking In Storage |
| P08 | Gia hạn và hủy | Renter, Host | Amendment Executed hoặc Booking Cancelled/Terminated |
| P09 | Bàn giao xuất kho | Renter, Host | Booking Checked-out |
| P10 | Giải ngân, hoa hồng, hoàn cọc, đối soát | Hệ thống, Finance, PSP | Booking Completed |
| P11 | Sự cố và tranh chấp | Renter, Host, Support | Dispute Resolved hoặc Escalated Externally |
| P12 | Đánh giá và uy tín | Host, Renter | Review |
| P13 | Thông báo và nhắc việc | Hệ thống | Notification |
| P14 | Quản trị, cấu hình, báo cáo | Admin, Finance | Cấu hình và báo cáo |

3.2 Mô tả chi tiết các quy trình

Mỗi quy trình được mô tả theo Actor, điều kiện bắt đầu, Input, Process, Output và ngoại lệ. Mã ngoại lệ (E-xx) tra cứu tại §6.5; quy tắc (BR-xx, ER-xx) tra cứu tại §3.4 và §3.7.

| P01 Đăng ký và xác minh tổ chức | P01 Đăng ký và xác minh tổ chức |
| --- | --- |
| Actor | Đại diện doanh nghiệp; Platform Administrator |
| Điều kiện bắt đầu | Doanh nghiệp chưa có tài khoản tổ chức |
| Input | Thông tin pháp nhân, người đại diện, người dùng thuộc tổ chức, giấy tờ pháp lý |
| Process | Tạo tài khoản đại diện và Organization Pending Verification; tài khoản được đăng nhập để bổ sung hồ sơ. Admin xác minh hồ sơ, duyệt hoặc từ chối và cấp quyền Host/Renter theo đăng ký; người đã được ủy quyền quản lý thành viên tổ chức. |
| Output | Organization Verified hoặc Rejected; thông báo kết quả |
| Ngoại lệ | E-01, E-02 |

| P02 Đăng và duyệt tin đăng | P02 Đăng và duyệt tin đăng |
| --- | --- |
| Actor | Host; Platform Administrator |
| Điều kiện bắt đầu | Organization Verified với vai trò Host |
| Input | Warehouse (địa chỉ, tọa độ, tài liệu an toàn); Space Listing (capacity m², khoảng khả dụng, thời hạn thuê tối thiểu và tối đa, điều kiện nhiệt độ, nhóm hàng nhận và không nhận, nhóm hàng đang lưu gần, giá thuê, mức cọc, dịch vụ kèm theo) |
| Process | Tạo Listing Draft cho một vùng cho thuê xác định, không chồng lấn vùng của tin đăng khác trong cùng kho; Host khai báo quyền cho thuê và gửi duyệt. Admin kiểm tra hồ sơ, sức chứa và chính sách hàng; duyệt Active hoặc Rejected. Tạm dừng, đóng hoặc đình chỉ theo §3.8. |
| Output | Space Listing Active, có thể xuất hiện trong ghép nối |
| Ngoại lệ | E-01, E-02 |

| P03 Tìm kiếm và ghép nối | P03 Tìm kiếm và ghép nối |
| --- | --- |
| Actor | Renter |
| Điều kiện bắt đầu | Organization Verified với vai trò Renter |
| Input | Khoảng thời gian thuê; capacity cần (m²); khu vực hoặc bán kính; dòng hàng (nhóm hàng, HS Code tham khảo nếu có); yêu cầu nhiệt độ; chứng nhận bổ sung; ngân sách (tùy chọn); cấu hình ưu tiên |
| Process | Kiểm tra khai báo hàng (C0); lọc Hard Filter H1–H9; xếp hạng Soft Ranking; tạo giải thích |
| Output | Danh sách kho xếp hạng kèm điểm thành phần, lý do khớp, cảnh báo; thống kê số kho bị loại theo mã lý do |
| Ngoại lệ | E-03 |

| P04 Yêu cầu đặt chỗ | P04 Yêu cầu đặt chỗ |
| --- | --- |
| Actor | Renter; Host |
| Điều kiện bắt đầu | Renter chọn một Space Listing từ kết quả ghép nối |
| Input | Dòng hàng khai báo (nhóm hàng, bao bì, số lượng, khối lượng, giá trị khai báo); thời gian thuê; capacity |
| Process | Kiểm tra lại C0, H1–H9 và BR-04; lưu Match Check Result; tạo Requested. Host phản hồi trong T_response. Khi chấp nhận, tái kiểm tra điều kiện hiện hành và giữ capacity nguyên tử theo ER-01; sinh Contract và lịch thanh toán. |
| Output | Booking Accepted, Rejected, Expired hoặc Withdrawn |
| Ngoại lệ | E-04, E-05 |

| P05 Lập và ký hợp đồng | P05 Lập và ký hợp đồng |
| --- | --- |
| Actor | Host; Renter; E-signature Provider |
| Điều kiện bắt đầu | Booking Accepted |
| Input | Dữ liệu Booking; mẫu hợp đồng; chứng nhận bảo hiểm (tùy chọn) |
| Process | Dùng Contract Draft sinh tại ER-01, không tạo bản chính thứ hai. Hai bên xem điều khoản và ký qua đối tác mô phỏng; nhận và lưu kết quả ký, PDF, mã băm và dấu vết ký. Không chỉnh sửa bản đã ký. |
| Output | Contract Fully Executed |
| Ngoại lệ | E-06, E-07 |

| P06 Thanh toán và đặt cọc | P06 Thanh toán và đặt cọc |
| --- | --- |
| Actor | Renter; PSP |
| Điều kiện bắt đầu | Booking Accepted, Contract Fully Executed, còn T_hold (khoản đầu); Booking Confirmed hoặc In Storage (kỳ sau theo lịch). |
| Input | Payment Schedule (cọc, kỳ thuê đầu, các kỳ sau) |
| Process | Tạo yêu cầu thu từng khoản cọc hoặc tiền thuê; nhận kết quả PSP có mã tham chiếu, đối chiếu số tiền và chống xử lý trùng. ER-03 chỉ chạy khi đủ chữ ký, cọc, kỳ đầu và còn hạn giữ chỗ. ER-05 theo dõi kỳ sau. |
| Output | Payment Schedule Item Paid; Booking Confirmed |
| Ngoại lệ | E-06, E-08 |

| P07 Bàn giao nhập kho (Check-in) | P07 Bàn giao nhập kho (Check-in) |
| --- | --- |
| Actor | Renter; Host (nhân sự kho) |
| Điều kiện bắt đầu | Booking Confirmed; ngày bàn giao đã thỏa thuận không trước ngày bắt đầu thuê. Tạo phiên nếu chưa có, nếu có thì tiếp tục hoặc cấp lại mã trong cùng phiên. |
| Input | Khung giờ bàn giao; mã phiên (QR); số lượng theo từng dòng hàng khai báo; checklist tình trạng; từ N_photo ảnh trở lên |
| Process | Renter đề nghị khung giờ, Host xác nhận; hệ thống tạo Handover Session và QR; Host quét QR tại kho; ghi nhận số lượng, checklist, ảnh; hai bên xác nhận; ER-04 |
| Output | Handover Session Confirmed hoặc Confirmed with Reservation, Booking In Storage; hoặc Discrepancy |
| Ngoại lệ | E-09, E-10, E-11, E-12 |

| P08 Gia hạn và hủy | P08 Gia hạn và hủy |
| --- | --- |
| Actor | Renter; Host |
| Điều kiện bắt đầu | Booking Accepted (hủy trước Confirmed); Confirmed hoặc In Storage (gia hạn/hủy hoặc chấm dứt theo điều kiện). |
| Input | Đề xuất gia hạn (ngày kết thúc mới) hoặc yêu cầu hủy |
| Process | Gia hạn: kiểm tra H1–H9 và BR-03 cho thời gian tăng thêm, giữ capacity bổ sung trong T_hold sau khi hai bên đồng ý; ký Amendment trước khi hết hạn, cập nhật ngày kết thúc và lịch tiền. Hủy/chấm dứt: BR-23; không đổi capacity khi In Storage. |
| Output | Amendment Executed; hoặc Booking Cancelled, Terminated |
| Ngoại lệ | E-13, E-14, E-15 |

| P09 Bàn giao xuất kho (Check-out) | P09 Bàn giao xuất kho (Check-out) |
| --- | --- |
| Actor | Renter; Host (nhân sự kho) |
| Điều kiện bắt đầu | Booking In Storage hoặc Terminated; Renter đề nghị trả toàn bộ không gian. Check-out sớm cần chấm dứt theo P08 nếu chưa đến hạn. |
| Input | Khung giờ; mã phiên; số lượng theo dòng hàng; checklist; từ N_photo ảnh trở lên |
| Process | Như P07; hệ thống hiển thị bản ghi Check-in để hai bên đối chiếu; xác nhận; ER-07 mở Claim Window |
| Output | Booking Checked-out; Claim Window T_claim bắt đầu |
| Ngoại lệ | E-09, E-10, E-11, E-16 |

| P10 Giải ngân, hoa hồng, hoàn cọc và đối soát | P10 Giải ngân, hoa hồng, hoàn cọc và đối soát |
| --- | --- |
| Actor | Hệ thống (quy tắc); Finance; PSP |
| Điều kiện bắt đầu | Kỳ thuê đủ điều kiện ER-06, hết T_claim (ER-08), có hoàn tiền hoặc xử lý tranh chấp (ER-09, ER-10). |
| Input | Payment Schedule; tỷ lệ r của Booking; trạng thái Discrepancy và Dispute |
| Process | Tính hoa hồng và số tiền phải thu/chi/hoàn; gửi lệnh duy nhất có mã nghiệp vụ đến PSP. Chỉ cập nhật kết quả tài chính khi PSP xác nhận thành công; Finance đối soát, xử lý lỗi và khoản cần thu hồi. Completed theo ER-08. |
| Output | Payment Transaction Succeeded; Commission Record Settled hoặc Adjusted; Booking Completed |
| Ngoại lệ | E-19 |

| P11 Sự cố và tranh chấp | P11 Sự cố và tranh chấp |
| --- | --- |
| Actor | Renter; Host; Customer Support |
| Điều kiện bắt đầu | Booking Confirmed, In Storage, Terminated hoặc Checked-out trong T_claim; yêu cầu ngoài hạn chỉ ghi nhận hỗ trợ. |
| Input | Mô tả, loại sự cố, giá trị khiếu nại, ảnh và bằng chứng |
| Process | Incident là ghi nhận sự cố, không giữ tiền. Chỉ Dispute hợp lệ mới tạo khoản giữ theo ER-09. Support phân công, thu bằng chứng, ghi nhận phản hồi và hòa giải; hai bên chấp nhận kết quả hoặc chuyển cơ chế ngoài. Tiền xử lý theo ER-09. |
| Output | Incident ghi nhận/đóng; Dispute Resolved, Escalated Externally hoặc Closed; kết quả tài chính được theo dõi riêng. |
| Ngoại lệ | E-17, E-18, E-20, E-22, E-23 |

| P12 Đánh giá và uy tín | P12 Đánh giá và uy tín |
| --- | --- |
| Actor | Host; Renter |
| Điều kiện bắt đầu | Booking Completed |
| Input | Điểm và nhận xét |
| Process | Kiểm tra điều kiện (mỗi bên một đánh giá cho mỗi Booking); lưu Review; cập nhật chỉ số uy tín (điểm trung bình, tỷ lệ chấp nhận, thời gian phản hồi, tỷ lệ tranh chấp) |
| Output | Review được ghi; chỉ số uy tín cập nhật |
| Ngoại lệ | E-24 |

| P13 Thông báo và nhắc việc | P13 Thông báo và nhắc việc |
| --- | --- |
| Actor | Hệ thống; cổng thông báo (External System) |
| Điều kiện bắt đầu | Phát sinh sự kiện nghiệp vụ hoặc đổi trạng thái |
| Input | Sự kiện, người nhận, nội dung |
| Process | Tạo Notification; gửi qua ứng dụng, email hoặc SMS; ghi trạng thái gửi; thử lại khi lỗi |
| Output | Notification đã gửi hoặc thất bại |
| Ngoại lệ | E-25 |

| P14 Quản trị, cấu hình và báo cáo | P14 Quản trị, cấu hình và báo cáo |
| --- | --- |
| Actor | Platform Administrator; Finance / Platform Operations |
| Điều kiện bắt đầu | Người dùng nội bộ đăng nhập |
| Input | Danh mục nhóm hàng; ma trận tương thích; mẫu hợp đồng; tham số nghiệp vụ; phiên bản tỷ lệ hoa hồng |
| Process | Cấu hình theo phiên bản có ngày hiệu lực; đình chỉ hoặc gỡ đình chỉ tổ chức và tin đăng; tra cứu Status Change Log; lập báo cáo vận hành, hoa hồng và đối soát |
| Output | Cấu hình có hiệu lực; báo cáo; nhật ký |
| Ngoại lệ | E-02 |

3.3 Quy tắc ghép nối (P03)

Cơ chế ghép nối dựa trên quy tắc nghiệp vụ, không dùng Machine Learning hoặc AI. Gồm kiểm tra khai báo (C0), Hard Filter (điều kiện bắt buộc) và Soft Ranking (xếp hạng). Mỗi kho được đề xuất hoặc bị loại đều có mã lý do.

3.3.1 Nhóm hàng và điều kiện loại trừ

Bảng 9. Nhóm hàng V1

| Nhóm | Mô tả | Ví dụ |
| --- | --- | --- |
| G1 | Hàng tổng hợp khô, nhiệt độ thường, đóng gói kín | Hàng tiêu dùng, điện tử, may mặc, đồ gia dụng, bao bì |
| G2 | Thực phẩm, đồ uống đóng gói, nhiệt độ thường | Thực phẩm khô, đồ uống đóng chai, đóng hộp |
| G3 | Thực phẩm hoặc hàng cần kiểm soát nhiệt độ (mát, đông) | Thực phẩm lạnh, đông lạnh; khoảng nhiệt độ yêu cầu được khai báo |
| G4 | Hóa mỹ phẩm, chất tẩy rửa, vật tư có mùi mạnh, đóng gói thông thường và không thuộc hàng nguy hiểm theo khai báo | Mỹ phẩm, nước giặt, vật tư vệ sinh đóng gói |
| Loại trừ | Không thuộc phạm vi nhận hàng của hệ thống V1 | Hàng nguy hiểm, hàng cấm, hàng hạn chế kinh doanh, hàng cần điều kiện hoặc giấy phép bảo quản chuyên biệt (ví dụ dược phẩm, vật tư y tế), động vật sống |

C0 – Kiểm tra khai báo hàng. Mỗi dòng hàng phải thuộc đúng một nhóm G1–G4 và Renter xác nhận hàng không thuộc danh mục loại trừ. Khai báo không đạt bị từ chối với mã X-EXCL; hệ thống không có cơ chế nhận hàng nguy hiểm theo chứng nhận hay điều kiện đặc biệt.

3.3.2 Hard Filter

Bảng 10. Hard Filter H1–H9

| ID | Điều kiện bắt buộc | Mã loại |
| --- | --- | --- |
| H1 | Listing Active, Host Verified, khác tổ chức Renter (BR-04) | X-STATUS |
| H2 | Khoảng thời gian thuê nằm trong khoảng khả dụng của tin đăng | X-DATE |
| H3 | Capacity còn trống suốt khoảng thời gian thuê không nhỏ hơn capacity cần (BR-03) | X-CAP |
| H4 | Thời hạn thuê nằm trong khoảng tối thiểu và tối đa của tin đăng | X-TERM |
| H5 | Mọi nhóm hàng của Renter thuộc danh sách Host nhận và không thuộc danh sách Host không nhận | X-CARGO |
| H6 | Ma trận cho phép mọi cặp nhóm trong yêu cầu và giữa yêu cầu với nhóm lưu gần Host khai báo cùng nhóm của Booking chiếm chỗ giao thời gian trong cùng vùng. | X-COMPAT |
| H7 | Khoảng nhiệt độ công bố bao trùm mọi yêu cầu nhiệt độ; G3 bắt buộc khai khoảng nhiệt độ. Không áp dụng nếu không có yêu cầu nhiệt độ. | X-TEMP |
| H8 | Hồ sơ an toàn đã duyệt và chứng nhận được yêu cầu còn hiệu lực đến hết kỳ thuê dự kiến; hồ sơ thiếu hoặc hết hạn không đạt. | X-CERT |
| H9 | Kho nằm trong khu vực hoặc bán kính tối đa Renter đặt (khoảng cách cụ thể xếp hạng ở bước Soft) | X-GEO |

Yêu cầu về hồ sơ phòng cháy chữa cháy dựa trên Luật Phòng cháy, chữa cháy và cứu nạn, cứu hộ số 55/2024/QH15 (hiệu lực 1/7/2025) [ĐXM]; loại tài liệu áp dụng cho từng cơ sở cụ thể cần xác minh [CXM].

Bảng 11. Ma trận tương thích nhóm hàng (minh họa)

| Nhóm | G1 | G2 | G3 | G4 |
| --- | --- | --- | --- | --- |
| G1 | Tương thích | Tương thích | Tương thích | Tương thích |
| G2 | Tương thích | Tương thích | Tương thích | Không tương thích |
| G3 | Tương thích | Tương thích | Tương thích | Không tương thích |
| G4 | Tương thích | Không tương thích | Không tương thích | Tương thích |

Ma trận là quy tắc sàng lọc giả định [GĐ], không phải chứng nhận an toàn; đường chéo là Tương thích trong cùng nhóm. Cặp chưa có quy tắc bị loại. Admin quản lý phiên bản; trước triển khai thật phải xác minh theo hàng hóa và điều kiện kỹ thuật cụ thể.

HS Code chỉ là trường tham khảo do Renter nhập; V1 không tra cứu hoặc tự động ánh xạ HS Code. Quyết định tương thích dựa trên nhóm khai báo, nhiệt độ và ma trận.

3.3.3 Soft Ranking

Điểm = Σ wᵢ × sᵢ, mỗi sᵢ ∈ [0;1]. Chỉ xếp hạng kết quả đạt C0, H1–H9. [GĐ] Bộ trọng số theo thứ tự bảng 12: cân bằng (30,25,10,10,25%); ưu tiên giá (50,15,10,10,15%); gần (15,50,10,10,15%); tin cậy (15,15,10,10,50%). Admin cấu hình, tổng 100%.

Bảng 12. Tiêu chí Soft Ranking

| Tiêu chí | Trọng số mặc định | Cách chuẩn hóa |
| --- | --- | --- |
| Giá thuê | 30% | Min–max đảo chiều trên tổng tiền thuê báo giá: (max − giá)/(max − min). Đồng giá: 1; vượt ngân sách tùy chọn: cảnh báo, không loại. |
| Khoảng cách | 25% | Min–max đảo chiều trên khoảng cách Haversine; đồng khoảng cách: 1. Không có điểm tham chiếu: 0,5 cho tất cả. |
| Độ vừa capacity | 10% | Diện tích yêu cầu / diện tích còn trống nhỏ nhất trong kỳ thuê. |
| Mức phù hợp dịch vụ | 10% | Số dịch vụ đáp ứng / số yêu cầu; không yêu cầu dịch vụ: 1. |
| Uy tín Host | 25% | Điểm Review trung bình / 5 (thang 1–5); ít hơn N_review đánh giá hợp lệ: 0,5. Chỉ số khác hiển thị tham khảo. |

Đồng điểm: ưu tiên điểm uy tín cao hơn, sau đó mã Listing tăng dần để kết quả ổn định.

Đầu ra: danh sách xếp hạng với điểm tổng, điểm thành phần, lý do khớp, cảnh báo, và số kho bị loại theo từng mã lý do.

Không có kết quả (E-03): hiển thị mã loại và gợi ý thay đổi bán kính, ngày thuê hoặc diện tích cần; không nới H5–H8. Mỗi Booking chỉ thuê một Listing; không tự chia hàng hoặc tạo Booking nhiều kho.

Lưu Match Check Result tại lúc gửi yêu cầu và lần kiểm tra lúc chấp nhận, kèm phiên bản ma trận và đầu vào; không ghi đè lịch sử.

Giới hạn: hệ thống chỉ kiểm tra dữ liệu khai báo, không kiểm tra hàng thật; Host giữ quyền từ chối cuối cùng.

3.4 Hợp đồng điện tử và quy tắc thực thi (P05, P06, P10)

Mô hình hai lớp: Lớp 1 – E-Contract ghi nhận thỏa thuận và chữ ký; Lớp 2 – Contract Execution Rules là bộ quy tắc xử lý tự động trong hệ thống dựa trên tham số đã ký. Hệ thống không triển khai blockchain và không gọi bộ quy tắc này là smart contract theo nghĩa blockchain.

Bảng 13. Hai lớp hợp đồng

| Lớp | Nội dung | Thực hiện bởi |
| --- | --- | --- |
| Lớp 1: E-Contract | Sinh hợp đồng từ mẫu; hai bên ký qua nhà cung cấp ký điện tử; lưu PDF đã ký, mã băm, dấu vết ký; tra cứu và tải về; phụ lục (Amendment) khi thay đổi | Hệ thống tạo và lưu; nhà cung cấp ký điện tử thực hiện ký; hai bên ký |
| Lớp 2: Contract Execution Rules | Kiểm tra điều kiện xác nhận Booking; theo dõi lịch thanh toán; tính hoa hồng; kiểm tra điều kiện giải ngân, hoàn tiền, hoàn cọc; chặn khi có Discrepancy hoặc Dispute | Hệ thống; lệnh tiền do PSP thực hiện |

Luật Giao dịch điện tử số 20/2023/QH15 (hiệu lực 1/7/2024) quy định giá trị pháp lý của thông điệp dữ liệu (Điều 8–11), chữ ký điện tử (Điều 22–23) và có chương riêng về giao kết, thực hiện hợp đồng điện tử [ĐXM]. Nghị định 23/2025/NĐ-CP (hiệu lực 10/4/2025) hướng dẫn về chữ ký điện tử và dịch vụ tin cậy [ĐXM]. Loại chữ ký điện tử phù hợp với hợp đồng mẫu và điều kiện áp dụng cụ thể cần xác minh với nhà cung cấp ký và văn bản gốc [CXM].

Bảng 14. Quy tắc thực thi hợp đồng

| ID | Sự kiện | Điều kiện | Hành động tự động | Con người xác nhận |
| --- | --- | --- | --- | --- |
| ER-01 | Host chấp nhận Booking Requested | Requested còn hạn; C0, H1–H9, BR-03/04 đạt tại thời điểm chấp nhận | Accepted; giữ capacity nguyên tử tới hạn; sinh Contract Draft, lịch thanh toán và snapshot tham số/giá, gồm r. | Host chấp nhận |
| ER-02 | Hết T_hold | Booking Accepted còn chưa Confirmed khi hết T_hold | Expired; nhả capacity; Contract Cancelled; hủy nghĩa vụ chưa thu, hoàn 100% khoản đã thu kể cả báo thu muộn. | Không |
| ER-03 | Hợp đồng đủ chữ ký và PSP báo đã thu cọc cùng kỳ đầu | Accepted còn T_hold; đủ chữ ký và cả hai khoản Paid | Booking Confirmed; Contract Active; dùng snapshot từ Accepted; cho phép đặt lịch Check-in. | Hai bên ký |
| ER-04 | Check-in được hai bên xác nhận | Hai bên xác nhận cùng bản ghi, kể cả bảo lưu; không còn Discrepancy chưa giải quyết về việc bàn giao | Booking In Storage; đánh giá đủ điều kiện giải ngân theo ER-06, không mặc định phát lệnh. | Hai bên |
| ER-05 | Đến hạn kỳ thanh toán | – | Payment Schedule Item Due; thông báo; quá hạn thì Overdue; sau T_overdue thông báo Host về quyền chấm dứt theo hợp đồng | Host quyết định chấm dứt |
| ER-06 | Kỳ thuê đủ điều kiện giải ngân | Đã Check-in; kỳ đã bắt đầu, đã Paid, không có Discrepancy hoặc Dispute chặn lệnh liên quan | Tính Commission Record; phát lệnh giải ngân cho Host qua PSP | Finance xử lý ngoại lệ |
| ER-07 | Check-out được hai bên xác nhận | – | Booking Checked-out; mở Claim Window T_claim | Hai bên |
| ER-08 | Hết T_claim | Checked-out và hết T_claim; kiểm tra phần cọc không bị giữ và các nghĩa vụ còn tồn. | Hoàn phần cọc không bị giữ; đánh giá lại khi Dispute kết thúc. Completed chỉ khi hết T_claim, không còn Dispute mở và mọi nghĩa vụ tiền, đối soát đã hoàn tất. | Không |
| ER-09 | Mở Dispute | Dispute hợp lệ theo BR-28; giá trị có bằng chứng và được Support ghi nhận | Giữ tối đa min(giá trị khiếu nại, cọc còn khả dụng chưa giữ); chặn lệnh tiền liên quan. Không giữ trùng; giải tỏa theo thỏa thuận hoặc quyết định ngoài có hiệu lực. | Support xử lý |
| ER-10 | Hủy Booking | Theo BR-23 hoặc hợp đồng | Tính hoàn và phần phí hủy nếu có; gửi PSP, cập nhật hoa hồng khi kết quả thành công; thu hồi phần đã chi nếu cần. | Bên hủy xác nhận |

Các vấn đề pháp lý không giải quyết được chỉ bằng quy tắc tự động:

Hiệu lực hợp đồng (năng lực chủ thể, thẩm quyền ký, nội dung hợp pháp) và bản chất quan hệ (thuê không gian hay dịch vụ lưu giữ).

Mức phạt vi phạm và mức bồi thường: do hợp đồng thỏa thuận trong khung pháp luật (xem §5.3).

Đánh giá thiệt hại thực tế, bất khả kháng và trách nhiệm của từng bên.

Giải quyết tranh chấp khi hai bên không thống nhất.

Bảo vệ dữ liệu cá nhân và nghĩa vụ thuế, hóa đơn.

3.5 Bàn giao, bằng chứng, Discrepancy (P07, P09, P11)

Mỗi Booking có tối đa một Handover Session loại Check-in và một loại Check-out, đều ở dạng tổng hợp cho toàn bộ hàng của Booking. V1 không quản lý nhiều đợt nhập hoặc xuất, không rút hàng một phần và không quản lý vị trí hàng trong kho.

Bảng 15. Quy trình bàn giao

| Bước | Nội dung |
| --- | --- |
| 1. Đề nghị | Renter đề nghị khung giờ cho Booking đủ điều kiện (Confirmed cho Check-in; In Storage hoặc Terminated cho Check-out); Host xác nhận khung giờ |
| 2. Tạo phiên và QR | Hệ thống tạo Handover Session gắn đúng một Booking và một loại phiên, sinh mã QR dùng một lần, hết hạn sau T_qr. QR định danh phiên, không định danh từng kiện hàng. Cấp lại mã sau khi hết hạn tạo mã mới cho cùng phiên |
| 3. Mở phiên tại kho | Nhân sự kho của Host quét QR hoặc nhập mã; hệ thống ghi thời điểm, người quét, thiết bị; đại diện Renter xác nhận có mặt |
| 4. Ghi nhận | Số lượng theo từng dòng hàng khai báo, khối lượng, checklist tình trạng bao bì, ghi chú, từ N_photo ảnh trở lên gắn vào phiên; ảnh lưu thời điểm tải, người tải, mã băm. Với Check-out, hệ thống hiển thị bản ghi Check-in để đối chiếu |
| 5. Xác nhận | Hai bên xác nhận trong ứng dụng sau khi xác thực lại. Kết quả: Confirmed; Confirmed with Reservation (kèm nội dung bảo lưu); hoặc Discrepancy |
| 6. Hệ quả | Check-in Confirmed hoặc Confirmed with Reservation: Booking In Storage (ER-04). Check-out đã xác nhận: Booking Checked-out và mở Claim Window (ER-07). Discrepancy: xử lý theo bảng sau; chặn lệnh giải ngân liên quan |

Bảng 16. Xử lý Discrepancy

| Tình huống | Xử lý |
| --- | --- |
| Hai bên thống nhất lại số liệu | Cập nhật số liệu trong cùng phiên, hai bên xác nhận lại; kết quả Confirmed |
| Một bên bảo lưu ý kiến | Confirmed with Reservation nếu cả hai xác nhận việc bàn giao đã xảy ra; lưu bảo lưu, có thể mở Dispute ngay theo BR-28. |
| Host từ chối nhận hàng khi Check-in | Giữ Booking Confirmed, mở Dispute; chặn giải ngân kỳ đầu. Nếu thỏa thuận nhận lại, mở lại cùng phiên bằng mã mới; nếu hủy, xử lý tiền theo kết luận. |
| Không thống nhất khi Check-out | Nếu thực tế đã trả toàn bộ không gian và hai bên xác nhận, ghi bảo lưu và mở Dispute. Nếu chưa đủ xác nhận, giữ trạng thái cũ; không tự Check-out. |
| Không thể thỏa thuận | Support hỗ trợ hòa giải; nếu không đạt, Dispute chuyển Escalated Externally |

Phân biệt hai việc. Xác nhận bàn giao ghi nhận sự kiện đã xảy ra và tình trạng quan sát được. Xác định trách nhiệm pháp lý thuộc về hợp đồng và pháp luật. QR và hình ảnh không tự động chuyển giao trách nhiệm hay miễn trừ trách nhiệm. Thông điệp dữ liệu có thể được dùng làm chứng cứ; giá trị chứng cứ được xác định theo độ tin cậy của cách khởi tạo, lưu trữ, bảo đảm toàn vẹn và xác định người khởi tạo (Điều 11 Luật Giao dịch điện tử 2023) [ĐXM] và do bên giải quyết tranh chấp đánh giá.

3.6 Thanh toán, giải ngân và bảo hiểm (P06, P10)

Thanh toán được xử lý qua PSP hoặc ngân hàng đối tác. Hệ thống chỉ gửi yêu cầu (thu, giải ngân, hoàn) và nhận kết quả giao dịch; hệ thống không giữ tiền trong tài khoản của mình. Trong đồ án, PSP được mô phỏng. Nếu đề cập Escrow, đó là khả năng của đối tác thanh toán và phụ thuộc dịch vụ thực tế của đối tác [CXM].

Bảng 17. Luồng tiền theo sự kiện

| Sự kiện | Hệ thống thực hiện | PSP hoặc ngân hàng thực hiện |
| --- | --- | --- |
| Thanh toán cọc và kỳ đầu | Tạo yêu cầu thu; ghi nhận kết quả vào Payment Schedule Item; ER-03 | Thu tiền từ Renter; báo kết quả và mã tham chiếu |
| Giải ngân kỳ đầu | Tính hoa hồng; phát lệnh giải ngân sau khi Check-in xác nhận (ER-04, ER-06) | Chuyển tiền cho Host sau khi trừ hoa hồng theo lệnh |
| Kỳ thuê tiếp theo | Tạo yêu cầu thu khi Due; theo dõi Overdue (ER-05); giải ngân theo ER-06 | Thu và chuyển tiền theo lệnh |
| Hoàn cọc | Sau T_claim hoàn phần cọc không bị giữ theo ER-08; Incident không chặn; phần giữ xử lý khi có kết quả. | Hoàn tiền cho Renter |
| Giữ tiền khi tranh chấp | Giữ theo ER-09, tổng các khoản giữ không vượt cọc còn lại, theo dõi giải tỏa từng khoản. | Giữ hoặc không chuyển phần tiền liên quan theo lệnh (nếu dịch vụ của đối tác hỗ trợ) |
| Hoàn tiền do hủy hoặc kết luận | Tính số hoàn theo BR-23 hoặc kết luận; điều chỉnh hoa hồng (ER-10) | Hoàn tiền cho Renter |

Nguồn tham chiếu pháp lý ban đầu gồm Nghị định 52/2024/NĐ-CP và Thông tư 40/2024/TT-NHNN [CXM về phiên bản hiện hành]. V1 chỉ mô phỏng interface PSP có hỗ trợ thu, chi, hoàn và giữ có điều kiện; không khẳng định đối tác thực tế cung cấp đầy đủ nghiệp vụ này.

Bảo hiểm (tùy chọn). Insurance Provider là bên ngoài, phát hành hợp đồng bảo hiểm và bồi thường theo điều khoản của hợp đồng đó. Hệ thống chỉ cho phép Renter hoặc Host khai báo, tải chứng nhận bảo hiểm và lưu số hợp đồng, thời hạn, giá trị bảo hiểm; hệ thống không bán, không tư vấn, không môi giới và không bồi thường. Luật Kinh doanh bảo hiểm số 08/2022/QH15 (hiệu lực 1/1/2023, đã được sửa đổi bởi Luật số 139/2025/QH15 hiệu lực 1/1/2026) nghiêm cấm kinh doanh bảo hiểm và môi giới bảo hiểm khi không có giấy phép [ĐXM]. Hệ thống không tuyên bố bảo đảm bồi thường.

3.7 Quy tắc nghiệp vụ

Bảng 18. Quy tắc nghiệp vụ

| ID | Quy tắc |
| --- | --- |
| BR-01 | Chỉ Organization Verified mới được đăng tin hoặc đặt chỗ |
| BR-02 | Space Listing chỉ xuất hiện trong kết quả tìm kiếm khi Active |
| BR-03 | Một Listing là một vùng vật lý không chồng lấn, capacity m² > 0. Khoảng thuê [start, end), tính ngày theo Asia/Ho_Chi_Minh. Capacity khả dụng = giá trị nhỏ nhất của (capacity − tổng diện tích đang chiếm) tại mọi ngày trong khoảng yêu cầu. Accepted còn hold, Confirmed, In Storage, Terminated chưa Check-out và phần gia hạn đang giữ chiếm chỗ; trạng thái khác không chiếm. Nếu đã quá end mà chưa trả kho, tiếp tục chặn diện tích từ end tới khi Check-out; không tự giải phóng. Kiểm tra và giữ trong cùng giao dịch chống đặt trùng; loại trừ chính Booking khi tính phần gia hạn. |
| BR-04 | Một tổ chức có thể giữ cả hai vai trò Host và Renter; không được đặt chỗ vào tin đăng của chính mình |
| BR-05 | Mỗi Booking có ít nhất một Cargo Declaration Line; mỗi dòng thuộc đúng một nhóm G1–G4; Renter xác nhận hàng không thuộc danh mục loại trừ (C0) |
| BR-06 | Hard Filter H1–H9 là bắt buộc; không nới H5–H8 theo yêu cầu người dùng; Soft Ranking chỉ áp dụng cho kho đã đạt Hard Filter |
| BR-07 | Ma trận có phiên bản; lưu riêng kết quả kiểm tra tại lúc Requested và Accepted, không tính lại bản ghi lịch sử. |
| BR-08 | Host phản hồi Booking Requested trong T_response; quá hạn thì Expired |
| BR-09 | Khi Host chấp nhận, tái kiểm C0, H1–H9 và BR-04, giữ capacity nguyên tử trong T_hold. Quá hạn chưa Confirmed thì Expired, nhả chỗ và hoàn khoản thu theo ER-02. |
| BR-10 | Chỉ Accepted còn hạn mới Confirmed khi Contract Fully Executed và PSP xác nhận đủ cọc + kỳ đầu. Callback trễ không hồi sinh Booking đã Expired/Cancelled; khoản thu muộn phải hoàn. |
| BR-11 | Booking chỉ sang In Storage khi Check-in được hai bên xác nhận (Confirmed hoặc Confirmed with Reservation) |
| BR-12 | Mỗi Booking có tối đa một Handover Session Check-in và một Check-out, đều tổng hợp toàn bộ hàng. V1 không đổi capacity khi In Storage; chỉ gia hạn thời hạn qua Amendment hoặc chấm dứt |
| BR-13 | Contract được sinh từ mẫu và dữ liệu Booking; nội dung đã ký không sửa; thay đổi qua Amendment do hai bên ký |
| BR-14 | Ký thực hiện qua nhà cung cấp ký điện tử; hệ thống lưu PDF đã ký, mã băm, dấu vết ký |
| BR-15 | Hợp đồng mẫu xác định quan hệ là thuê quyền sử dụng không gian kho; không giao Host nghĩa vụ kiểm đếm, xuất nhập hoặc quản lý tồn kho thay Renter |
| BR-16 | Mọi khoản thu, giải ngân, hoàn tiền đi qua PSP; hệ thống chỉ gửi yêu cầu và ghi nhận kết quả; hệ thống không giữ tiền trong tài khoản của mình |
| BR-17 | Giải ngân tiền thuê chỉ sau Check-in đã xác nhận, kỳ đã bắt đầu, đã Paid, không có Discrepancy/Dispute chặn liên quan. Phí hủy trước Check-in là ngoại lệ ER-10. |
| BR-18 | Sau Check-out và hết T_claim, hoàn phần cọc không bị giữ. Incident không chặn tiền; Dispute hợp lệ giữ tối đa phần cọc còn khả dụng chưa giữ, chặn lệnh liên quan. Chỉ Completed khi toàn bộ nghĩa vụ tiền và tranh chấp đã kết thúc theo ER-08/09. |
| BR-19 | Kỳ quá hạn thanh toán chuyển Overdue; sau T_overdue Host được quyền yêu cầu chấm dứt theo hợp đồng; hệ thống không tự động chấm dứt |
| BR-20 | Hoa hồng của một kỳ = r × doanh thu thuê thực nhận của kỳ, trong đó doanh thu thuê thực nhận = tiền thuê đã thu của kỳ trừ tiền thuê đã hoàn cho Renter, chưa gồm thuế giá trị gia tăng. Tiền cọc, tiền bồi thường và khoản hoàn không phải doanh thu thuê. Phần tiền thuê Host giữ lại làm phí hủy là doanh thu thuê |
| BR-21 | Admin cấu hình r theo phiên bản; snapshot tại Accepted để hợp đồng và lịch tiền cố định trước khi ký. Host chịu phí, khấu trừ khi giải ngân. |
| BR-22 | Hoàn sau giải ngân phải ghi khoản thu hồi từ Host và hoàn/điều chỉnh phần hoa hồng tương ứng qua PSP. Không coi điều chỉnh là hoàn tất nếu chưa đối soát đủ; hoàn trước giải ngân thì không tính hoa hồng phần hoàn. |
| BR-23 | Accepted bị hủy: hoàn toàn bộ đã thu. Confirmed chưa Check-in và trước ngày bắt đầu: Renter hủy theo f1/f2/f3, Host hủy hoàn 100%; hoàn toàn bộ cọc. Sau ngày bắt đầu nhưng chưa Check-in: Support ghi nhận thỏa thuận hai bên (mặc định demo hoàn toàn bộ nếu cả hai đồng ý). In Storage không hủy: Terminated theo hợp đồng, hoàn các kỳ chưa bắt đầu, giữ cọc tới Check-out và T_claim. Mốc và tỷ lệ là giả định demo. |
| BR-24 | Mã QR gắn một Handover Session; dùng một lần; hết hạn sau T_qr; cấp lại mã tạo mã mới cho cùng phiên |
| BR-25 | Mỗi phiên có checklist, số lượng theo từng dòng hàng và ít nhất N_photo ảnh, metadata và mã băm. Hai bên xác nhận cùng phiên bản; sửa trước khi hoàn tất phải hủy xác nhận cũ. Bản đã xác nhận không sửa/xóa; bổ sung bằng chứng bằng bản ghi mới. |
| BR-26 | Xác nhận bàn giao và bằng chứng số chỉ ghi nhận sự kiện; không tự động chuyển giao trách nhiệm pháp lý hoặc miễn trừ trách nhiệm |
| BR-27 | Discrepancy phải được xử lý trước khi phát lệnh giải ngân liên quan; nội dung bảo lưu phải được ghi lại |
| BR-28 | Incident được ghi nhận từ Confirmed đến hết T_claim; Dispute có thể mở khi phát sinh sự cố trong thời gian đó, kể cả bàn giao. Ngoài hạn chỉ ghi nhận hỗ trợ, không tự giữ tiền. T_claim bắt đầu từ Check-out xác nhận. |
| BR-29 | Support tiếp nhận, phân công, ghi hạn phản hồi và hòa giải; Resolved chỉ khi hai bên chấp nhận hoặc có quyết định ngoài được ghi nhận. Escalated Externally chưa phải kết thúc tài chính; Closed chỉ khi rút hợp lệ và khoản giữ được giải tỏa. Không tự xử thắng/thua vì quá hạn. |
| BR-30 | Thông tin liên hệ trực tiếp của đối tác chỉ hiển thị sau khi Booking Confirmed |
| BR-31 | Review chỉ sau Booking Completed; mỗi bên một Review cho mỗi Booking |
| BR-32 | Mọi thay đổi trạng thái của Organization, Space Listing, Booking, Contract, Payment Schedule Item, Handover Session, Dispute Case được ghi Status Change Log (đối tượng, từ, sang, người hoặc hệ thống, thời điểm, lý do) |
| BR-33 | Snapshot điều khoản thương mại, r, mẫu và tham số Booking tại Accepted; cấu hình mới chỉ áp dụng giao dịch mới. Kiểm tra an toàn hiện hành tại lần chấp nhận/gia hạn, không sửa lịch sử; thay đổi hợp đồng qua Amendment. |
| BR-34 | Dữ liệu cá nhân (người đại diện, nhân sự kho) và ảnh được thu thập tối thiểu, phân quyền truy cập, lưu theo thời hạn cấu hình [GĐ] và xử lý theo pháp luật bảo vệ dữ liệu cá nhân [CXM về nghĩa vụ chi tiết] |

3.8 Trạng thái các đối tượng chính

Bảng 19. Trạng thái và điều kiện chuyển đổi

| Đối tượng | Trạng thái và chuyển đổi (điều kiện) |
| --- | --- |
| Organization | Pending Verification → Verified hoặc Rejected; Rejected → Pending Verification khi nộp lại; Verified ↔ Suspended do Admin. Đình chỉ chặn giao dịch mới, không xóa nghĩa vụ cũ. |
| Space Listing | Draft → Pending Review → Active hoặc Rejected; Rejected → Draft khi sửa. Active ↔ Paused; Active/Paused → Suspended do Admin hoặc hết hạn hồ sơ; Suspended → Active sau duyệt lại. Closed khi không còn Booking chiếm chỗ; sửa điều kiện thương mại/an toàn phải duyệt lại, giữ snapshot giao dịch cũ. |
| Booking | Requested → Accepted \| Rejected \| Expired \| Withdrawn; Accepted → Confirmed \| Expired \| Cancelled; Confirmed → In Storage \| Cancelled; In Storage → Checked-out \| Terminated; Terminated → Checked-out; Checked-out → Completed theo ER-08. Escalated Externally còn nghĩa vụ tiền thì giữ Checked-out. Cancelled/Expired là trạng thái giao dịch, không có nghĩa hoàn tiền đã thành công. |
| Contract | Draft → Awaiting Signatures → Fully Executed → Active khi Confirmed; Active → Expired \| Terminated. Trước Confirmed có thể Cancelled nếu Booking Cancelled/Expired (kể cả Fully Executed); giữ bản ký, không xóa. Amendment: Draft → Awaiting Signatures → Executed \| Rejected \| Expired. |
| Payment Schedule Item | Scheduled → Due → Paid \| Overdue; Overdue → Paid; Paid → Partially Refunded → Refunded hoặc Paid → Refunded; Scheduled/Due/Overdue → Cancelled khi nghĩa vụ hủy hợp lệ. Phản ánh số tiền thực tế, không dựa vào lệnh chưa xác nhận. |
| Payment Transaction | Pending → Succeeded \| Failed. Callback trùng không ghi lại hiệu ứng; trạng thái chưa biết giữ Pending và đối soát trước khi thử lại. Loại: thu, chi Host/phí nền tảng, hoàn, thu hồi/điều chỉnh; lệnh giữ theo Dispute được theo dõi riêng. |
| Handover Session | Issued → Opened → Pending Confirmation → Confirmed \| Confirmed with Reservation \| Discrepancy. Discrepancy → Pending Confirmation \| Rejected by Host (Check-in) \| Escalated. Issued → Expired → Issued; Rejected by Host/Escalated → Issued nếu hai bên thống nhất bàn giao lại cùng phiên. Hai trạng thái xác nhận là kết quả cuối. |
| Dispute Case | Opened → Under Review → Awaiting Response → Mediation → Resolved \| Escalated Externally; Escalated Externally → Resolved khi có căn cứ kết quả. Closed khi rút hợp lệ và giải tỏa tiền. Quá hạn không tự Closed. Incident: Opened → Closed hoặc liên kết Dispute; không giữ tiền. |
| Commission Record | Calculated → Settled khi chi thành công; Calculated → Voided nếu không còn doanh thu trước chi; Settled → Adjusted sau hoàn/thu hồi và đối soát thành công; có thể điều chỉnh nhiều lần, lưu lịch sử. |

3.9 Tham số nghiệp vụ

Các giá trị dưới đây là giả định thiết kế cho đồ án [GĐ], Admin cấu hình được, không phải dữ liệu thị trường hay quy định pháp luật.

Bảng 20. Tham số nghiệp vụ mặc định [GĐ]

| Mã | Ý nghĩa | Giá trị mặc định |
| --- | --- | --- |
| T_response | Thời hạn Host phản hồi Booking Requested | 48 giờ |
| T_hold | Thời hạn giữ capacity sau khi Host chấp nhận, chờ ký và thanh toán | 24 giờ |
| T_qr | Thời hạn hiệu lực của mã QR phiên bàn giao | 24 giờ |
| T_claim | Thời hạn mở Dispute sau Check-out xác nhận | 48 giờ |
| T_overdue | Thời gian từ khi quá hạn thanh toán đến khi thông báo quyền chấm dứt cho Host | 3 ngày |
| N_photo | Số ảnh tối thiểu cho mỗi Handover Session | 3 ảnh |
| r | Tỷ lệ hoa hồng mặc định, một tỷ lệ duy nhất | 10% (giả định để mô phỏng) |
| T_c1, T_c2 | Mốc thời gian hủy so với ngày bắt đầu thuê | 7 ngày; 3 ngày |
| f1, f2, f3 | Tỷ lệ tiền thuê kỳ đầu Host giữ lại khi Renter hủy theo từng mốc | 0%; 20%; 50% |
| Mức cọc | Do Host cấu hình theo tin đăng | Mặc định bằng tiền thuê kỳ đầu; giá trị cố định tại Accepted. |
| Kỳ thanh toán | Độ dài kỳ thuê; giá theo ngày, kỳ cuối tính số ngày thực tế | 30 ngày; kỳ cuối tính theo số ngày còn lại |
| Đơn vị capacity | Đơn vị diện tích của tin đăng | m² |
| N_review | Số đánh giá hợp lệ tối thiểu để tính uy tín | 3 |
| T_dispute | Hạn phản hồi kể từ khi Support gửi yêu cầu | 48 giờ; quá hạn nhắc/chuyển ngoài |
| Giá thuê | VND/m²/ngày; tiền kỳ = đơn giá × m² × số ngày; làm tròn VND | Do Host khai báo; cọc mặc định bằng kỳ đầu |

Phần 4. Stakeholder và System Scope

4.1 Stakeholder Register

Stakeholder là bên có lợi ích liên quan; System User là người tương tác trực tiếp với hệ thống. Ranh giới mô hình là phần mềm WARESHARE, không phải tổ chức vận hành nền tảng: cả nhân sự nội bộ và đối tác có trao đổi dữ liệu đều nằm ngoài ranh giới phần mềm. Bảng 21 xác định đối tượng tương tác của V1.

Bảng 21. Stakeholder Register

| Mã | Bên liên quan | Phân loại | System User | Vai trò và trách nhiệm | Đối tượng mô hình hóa V1 |
| --- | --- | --- | --- | --- | --- |
| S01 | Host (tổ chức) | Ngoài; human | Có | Đăng tin, phản hồi yêu cầu, ký hợp đồng, bàn giao, nhận tiền thuê | Actor UML; External Entity DFD |
| S02 | Nhân sự kho của Host | Ngoài; human | Có (thuộc Host) | Quét mã phiên, ghi nhận và xác nhận bàn giao tại kho | Actor UML; External Entity DFD |
| S03 | Renter (tổ chức) | Ngoài; human | Có | Tìm kho, đặt chỗ, ký, thanh toán, bàn giao, khiếu nại, đánh giá | Actor UML; External Entity DFD |
| S04 | Người giao nhận hàng của Renter | Ngoài; human | Không | Giao hoặc nhận hàng; xuất trình mã phiên; được ghi danh trong phiên | Không phải Actor V1 |
| S05 | Platform Administrator | Nội bộ; human | Có | Duyệt tổ chức và tin đăng; cấu hình quy tắc, danh mục, tham số | Actor UML; External Entity DFD |
| S06 | Customer Support | Nội bộ; human | Có | Xử lý Incident và Dispute; thu bằng chứng; hỗ trợ hòa giải | Actor UML; External Entity DFD |
| S07 | Finance / Platform Operations | Nội bộ; human | Có | Đối soát với PSP; xử lý ngoại lệ giải ngân; báo cáo hoa hồng | Actor UML; External Entity DFD |
| S08 | Payment Service Provider / ngân hàng | Ngoài; External System | Không | Thu, chi, hoàn tiền theo yêu cầu; báo kết quả giao dịch | Actor hệ thống ngoài; External Entity DFD (mô phỏng) |
| S09 | E-signature Provider | Ngoài; External System | Không | Thực hiện ký điện tử; trả trạng thái và bằng chứng ký | Actor hệ thống ngoài; External Entity DFD (mô phỏng) |
| S10 | Insurance Provider (tùy chọn) | Ngoài; tổ chức | Không | Phát hành bảo hiểm và bồi thường theo hợp đồng bảo hiểm | Stakeholder; không có interface V1 |
| S11 | Cổng thông báo (email, SMS) | Ngoài; External System | Không | Gửi thông báo, trả trạng thái gửi | Actor hệ thống ngoài; External Entity DFD (mô phỏng) |
| S12 | Dịch vụ bản đồ (tùy chọn) | Ngoài; External System | Không | Chuyển địa chỉ thành tọa độ | Stakeholder; không có interface V1 |
| S13 | Cơ quan quản lý nhà nước | Ngoài | Không | Đặt khuôn khổ pháp lý cho thương mại điện tử, thanh toán, bảo hiểm, PCCC, dữ liệu cá nhân | Stakeholder, không phải actor |
| S14 | Trọng tài, tòa án | Ngoài | Không | Giải quyết tranh chấp khi hai bên không thỏa thuận | Ngoài phạm vi |
| S15 | Chủ sở hữu nền tảng | Nội bộ | Không (qua Admin) | Quyết định chính sách vận hành và mô hình doanh thu | Stakeholder |

4.2 In-Scope

Quản lý tổ chức và người dùng, xác minh tổ chức (P01).

Quản lý Warehouse, Space Listing, khả dụng theo thời gian, chính sách nhóm hàng và tài liệu an toàn (P02).

Kiểm tra khai báo hàng, Hard Filter, Soft Ranking có giải thích (P03).

Booking Requested đến Completed, giữ capacity, phản hồi của Host (P04).

Hợp đồng điện tử từ mẫu, Amendment, lưu PDF, mã băm, dấu vết ký; ký qua nhà cung cấp ngoài (P05, P08).

Payment Schedule, yêu cầu thu, ghi nhận kết quả PSP, quy tắc giải ngân, hoàn tiền, hoàn cọc, đối soát (P06, P10).

Handover Session Check-in và Check-out, QR, checklist, ảnh, xác nhận hai bên, Discrepancy (P07, P09).

Incident, Dispute, theo dõi hạn xử lý, hòa giải, chuyển ra cơ chế bên ngoài (P11).

Hoa hồng và Commission Record (P10).

Đánh giá, uy tín, thông báo, quản trị cấu hình, nhật ký, báo cáo (P12–P14).

4.3 Out-of-Scope

WMS: vị trí kệ, slotting, tồn kho theo vị trí hoặc lô, điều phối xe nâng và nhân công, picking, packing.

Quản lý nhiều đợt nhập hoặc xuất, rút hàng một phần; thay đổi capacity khi đang lưu kho.

Hàng nguy hiểm, hàng cấm, hàng hạn chế kinh doanh, hàng cần điều kiện hoặc giấy phép bảo quản chuyên biệt.

AI hoặc Computer Vision kiểm tra ngoại quan, tự nghiệm thu; Blockchain; IoT cảm biến.

Giữ tiền và xử lý giao dịch thanh toán; mật mã và dịch vụ chứng thực chữ ký (thuộc đối tác).

Thẩm định, phát hành, bồi thường bảo hiểm; môi giới bảo hiểm.

Phán quyết tranh chấp; thi hành quyết định.

Kiểm tra hiện trường kho; chứng nhận an toàn hoặc chất lượng thay cơ quan có thẩm quyền.

Vận tải, giao hàng chặng cuối, khai báo hải quan, tra cứu hoặc phân loại HS Code.

Kế toán, kê khai thuế, xuất hóa đơn điện tử.

Lưu yêu cầu tìm kho để thông báo sau; WMS-lite; Subscription; chức năng bổ trợ không trực tiếp phục vụ giao dịch.

4.4 Mức quản lý kho

Bảng 22. Ranh giới quản lý kho

| Hệ thống quản lý | Hệ thống không quản lý |
| --- | --- |
| Capacity theo thời gian của tin đăng | Vị trí cụ thể của hàng trong kho |
| Booking và dòng hàng khai báo (nhóm hàng, bao bì, số lượng, khối lượng, giá trị khai báo) | Tồn kho theo lô, hạn dùng, vị trí; kiểm kê chu kỳ |
| Số lượng ghi nhận khi Check-in và Check-out theo dòng hàng, để phát hiện chênh lệch | Hoạt động bên trong kho: nhập kệ, picking, điều phối nhân công, thiết bị |
| Bản ghi bàn giao và bằng chứng của hai phiên | Nhiều đợt nhập, xuất trong thời gian lưu kho |

Quy tắc chặn trôi phạm vi: chức năng nào đòi hỏi biết hàng nằm ở đâu hoặc di chuyển thế nào trong kho thì thuộc ngoài phạm vi.

4.5 External Integrations

Bảng 23. Dịch vụ bên ngoài và cách thực hiện trong đồ án

| Dịch vụ | Hệ thống gửi | Hệ thống nhận | Trong đồ án |
| --- | --- | --- | --- |
| PSP / ngân hàng | Yêu cầu thu, chi, hoàn, giữ, giải tỏa giữ, thu hồi/điều chỉnh | Kết quả giao dịch/lệnh giữ, mã tham chiếu, số tiền và trạng thái | Mô phỏng; không giữ tiền thật |
| E-signature Provider | Tài liệu hợp đồng, danh tính người ký | Trạng thái ký, tài liệu đã ký, bằng chứng ký | Mô phỏng quy trình ký |
| Insurance Provider (tùy chọn) | Không gửi | Không nhận trực tiếp | Nhập thủ công; không tích hợp |
| Cổng email, SMS | Nội dung và người nhận | Trạng thái gửi | Mô phỏng |
| Dịch vụ bản đồ (tùy chọn) | Không gửi | Không nhận trực tiếp | Host nhập tọa độ trực tiếp |

4.6 Assumptions và Constraints

Bảng 24. Giả định và ràng buộc

| Mã | Nội dung |
| --- | --- |
| A1 | Host khai báo trung thực; Admin chỉ kiểm tra tài liệu, không kiểm tra hiện trường [GĐ] |
| A2 | Hợp đồng mẫu do nhóm soạn dựa trên khung pháp luật; cần luật sư rà soát trước khi áp dụng thực tế [CXM] |
| A3 | Thanh toán bằng VND qua PSP hoặc ngân hàng đối tác; việc giữ tiền có điều kiện phụ thuộc dịch vụ thực tế của đối tác [CXM] |
| A4 | Chỉ doanh nghiệp (B2B) tham gia; không có người tiêu dùng cá nhân [GĐ] |
| A5 | Tham số nghiệp vụ ở §3.9 là giả định thiết kế, Admin cấu hình [GĐ] |
| A6 | Một tin đăng dùng một đơn vị capacity (m²); khoảng cách tính theo đường chim bay [GĐ] |
| A7 | Hóa đơn điện tử và nghĩa vụ thuế do các bên tự thực hiện; quy định hiện hành chưa được đối chiếu [CXM] |
| R1 | Dữ liệu cá nhân của người đại diện, nhân sự kho và ảnh bằng chứng chịu Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP, hiệu lực 1/1/2026 [ĐXM]; nghĩa vụ chi tiết cần xác minh [CXM] |
| R2 | Hệ thống không xác minh hàng thực tế; chỉ kiểm tra dữ liệu khai báo và tài liệu |
| R3 | Các External System được mô phỏng trong đồ án |
| R4 | Luật Thương mại điện tử số 122/2025/QH15 (hiệu lực 1/7/2026) định nghĩa nền tảng thương mại điện tử trung gian là nền tảng cho phép tổ chức, cá nhân khác đăng ký tài khoản để giới thiệu, bán hàng hóa hoặc cung ứng dịch vụ trên chính nền tảng [ĐXM]. Việc nền tảng này thuộc phạm vi áp dụng và thủ tục đăng ký, thông báo đi kèm cần xác minh [CXM]; hệ thống giả định thực hiện xác minh danh tính tổ chức ở P01 |

Phần 5. Business Model

5.1 Nguồn doanh thu

Nguồn doanh thu duy nhất trong lõi hệ thống là phí hoa hồng trên giao dịch thành công (Commission on Transaction). Hệ thống không dùng Subscription và không có nguồn doanh thu thứ hai áp lên cùng một giao dịch.

5.2 Quy tắc thu phí

Bảng 25. Quy tắc hoa hồng

| Nội dung | Quy tắc |
| --- | --- |
| Tỷ lệ | Một tỷ lệ r thống nhất, Admin cấu hình theo phiên bản có ngày hiệu lực (BR-21). Giá trị mặc định 10% là giả định để mô phỏng [GĐ], không phải số liệu thị trường |
| Cơ sở tính | Doanh thu thuê thực nhận của từng kỳ = tiền thuê đã thu của kỳ trừ tiền thuê đã hoàn cho Renter, chưa gồm thuế giá trị gia tăng (BR-20). Không tính trên tiền cọc, tiền bồi thường và khoản hoàn |
| Bên chịu phí | Host; hoa hồng được khấu trừ khi phát lệnh giải ngân. Renter trả đúng giá niêm yết |
| Thời điểm ghi nhận | Calculated khi phát lệnh; Settled khi PSP chi thành công và đối soát. Phí hủy trước Check-in là trường hợp riêng ER-10. |
| Phiên bản áp dụng | Snapshot r tại Accepted, ghi trong hợp đồng trước khi ký, giữ suốt Booking. |

Host chịu phí để tạo một luồng phí duy nhất, minh bạch với Renter. Hạn chế cần thừa nhận: Host có thể tăng giá niêm yết để bù phí hoặc rời nền tảng.

5.3 Hủy và hoàn tiền

Bảng 26. Hủy, hoàn tiền và điều chỉnh hoa hồng

| Tình huống | Tiền thuê | Cọc | Hoa hồng |
| --- | --- | --- | --- |
| Renter rút trước khi Host phản hồi | Chưa thu | – | Không phát sinh |
| Hết T_hold khi chưa ký đủ hoặc chưa thanh toán | Hoàn 100% khoản đã thu nếu có | Hoàn | Không phát sinh |
| Renter hủy sau Confirmed, trước ngày bắt đầu | Host giữ lại f × tiền thuê kỳ đầu theo mốc (BR-23); hoàn phần còn lại | Hoàn toàn bộ | r × phần tiền thuê Host giữ lại |
| Host hủy sau Confirmed, trước Check-in theo BR-23 | Hoàn 100% | Hoàn toàn bộ | Không phát sinh; Host bị ghi nhận vào chỉ số uy tín |
| Chấm dứt sớm khi đang lưu kho (Terminated) | Theo hợp đồng; các kỳ chưa bắt đầu được hoàn; kỳ đang diễn ra xử lý theo thỏa thuận, không tự tính bồi thường. | Giữ đến hết T_claim sau Check-out | Theo các kỳ đã giải ngân |
| Hoàn một phần sau khi đã giải ngân (kết luận tranh chấp) | Hoàn theo kết luận | Theo kết luận | Adjusted sau khi hoàn, thu hồi và đối soát thành công |
| Bồi thường thiệt hại hàng hóa | Không phải doanh thu thuê | Khấu trừ theo kết luận | Không tính |

Tỷ lệ f là giả định mô phỏng chính sách hủy trước khi sử dụng kho; không khẳng định là mức phạt hợp pháp. Không tự tính bồi thường hoặc áp dụng giới hạn pháp lý khi chưa xác định bản chất khoản tiền. Hợp đồng thật, mức giữ lại và điều kiện chấm dứt cần được thẩm định pháp lý trước vận hành.

5.4 Ví dụ minh họa

Số liệu giả định, không phải dữ liệu thị trường: Booking 2 kỳ 30 ngày, mỗi kỳ 20.000.000 đồng (giá thuê quy đổi), cọc 20.000.000 đồng, r = 10%; ví dụ đơn giản bỏ qua thuế. Mốc hủy theo bảng tham số.

Bảng 27. Ví dụ minh họa hoa hồng và hoàn tiền (đơn vị: đồng)

| Tình huống | Kết quả |
| --- | --- |
| A. Giao dịch hoàn tất bình thường | Kỳ 1: hoa hồng 2.000.000; Host nhận 18.000.000. Kỳ 2: tương tự. Sau Check-out không có Dispute chặn và hết T_claim: hoàn cọc 20.000.000 cho Renter |
| B. Renter hủy sau Confirmed, còn 5 ngày trước ngày bắt đầu (f2 = 20%) | Host giữ lại 4.000.000; Renter được hoàn 16.000.000 tiền thuê và 20.000.000 cọc; hoa hồng 400.000; Host nhận 3.600.000 |
| C. Hoàn 5.000.000 tiền thuê kỳ 1 sau khi đã giải ngân theo kết luận tranh chấp | Doanh thu còn 15.000.000; hoa hồng còn 1.500.000; PSP mô phỏng thu hồi 4.500.000 từ Host và 500.000 phí nền tảng để hoàn 5.000.000; Adjusted sau đối soát. |

5.5 Platform Leakage và cơ chế giữ chân

Host và Renter có thể thỏa thuận trực tiếp sau lần giao dịch đầu. Hệ thống không bán thông tin liên hệ mà cung cấp giá trị vận hành và bảo vệ rủi ro để việc tiếp tục giao dịch trên nền tảng có lợi hơn.

Bảng 28. Cơ chế giữ chân người dùng

| Cơ chế | Giá trị cho Host | Giá trị cho Renter | Quy trình |
| --- | --- | --- | --- |
| Thanh toán và cọc qua PSP | Nhận tiền đúng hạn theo quy tắc đã ký | Cọc được quản lý theo quy tắc đã ký | P06, P10 |
| Hợp đồng và bàn giao số hóa | Hồ sơ chuẩn khi có tranh chấp | Bằng chứng nhập và xuất | P05, P07, P09 |
| Hỗ trợ tranh chấp | Có bên trung gian trước khi ra cơ chế bên ngoài | Như Host | P11 |
| Tìm kho thay thế qua ghép nối | Có thêm nhu cầu khi khách cũ không thuê tiếp | Có kho thay thế đạt Hard Filter khi nguồn hiện tại không đáp ứng | P03 |
| Uy tín tích lũy | Xếp hạng cao hơn khi có lịch sử tốt | Chọn Host có lịch sử đáng tin | P12 |
| Sao kê và đối soát theo kỳ | Giảm đối soát thủ công | Như Host | P10 |
| Ẩn liên hệ trực tiếp đến khi Booking Confirmed (BR-30) | – | – | P04 |

Giới hạn cần thừa nhận. Hệ thống không ngăn hoàn toàn giao dịch ngoài nền tảng; điều khoản cấm giao dịch ngoài nền tảng có thể khó thực thi; cặp giao dịch lớn và lặp lại có thể rời đi. Rò rỉ không đo trực tiếp được; có thể theo dõi gián tiếp qua tỷ lệ cặp (Host, Renter) tiếp tục đặt qua nền tảng và khoảng thời gian giữa các lần đặt.

Phần 6. Cơ sở cho các giai đoạn phân tích và thiết kế

Phần này là nền tảng phân tích, chưa phải bộ FR/NFR hoặc sơ đồ cuối. ID P/BR/ER/E được giữ ổn định. Các bảng ứng viên được kiểm tra lại khi thiết kế; không ánh xạ cơ học mỗi Data Store thành một bảng SQL hoặc mỗi FR thành một Use Case độc lập.

6.1 Business Process Mapping

Bảng 29. Liên kết quy trình với nhóm chức năng, dữ liệu, quy tắc và mô hình

| Quy trình | Nhóm chức năng | Đối tượng dữ liệu chính | Quy tắc và trạng thái liên quan | Mô hình khai thác |
| --- | --- | --- | --- | --- |
| P01 | A | Organization, User, Organization Document, Membership | BR-01; Organization | UC, Activity; ERD |
| P02 | B | Warehouse, Warehouse Document, Space Listing, Listing Availability, Listing Cargo Policy | BR-02, BR-03; Space Listing | UC, Activity; ERD |
| P03 | C | Cargo Group, Compatibility Rule, Space Listing, Review (chỉ số uy tín) | BR-05, BR-06, BR-07 | DFD, Activity; dữ liệu tham chiếu |
| P04 | D | Booking, Cargo Declaration Line, Match Check Result, Capacity Reservation | BR-03, BR-04, BR-08, BR-09; Booking | DFD, UC, Activity; ERD |
| P05 | E | Contract, Signature Event, Insurance Reference | BR-13, BR-14, BR-15; Contract | DFD (E-signature Provider), Activity; ERD |
| P06 | F | Payment Schedule Item, Payment Transaction | BR-10, BR-16, BR-19; Payment Schedule Item | DFD (PSP), Activity; ERD |
| P07 | G | Handover Session, Handover Line, Handover Confirmation, Evidence | BR-11, BR-12, BR-24, BR-25, BR-26, BR-27; Handover Session | UC, Activity; ERD |
| P08 | H | Contract Amendment, Capacity Reservation, Payment Schedule Item, Payment Transaction | BR-12, BR-23; Booking, Contract | UC, Activity; ERD |
| P09 | G | Handover Session, Handover Line, Handover Confirmation, Evidence | BR-12, BR-24 đến BR-28 | UC, Activity; ERD |
| P10 | F, J | Payment Transaction, Commission Record | BR-17, BR-18, BR-20 đến BR-22; Commission Record | DFD (PSP), Activity; ERD |
| P11 | I | Incident, Dispute Case, Dispute Hold, Dispute Message, Evidence | BR-27 đến BR-29; Dispute Case | UC, Activity; ERD |
| P12 | K | Review | BR-31 | UC; ERD |
| P13 | L | Notification | – | DFD (cổng thông báo) |
| P14 | L | System Parameter, Status Change Log, Cargo Group, Compatibility Rule | BR-21, BR-32, BR-33 | UC, DFD; ERD |

6.2 Các nhóm chức năng tiềm năng

Bảng nêu hướng khai thác, chưa phải danh sách FR chính thức. Mỗi nhóm bắt nguồn từ quy trình ở §3.2.

Bảng 30. Nhóm chức năng nghiệp vụ

| Nhóm | Tên nhóm | Các chức năng có thể khai thác |
| --- | --- | --- |
| A | Tài khoản và xác minh | Đăng ký tổ chức, đăng nhập, phân quyền theo vai trò, quản lý người dùng thuộc tổ chức, tải và quản lý giấy tờ, duyệt, đình chỉ |
| B | Kho và tin đăng | Tạo và sửa Warehouse, Space Listing; khai báo điều kiện, chính sách nhóm hàng, khả dụng; tạm dừng, đóng; duyệt tin; cảnh báo tài liệu hết hạn |
| C | Ghép nối | Nhập yêu cầu, kiểm tra khai báo hàng, lọc Hard Filter, xếp hạng, giải thích, gợi ý khi không có kết quả; cấu hình ma trận và trọng số |
| D | Đặt chỗ | Gửi yêu cầu, khai báo hàng, phản hồi của Host, giữ capacity, hết hạn, rút yêu cầu, lịch sử Booking |
| E | Hợp đồng | Quản lý mẫu, sinh hợp đồng, gửi ký, theo dõi ký, lưu và tra cứu PDF, Amendment |
| F | Thanh toán | Lịch thanh toán, yêu cầu thu, ghi nhận kết quả, nhắc hạn, giải ngân theo quy tắc, hoàn tiền, khoản giữ theo tranh chấp, đối soát |
| G | Bàn giao và bằng chứng | Đề nghị bàn giao, tạo phiên và QR, xác thực mã, checklist, tải ảnh, xác nhận hai bên, xử lý Discrepancy, đối chiếu Check-in và Check-out |
| H | Gia hạn và hủy | Đề xuất gia hạn, phản hồi, ký phụ lục, tính phí hủy, chấm dứt sớm |
| I | Sự cố và tranh chấp | Tạo Incident hoặc Dispute, đính kèm bằng chứng, phản hồi, hòa giải, kết luận, chuyển ra ngoài, theo dõi hạn |
| J | Hoa hồng và tài chính nền tảng | Tính hoa hồng, điều chỉnh, sao kê theo kỳ, báo cáo |
| K | Đánh giá và uy tín | Đánh giá hai chiều, tính chỉ số uy tín, gỡ đánh giá vi phạm |
| L | Thông báo, báo cáo, quản trị | Thông báo, nhật ký trạng thái và kiểm toán, cấu hình tham số theo phiên bản, báo cáo vận hành |

NFR cần đo được: điều kiện đo, ngưỡng, phương pháp kiểm thử; nhóm chốt ở bộ FR/NFR. Trọng tâm: phân quyền theo tổ chức, chống vượt capacity, toàn vẹn tiền và callback trùng, nhật ký, hiệu năng tìm kiếm, lưu bằng chứng, phục hồi khi đối tác lỗi, giao diện điện thoại. Không tuyên bố chứng nhận ISO.

6.3 Thực thể dữ liệu ứng viên

Danh sách là ứng viên nghiệp vụ, không phải ERD đã chốt. “Lõi” là đối tượng có nghiệp vụ sinh ra trực tiếp; “Cân nhắc” là đối tượng có thể gộp, tách hoặc để dạng thuộc tính; việc gộp, tách và xác định cardinality thực hiện ở giai đoạn ERD.

Bảng 31. Thực thể dữ liệu ứng viên

| # | Ứng viên | Lý do tồn tại | Quy trình nguồn | Mức |
| --- | --- | --- | --- | --- |
| 1 | Organization | Chủ thể pháp lý, có thể giữ cả hai vai trò Host và Renter | P01 | Lõi |
| 2 | User | Tài khoản người dùng; thành viên doanh nghiệp hoặc nhân sự nền tảng; vai trò và quyền theo tổ chức. | P01 | Lõi |
| 3 | Warehouse | Địa điểm vật lý của Host | P02 | Lõi |
| 4 | Warehouse Document | Tài liệu an toàn, chứng nhận và hạn hiệu lực, phục vụ H8 | P02 | Lõi |
| 5 | Space Listing | Phần không gian chào thuê: capacity, điều kiện, giá, mức cọc | P02 | Lõi |
| 6 | Listing Availability | Khoảng khả dụng theo thời gian; có thể gộp vào Space Listing nếu chỉ một khoảng | P02 | Cân nhắc |
| 7 | Cargo Group | Danh mục nhóm hàng G1–G4 | P03, P14 | Lõi (tham chiếu) |
| 8 | Compatibility Rule | Cặp nhóm hàng và mức tương thích, có phiên bản | P03, P14 | Lõi (tham chiếu) |
| 9 | Listing Cargo Policy | Nhóm hàng nhận, không nhận, đang lưu gần của một tin đăng | P02, P03 | Lõi |
| 10 | Booking | Giao dịch thuê từ yêu cầu đến Completed, một thực thể có trạng thái | P04–P10 | Lõi |
| 11 | Cargo Declaration Line | Dòng hàng khai báo của Booking | P04 | Lõi |
| 12 | Match Check Result | Kết quả C0/H1–H9, đầu vào và phiên bản ma trận ở Requested/Accepted. | P04 | Cân nhắc |
| 13 | Contract | Hợp đồng chính sinh khi Accepted; PDF, mã băm, snapshot điều khoản và trạng thái. | P05 | Lõi |
| 14 | Contract Amendment | Phụ lục khi gia hạn hoặc thay đổi | P08 | Cân nhắc |
| 15 | Signature Event | Sự kiện ký của từng bên, dấu vết ký | P05 | Lõi |
| 16 | Payment Schedule Item | Kỳ thanh toán theo hợp đồng (cọc, kỳ thuê) | P05, P06 | Lõi |
| 17 | Payment Transaction | Thu, chi, hoàn, thu hồi/điều chỉnh qua PSP; mã nghiệp vụ duy nhất và tham chiếu PSP. | P06, P10 | Lõi |
| 18 | Commission Record | Hoa hồng của từng kỳ, phiên bản r, trạng thái | P10 | Lõi |
| 19 | Handover Session | Phiên Check-in hoặc Check-out của Booking, mã QR, trạng thái | P07, P09 | Lõi |
| 20 | Handover Line | Số lượng và tình trạng xác nhận theo dòng hàng khai báo | P07, P09 | Lõi |
| 21 | Evidence | Tệp bằng chứng (ảnh), mã băm, metadata | P07, P09, P11 | Lõi |
| 22 | Dispute Case | Khiếu nại, giá trị khiếu nại, khoản giữ, hạn xử lý, kết quả | P11 | Lõi |
| 23 | Dispute Message | Phản hồi và trao đổi trong Dispute | P11 | Cân nhắc |
| 24 | Review | Đánh giá hai chiều sau Completed, nguồn của chỉ số uy tín | P12 | Cân nhắc |
| 25 | Insurance Reference | Thông tin chứng nhận bảo hiểm do bên ngoài cấp | P05 | Tùy chọn |
| 26 | Status Change Log | Lịch sử trạng thái phục vụ đối soát và tranh chấp | P14, mọi quy trình | Lõi |
| 27 | Notification | Thông báo đã gửi và trạng thái gửi | P13 | Cân nhắc |
| 28 | System Parameter | Tham số, tỷ lệ, trọng số và mẫu hợp đồng có phiên bản; snapshot giao dịch. | P14 | Cân nhắc |
| 29 | Incident | Ghi nhận sự cố, không giữ tiền; có thể liên kết Dispute | P11 | Lõi |
| 30 | Capacity Reservation | Khoảng thời gian và diện tích giữ cho Booking/gia hạn, hạn giữ | P04, P08 | Lõi |
| 31 | Handover Confirmation | Xác nhận của từng bên, phiên bản bản ghi, thời điểm | P07, P09 | Lõi |
| 32 | Dispute Hold | Giá trị giữ, căn cứ, trạng thái giải tỏa; không vượt cọc còn khả dụng | P11, P10 | Lõi |
| 33 | Organization Document / Membership | Hồ sơ xác minh và phân quyền thành viên; nhân sự nền tảng không thuộc Host/Renter | P01, P14 | Lõi |

6.4 Quan hệ nghiệp vụ sơ bộ

Bảng 32. Quan hệ nghiệp vụ sơ bộ

| Quan hệ | Mô tả nghiệp vụ |
| --- | --- |
| Organization – User | Organization có nhiều thành viên; User là tài khoản, quyền gắn tổ chức. Nhân sự nền tảng có quyền nội bộ, không bắt buộc thuộc Organization doanh nghiệp. |
| Organization – Warehouse – Space Listing | Host quản lý nhiều Warehouse; mỗi Warehouse có nhiều Space Listing và nhiều Warehouse Document |
| Space Listing – Booking | Một tin đăng có thể có nhiều Booking, ở các khoảng thời gian khác nhau hoặc đồng thời nếu capacity còn đủ (BR-03) |
| Organization (Renter) – Booking | Một tổ chức có thể là Renter của nhiều Booking; không đặt vào tin đăng của chính mình |
| Booking – Cargo Declaration Line | Mỗi Booking có ít nhất một dòng hàng khai báo, mỗi dòng thuộc một nhóm hàng |
| Booking – Contract – Signature Event | Requested có thể chưa có Contract; từ Accepted có một hợp đồng chính, có thể có nhiều Amendment và sự kiện ký. |
| Booking – Payment Schedule Item – Payment Transaction | Requested chưa có lịch; từ Accepted có lịch cọc và kỳ thuê; mỗi khoản có thể chưa có hoặc có nhiều Payment Transaction. |
| Payment Schedule Item – Commission Record | Hoa hồng gắn với kỳ thuê được giải ngân |
| Booking – Handover Session – Handover Line – Evidence | Tối đa một phiên mỗi loại; phiên có nhiều dòng, ảnh và xác nhận theo phiên bản. Mỗi Handover Line tham chiếu một Cargo Declaration Line của cùng Booking. |
| Booking – Dispute Case – Evidence | Một Booking có thể có nhiều Dispute; mỗi Dispute có bằng chứng và trao đổi |
| Booking – Review | Mỗi bên có tối đa một Review cho mỗi Booking Completed |
| Status Change Log | Tham chiếu các đối tượng có trạng thái |
| Booking – Incident – Dispute Hold | Booking có thể có nhiều Incident/Dispute; Incident có thể liên kết Dispute. Dispute có thể có khoản giữ và lịch sử giải tỏa. |
| Booking – Capacity Reservation | Booking có thể có nhiều bản ghi giữ chỗ (ban đầu, gia hạn); ràng buộc chống vượt capacity theo thời gian. |

6.5 Tình huống ngoại lệ

Bảng 33. Danh mục ngoại lệ

| ID | Tình huống | Hướng xử lý |
| --- | --- | --- |
| E-01 | Hồ sơ tổ chức hoặc tài liệu kho thiếu, sai hoặc hết hạn | Trả lại yêu cầu bổ sung; từ chối; Space Listing chuyển Suspended nếu tài liệu hết hạn |
| E-02 | Tổ chức hoặc tin đăng bị đình chỉ khi đã có Booking đang chạy | Booking đang chạy giữ nguyên; Admin liên hệ Host; không nhận Booking mới |
| E-03 | Không có kho đạt Hard Filter | Hiển thị mã loại phổ biến; gợi ý nới tiêu chí không liên quan an toàn |
| E-04 | Hai yêu cầu cạnh tranh phần capacity cuối | Kiểm tra và giữ capacity trong cùng giao dịch; yêu cầu cạnh tranh không đủ chỗ bị từ chối, không overbooking. |
| E-05 | Host không phản hồi trong T_response | Booking Expired; thông báo Renter |
| E-06 | Hết T_hold khi chưa ký đủ hoặc chưa thanh toán | Booking Expired; nhả capacity; hoàn khoản đã thu (ER-02) |
| E-07 | Nhà cung cấp ký lỗi hoặc một bên từ chối ký | Thử lại; nếu từ chối hoặc hết hạn thì Booking Expired hoặc Cancelled |
| E-08 | Thanh toán thất bại, trễ, trùng hoặc PSP không phản hồi | Callback trùng bỏ qua hiệu ứng; chưa rõ kết quả giữ Pending và đối soát, chỉ thử lại khi biết lệnh cũ thất bại; thu muộn sau Expired/Cancelled phải hoàn. |
| E-09 | Mã phiên hết hạn hoặc không khớp Booking | Từ chối quét; cấp lại mã cho cùng phiên |
| E-10 | Một bên vắng mặt khi bàn giao | Phiên không hoàn tất; đặt lại khung giờ |
| E-11 | Discrepancy về số lượng, tình trạng hoặc khai sai nhóm hàng | Xử lý theo §3.5; chặn lệnh giải ngân liên quan |
| E-12 | Host từ chối nhận hàng khi Check-in | Mở Dispute; giữ tiền; kết quả theo hợp đồng hoặc thỏa thuận |
| E-13 | Renter hủy muộn | Áp dụng BR-23; hoàn tiền và điều chỉnh hoa hồng |
| E-14 | Host hủy sau Confirmed | Trước Check-in áp dụng BR-23; khi đang lưu kho áp dụng Terminated, không hủy trực tiếp. |
| E-15 | Gia hạn nhưng capacity đã có Booking khác | Từ chối gia hạn; Booking giữ thời hạn cũ |
| E-16 | Renter không lấy hàng khi hết hạn hợp đồng | Không tự giải phóng diện tích; chặn vùng đang chiếm, cảnh báo xung đột Booking kế tiếp; Support hỗ trợ thỏa thuận đổi lịch/hủy/hoàn theo hợp đồng. |
| E-17 | Mất mát hoặc hư hỏng phát hiện trong T_claim; khiếu nại ngoài T_claim | Incident ghi nhận không chặn tiền; Dispute hợp lệ theo BR-28/ER-09; ngoài hạn chỉ hỗ trợ. |
| E-18 | Bất khả kháng (thiên tai, hỏa hoạn) | Ghi Incident; nếu cần chặn tiền, mở Dispute hợp lệ; không tự quyết trách nhiệm. |
| E-19 | Lệnh chi hoặc hoàn của PSP thất bại; sai lệch đối soát | Finance xử lý; Payment Transaction mới; ghi nhận chênh lệch |
| E-20 | Nghi ngờ bằng chứng không hợp lệ (ảnh cũ, ảnh không thuộc phiên) | Support kiểm tra metadata và yêu cầu bổ sung |
| E-21 | Hai bên giao dịch ngoài nền tảng | Không phát hiện trực tiếp; theo dõi gián tiếp (§5.5) |
| E-22 | Hai bên không đạt thỏa thuận trong Dispute | Dispute Escalated Externally; thực hiện lệnh tiền theo quyết định nhận được |
| E-23 | Một bên không phản hồi Dispute trong hạn | Nhắc phản hồi; Support chuyển ngoài nếu không đạt thỏa thuận, không tự đóng hoặc tự giải tỏa khoản giữ. |
| E-24 | Đánh giá vi phạm quy định | Admin gỡ đánh giá; cập nhật chỉ số uy tín |
| E-25 | Gửi thông báo thất bại | Ghi trạng thái, thử lại; không chặn nghiệp vụ |

6.6 Luồng thông tin giữa các bên

Bảng 34. Luồng thông tin chính

| Từ | Đến | Thông tin |
| --- | --- | --- |
| Host | Hệ thống | Hồ sơ tổ chức, thông tin kho và tin đăng, phản hồi yêu cầu đặt chỗ, ký hợp đồng, xác nhận bàn giao, phản hồi khiếu nại, đánh giá |
| Renter | Hệ thống | Hồ sơ tổ chức, yêu cầu tìm kho, khai báo hàng, Booking Requested, ký hợp đồng, thanh toán, xác nhận bàn giao, khiếu nại, đánh giá |
| Hệ thống | Host, Renter | Kết quả ghép nối, thông báo, hợp đồng, lịch thanh toán, mã phiên bàn giao, sao kê |
| Admin | Hệ thống | Quyết định duyệt, cấu hình danh mục, ma trận, mẫu hợp đồng, tham số, phiên bản r |
| Hệ thống | Admin | Hàng đợi duyệt, báo cáo, nhật ký |
| Support | Hệ thống | Kết luận hòa giải, ghi chú, yêu cầu bổ sung bằng chứng |
| Hệ thống | Support | Hồ sơ Dispute, bằng chứng, lịch sử trạng thái |
| Finance | Hệ thống | Xử lý ngoại lệ giải ngân, kết quả đối soát |
| Hệ thống | Finance | Danh sách giao dịch, hoa hồng, chênh lệch đối soát |
| Hệ thống | PSP | Yêu cầu thu, chi, hoàn, giữ, giải tỏa giữ, thu hồi/điều chỉnh |
| PSP | Hệ thống | Kết quả giao dịch/lệnh giữ, mã tham chiếu, số tiền và trạng thái |
| Hệ thống | E-signature Provider | Tài liệu hợp đồng, danh tính người ký |
| E-signature Provider | Hệ thống | Trạng thái ký, tài liệu đã ký, dấu vết ký |
| Host hoặc Renter | Hệ thống | Thông tin chứng nhận bảo hiểm nhập thủ công (tùy chọn) |
| Hệ thống | Cổng thông báo | Nội dung và người nhận thông báo |
| Cổng thông báo | Hệ thống | Kết quả gửi và mã tham chiếu |
| Nhân sự kho Host | Hệ thống | Mã phiên, số liệu/checklist, ảnh, xác nhận bàn giao |
| Hệ thống | Nhân sự kho Host | Lịch và thông tin phiên, kết quả xác thực, trạng thái bàn giao |

6.7 Quy ước triển khai và truy vết

FR/NFR: tham chiếu ISO/IEC/IEEE 29148:2018 và ISO/IEC 25010:2023; mỗi FR có Actor, điều kiện, Input–Process–Output, ngoại lệ, nguồn P/BR/ER/E, ưu tiên và tiêu chí nghiệm thu. NFR có phép đo và điều kiện kiểm thử.

DFD: Context có một tiến trình hệ thống và thực thể ngoài; phân rã cân bằng luồng vào/ra, không nối trực tiếp external entity–data store hoặc data store–data store. Dùng một hệ ký hiệu DFD thống nhất. UML: OMG UML 2.5.1; actor ngoài ranh giới phần mềm, Use Case theo mục tiêu; Activity biểu diễn điều kiện, luồng và trách nhiệm. Mỗi FR có truy vết đến Use Case/Activity tương ứng; không bắt buộc tạo Use Case độc lập cho quy tắc nội bộ.

ERD dựa trên FR, quy tắc, data store và luồng dữ liệu DFD; đối chiếu UML, cardinality và optionality. Relational Schema xác định PK/FK, UNIQUE, CHECK, phụ thuộc hàm và chuẩn hóa tới 3NF khi phù hợp; quy tắc liên hàng xử lý bằng transaction. Không lấy quan hệ ứng viên làm schema đã chốt.

Phạm vi demo ưu tiên vòng đời giao dịch hoàn chỉnh: xác minh, đăng tin, lọc/xếp hạng, Booking, ký và thanh toán mô phỏng, Check-in/out, hoàn cọc và hoa hồng; thêm ít nhất một ngoại lệ cạnh tranh capacity hoặc Dispute. P08/P11–P14 vẫn thuộc phạm vi phân tích; mức triển khai từng FR phải được ghi rõ trong bộ FR/NFR, không báo cáo chức năng chưa chạy là đã triển khai.

Phần 7. Giới hạn, giả định và định hướng phát triển

7.1 Giới hạn của V1

Bảng 35. Giới hạn của V1

| Giới hạn | Nội dung |
| --- | --- |
| Bàn giao | Một Check-in và một Check-out tổng hợp cho mỗi Booking; không nhiều đợt nhập hoặc xuất; không rút hàng một phần |
| Thay đổi khi đang lưu kho | Không đổi capacity khi Booking In Storage; chỉ gia hạn thời hạn hoặc chấm dứt |
| Nhóm hàng | Chỉ nhóm hàng G1–G4; không nhận hàng nguy hiểm, hàng cấm, hàng hạn chế kinh doanh, hàng cần điều kiện bảo quản chuyên biệt |
| Độ tin cậy dữ liệu | Hệ thống chỉ kiểm tra dữ liệu khai báo và tài liệu; không xác minh hàng thật hoặc hiện trường kho |
| Xác nhận bàn giao | Do con người thực hiện; không có tự động nghiệm thu |
| Dòng tiền | Nền tảng không giữ tiền; phụ thuộc dịch vụ của PSP hoặc ngân hàng đối tác |
| Tranh chấp | Nền tảng hỗ trợ hòa giải và lưu hồ sơ, không phán quyết |
| Đối tượng và tiền tệ | Chỉ doanh nghiệp; chỉ VND; một đơn vị capacity (m²); khoảng cách đường chim bay |
| Uy tín | Ít hơn N_review đánh giá hợp lệ thì điểm uy tín trung tính 0,5; hiển thị chưa đủ dữ liệu. |

7.2 Nghiệp vụ được mô phỏng

Phân biệt tính năng do hệ thống tự thực hiện, do External System thực hiện, và phần được mô phỏng trong đồ án.

Bảng 36. Phân chia trách nhiệm giữa hệ thống và External System

| Chức năng | Hệ thống tự thực hiện | External System thực hiện | Trong đồ án |
| --- | --- | --- | --- |
| Hợp đồng và chữ ký | Sinh hợp đồng từ mẫu; lưu PDF, mã băm, dấu vết ký; theo dõi trạng thái | Thực hiện ký điện tử; chứng thực | Mô phỏng bước ký và kết quả |
| Thanh toán | Lịch thanh toán; yêu cầu thu; quy tắc giải ngân; tính hoa hồng; ghi nhận kết quả | Thu, giữ, chi, hoàn tiền; báo kết quả | Mô phỏng PSP bằng giao diện gửi yêu cầu và nhận kết quả |
| Bảo hiểm | Lưu thông tin chứng nhận bảo hiểm | Phát hành và bồi thường | Nhập thủ công thông tin chứng nhận |
| Thông báo | Tạo Notification, theo dõi trạng thái | Gửi email, SMS | Mô phỏng gửi |
| Khoảng cách | Tính khoảng cách đường chim bay từ tọa độ | Chuyển địa chỉ thành tọa độ (tùy chọn) | Host nhập tọa độ |
| Ghép nối, bàn giao, tranh chấp, đối soát | Toàn bộ xử lý nghiệp vụ | Không có | Triển khai trong demo |

7.3 Công nghệ nằm ngoài phạm vi

AI và Computer Vision kiểm tra ngoại quan; Machine Learning trong ghép nối.

Blockchain và smart contract theo nghĩa blockchain.

IoT cảm biến nhiệt độ, độ ẩm hoặc vị trí.

WMS và các chức năng quản lý tồn kho.

7.4 Hướng phát triển trong tương lai

Các hướng dưới đây chỉ là định hướng nghiên cứu, không nằm trong quy trình, FR hoặc mô hình dữ liệu lõi của V1.

Hỗ trợ kiểm tra ngoại quan bằng thị giác máy tính: chỉ đưa ra gợi ý cảnh báo hiển thị cho người xác nhận, không kích hoạt giải ngân hay nghiệm thu; cần tập dữ liệu hình ảnh gán nhãn và đánh giá False Positive, False Negative trước khi áp dụng.

Nhiều đợt nhập, xuất và rút hàng một phần, kèm quy tắc về capacity khi đang lưu kho.

Lưu yêu cầu tìm kho và thông báo khi có tin đăng phù hợp.

Hàng cần điều kiện chuyên biệt (hàng nguy hiểm, dược phẩm) với cơ chế tuân thủ riêng.

Tích hợp thanh toán và ký điện tử thực tế với đối tác được cấp phép.

Neo mã băm hợp đồng lên sổ cái phân tán nếu có yêu cầu về bất biến và khung pháp lý rõ ràng.

Tích hợp với hệ thống của Host (ERP, WMS) và cảm biến nhiệt độ.

Dịch vụ bổ trợ như quảng bá tin đăng, nếu không làm thay đổi quy tắc hoa hồng.

Phần 8. Nguồn tham khảo

8.1 Cách đọc mức đối chiếu

Các nguồn pháp lý dưới đây được kế thừa từ bản Definition ngày 09/12/2026, chưa được kiểm tra toàn văn trong đợt rà soát 19/12/2026. [ĐXM] chỉ thể hiện mức đối chiếu được ghi nhận ở bản gốc, không xác nhận hiệu lực hiện hành. Các nội dung này không quyết định khả năng chạy demo; cần kiểm tra văn bản gốc trước khi sử dụng làm luận cứ pháp lý.

8.2 Nguồn đã đối chiếu

Bảng 37. Nguồn đã đối chiếu

| Văn bản hoặc nguồn | Nội dung được dùng | Tình trạng ghi nhận | Mức |
| --- | --- | --- | --- |
| Luật Giao dịch điện tử 20/2023/QH15 (văn bản hợp nhất 154/VBHN-VPQH) | Điều 8–11 thông điệp dữ liệu và chứng cứ; Điều 22–23 chữ ký điện tử; Chương IV hợp đồng điện tử | Hiệu lực 1/7/2024; đã sửa đổi bởi Luật 60/2024, 116/2025, 148/2025 | A, B |
| Nghị định 23/2025/NĐ-CP | Chữ ký điện tử và dịch vụ tin cậy | Hiệu lực 10/4/2025 | B |
| Nghị định 52/2024/NĐ-CP; Thông tư 40/2024/TT-NHNN | Dịch vụ trung gian thanh toán, hỗ trợ thu hộ chi hộ, tài khoản đảm bảo thanh toán | Cần kiểm tra văn bản hợp nhất, hiệu lực và dịch vụ cụ thể của PSP. | A, B |
| Luật Thương mại điện tử 122/2025/QH15 | Định nghĩa nền tảng thương mại điện tử trung gian; trách nhiệm xác thực người bán | Hiệu lực 1/7/2026 | B |
| Luật Kinh doanh bảo hiểm 08/2022/QH15 | Hành vi bị nghiêm cấm: kinh doanh, môi giới bảo hiểm khi không có giấy phép | Hiệu lực 1/1/2023; sửa đổi bởi Luật 139/2025/QH15 hiệu lực 1/1/2026 | A, B |
| Bộ luật Dân sự 91/2015/QH13 | Điều 472 hợp đồng thuê tài sản; Điều 554 hợp đồng gửi giữ tài sản | Đang áp dụng | B |
| Luật Thương mại 36/2005/QH11 | Điều 233 dịch vụ logistics gồm lưu kho, lưu bãi; Điều 301 mức phạt vi phạm | Cần kiểm tra hiệu lực và sửa đổi trước khi dùng làm căn cứ pháp lý. | B |
| Văn bản sửa đổi Luật Thương mại (nếu áp dụng) | Thay đổi chế tài thương mại, trong đó có phạt vi phạm | Chưa xác minh; không dùng làm căn cứ nghiệp vụ V1. | B |
| Luật Phòng cháy, chữa cháy và cứu nạn, cứu hộ 55/2024/QH15; Nghị định 105/2025/NĐ-CP | Yêu cầu hồ sơ an toàn phòng cháy chữa cháy của cơ sở | Hiệu lực 1/7/2025 | B |
| Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15; Nghị định 356/2025/NĐ-CP | Bảo vệ dữ liệu cá nhân của người đại diện, nhân sự kho, ảnh | Hiệu lực 1/1/2026 | B |
| Tổ chức Hải quan Thế giới (WCO), Harmonized System | HS là danh pháp đa mục đích cho thuế quan và thống kê thương mại | Nguồn của tổ chức ban hành | A |
| Khuyến nghị của Liên hợp quốc về vận chuyển hàng nguy hiểm (Model Regulations) | Phân loại hàng nguy hiểm thành 9 lớp (dùng để xác định danh mục loại trừ) | Nguồn của tổ chức ban hành | A |
| Tài liệu học thuật về hợp đồng thông minh trong pháp luật Việt Nam (Tạp chí Tòa án; Tạp chí Dân chủ và Pháp luật) | Chưa có khung pháp lý riêng cho hợp đồng thông minh; phân tích theo nguyên tắc của Bộ luật Dân sự | Bài nghiên cứu 2025–2026 | B |
| Flexe (Hoa Kỳ) và các bài báo về kho theo yêu cầu | Bối cảnh: mô hình sàn kho theo yêu cầu đã được triển khai ở một số thị trường | Tham khảo bối cảnh | B |

8.3 Nội dung còn cần xác minh

Quy định hiện hành và chuyển tiếp về phạt vi phạm, phí hủy và thỏa thuận chấm dứt; kiểm tra văn bản gốc trước khi dùng.

Văn bản hợp nhất hiện hành của Nghị định 52/2024/NĐ-CP và khả năng của PSP hoặc ngân hàng cụ thể trong việc giữ tiền có điều kiện, giải ngân theo lệnh nền tảng.

Phạm vi áp dụng của Luật Thương mại điện tử 2025 đối với nền tảng này và thủ tục đăng ký, thông báo đi kèm.

Điều khoản cụ thể của Luật Giao dịch điện tử 2023 về giao kết, thực hiện hợp đồng điện tử qua hệ thống thông tin tự động; loại chữ ký điện tử và điều kiện áp dụng cho hợp đồng mẫu.

Bản chất pháp lý của quan hệ thuê không gian kho và nghĩa vụ bảo quản của Host (Bộ luật Dân sự 2015, Luật Thương mại 2005, Nghị định 163/2017/NĐ-CP), điều kiện pháp lý của Host khi cho thuê kho hoặc cho thuê lại (quyền sử dụng đất, quyền sở hữu công trình).

Tính chất pháp lý của khoản tiền thuê Host giữ lại khi Renter hủy (phí hủy hay phạt vi phạm) và giới hạn áp dụng.

Loại hình bảo hiểm phù hợp cho hàng hóa trong kho và vai trò của nền tảng trong việc giới thiệu sản phẩm bảo hiểm của đối tác.

Quy định về hóa đơn điện tử và thuế đối với tiền thuê và hoa hồng.

Giá trị cụ thể của ma trận tương thích nhóm hàng và nguồn tham chiếu kỹ thuật (an toàn thực phẩm, hóa chất, bảo quản).

Loại tài liệu an toàn phòng cháy chữa cháy áp dụng cho từng loại cơ sở kho.

Nghĩa vụ chi tiết theo pháp luật bảo vệ dữ liệu cá nhân đối với dữ liệu đại diện doanh nghiệp, nhân sự kho và ảnh bằng chứng.

Mọi số liệu thị trường (mức dư thừa kho theo mùa, điều kiện thuê của đơn vị cung cấp kho, quy mô phân khúc thuê diện tích nhỏ).

ISO/IEC/IEEE 29148:2018 — Requirements engineering: https://www.iso.org/standard/72089.html

ISO/IEC 25010:2023 — Product quality model: https://www.iso.org/standard/78176.html

OMG UML 2.5.1: https://www.omg.org/spec/UML/

UKHSA — Data flow diagram guidelines (Yourdon–DeMarco, Gane–Sarson): https://www.gov.uk/government/publications/accessing-ukhsa-protected-data/approval-standards-and-guidelines-data-flow-diagram
