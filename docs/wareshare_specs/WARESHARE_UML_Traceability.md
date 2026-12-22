# WARESHARE — UML Specification & Traceability

Nguồn: Project Definition; FR/NFR; Context Flow Register; DFD Data Dictionary; Relational Schema; [OMG UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) (Use Cases, Activities); [IBM Control nodes](https://www.ibm.com/docs/en/dma?topic=diagrams-control-nodes).

## 1. Quy ước mô hình

- 43 Use Case được nhóm thành 14 sơ đồ theo P01–P14; 75 Activity Diagram, mỗi FR một sơ đồ chi tiết. ID UC và AD ổn định. UC là mục tiêu/ tương tác, không bắt buộc 1 UC/FR. Các FR kiểm tra, tính toán, xử lý hạn và ghi log được truy vết vào hành vi của UC có liên quan, không tạo actor nội bộ.
- Actor là vai trò ngoài phần mềm, không phải cá nhân/pháp nhân cụ thể; Host/Renter gồm đại diện đăng ký tương ứng. Nhân sự kho chỉ thực hiện bàn giao khi được ủy quyền; Admin/Support/Finance là vai trò nền tảng nhưng ngoài ranh giới phần mềm. PSP, E-signature Provider và Gateway mô phỏng ranh giới logic tích hợp.
- Association là đường liền không hướng; không dùng nó để chỉ thời gian, điều khiển hoặc dữ liệu. Không cưỡng ép include/extend: các FR dùng chung thể hiện trong đặc tả hoạt động và ma trận; đăng nhập là tiền điều kiện, không include vô điều kiện. UC-26 tái sử dụng các hành vi FR-034–037/039 của UC bàn giao chung, khác mục tiêu trả kho.
- Activity: nút đầu tròn đặc, action chữ nhật bo góc, decision hình thoi, control flow mũi tên mở, guard trong ngoặc vuông, nút kết thúc hai vòng (tâm đen). Không dùng fork/join để biểu diễn callback hoặc hai chữ ký xảy ra bất đồng bộ. Mỗi nhánh kết thúc độc lập tại điểm trả kết quả hoặc chờ sự kiện tiếp theo; Activity Final không đồng nghĩa Booking Completed. Đây là sơ đồ hành vi ở mức yêu cầu, không phải trình tự HTTP/worker; không giữ transaction trong lúc chờ PSP, chữ ký hoặc quyết định người dùng.
- Bên chịu trách nhiệm được ghi bằng tiền tố hành động khi có tương tác; action còn lại thuộc phần mềm. Các hệ thống đối tác được biểu diễn là actor, không phải kho dữ liệu. Không dùng swimlane vì sơ đồ từng FR ngắn và actor/trigger đã định danh. Các quy tắc RBAC, idempotency, audit, file và transaction áp dụng xuyên suốt theo FR/NFR/schema kể cả khi không lặp lại trên từng nút.

## 2. Use Case Register

| UC | Tên mục tiêu | Actor tham gia | FR truy vết |
|---|---|---|---|
| UC-01 | Đăng ký và nộp hồ sơ doanh nghiệp | Host, Renter | FR-001, FR-003 |
| UC-02 | Đăng nhập và đăng xuất | Host, Renter, Nhân sự kho Host, Platform Administrator, Customer Support, Finance / Operations | FR-002 |
| UC-03 | Xét duyệt tổ chức | Platform Administrator | FR-004 |
| UC-04 | Quản lý thành viên | Host, Renter | FR-005 |
| UC-05 | Quản lý hồ sơ kho và không gian | Host | FR-006, FR-007 |
| UC-06 | Gửi và xét duyệt tin đăng | Host, Platform Administrator | FR-008 |
| UC-07 | Quản lý vòng đời tin đăng | Host | FR-009, FR-010 |
| UC-08 | Tìm kho phù hợp | Renter | FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018 |
| UC-09 | Gửi yêu cầu đặt chỗ | Renter | FR-019, FR-023 |
| UC-10 | Tra cứu và theo dõi Booking | Host, Renter | FR-020 |
| UC-11 | Phản hồi yêu cầu đặt chỗ | Host | FR-021, FR-022, FR-023, FR-024, FR-028 |
| UC-12 | Rút yêu cầu đặt chỗ | Renter | FR-022 |
| UC-13 | Xem hợp đồng và tài liệu đã ký | Host, Renter | FR-024, FR-026 |
| UC-14 | Ký hợp đồng | Host, Renter, E-signature Provider | FR-025, FR-026, FR-031 |
| UC-15 | Khai báo tham chiếu bảo hiểm | Host, Renter | FR-027 |
| UC-16 | Xem lịch thanh toán và kỳ đến hạn | Host, Renter | FR-028, FR-032 |
| UC-17 | Thanh toán khoản đến hạn | Renter, Payment Service Provider | FR-029, FR-030, FR-031 |
| UC-18 | Thống nhất lịch bàn giao nhập kho | Host, Renter | FR-033, FR-034 |
| UC-19 | Mở phiên bàn giao bằng mã | Nhân sự kho Host, Renter | FR-035 |
| UC-20 | Ghi nhận và xác nhận bàn giao | Nhân sự kho Host, Renter, Host | FR-036, FR-037, FR-038, FR-046 |
| UC-21 | Xử lý bất đồng bàn giao | Host, Renter, Customer Support | FR-039, FR-058 |
| UC-22 | Gia hạn thời gian thuê | Host, Renter, E-signature Provider | FR-040, FR-041 |
| UC-23 | Hủy trước check-in | Host, Renter, Customer Support | FR-042, FR-051 |
| UC-24 | Chấm dứt sớm | Host, Renter, Customer Support | FR-043, FR-051 |
| UC-25 | Thống nhất lịch bàn giao xuất kho | Host, Renter | FR-044, FR-034 |
| UC-26 | Đối chiếu và xác nhận trả kho | Host, Renter, Nhân sự kho Host | FR-045, FR-035, FR-036, FR-037, FR-039, FR-046 |
| UC-27 | Xử lý quá hạn chưa trả | Customer Support | FR-047 |
| UC-28 | Giải ngân tiền thuê | Finance / Operations, Payment Service Provider | FR-048, FR-049, FR-050 |
| UC-29 | Thực hiện hoàn tiền và hoàn cọc | Payment Service Provider | FR-051, FR-052, FR-055 |
| UC-30 | Đối soát và xử lý ngoại lệ tài chính | Finance / Operations, Payment Service Provider | FR-053, FR-054, FR-055 |
| UC-31 | Tra cứu sao kê và hoa hồng | Host, Renter, Finance / Operations | FR-056 |
| UC-32 | Ghi nhận và theo dõi sự cố | Host, Renter, Customer Support | FR-057, FR-064 |
| UC-33 | Mở và tiếp nhận tranh chấp | Host, Renter, Customer Support, Payment Service Provider | FR-058, FR-059 |
| UC-34 | Phản hồi và hòa giải | Host, Renter, Customer Support | FR-060, FR-061, FR-062 |
| UC-35 | Giải tỏa và phân bổ khoản giữ | Customer Support, Finance / Operations, Payment Service Provider | FR-063, FR-055 |
| UC-36 | Đánh giá và xem uy tín đối tác | Host, Renter | FR-065, FR-066 |
| UC-37 | Kiểm duyệt đánh giá | Platform Administrator | FR-067, FR-066 |
| UC-38 | Nhận và xem thông báo nghiệp vụ | Host, Renter, Nhân sự kho Host, Platform Administrator, Customer Support, Finance / Operations | FR-068 |
| UC-39 | Gửi thông báo qua cổng mô phỏng | Notification Gateway | FR-069 |
| UC-40 | Đình chỉ và khôi phục hồ sơ | Platform Administrator | FR-070 |
| UC-41 | Quản lý cấu hình nghiệp vụ | Platform Administrator | FR-071, FR-072, FR-073 |
| UC-42 | Tra cứu lịch sử trạng thái | Platform Administrator | FR-074 |
| UC-43 | Tra cứu báo cáo vận hành và doanh thu | Platform Administrator, Finance / Operations | FR-075 |

## 3. Ma trận truy vết từng FR

| FR | Yêu cầu | Use Case | Activity | DFD chính | Nhóm dữ liệu theo schema |
|---|---|---|---|---|---|
| FR-001 | Đăng ký tổ chức | UC-01 | AD-001 | 1.1 | D1,D11 |
| FR-002 | Đăng nhập và đăng xuất | UC-02 | AD-002 | 1.1 | D1,D11 |
| FR-003 | Nộp và bổ sung hồ sơ xác minh | UC-01 | AD-003 | 1.1 | D1,D11 |
| FR-004 | Xét duyệt tổ chức | UC-03 | AD-004 | 1.2 | D1,D11 |
| FR-005 | Quản lý thành viên tổ chức | UC-04 | AD-005 | 1.1 | D1,D11 |
| FR-006 | Quản lý hồ sơ kho | UC-05 | AD-006 | 2.1 | D2,D1,D11 |
| FR-007 | Tạo tin đăng không gian | UC-05 | AD-007 | 2.1 | D2,D1,D11 |
| FR-008 | Gửi và xét duyệt tin đăng | UC-06 | AD-008 | 2.1 | D2,D1,D11 |
| FR-009 | Sửa, tạm dừng và đóng tin đăng | UC-07 | AD-009 | 2.1 | D2,D1,D11 |
| FR-010 | Kiểm tra hết hạn tài liệu kho | UC-07 | AD-010 | 2.1 | D2,D1,D11 |
| FR-011 | Nhập nhu cầu và kiểm tra khai báo | UC-08 | AD-011 | 2.2 | D2,D3,D4,D9 |
| FR-012 | Lọc kho theo trạng thái và thời gian | UC-08 | AD-012 | 2.2 | D2,D3,D4,D9 |
| FR-013 | Tính diện tích khả dụng | UC-08 | AD-013 | 2.2 | D2,D3,D4,D9 |
| FR-014 | Lọc điều kiện hàng và tương thích | UC-08 | AD-014 | 2.2 | D2,D3,D4,D9 |
| FR-015 | Lọc nhiệt độ và chứng nhận | UC-08 | AD-015 | 2.2 | D2,D3,D4,D9 |
| FR-016 | Lọc địa lý | UC-08 | AD-016 | 2.2 | D2,D3,D4,D9 |
| FR-017 | Xếp hạng kết quả | UC-08 | AD-017 | 2.3 | D2,D3,D4,D9 |
| FR-018 | Giải thích kết quả và không có kho phù hợp | UC-08 | AD-018 | 2.3 | D2,D3,D4,D9 |
| FR-019 | Gửi yêu cầu đặt chỗ | UC-09 | AD-019 | 3.1 | D4,D5,D6,D11 |
| FR-020 | Xem và theo dõi booking | UC-10 | AD-020 | 3.1 | D4,D5,D6,D11 |
| FR-021 | Host chấp nhận và giữ chỗ | UC-11 | AD-021 | 3.1 | D4,D5,D6,D11 |
| FR-022 | Từ chối hoặc rút yêu cầu | UC-11, UC-12 | AD-022 | 3.1 | D4,D5,D6,D11 |
| FR-023 | Hết hạn phản hồi và giữ chỗ | UC-09, UC-11 | AD-023 | 3.1 | D4,D5,D6,D11 |
| FR-024 | Sinh và xem hợp đồng | UC-11, UC-13 | AD-024 | 3.2 | D5,D11 |
| FR-025 | Gửi ký và nhận kết quả ký | UC-14 | AD-025 | 3.2 | D5,D11 |
| FR-026 | Lưu và tải hợp đồng đã ký | UC-13, UC-14 | AD-026 | 3.2 | D5,D11 |
| FR-027 | Lưu tham chiếu bảo hiểm | UC-15 | AD-027 | 3.2 | D5,D11 |
| FR-028 | Tạo và xem lịch thanh toán | UC-11, UC-16 | AD-028 | 3.2 | D6,D4,D5,D11 |
| FR-029 | Khởi tạo yêu cầu thu | UC-17 | AD-029 | 4.1 | D6,D4,D5,D11 |
| FR-030 | Nhận kết quả thu tiền | UC-17 | AD-030 | 4.1 | D6,D4,D5,D11 |
| FR-031 | Xác nhận booking | UC-14, UC-17 | AD-031 | 3.2 | D6,D4,D5,D11 |
| FR-032 | Theo dõi kỳ đến hạn và quá hạn | UC-16 | AD-032 | 4.1 | D6,D4,D5,D11 |
| FR-033 | Đề nghị và xác nhận lịch check-in | UC-18 | AD-033 | 5.1 | D7,D4,D8,D11 |
| FR-034 | Cấp và cấp lại mã phiên | UC-18, UC-25 | AD-034 | 5.1 | D7,D4,D8,D11 |
| FR-035 | Xác thực và mở phiên bàn giao | UC-19, UC-26 | AD-035 | 5.1 | D7,D4,D8,D11 |
| FR-036 | Ghi nhận số liệu và bằng chứng bàn giao | UC-20, UC-26 | AD-036 | 5.2 | D7,D4,D8,D11 |
| FR-037 | Hai bên xác nhận bàn giao | UC-20, UC-26 | AD-037 | 5.2 | D7,D4,D8,D11 |
| FR-038 | Cập nhật trạng thái sau check-in | UC-20 | AD-038 | 5.2 | D7,D4,D8,D11 |
| FR-039 | Xử lý bất đồng bàn giao | UC-21, UC-26 | AD-039 | 5.2 | D7,D4,D8,D11 |
| FR-040 | Đề nghị và phản hồi gia hạn | UC-22 | AD-040 | 3.3 | D4,D5,D6,D11 |
| FR-041 | Ký và thực hiện phụ lục gia hạn | UC-22 | AD-041 | 3.3 | D4,D5,D6,D11 |
| FR-042 | Yêu cầu hủy trước check-in | UC-23 | AD-042 | 3.3 | D4,D5,D6,D11 |
| FR-043 | Chấm dứt sớm khi đang lưu kho | UC-24 | AD-043 | 3.3 | D4,D5,D6,D11 |
| FR-044 | Đặt lịch check-out | UC-25 | AD-044 | 5.1 | D7,D4,D11 |
| FR-045 | Đối chiếu bản ghi check-in khi check-out | UC-26 | AD-045 | 5.2 | D7,D4,D11 |
| FR-046 | Hoàn tất check-out và mở claim window | UC-20, UC-26 | AD-046 | 5.3 | D7,D4,D11 |
| FR-047 | Xử lý quá hạn chưa trả kho | UC-27 | AD-047 | 5.3 | D7,D4,D11 |
| FR-048 | Đánh giá điều kiện giải ngân | UC-28 | AD-048 | 4.2 | D6,D8,D4,D11 |
| FR-049 | Tính hoa hồng và tiền chi Host | UC-28 | AD-049 | 4.2 | D6,D8,D4,D11 |
| FR-050 | Gửi lệnh chi và ghi nhận kết quả | UC-28 | AD-050 | 4.2 | D6,D8,D4,D11 |
| FR-051 | Tính và thực hiện hoàn tiền khi hủy | UC-23, UC-24, UC-29 | AD-051 | 4.2 | D6,D8,D4,D11 |
| FR-052 | Hoàn cọc sau claim window | UC-29 | AD-052 | 4.2 | D6,D8,D4,D11 |
| FR-053 | Điều chỉnh hoa hồng sau hoàn tiền | UC-30 | AD-053 | 4.2 | D6,D8,D4,D11 |
| FR-054 | Đối soát và xử lý ngoại lệ tài chính | UC-30 | AD-054 | 4.3 | D6,D8,D4,D11 |
| FR-055 | Hoàn tất booking | UC-29, UC-30, UC-35 | AD-055 | 4.3 | D6,D8,D4,D11 |
| FR-056 | Tra cứu sao kê và hoa hồng | UC-31 | AD-056 | 4.3 | D6,D8,D4,D11 |
| FR-057 | Ghi nhận incident | UC-32 | AD-057 | 6.1 | D8,D6,D11 |
| FR-058 | Mở dispute hợp lệ | UC-21, UC-33 | AD-058 | 6.1 | D8,D6,D11 |
| FR-059 | Phân công và ghi nhận khoản giữ | UC-33 | AD-059 | 6.1 | D8,D6,D11 |
| FR-060 | Phản hồi và bổ sung bằng chứng | UC-34 | AD-060 | 6.2 | D8,D6,D11 |
| FR-061 | Hòa giải và xác nhận kết quả | UC-34 | AD-061 | 6.2 | D8,D6,D11 |
| FR-062 | Chuyển tranh chấp ra ngoài hoặc rút | UC-34 | AD-062 | 6.2 | D8,D6,D11 |
| FR-063 | Giải tỏa và phân bổ khoản giữ | UC-35 | AD-063 | 4.3 | D8,D6,D11 |
| FR-064 | Tra cứu và đóng incident | UC-32 | AD-064 | 6.1 | D8,D6,D11 |
| FR-065 | Đánh giá đối tác | UC-36 | AD-065 | 7.1 | D9,D4,D11 |
| FR-066 | Tính và hiển thị uy tín | UC-36, UC-37 | AD-066 | 7.1 | D9,D4,D11 |
| FR-067 | Gỡ đánh giá vi phạm | UC-37 | AD-067 | 7.1 | D9,D4,D11 |
| FR-068 | Tạo thông báo nghiệp vụ | UC-38 | AD-068 | 7.2 | D10,D11 |
| FR-069 | Gửi qua cổng và thử lại | UC-39 | AD-069 | 7.2 | D10,D11 |
| FR-070 | Đình chỉ và khôi phục tổ chức/tin đăng | UC-40 | AD-070 | 1.2 | D1,D2,D3,D6,D8,D9,D11 |
| FR-071 | Quản lý danh mục và ma trận | UC-41 | AD-071 | 1.3 | D1,D2,D3,D6,D8,D9,D11 |
| FR-072 | Cấu hình tham số và trọng số | UC-41 | AD-072 | 1.3 | D1,D2,D3,D6,D8,D9,D11 |
| FR-073 | Quản lý mẫu hợp đồng | UC-41 | AD-073 | 1.3 | D1,D2,D3,D6,D8,D9,D11 |
| FR-074 | Ghi và tra cứu lịch sử trạng thái | UC-42 | AD-074 | 1.3 | D1,D2,D3,D6,D8,D9,D11 |
| FR-075 | Báo cáo vận hành và doanh thu | UC-43 | AD-075 | 7.3 | D1,D2,D3,D6,D8,D9,D11 |

Ánh xạ DFD chính được lấy trực tiếp từ Process Register; nhóm dữ liệu là ánh xạ theo dải FR từ Relational Schema §7, không phải danh sách bảng đọc/ghi đầy đủ cho từng FR. FR-074 ghi nhật ký cùng transaction tại mọi tiến trình đổi trạng thái. FR-034–037/039 dùng chung hai loại bàn giao.

## 4. Điểm chuyển giao bắt buộc giữa các hoạt động

| Sự kiện/điều kiện | Hoạt động tiếp theo | Ràng buộc giữ nguyên |
|---|---|---|
| FR-019 Requested | FR-021/022/023 | Requested chưa giữ chỗ. |
| FR-021 Accepted | FR-024/028; FR-025 | Contract Draft, lịch tiền, reservation được tạo nguyên tử; không sinh trùng trong FR-024/028. |
| FR-025/030 thành công | FR-031 | Đủ chữ ký và Paid cả cọc/kỳ đầu trước deadline, không hồi sinh Expired. |
| FR-033/044 lịch xác nhận | FR-034/035 → FR-036/045 → FR-037/039 | 1 session mỗi kind, QR dùng một lần, revision và xác nhận độc lập. |
| FR-037 Check-in cuối | FR-038 → FR-048/049/050 | Đủ xác nhận mới In Storage, chỉ chi đủ điều kiện. |
| FR-037 Check-out cuối | FR-046 → FR-052/055 | Release chỉ sau trả toàn bộ; claim tính từ xác nhận. |
| FR-040/041 | FR-028 (phần tăng) | Gia hạn chỉ cập nhật khi đủ chữ ký trước hạn; không thay đổi cọc/giá đã chốt ngoài quy tắc. |
| FR-023/042/043 hoặc callback muộn | FR-051, FR-053 nếu đã chi | Expired/Cancelled không hồi sinh; Terminated giữ chỗ đến checkout. |
| FR-058/059/060/061/062 | FR-063 → FR-052/055 | Incident không giữ tiền; hold không vượt cọc; giải tỏa chỉ khi có kết quả hợp lệ. |
| FR-055 Completed | FR-065/066 | Hoàn tất nghĩa vụ và đối soát trước review. |
| Mọi chuyển trạng thái | FR-074 → FR-068/069 | Log cùng transaction, notification sau commit; lỗi gateway không rollback. |

## 5. Kiểm tra và giới hạn

- Đã kiểm tra 75/75 FR có UC, AD và tiến trình DFD; UC ID liên tục, AD ID khớp FR. 9 vai trò theo Context; không sinh actor Timer/System.
- FR-021, FR-031, FR-037/038/046, FR-051/052/055, FR-059/063 là các checkpoint nhất quán với §4 của Relational Schema.
- Chưa chạy PostgreSQL migration hoặc acceptance test; chỉ kiểm tra mô hình và ánh xạ ở cấp đặc tả. Chưa chứng minh FD/3NF toàn bộ 64 quan hệ. Không coi UML thay thế đặc tả giao dịch hoặc FR/NFR.
- NFR-004/005/006/007/010/014/015/018/024/025/028 được xem là điều kiện xuyên suốt; benchmark, security, usability và chạy demo vẫn phải kiểm thử trên app.
- Không dùng 75 AD làm danh sách 75 màn hình. Trình bày báo cáo ưu tiên các use case và activity của tìm kho, accept, ký/thu, bàn giao, hoàn cọc và dispute.
