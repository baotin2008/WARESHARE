# WARESHARE – DFD Specification & Data Dictionary

**Nguồn:** WARESHARE_Project_Definition.docx, WARESHARE_FR_NFR.docx, WARESHARE_Context_Diagram.pdf và WARESHARE_Context_Flow_Register.md; IS.Week 3.pdf trang 5–7, 10–15, 19–22, 28; Gane & Sarson (1979), Structured Systems Analysis; [UKHSA DFD guidelines](https://www.gov.uk/government/publications/accessing-ukhsa-protected-data/approval-standards-and-guidelines-data-flow-diagram). Không tuyên bố có một chuẩn ISO duy nhất cho DFD.

## 1. Quy ước và phạm vi
Context Diagram: Process 0. Diagram 0: phân rã Process 0 thành 1.0–7.0. Diagram 1–7: phân rã từng tiến trình chính thành 1.1, 1.2… Số chỉ phân cấp, không chỉ thứ tự thực thi. Các mã EE giữ nguyên Context (E1–E9 chỉ là mã nội bộ trong bộ sinh). Mỗi tiến trình là biến đổi dữ liệu; các tác vụ theo hạn sử dụng thời gian hệ thống nội bộ, không sinh actor Clock/Scheduler. Các kho cùng mã, các EE cùng mã xuất hiện lặp để tránh đường giao cắt, không phải đối tượng khác. EE lặp đánh dấu góc chéo; D lặp đánh dấu vạch đứng đôi bên trái. ID Pxxx/Fxxx trên nhãn là mã luồng cha/con trong từ điển, không phải mã quy trình nghiệp vụ P01–P14. Mũi tên từ kho đến tiến trình là đọc, ngược lại là ghi. Không có mũi tên kho–kho hoặc EE–EE. Giao dịch nguyên tử vẫn bắt buộc theo BR/ER; phân rã logic không phải ranh giới transaction hoặc service.

## 2. External entities
| Mã | Tên |
| --- | --- |
| EE-01 | Host |
| EE-02 | Renter |
| EE-03 | Nhân sự kho Host |
| EE-04 | Platform Administrator |
| EE-05 | Customer Support |
| EE-06 | Finance / Operations |
| EE-07 | Payment Service Provider |
| EE-08 | E-signature Provider |
| EE-09 | Notification Gateway |

## 3. Danh mục Data Store
| Kho | Tên | Nội dung logic | Đọc bởi | Ghi bởi |
| --- | --- | --- | --- | --- |
| D1 | Tổ chức, tài khoản và quyền | Organization, Organization Document, User, Membership, Role/Permission, Session; thông tin xác thực dạng hash và dữ liệu tối thiểu. | 1.1, 1.2, 1.3, 2.1, 2.2, 3.1, 3.2, 3.3, 4.1, 4.2, 4.3, 5.1, 5.2, 5.3, 6.1, 6.2, 7.1, 7.2, 7.3 | 1.1, 1.2 |
| D2 | Kho, vùng và tin đăng | Warehouse, Warehouse Document, Space/Listing; vùng vật lý, diện tích, khoảng khả dụng, giá/cọc, nhiệt độ, cargo policy, dịch vụ, tọa độ, trạng thái. | 1.2, 2.1, 2.2, 3.1, 3.3 | 1.2, 2.1 |
| D3 | Cấu hình và phiên bản | Cargo Group, Compatibility Matrix/Version, Parameter Version, Ranking Profile, Contract Template Version; ngày hiệu lực và giá trị. | 1.3, 2.1, 2.2, 2.3, 3.1, 3.2, 3.3, 7.1 | 1.3 |
| D4 | Booking, khai báo và giữ chỗ | Booking, Cargo Declaration Line, Match Check Result, Capacity Reservation; snapshot giá/r/tham số, deadline, trạng thái, lịch sử thời hạn; không phải tồn kho WMS. | 1.2, 2.1, 2.2, 3.1, 3.2, 3.3, 4.1, 4.2, 4.3, 5.1, 5.2, 5.3, 6.1, 6.2, 7.1, 7.3 | 3.1, 3.2, 3.3, 4.3, 5.2, 5.3 |
| D5 | Hợp đồng và chữ ký | Contract, Amendment, Signature Event, Insurance Reference; phiên bản, tài liệu, hash, mã tham chiếu và trạng thái ký. | 3.1, 3.2, 3.3, 4.2 | 3.1, 3.2, 3.3 |
| D6 | Lịch tiền, giao dịch và hoa hồng | Payment Schedule Item, Payment Transaction, Commission Record, reconciliation record/financial obligation; mã nghiệp vụ, loại, số tiền VND, kết quả PSP, chênh lệch, trạng thái. Không lưu tiền thực. | 3.1, 3.2, 3.3, 4.1, 4.2, 4.3, 6.1, 7.3 | 3.1, 3.2, 3.3, 4.1, 4.2, 4.3, 6.1 |
| D7 | Bàn giao và bằng chứng | Handover Session, QR/token, Handover Line, Evidence, Handover Confirmation; loại phiên, lịch, số liệu, ảnh/hash, phiên bản, xác nhận và bảo lưu. | 4.2, 5.1, 5.2, 5.3, 6.1 | 5.1, 5.2 |
| D8 | Incident, Dispute và khoản giữ | Incident, Dispute Case, Dispute Hold, Dispute Evidence/Response, Mediation Result; hạn, chứng cứ, giá trị, kết luận, phân bổ/giải tỏa. | 4.2, 4.3, 6.1, 6.2, 7.1, 7.3 | 4.3, 5.2, 6.1, 6.2 |
| D9 | Đánh giá và uy tín | Review và chỉ số uy tín dẫn xuất; điểm, nhận xét, tác giả, đối tác, booking, trạng thái hợp lệ. | 2.3, 7.1 | 7.1 |
| D10 | Thông báo và kết quả gửi | Notification và delivery attempt; mã sự kiện, người nhận, nội dung, kênh, trạng thái đọc/gửi, mã tham chiếu, số lần thử. | 7.2 | 7.2 |
| D11 | Nhật ký và sự kiện nghiệp vụ | Status Change Log và bản ghi sự kiện nghiệp vụ tối thiểu phục vụ thông báo; mã sự kiện, đối tượng, loại, trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan. Không đồng nghĩa toàn bộ dữ liệu nghiệp vụ bị sao chép. | 1.3, 7.2, 7.3 | 1.1, 1.2, 1.3, 2.1, 3.1, 3.2, 3.3, 4.1, 4.2, 4.3, 5.1, 5.2, 5.3, 6.1, 6.2, 7.1 |

Các tên đối tượng là ứng viên thực thể, không phải bảng vật lý hoặc quyết định PK/FK cuối cùng. Dữ liệu dẫn xuất có thể tính khi đọc; ERD sẽ quyết định lưu hay tính.

## 4. Process Register và truy vết FR
| Process cha | Tiến trình con | Tên xử lý | FR |
| --- | --- | --- | --- |
| 1.0 | 1.1 | Xác thực và quản lý tài khoản | FR-001, FR-002, FR-003, FR-005 |
| 1.0 | 1.2 | Xét duyệt và đình chỉ hồ sơ | FR-004, FR-070 |
| 1.0 | 1.3 | Cấu hình và tra cứu nhật ký | FR-071, FR-072, FR-073, FR-074 |
| 2.0 | 2.1 | Quản lý kho và tin đăng | FR-006, FR-007, FR-008, FR-009, FR-010 |
| 2.0 | 2.2 | Kiểm tra nhu cầu và lọc kho | FR-011, FR-012, FR-013, FR-014, FR-015, FR-016 |
| 2.0 | 2.3 | Xếp hạng và giải thích | FR-017, FR-018 |
| 3.0 | 3.1 | Tiếp nhận và quyết định booking | FR-019, FR-020, FR-021, FR-022, FR-023 |
| 3.0 | 3.2 | Lập hợp đồng và lịch thanh toán | FR-024, FR-025, FR-026, FR-027, FR-028, FR-031 |
| 3.0 | 3.3 | Gia hạn, hủy và chấm dứt | FR-040, FR-041, FR-042, FR-043 |
| 4.0 | 4.1 | Thu tiền và theo dõi hạn | FR-029, FR-030, FR-032 |
| 4.0 | 4.2 | Tính hoa hồng và hoàn/chi | FR-048, FR-049, FR-050, FR-051, FR-052, FR-053 |
| 4.0 | 4.3 | Đối soát, giải tỏa và hoàn tất | FR-054, FR-055, FR-056, FR-063 |
| 5.0 | 5.1 | Lập lịch và xác thực phiên | FR-033, FR-034, FR-035, FR-044 |
| 5.0 | 5.2 | Ghi bằng chứng và xác nhận | FR-036, FR-037, FR-038, FR-039, FR-045 |
| 5.0 | 5.3 | Hoàn tất trả kho và xử lý quá hạn | FR-046, FR-047 |
| 6.0 | 6.1 | Tiếp nhận incident và dispute | FR-057, FR-058, FR-059, FR-064 |
| 6.0 | 6.2 | Thu bằng chứng và hòa giải | FR-060, FR-061, FR-062 |
| 7.0 | 7.1 | Quản lý đánh giá và uy tín | FR-065, FR-066, FR-067 |
| 7.0 | 7.2 | Tạo và gửi thông báo | FR-068, FR-069 |
| 7.0 | 7.3 | Tổng hợp báo cáo | FR-075 |

FR-074 ghi nhật ký là chức năng xuyên suốt: 1.3 quản lý/tra cứu nhật ký, các tiến trình biến đổi trạng thái ghi D11 trong cùng transaction. FR-034–037 và FR-039 dùng chung cho check-in/check-out (không nhân đôi chức năng). FR-013 và FR-014 được tái sử dụng khi chấp nhận booking và gia hạn.

## 5. Balancing Context → Diagram 0
Mỗi nhóm luồng Context được phân thành các luồng Diagram 0 dưới đây. Đọc bảng 6 để xem các thành phần chi tiết; không có EE hoặc chiều mới. Các nhãn Context giữ nguyên từ register; cùng dữ liệu được phân bổ tới tiến trình có trách nhiệm.

| Context ID | Nhãn Context | Luồng Diagram 0 tương ứng |
| --- | --- | --- |
| EE-01-IN | Hồ sơ Host, kho, tin đăng; yêu cầu và phản hồi giao dịch | P001 (1.0: Thông tin xác thực; hồ sơ đăng ký, thành viên); P022 (2.0: Hồ sơ kho và tin đăng); P035 (3.0: Phản hồi và truy vấn booking; Yêu cầu hợp đồng và chữ ký; Đề nghị và phản hồi thay đổi); P055 (4.0: Truy vấn kỳ thuê; Tiêu chí sao kê); P073 (5.0: Phản hồi lịch và yêu cầu mã; Xác nhận và bảo lưu); P088 (6.0: Hồ sơ sự cố và khiếu nại; Phản hồi và ý kiến hòa giải); P104 (7.0: Đánh giá và truy vấn uy tín) |
| EE-01-OUT | Kết quả hồ sơ, tin đăng; hồ sơ và trạng thái giao dịch | P002 (1.0: Kết quả xác thực; hồ sơ thành viên); P023 (2.0: Kết quả hồ sơ kho và tin đăng); P036 (3.0: Kết quả yêu cầu booking; Hồ sơ hợp đồng và lịch tiền; Kết quả thay đổi hợp đồng); P056 (4.0: Tình trạng kỳ thuê; Sao kê Host); P074 (5.0: Lịch và mã bàn giao; Kết quả bàn giao); P089 (6.0: Hồ sơ tiếp nhận; Hồ sơ và kết quả tranh chấp); P105 (7.0: Đánh giá và chỉ số Host; Thông báo nghiệp vụ) |

| Context ID | Nhãn Context | Luồng Diagram 0 tương ứng |
| --- | --- | --- |
| EE-02-IN | Hồ sơ Renter, nhu cầu thuê; yêu cầu và phản hồi giao dịch | P003 (1.0: Thông tin xác thực; hồ sơ đăng ký, thành viên); P032 (2.0: Nhu cầu thuê và khai báo); P037 (3.0: Yêu cầu đặt chỗ và truy vấn; Yêu cầu hợp đồng và chữ ký; Đề nghị và phản hồi thay đổi); P053 (4.0: Yêu cầu thanh toán và tra cứu kỳ; Tiêu chí sao kê); P075 (5.0: Đề nghị lịch và hiện diện; Số liệu và xác nhận bàn giao); P090 (6.0: Hồ sơ sự cố và khiếu nại; Phản hồi và ý kiến hòa giải); P106 (7.0: Đánh giá và truy vấn uy tín) |
| EE-02-OUT | Kết quả hồ sơ, ghép nối; hồ sơ và trạng thái giao dịch | P004 (1.0: Kết quả xác thực; hồ sơ thành viên); P033 (2.0: Kết quả kiểm tra khai báo; Kết quả ghép nối); P038 (3.0: Kết quả đặt chỗ; Hồ sơ hợp đồng và lịch tiền; Kết quả thay đổi hợp đồng); P054 (4.0: Kết quả thu và kỳ đến hạn; Sao kê Renter); P076 (5.0: Lịch và mã bàn giao; Hồ sơ bàn giao và đối chiếu); P091 (6.0: Hồ sơ tiếp nhận; Hồ sơ và kết quả tranh chấp); P107 (7.0: Đánh giá và chỉ số Renter; Thông báo nghiệp vụ) |

| Context ID | Nhãn Context | Luồng Diagram 0 tương ứng |
| --- | --- | --- |
| EE-03-IN | Thông tin xác thực, mã phiên; số liệu, bằng chứng, xác nhận | P005 (1.0: Thông tin xác thực); P077 (5.0: Mã và thông tin quét; Số liệu và xác nhận bàn giao) |
| EE-03-OUT | Kết quả xác thực phiên; hồ sơ và kết quả bàn giao | P006 (1.0: Kết quả xác thực); P078 (5.0: Kết quả xác thực mã; Hồ sơ bàn giao và đối chiếu); P117 (7.0: Thông báo nghiệp vụ) |

| Context ID | Nhãn Context | Luồng Diagram 0 tương ứng |
| --- | --- | --- |
| EE-04-IN | Thông tin xác thực, quyết định duyệt; cấu hình và yêu cầu báo cáo | P007 (1.0: Thông tin xác thực; Quyết định xét duyệt và đình chỉ; Cấu hình và tiêu chí tra cứu); P024 (2.0: Quyết định duyệt tin); P108 (7.0: Quyết định gỡ đánh giá; Tiêu chí báo cáo vận hành) |
| EE-04-OUT | Hàng đợi xét duyệt, kết quả cấu hình; nhật ký và báo cáo vận hành | P008 (1.0: Kết quả xác thực; Hàng đợi và kết quả xét duyệt; Phiên bản cấu hình và nhật ký); P025 (2.0: Hồ sơ chờ duyệt tin); P109 (7.0: Kết quả kiểm duyệt đánh giá; Báo cáo vận hành và doanh thu) |

| Context ID | Nhãn Context | Luồng Diagram 0 tương ứng |
| --- | --- | --- |
| EE-05-IN | Thông tin xác thực, hồ sơ xử lý; đề xuất và căn cứ hòa giải | P009 (1.0: Thông tin xác thực); P051 (3.0: Căn cứ hỗ trợ chấm dứt); P069 (4.0: Kết quả phân bổ khoản giữ); P084 (5.0: Ghi chú xử lý bất đồng; Căn cứ xử lý quá hạn); P092 (6.0: Tiếp nhận, phân công và xác minh; Đề xuất và căn cứ hòa giải) |
| EE-05-OUT | Hồ sơ sự cố, tranh chấp; kết quả và cảnh báo xử lý | P010 (1.0: Kết quả xác thực); P052 (3.0: Kết quả xử lý thay đổi); P070 (4.0: Kết quả giải tỏa); P085 (5.0: Hồ sơ bất đồng; Hồ sơ quá hạn và xung đột); P093 (6.0: Hồ sơ xử lý và khoản giữ; Hồ sơ hòa giải); P118 (7.0: Thông báo nghiệp vụ) |

| Context ID | Nhãn Context | Luồng Diagram 0 tương ứng |
| --- | --- | --- |
| EE-06-IN | Thông tin xác thực, yêu cầu đối soát; quyết định xử lý ngoại lệ | P011 (1.0: Thông tin xác thực); P064 (4.0: Yêu cầu xử lý chi và điều chỉnh; Yêu cầu đối soát và xử lý); P124 (7.0: Tiêu chí báo cáo tài chính) |
| EE-06-OUT | Sao kê, chênh lệch đối soát; kết quả xử lý và báo cáo | P012 (1.0: Kết quả xác thực); P065 (4.0: Kết quả chi và điều chỉnh; Sao kê và chênh lệch); P125 (7.0: Báo cáo tài chính) |

| Context ID | Nhãn Context | Luồng Diagram 0 tương ứng |
| --- | --- | --- |
| EE-07-IN | Kết quả giao dịch, mã PSP; sao kê đối tác | P057 (4.0: Kết quả thu PSP; Kết quả chi, hoàn và điều chỉnh; Sao kê và kết quả giải tỏa); P094 (6.0: Kết quả giữ tiền) |
| EE-07-OUT | Yêu cầu thu, giữ, chi, hoàn; yêu cầu đối soát/giải tỏa | P058 (4.0: Yêu cầu thu PSP; Lệnh chi, hoàn và điều chỉnh; Lệnh giải tỏa và truy vấn đối soát); P095 (6.0: Lệnh giữ tiền) |

| Context ID | Nhãn Context | Luồng Diagram 0 tương ứng |
| --- | --- | --- |
| EE-08-IN | Kết quả ký, PDF đã ký; dấu vết ký | P049 (3.0: Kết quả ký hợp đồng; Kết quả ký phụ lục) |
| EE-08-OUT | Hợp đồng/phụ lục cần ký; thông tin người ký | P050 (3.0: Hợp đồng cần ký; Phụ lục cần ký) |

| Context ID | Nhãn Context | Luồng Diagram 0 tương ứng |
| --- | --- | --- |
| EE-09-IN | Kết quả gửi và mã tham chiếu | P119 (7.0: Kết quả gửi) |
| EE-09-OUT | Nội dung thông báo, người nhận; mã gửi | P120 (7.0: Nội dung thông báo) |

## 6. Balancing Diagram 0 → Diagram 1–7
Mỗi luồng cha là hợp của các luồng con có ID tương ứng. Các luồng 2.2→2.3 và 3.1→3.2 chỉ nằm nội bộ trong sơ đồ con, không vượt ranh giới tiến trình cha. Không phải mọi trường trong một nhóm đều xuất hiện trong mọi giao dịch; nhóm mô tả cấu trúc logic hợp của các trường.

### 1.0 Quản lý tổ chức và quản trị
| ID cha | Nguồn → đích | Nhãn dữ liệu gộp | Luồng con |
| --- | --- | --- | --- |
| P001 | EE-01 · Host → 1 | Thông tin xác thực; hồ sơ đăng ký, thành viên | F001 |
| P002 | 1 → EE-01 · Host | Kết quả xác thực; hồ sơ thành viên | F002 |
| P003 | EE-02 · Renter → 1 | Thông tin xác thực; hồ sơ đăng ký, thành viên | F003 |
| P004 | 1 → EE-02 · Renter | Kết quả xác thực; hồ sơ thành viên | F004 |
| P005 | EE-03 · Nhân sự kho Host → 1 | Thông tin xác thực | F005 |
| P006 | 1 → EE-03 · Nhân sự kho Host | Kết quả xác thực | F006 |
| P007 | EE-04 · Platform Administrator → 1 | Thông tin xác thực; Quyết định xét duyệt và đình chỉ; Cấu hình và tiêu chí tra cứu | F007, F016, F024 |
| P008 | 1 → EE-04 · Platform Administrator | Kết quả xác thực; Hàng đợi và kết quả xét duyệt; Phiên bản cấu hình và nhật ký | F008, F017, F025 |
| P009 | EE-05 · Customer Support → 1 | Thông tin xác thực | F009 |
| P010 | 1 → EE-05 · Customer Support | Kết quả xác thực | F010 |
| P011 | EE-06 · Finance / Operations → 1 | Thông tin xác thực | F011 |
| P012 | 1 → EE-06 · Finance / Operations | Kết quả xác thực | F012 |
| P013 | D1 · Tổ chức, tài khoản và quyền → 1 | Tài khoản và hồ sơ hiện có; Hồ sơ tổ chức và quyền; Quyền truy cập | F013, F018, F026 |
| P014 | 1 → D1 · Tổ chức, tài khoản và quyền | Hồ sơ tài khoản cập nhật; Trạng thái tổ chức | F014, F019 |
| P015 | 1 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | F015, F023, F030 |
| P016 | D2 · Kho, vùng và tin đăng → 1 | Hồ sơ tin đăng | F020 |
| P017 | 1 → D2 · Kho, vùng và tin đăng | Trạng thái đình chỉ tin đăng | F021 |
| P018 | D4 · Booking, khai báo và giữ chỗ → 1 | Booking liên quan | F022 |
| P019 | D3 · Cấu hình và phiên bản → 1 | Phiên bản cấu hình hiện hành | F027 |
| P020 | 1 → D3 · Cấu hình và phiên bản | Phiên bản cấu hình mới | F028 |
| P021 | D11 · Nhật ký và sự kiện nghiệp vụ → 1 | Nhật ký trạng thái | F029 |

### 2.0 Quản lý tin đăng và ghép nối
| ID cha | Nguồn → đích | Nhãn dữ liệu gộp | Luồng con |
| --- | --- | --- | --- |
| P022 | EE-01 · Host → 2 | Hồ sơ kho và tin đăng | F031 |
| P023 | 2 → EE-01 · Host | Kết quả hồ sơ kho và tin đăng | F032 |
| P024 | EE-04 · Platform Administrator → 2 | Quyết định duyệt tin | F033 |
| P025 | 2 → EE-04 · Platform Administrator | Hồ sơ chờ duyệt tin | F034 |
| P026 | D1 · Tổ chức, tài khoản và quyền → 2 | Quyền truy cập; Hồ sơ Host và Renter | F035, F043 |
| P027 | D2 · Kho, vùng và tin đăng → 2 | Hồ sơ kho hiện có; Thông tin ứng viên | F036, F044 |
| P028 | 2 → D2 · Kho, vùng và tin đăng | Kho và tin đăng cập nhật | F037 |
| P029 | D3 · Cấu hình và phiên bản → 2 | Danh mục và điều kiện; Quy tắc ghép nối; Trọng số và ngưỡng uy tín | F038, F045, F048 |
| P030 | D4 · Booking, khai báo và giữ chỗ → 2 | Booking chiếm chỗ; Dữ liệu chiếm chỗ và hàng gần | F039, F046 |
| P031 | 2 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | F040 |
| P032 | EE-02 · Renter → 2 | Nhu cầu thuê và khai báo | F041 |
| P033 | 2 → EE-02 · Renter | Kết quả kiểm tra khai báo; Kết quả ghép nối | F042, F050 |
| P034 | D9 · Đánh giá và uy tín → 2 | Chỉ số uy tín Host | F049 |

### 3.0 Quản lý booking và hợp đồng
| ID cha | Nguồn → đích | Nhãn dữ liệu gộp | Luồng con |
| --- | --- | --- | --- |
| P035 | EE-01 · Host → 3 | Phản hồi và truy vấn booking; Yêu cầu hợp đồng và chữ ký; Đề nghị và phản hồi thay đổi | F051, F066, F081 |
| P036 | 3 → EE-01 · Host | Kết quả yêu cầu booking; Hồ sơ hợp đồng và lịch tiền; Kết quả thay đổi hợp đồng | F052, F067, F082 |
| P037 | EE-02 · Renter → 3 | Yêu cầu đặt chỗ và truy vấn; Yêu cầu hợp đồng và chữ ký; Đề nghị và phản hồi thay đổi | F053, F068, F083 |
| P038 | 3 → EE-02 · Renter | Kết quả đặt chỗ; Hồ sơ hợp đồng và lịch tiền; Kết quả thay đổi hợp đồng | F054, F069, F084 |
| P039 | D1 · Tổ chức, tài khoản và quyền → 3 | Hồ sơ và quyền các bên; Quyền truy cập | F055, F072, F089 |
| P040 | D2 · Kho, vùng và tin đăng → 3 | Điều kiện kho hiện hành; Điều kiện kho gia hạn | F056, F090 |
| P041 | D3 · Cấu hình và phiên bản → 3 | Quy tắc và tham số hiện hành; Mẫu và điều khoản phiên bản; Quy tắc và mẫu phụ lục | F057, F073, F091 |
| P042 | D4 · Booking, khai báo và giữ chỗ → 3 | Booking và reservation; Booking đã giữ chỗ; Booking và chiếm chỗ | F058, F074, F092 |
| P043 | 3 → D4 · Booking, khai báo và giữ chỗ | Booking và giữ chỗ cập nhật; Booking xác nhận; Booking thay đổi và reservation | F059, F075, F093 |
| P044 | D5 · Hợp đồng và chữ ký → 3 | Tình trạng hợp đồng; Hợp đồng và sự kiện ký; Hợp đồng hiện hành | F060, F076, F094 |
| P045 | 3 → D5 · Hợp đồng và chữ ký | Hợp đồng hủy do hết hạn; Hợp đồng và chữ ký cập nhật; Phụ lục và trạng thái hợp đồng | F061, F077, F095 |
| P046 | D6 · Lịch tiền, giao dịch và hoa hồng → 3 | Khoản đã thu; Lịch và kết quả thu; Lịch tiền và thu thực tế | F062, F078, F096 |
| P047 | 3 → D6 · Lịch tiền, giao dịch và hoa hồng | Nghĩa vụ hết hạn; Lịch thanh toán ban đầu; Nghĩa vụ thay đổi | F063, F079, F097 |
| P048 | 3 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | F065, F080, F098 |
| P049 | EE-08 · E-signature Provider → 3 | Kết quả ký hợp đồng; Kết quả ký phụ lục | F070, F087 |
| P050 | 3 → EE-08 · E-signature Provider | Hợp đồng cần ký; Phụ lục cần ký | F071, F088 |
| P051 | EE-05 · Customer Support → 3 | Căn cứ hỗ trợ chấm dứt | F085 |
| P052 | 3 → EE-05 · Customer Support | Kết quả xử lý thay đổi | F086 |

### 4.0 Quản lý thanh toán và quyết toán
| ID cha | Nguồn → đích | Nhãn dữ liệu gộp | Luồng con |
| --- | --- | --- | --- |
| P053 | EE-02 · Renter → 4 | Yêu cầu thanh toán và tra cứu kỳ; Tiêu chí sao kê | F099, F124 |
| P054 | 4 → EE-02 · Renter | Kết quả thu và kỳ đến hạn; Sao kê Renter | F100, F125 |
| P055 | EE-01 · Host → 4 | Truy vấn kỳ thuê; Tiêu chí sao kê | F101, F122 |
| P056 | 4 → EE-01 · Host | Tình trạng kỳ thuê; Sao kê Host | F102, F123 |
| P057 | EE-07 · Payment Service Provider → 4 | Kết quả thu PSP; Kết quả chi, hoàn và điều chỉnh; Sao kê và kết quả giải tỏa | F103, F112, F130 |
| P058 | 4 → EE-07 · Payment Service Provider | Yêu cầu thu PSP; Lệnh chi, hoàn và điều chỉnh; Lệnh giải tỏa và truy vấn đối soát | F104, F113, F131 |
| P059 | D1 · Tổ chức, tài khoản và quyền → 4 | Quyền truy cập | F105, F114, F132 |
| P060 | D4 · Booking, khai báo và giữ chỗ → 4 | Booking và snapshot; Booking và điều khoản tài chính; Booking và thời hạn claim | F106, F115, F133 |
| P061 | D6 · Lịch tiền, giao dịch và hoa hồng → 4 | Lịch tiền và lệnh thu; Lịch tiền, giao dịch và hoa hồng; Sổ giao dịch và nghĩa vụ | F107, F117, F135 |
| P062 | 4 → D6 · Lịch tiền, giao dịch và hoa hồng | Kết quả thu và nghĩa vụ; Giao dịch và hoa hồng cập nhật; Đối soát và giao dịch xử lý | F108, F118, F136 |
| P063 | 4 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | F109, F121, F139 |
| P064 | EE-06 · Finance / Operations → 4 | Yêu cầu xử lý chi và điều chỉnh; Yêu cầu đối soát và xử lý | F110, F128 |
| P065 | 4 → EE-06 · Finance / Operations | Kết quả chi và điều chỉnh; Sao kê và chênh lệch | F111, F129 |
| P066 | D5 · Hợp đồng và chữ ký → 4 | Điều khoản hợp đồng | F116 |
| P067 | D7 · Bàn giao và bằng chứng → 4 | Kết quả bàn giao | F119 |
| P068 | D8 · Incident, Dispute và khoản giữ → 4 | Tranh chấp và khoản giữ; Kết luận tranh chấp và hold | F120, F137 |
| P069 | EE-05 · Customer Support → 4 | Kết quả phân bổ khoản giữ | F126 |
| P070 | 4 → EE-05 · Customer Support | Kết quả giải tỏa | F127 |
| P071 | 4 → D4 · Booking, khai báo và giữ chỗ | Booking hoàn tất | F134 |
| P072 | 4 → D8 · Incident, Dispute và khoản giữ | Khoản giữ cập nhật | F138 |

### 5.0 Quản lý bàn giao
| ID cha | Nguồn → đích | Nhãn dữ liệu gộp | Luồng con |
| --- | --- | --- | --- |
| P073 | EE-01 · Host → 5 | Phản hồi lịch và yêu cầu mã; Xác nhận và bảo lưu | F140, F151 |
| P074 | 5 → EE-01 · Host | Lịch và mã bàn giao; Kết quả bàn giao | F141, F152 |
| P075 | EE-02 · Renter → 5 | Đề nghị lịch và hiện diện; Số liệu và xác nhận bàn giao | F142, F153 |
| P076 | 5 → EE-02 · Renter | Lịch và mã bàn giao; Hồ sơ bàn giao và đối chiếu | F143, F154 |
| P077 | EE-03 · Nhân sự kho Host → 5 | Mã và thông tin quét; Số liệu và xác nhận bàn giao | F144, F155 |
| P078 | 5 → EE-03 · Nhân sự kho Host | Kết quả xác thực mã; Hồ sơ bàn giao và đối chiếu | F145, F156 |
| P079 | D1 · Tổ chức, tài khoản và quyền → 5 | Quyền truy cập | F146, F159, F168 |
| P080 | D4 · Booking, khai báo và giữ chỗ → 5 | Điều kiện booking; Khai báo booking và điều kiện; Booking và reservation | F147, F160, F169 |
| P081 | D7 · Bàn giao và bằng chứng → 5 | Phiên và mã hiện tại; Bản ghi và xác nhận hiện có; Kết quả check-out | F148, F162, F171 |
| P082 | 5 → D7 · Bàn giao và bằng chứng | Phiên bàn giao cập nhật; Bản ghi bàn giao xác nhận | F149, F163 |
| P083 | 5 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | F150, F165, F172 |
| P084 | EE-05 · Customer Support → 5 | Ghi chú xử lý bất đồng; Căn cứ xử lý quá hạn | F157, F166 |
| P085 | 5 → EE-05 · Customer Support | Hồ sơ bất đồng; Hồ sơ quá hạn và xung đột | F158, F167 |
| P086 | 5 → D4 · Booking, khai báo và giữ chỗ | Booking nhập kho; Booking trả kho | F161, F170 |
| P087 | 5 → D8 · Incident, Dispute và khoản giữ | Dispute do bất đồng | F164 |

### 6.0 Quản lý sự cố và tranh chấp
| ID cha | Nguồn → đích | Nhãn dữ liệu gộp | Luồng con |
| --- | --- | --- | --- |
| P088 | EE-01 · Host → 6 | Hồ sơ sự cố và khiếu nại; Phản hồi và ý kiến hòa giải | F173, F189 |
| P089 | 6 → EE-01 · Host | Hồ sơ tiếp nhận; Hồ sơ và kết quả tranh chấp | F174, F190 |
| P090 | EE-02 · Renter → 6 | Hồ sơ sự cố và khiếu nại; Phản hồi và ý kiến hòa giải | F175, F191 |
| P091 | 6 → EE-02 · Renter | Hồ sơ tiếp nhận; Hồ sơ và kết quả tranh chấp | F176, F192 |
| P092 | EE-05 · Customer Support → 6 | Tiếp nhận, phân công và xác minh; Đề xuất và căn cứ hòa giải | F177, F193 |
| P093 | 6 → EE-05 · Customer Support | Hồ sơ xử lý và khoản giữ; Hồ sơ hòa giải | F178, F194 |
| P094 | EE-07 · Payment Service Provider → 6 | Kết quả giữ tiền | F179 |
| P095 | 6 → EE-07 · Payment Service Provider | Lệnh giữ tiền | F180 |
| P096 | D1 · Tổ chức, tài khoản và quyền → 6 | Quyền truy cập | F181, F195 |
| P097 | D4 · Booking, khai báo và giữ chỗ → 6 | Booking và claim window; Booking liên quan | F182, F196 |
| P098 | D6 · Lịch tiền, giao dịch và hoa hồng → 6 | Cọc và giao dịch | F183 |
| P099 | 6 → D6 · Lịch tiền, giao dịch và hoa hồng | Giao dịch giữ tiền | F184 |
| P100 | D7 · Bàn giao và bằng chứng → 6 | Hồ sơ bàn giao liên quan | F185 |
| P101 | D8 · Incident, Dispute và khoản giữ → 6 | Hồ sơ và hold hiện tại; Hồ sơ tranh chấp và khoản giữ | F186, F197 |
| P102 | 6 → D8 · Incident, Dispute và khoản giữ | Hồ sơ incident/dispute/hold; Kết quả hòa giải và xử lý | F187, F198 |
| P103 | 6 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | F188, F199 |

### 7.0 Quản lý đánh giá, thông báo và báo cáo
| ID cha | Nguồn → đích | Nhãn dữ liệu gộp | Luồng con |
| --- | --- | --- | --- |
| P104 | EE-01 · Host → 7 | Đánh giá và truy vấn uy tín | F200 |
| P105 | 7 → EE-01 · Host | Đánh giá và chỉ số Host; Thông báo nghiệp vụ | F201, F213 |
| P106 | EE-02 · Renter → 7 | Đánh giá và truy vấn uy tín | F202 |
| P107 | 7 → EE-02 · Renter | Đánh giá và chỉ số Renter; Thông báo nghiệp vụ | F203, F214 |
| P108 | EE-04 · Platform Administrator → 7 | Quyết định gỡ đánh giá; Tiêu chí báo cáo vận hành | F204, F223 |
| P109 | 7 → EE-04 · Platform Administrator | Kết quả kiểm duyệt đánh giá; Báo cáo vận hành và doanh thu | F205, F224 |
| P110 | D1 · Tổ chức, tài khoản và quyền → 7 | Quyền truy cập; Thông tin người nhận | F206, F219, F227 |
| P111 | D3 · Cấu hình và phiên bản → 7 | Ngưỡng uy tín | F207 |
| P112 | D4 · Booking, khai báo và giữ chỗ → 7 | Booking và lịch sử phản hồi; Số liệu booking | F208, F228 |
| P113 | D8 · Incident, Dispute và khoản giữ → 7 | Thống kê tranh chấp; Số liệu tranh chấp | F209, F230 |
| P114 | D9 · Đánh giá và uy tín → 7 | Review hiện có | F210 |
| P115 | 7 → D9 · Đánh giá và uy tín | Review và uy tín cập nhật | F211 |
| P116 | 7 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | F212 |
| P117 | 7 → EE-03 · Nhân sự kho Host | Thông báo nghiệp vụ | F215 |
| P118 | 7 → EE-05 · Customer Support | Thông báo nghiệp vụ | F216 |
| P119 | EE-09 · Notification Gateway → 7 | Kết quả gửi | F217 |
| P120 | 7 → EE-09 · Notification Gateway | Nội dung thông báo | F218 |
| P121 | D11 · Nhật ký và sự kiện nghiệp vụ → 7 | Sự kiện nghiệp vụ; Lịch sử nghiệp vụ | F220, F231 |
| P122 | D10 · Thông báo và kết quả gửi → 7 | Thông báo và lần gửi | F221 |
| P123 | 7 → D10 · Thông báo và kết quả gửi | Thông báo và kết quả gửi cập nhật | F222 |
| P124 | EE-06 · Finance / Operations → 7 | Tiêu chí báo cáo tài chính | F225 |
| P125 | 7 → EE-06 · Finance / Operations | Báo cáo tài chính | F226 |
| P126 | D6 · Lịch tiền, giao dịch và hoa hồng → 7 | Số liệu tài chính | F229 |

## 7. Data Flow Dictionary – thành phần dữ liệu logic
Tên trường dưới đây là thành phần thông tin ở mức phân tích, không khóa tên cột SQL hoặc payload API. Dữ liệu nhận dạng/quyền, mã đối tượng và thời điểm được hiểu là thuộc ngữ cảnh xử lý khi cần; mật khẩu chỉ đi vào xử lý xác thực, không lưu plaintext. Tệp được biểu diễn bằng nội dung hoặc tham chiếu có quyền truy cập.

### Diagram 1 — Quản lý tổ chức và quản trị
| Mã | Nguồn → đích | Tên luồng | Thành phần |
| --- | --- | --- | --- |
| F001 | EE-01 · Host → 1.1 | Thông tin xác thực; hồ sơ đăng ký, thành viên | email, mật khẩu, yêu cầu kết thúc phiên, mã doanh nghiệp, tên, địa chỉ, đại diện, vai trò, tài liệu, quyền thành viên |
| F002 | 1.1 → EE-01 · Host | Kết quả xác thực; hồ sơ thành viên | phiên, lỗi, hồ sơ tiếp nhận, trạng thái xác minh, danh sách thành viên và quyền |
| F003 | EE-02 · Renter → 1.1 | Thông tin xác thực; hồ sơ đăng ký, thành viên | email, mật khẩu, yêu cầu kết thúc phiên, mã doanh nghiệp, tên, địa chỉ, đại diện, vai trò, tài liệu, quyền thành viên |
| F004 | 1.1 → EE-02 · Renter | Kết quả xác thực; hồ sơ thành viên | phiên, lỗi, hồ sơ tiếp nhận, trạng thái xác minh, danh sách thành viên và quyền |
| F005 | EE-03 · Nhân sự kho Host → 1.1 | Thông tin xác thực | email, mật khẩu, yêu cầu kết thúc phiên |
| F006 | 1.1 → EE-03 · Nhân sự kho Host | Kết quả xác thực | phiên hoặc lỗi xác thực |
| F007 | EE-04 · Platform Administrator → 1.1 | Thông tin xác thực | email, mật khẩu, yêu cầu kết thúc phiên |
| F008 | 1.1 → EE-04 · Platform Administrator | Kết quả xác thực | phiên hoặc lỗi xác thực |
| F009 | EE-05 · Customer Support → 1.1 | Thông tin xác thực | email, mật khẩu, yêu cầu kết thúc phiên |
| F010 | 1.1 → EE-05 · Customer Support | Kết quả xác thực | phiên hoặc lỗi xác thực |
| F011 | EE-06 · Finance / Operations → 1.1 | Thông tin xác thực | email, mật khẩu, yêu cầu kết thúc phiên |
| F012 | 1.1 → EE-06 · Finance / Operations | Kết quả xác thực | phiên hoặc lỗi xác thực |
| F013 | D1 · Tổ chức, tài khoản và quyền → 1.1 | Tài khoản và hồ sơ hiện có | email, mã doanh nghiệp, hash mật khẩu, tổ chức, quyền, phiên |
| F014 | 1.1 → D1 · Tổ chức, tài khoản và quyền | Hồ sơ tài khoản cập nhật | tổ chức Pending Verification, thành viên, tài liệu xác minh, hash mật khẩu, phiên và quyền |
| F015 | 1.1 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F016 | EE-04 · Platform Administrator → 1.2 | Quyết định xét duyệt và đình chỉ | mã tổ chức hoặc tin đăng, kết quả, lý do |
| F017 | 1.2 → EE-04 · Platform Administrator | Hàng đợi và kết quả xét duyệt | hồ sơ pháp nhân, quyết định, trạng thái |
| F018 | D1 · Tổ chức, tài khoản và quyền → 1.2 | Hồ sơ tổ chức và quyền | tài liệu, vai trò, trạng thái, quyền Admin |
| F019 | 1.2 → D1 · Tổ chức, tài khoản và quyền | Trạng thái tổ chức | Verified, Rejected, Suspended, vai trò |
| F020 | D2 · Kho, vùng và tin đăng → 1.2 | Hồ sơ tin đăng | listing, tài liệu, trạng thái |
| F021 | 1.2 → D2 · Kho, vùng và tin đăng | Trạng thái đình chỉ tin đăng | listing, trạng thái, lý do |
| F022 | D4 · Booking, khai báo và giữ chỗ → 1.2 | Booking liên quan | mã booking, trạng thái, nghĩa vụ cũ |
| F023 | 1.2 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F024 | EE-04 · Platform Administrator → 1.3 | Cấu hình và tiêu chí tra cứu | G1–G4, ma trận, tham số, trọng số, mẫu hợp đồng, ngày hiệu lực, bộ lọc log |
| F025 | 1.3 → EE-04 · Platform Administrator | Phiên bản cấu hình và nhật ký | kết quả kiểm tra, phiên bản, bản ghi log |
| F026 | D1 · Tổ chức, tài khoản và quyền → 1.3 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F027 | D3 · Cấu hình và phiên bản → 1.3 | Phiên bản cấu hình hiện hành | ma trận, danh mục, tham số, trọng số, mẫu |
| F028 | 1.3 → D3 · Cấu hình và phiên bản | Phiên bản cấu hình mới | giá trị, ngày hiệu lực, mã phiên bản |
| F029 | D11 · Nhật ký và sự kiện nghiệp vụ → 1.3 | Nhật ký trạng thái | đối tượng, từ/sang, chủ thể, thời điểm, lý do |
| F030 | 1.3 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |

### Diagram 2 — Quản lý tin đăng và ghép nối
| Mã | Nguồn → đích | Tên luồng | Thành phần |
| --- | --- | --- | --- |
| F031 | EE-01 · Host → 2.1 | Hồ sơ kho và tin đăng | địa chỉ, tọa độ, vùng, diện tích, ngày, giá, cọc, nhiệt độ, nhóm hàng, dịch vụ, tài liệu, yêu cầu sửa/duyệt/tạm dừng/đóng |
| F032 | 2.1 → EE-01 · Host | Kết quả hồ sơ kho và tin đăng | mã kho, listing, trạng thái, lý do |
| F033 | EE-04 · Platform Administrator → 2.1 | Quyết định duyệt tin | mã listing, quyết định, lý do |
| F034 | 2.1 → EE-04 · Platform Administrator | Hồ sơ chờ duyệt tin | listing, tài liệu, kết quả |
| F035 | D1 · Tổ chức, tài khoản và quyền → 2.1 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F036 | D2 · Kho, vùng và tin đăng → 2.1 | Hồ sơ kho hiện có | vùng, tài liệu, thời hạn, listing |
| F037 | 2.1 → D2 · Kho, vùng và tin đăng | Kho và tin đăng cập nhật | warehouse, vùng, listing, tài liệu, trạng thái |
| F038 | D3 · Cấu hình và phiên bản → 2.1 | Danh mục và điều kiện | nhóm hàng, phiên bản cấu hình |
| F039 | D4 · Booking, khai báo và giữ chỗ → 2.1 | Booking chiếm chỗ | reservation, thời gian, trạng thái |
| F040 | 2.1 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F041 | EE-02 · Renter → 2.2 | Nhu cầu thuê và khai báo | ngày, m², địa lý, nhóm hàng, nhiệt độ, chứng nhận, dịch vụ, ngân sách, ưu tiên |
| F042 | 2.2 → EE-02 · Renter | Kết quả kiểm tra khai báo | lỗi trường, X-EXCL hoặc nhu cầu hợp lệ |
| F043 | D1 · Tổ chức, tài khoản và quyền → 2.2 | Hồ sơ Host và Renter | tổ chức, quyền, trạng thái |
| F044 | D2 · Kho, vùng và tin đăng → 2.2 | Thông tin ứng viên | vùng, diện tích, ngày, giá, nhóm hàng, nhiệt độ, hồ sơ, tọa độ, dịch vụ |
| F045 | D3 · Cấu hình và phiên bản → 2.2 | Quy tắc ghép nối | ma trận, nhóm hàng, phiên bản |
| F046 | D4 · Booking, khai báo và giữ chỗ → 2.2 | Dữ liệu chiếm chỗ và hàng gần | reservation, ngày, trạng thái, nhóm hàng |
| F047 | 2.2 → 2.3 | Kết quả lọc | nhu cầu, danh sách đạt, mã loại, diện tích trống, khoảng cách, giá, dịch vụ |
| F048 | D3 · Cấu hình và phiên bản → 2.3 | Trọng số và ngưỡng uy tín | bộ trọng số, N_review, phiên bản |
| F049 | D9 · Đánh giá và uy tín → 2.3 | Chỉ số uy tín Host | điểm trung bình, số review hợp lệ |
| F050 | 2.3 → EE-02 · Renter | Kết quả ghép nối | danh sách xếp hạng, điểm thành phần, lý do, cảnh báo ngân sách, thống kê loại, gợi ý |

### Diagram 3 — Quản lý booking và hợp đồng
| Mã | Nguồn → đích | Tên luồng | Thành phần |
| --- | --- | --- | --- |
| F051 | EE-01 · Host → 3.1 | Phản hồi và truy vấn booking | mã booking, chấp nhận/từ chối, lý do, bộ lọc |
| F052 | 3.1 → EE-01 · Host | Kết quả yêu cầu booking | danh sách, hồ sơ, trạng thái, deadline, liên hệ theo quyền |
| F053 | EE-02 · Renter → 3.1 | Yêu cầu đặt chỗ và truy vấn | listing, ngày, m², dòng hàng, giá trị, rút yêu cầu, bộ lọc |
| F054 | 3.1 → EE-02 · Renter | Kết quả đặt chỗ | booking, trạng thái, mã loại, deadline, liên hệ theo quyền |
| F055 | D1 · Tổ chức, tài khoản và quyền → 3.1 | Hồ sơ và quyền các bên | tổ chức, trạng thái, vai trò, liên hệ |
| F056 | D2 · Kho, vùng và tin đăng → 3.1 | Điều kiện kho hiện hành | listing, vùng, giá, hồ sơ, nhóm hàng, nhiệt độ, vị trí |
| F057 | D3 · Cấu hình và phiên bản → 3.1 | Quy tắc và tham số hiện hành | C0, ma trận, trọng số, r, T_response, T_hold, mẫu, f, mốc |
| F058 | D4 · Booking, khai báo và giữ chỗ → 3.1 | Booking và reservation | booking, dòng hàng, hạn, trạng thái, chiếm chỗ |
| F059 | 3.1 → D4 · Booking, khai báo và giữ chỗ | Booking và giữ chỗ cập nhật | Requested, Accepted, Rejected, Withdrawn, Expired, Match Check Result, snapshot, reservation |
| F060 | D5 · Hợp đồng và chữ ký → 3.1 | Tình trạng hợp đồng | mã, trạng thái, chữ ký |
| F061 | 3.1 → D5 · Hợp đồng và chữ ký | Hợp đồng hủy do hết hạn | mã hợp đồng, trạng thái Cancelled |
| F062 | D6 · Lịch tiền, giao dịch và hoa hồng → 3.1 | Khoản đã thu | lịch, số tiền, kết quả PSP |
| F063 | 3.1 → D6 · Lịch tiền, giao dịch và hoa hồng | Nghĩa vụ hết hạn | khoản hủy chưa thu, căn cứ hoàn tiền |
| F064 | 3.1 → 3.2 | Dữ liệu giao kết đã chấp nhận | booking_id, snapshot, mẫu, giá, kỳ, cọc |
| F065 | 3.1 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F066 | EE-01 · Host → 3.2 | Yêu cầu hợp đồng và chữ ký | mã hợp đồng, người ký, yêu cầu xem/tải, chứng nhận bảo hiểm, truy vấn lịch |
| F067 | 3.2 → EE-01 · Host | Hồ sơ hợp đồng và lịch tiền | bản xem, PDF, dấu vết ký, trạng thái, bảo hiểm, lịch kỳ/cọc |
| F068 | EE-02 · Renter → 3.2 | Yêu cầu hợp đồng và chữ ký | mã hợp đồng, người ký, yêu cầu xem/tải, chứng nhận bảo hiểm, truy vấn lịch |
| F069 | 3.2 → EE-02 · Renter | Hồ sơ hợp đồng và lịch tiền | bản xem, PDF, dấu vết ký, trạng thái, bảo hiểm, lịch kỳ/cọc |
| F070 | EE-08 · E-signature Provider → 3.2 | Kết quả ký hợp đồng | trạng thái, PDF, mã tham chiếu, dấu vết |
| F071 | 3.2 → EE-08 · E-signature Provider | Hợp đồng cần ký | mã, phiên bản, tài liệu, người ký |
| F072 | D1 · Tổ chức, tài khoản và quyền → 3.2 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F073 | D3 · Cấu hình và phiên bản → 3.2 | Mẫu và điều khoản phiên bản | mẫu hợp đồng, tham số snapshot |
| F074 | D4 · Booking, khai báo và giữ chỗ → 3.2 | Booking đã giữ chỗ | snapshot, hạn giữ, trạng thái |
| F075 | 3.2 → D4 · Booking, khai báo và giữ chỗ | Booking xác nhận | Confirmed khi đủ chữ ký và cọc + kỳ đầu Paid |
| F076 | D5 · Hợp đồng và chữ ký → 3.2 | Hợp đồng và sự kiện ký | bản dự thảo, chữ ký, PDF, hash |
| F077 | 3.2 → D5 · Hợp đồng và chữ ký | Hợp đồng và chữ ký cập nhật | Draft, Awaiting Signatures, Fully Executed, Active, PDF/hash, bảo hiểm |
| F078 | D6 · Lịch tiền, giao dịch và hoa hồng → 3.2 | Lịch và kết quả thu | kỳ, cọc, trạng thái Paid |
| F079 | 3.2 → D6 · Lịch tiền, giao dịch và hoa hồng | Lịch thanh toán ban đầu | kỳ, ngày, số tiền, cọc, trạng thái |
| F080 | 3.2 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F081 | EE-01 · Host → 3.3 | Đề nghị và phản hồi thay đổi | ngày kết thúc mới, chữ ký, bên hủy, lý do, căn cứ |
| F082 | 3.3 → EE-01 · Host | Kết quả thay đổi hợp đồng | phụ lục, trạng thái gia hạn/hủy/chấm dứt |
| F083 | EE-02 · Renter → 3.3 | Đề nghị và phản hồi thay đổi | ngày kết thúc mới, chữ ký, bên hủy, lý do, căn cứ |
| F084 | 3.3 → EE-02 · Renter | Kết quả thay đổi hợp đồng | phụ lục, trạng thái gia hạn/hủy/chấm dứt |
| F085 | EE-05 · Customer Support → 3.3 | Căn cứ hỗ trợ chấm dứt | thỏa thuận, lý do, quyết định ngoài |
| F086 | 3.3 → EE-05 · Customer Support | Kết quả xử lý thay đổi | trạng thái, nghĩa vụ |
| F087 | EE-08 · E-signature Provider → 3.3 | Kết quả ký phụ lục | trạng thái, PDF, dấu vết, mã tham chiếu |
| F088 | 3.3 → EE-08 · E-signature Provider | Phụ lục cần ký | mã, phiên bản, người ký, tài liệu |
| F089 | D1 · Tổ chức, tài khoản và quyền → 3.3 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F090 | D2 · Kho, vùng và tin đăng → 3.3 | Điều kiện kho gia hạn | vùng, hồ sơ, ngày, chính sách |
| F091 | D3 · Cấu hình và phiên bản → 3.3 | Quy tắc và mẫu phụ lục | ma trận, cấu hình, phiên bản |
| F092 | D4 · Booking, khai báo và giữ chỗ → 3.3 | Booking và chiếm chỗ | ngày, trạng thái, snapshot, reservation, hàng gần |
| F093 | 3.3 → D4 · Booking, khai báo và giữ chỗ | Booking thay đổi và reservation | end, giữ gia hạn, Cancelled/Terminated, nhả phần bổ sung hoặc giữ đến checkout |
| F094 | D5 · Hợp đồng và chữ ký → 3.3 | Hợp đồng hiện hành | điều khoản, phụ lục, trạng thái |
| F095 | 3.3 → D5 · Hợp đồng và chữ ký | Phụ lục và trạng thái hợp đồng | Draft, ký, Executed/Expired, Cancelled/Terminated |
| F096 | D6 · Lịch tiền, giao dịch và hoa hồng → 3.3 | Lịch tiền và thu thực tế | kỳ, cọc, khoản đã thu |
| F097 | 3.3 → D6 · Lịch tiền, giao dịch và hoa hồng | Nghĩa vụ thay đổi | kỳ tăng thêm, khoản hủy, căn cứ hoàn/phí hủy |
| F098 | 3.3 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |

### Diagram 4 — Quản lý thanh toán và quyết toán
| Mã | Nguồn → đích | Tên luồng | Thành phần |
| --- | --- | --- | --- |
| F099 | EE-02 · Renter → 4.1 | Yêu cầu thanh toán và tra cứu kỳ | mã khoản, mã booking, số tiền |
| F100 | 4.1 → EE-02 · Renter | Kết quả thu và kỳ đến hạn | Pending, Paid, Failed, Due/Overdue |
| F101 | EE-01 · Host → 4.1 | Truy vấn kỳ thuê | mã booking, kỳ |
| F102 | 4.1 → EE-01 · Host | Tình trạng kỳ thuê | Due/Overdue, quyền yêu cầu chấm dứt |
| F103 | EE-07 · Payment Service Provider → 4.1 | Kết quả thu PSP | mã nghiệp vụ, mã PSP, số tiền, trạng thái |
| F104 | 4.1 → EE-07 · Payment Service Provider | Yêu cầu thu PSP | mã nghiệp vụ, khoản, số tiền, bên trả |
| F105 | D1 · Tổ chức, tài khoản và quyền → 4.1 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F106 | D4 · Booking, khai báo và giữ chỗ → 4.1 | Booking và snapshot | trạng thái, hạn, điều khoản |
| F107 | D6 · Lịch tiền, giao dịch và hoa hồng → 4.1 | Lịch tiền và lệnh thu | mã khoản, hạn, trạng thái, giao dịch |
| F108 | 4.1 → D6 · Lịch tiền, giao dịch và hoa hồng | Kết quả thu và nghĩa vụ | giao dịch Pending/Succeeded/Failed, Paid/Due/Overdue, căn cứ hoàn thu muộn |
| F109 | 4.1 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F110 | EE-06 · Finance / Operations → 4.2 | Yêu cầu xử lý chi và điều chỉnh | mã giao dịch, khoản, căn cứ xử lý |
| F111 | 4.2 → EE-06 · Finance / Operations | Kết quả chi và điều chỉnh | trạng thái, hoa hồng, khoản thu hồi |
| F112 | EE-07 · Payment Service Provider → 4.2 | Kết quả chi, hoàn và điều chỉnh | mã nghiệp vụ, mã PSP, số tiền, trạng thái |
| F113 | 4.2 → EE-07 · Payment Service Provider | Lệnh chi, hoàn và điều chỉnh | mã, số tiền, người nhận, loại lệnh |
| F114 | D1 · Tổ chức, tài khoản và quyền → 4.2 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F115 | D4 · Booking, khai báo và giữ chỗ → 4.2 | Booking và điều khoản tài chính | snapshot, r, trạng thái, deadline claim, căn cứ hủy |
| F116 | D5 · Hợp đồng và chữ ký → 4.2 | Điều khoản hợp đồng | snapshot và kết quả thay đổi |
| F117 | D6 · Lịch tiền, giao dịch và hoa hồng → 4.2 | Lịch tiền, giao dịch và hoa hồng | Paid, thu/hoàn, lệnh cũ, khoản chưa thu, đối soát |
| F118 | 4.2 → D6 · Lịch tiền, giao dịch và hoa hồng | Giao dịch và hoa hồng cập nhật | Calculated/Settled/Adjusted, lệnh chi/hoàn/thu hồi, số tiền, trạng thái |
| F119 | D7 · Bàn giao và bằng chứng → 4.2 | Kết quả bàn giao | check-in, check-out, discrepancy |
| F120 | D8 · Incident, Dispute và khoản giữ → 4.2 | Tranh chấp và khoản giữ | dispute mở, phạm vi chặn, khoản giữ, kết luận |
| F121 | 4.2 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F122 | EE-01 · Host → 4.3 | Tiêu chí sao kê | booking, kỳ, khoảng ngày |
| F123 | 4.3 → EE-01 · Host | Sao kê Host | thu/chi/hoàn, phí, mã PSP, trạng thái |
| F124 | EE-02 · Renter → 4.3 | Tiêu chí sao kê | booking, kỳ, khoảng ngày |
| F125 | 4.3 → EE-02 · Renter | Sao kê Renter | thu/hoàn/cọc, mã PSP, trạng thái |
| F126 | EE-05 · Customer Support → 4.3 | Kết quả phân bổ khoản giữ | mã hold, căn cứ đồng thuận/quyết định |
| F127 | 4.3 → EE-05 · Customer Support | Kết quả giải tỏa | hold, lệnh, trạng thái |
| F128 | EE-06 · Finance / Operations → 4.3 | Yêu cầu đối soát và xử lý | mã giao dịch, sao kê, quyết định thử lại, phân bổ |
| F129 | 4.3 → EE-06 · Finance / Operations | Sao kê và chênh lệch | kết quả đối soát, giao dịch, kết quả xử lý |
| F130 | EE-07 · Payment Service Provider → 4.3 | Sao kê và kết quả giải tỏa | mã PSP, trạng thái, số tiền, sao kê |
| F131 | 4.3 → EE-07 · Payment Service Provider | Lệnh giải tỏa và truy vấn đối soát | mã lệnh, hold, số tiền, người nhận, truy vấn, lệnh thử lại hợp lệ |
| F132 | D1 · Tổ chức, tài khoản và quyền → 4.3 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F133 | D4 · Booking, khai báo và giữ chỗ → 4.3 | Booking và thời hạn claim | trạng thái, deadline |
| F134 | 4.3 → D4 · Booking, khai báo và giữ chỗ | Booking hoàn tất | Completed nếu đủ điều kiện |
| F135 | D6 · Lịch tiền, giao dịch và hoa hồng → 4.3 | Sổ giao dịch và nghĩa vụ | khoản, giao dịch, hoa hồng, số dư, mã PSP |
| F136 | 4.3 → D6 · Lịch tiền, giao dịch và hoa hồng | Đối soát và giao dịch xử lý | chênh lệch, kết quả, lệnh thử lại, giải tỏa, số dư |
| F137 | D8 · Incident, Dispute và khoản giữ → 4.3 | Kết luận tranh chấp và hold | căn cứ, số còn giữ, trạng thái |
| F138 | 4.3 → D8 · Incident, Dispute và khoản giữ | Khoản giữ cập nhật | số giải tỏa, kết quả PSP, trạng thái |
| F139 | 4.3 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |

### Diagram 5 — Quản lý bàn giao
| Mã | Nguồn → đích | Tên luồng | Thành phần |
| --- | --- | --- | --- |
| F140 | EE-01 · Host → 5.1 | Phản hồi lịch và yêu cầu mã | booking, khung giờ, loại phiên, yêu cầu cấp lại |
| F141 | 5.1 → EE-01 · Host | Lịch và mã bàn giao | khung giờ, session, QR, hạn, kết quả |
| F142 | EE-02 · Renter → 5.1 | Đề nghị lịch và hiện diện | booking, khung giờ, loại phiên, yêu cầu mã, xác nhận có mặt |
| F143 | 5.1 → EE-02 · Renter | Lịch và mã bàn giao | khung giờ, session, QR, hạn, kết quả |
| F144 | EE-03 · Nhân sự kho Host → 5.1 | Mã và thông tin quét | QR, thiết bị, người quét |
| F145 | 5.1 → EE-03 · Nhân sự kho Host | Kết quả xác thực mã | session, trạng thái, lỗi |
| F146 | D1 · Tổ chức, tài khoản và quyền → 5.1 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F147 | D4 · Booking, khai báo và giữ chỗ → 5.1 | Điều kiện booking | trạng thái, ngày bắt đầu/kết thúc, T_qr snapshot |
| F148 | D7 · Bàn giao và bằng chứng → 5.1 | Phiên và mã hiện tại | loại, lịch, mã, hạn, đã dùng |
| F149 | 5.1 → D7 · Bàn giao và bằng chứng | Phiên bàn giao cập nhật | lịch, mã, hạn, trạng thái Issued/Opened, dấu vết quét |
| F150 | 5.1 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F151 | EE-01 · Host → 5.2 | Xác nhận và bảo lưu | booking, phiên bản, xác thực lại, xác nhận/từ chối |
| F152 | 5.2 → EE-01 · Host | Kết quả bàn giao | bản ghi, chênh lệch, xác nhận, trạng thái |
| F153 | EE-02 · Renter → 5.2 | Số liệu và xác nhận bàn giao | dòng hàng, số lượng, khối lượng, checklist, ảnh, ghi chú, phiên bản, xác thực lại, bảo lưu |
| F154 | 5.2 → EE-02 · Renter | Hồ sơ bàn giao và đối chiếu | bản check-in, số liệu, bằng chứng, chênh lệch, trạng thái |
| F155 | EE-03 · Nhân sự kho Host → 5.2 | Số liệu và xác nhận bàn giao | dòng hàng, số lượng, khối lượng, checklist, ảnh, ghi chú, phiên bản, xác thực lại, bảo lưu |
| F156 | 5.2 → EE-03 · Nhân sự kho Host | Hồ sơ bàn giao và đối chiếu | bản check-in, số liệu, bằng chứng, chênh lệch, trạng thái |
| F157 | EE-05 · Customer Support → 5.2 | Ghi chú xử lý bất đồng | căn cứ, ghi chú, thỏa thuận nhận lại |
| F158 | 5.2 → EE-05 · Customer Support | Hồ sơ bất đồng | phiên, bằng chứng, chênh lệch, kết quả |
| F159 | D1 · Tổ chức, tài khoản và quyền → 5.2 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F160 | D4 · Booking, khai báo và giữ chỗ → 5.2 | Khai báo booking và điều kiện | dòng hàng, trạng thái, N_photo snapshot |
| F161 | 5.2 → D4 · Booking, khai báo và giữ chỗ | Booking nhập kho | In Storage khi đủ xác nhận |
| F162 | D7 · Bàn giao và bằng chứng → 5.2 | Bản ghi và xác nhận hiện có | check-in, phiên bản, evidence, confirmation |
| F163 | 5.2 → D7 · Bàn giao và bằng chứng | Bản ghi bàn giao xác nhận | số liệu, checklist, ảnh/hash, phiên bản, xác nhận, bảo lưu, discrepancy |
| F164 | 5.2 → D8 · Incident, Dispute và khoản giữ | Dispute do bất đồng | booking, phiên, lý do, bằng chứng, trạng thái |
| F165 | 5.2 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F166 | EE-05 · Customer Support → 5.3 | Căn cứ xử lý quá hạn | booking, ghi chú, thỏa thuận |
| F167 | 5.3 → EE-05 · Customer Support | Hồ sơ quá hạn và xung đột | booking chưa trả, booking kế tiếp, cảnh báo |
| F168 | D1 · Tổ chức, tài khoản và quyền → 5.3 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F169 | D4 · Booking, khai báo và giữ chỗ → 5.3 | Booking và reservation | trạng thái, end, thời hạn, booking kế tiếp |
| F170 | 5.3 → D4 · Booking, khai báo và giữ chỗ | Booking trả kho | Checked-out, deadline claim, kết thúc chiếm chỗ hoặc giữ quá hạn |
| F171 | D7 · Bàn giao và bằng chứng → 5.3 | Kết quả check-out | hai xác nhận, phiên bản, thời điểm |
| F172 | 5.3 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |

### Diagram 6 — Quản lý sự cố và tranh chấp
| Mã | Nguồn → đích | Tên luồng | Thành phần |
| --- | --- | --- | --- |
| F173 | EE-01 · Host → 6.1 | Hồ sơ sự cố và khiếu nại | booking, mô tả, thời điểm, loại, giá trị, bằng chứng, truy vấn |
| F174 | 6.1 → EE-01 · Host | Hồ sơ tiếp nhận | incident, dispute, trạng thái, kết quả ngoài hạn |
| F175 | EE-02 · Renter → 6.1 | Hồ sơ sự cố và khiếu nại | booking, mô tả, thời điểm, loại, giá trị, bằng chứng, truy vấn |
| F176 | 6.1 → EE-02 · Renter | Hồ sơ tiếp nhận | incident, dispute, trạng thái, kết quả ngoài hạn |
| F177 | EE-05 · Customer Support → 6.1 | Tiếp nhận, phân công và xác minh | hồ sơ, người xử lý, giá trị xác minh, ghi chú, đóng incident |
| F178 | 6.1 → EE-05 · Customer Support | Hồ sơ xử lý và khoản giữ | incident, dispute, deadline, giá trị, kết quả |
| F179 | EE-07 · Payment Service Provider → 6.1 | Kết quả giữ tiền | mã nghiệp vụ, mã PSP, số tiền, trạng thái |
| F180 | 6.1 → EE-07 · Payment Service Provider | Lệnh giữ tiền | mã lệnh, hold, số tiền, booking |
| F181 | D1 · Tổ chức, tài khoản và quyền → 6.1 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F182 | D4 · Booking, khai báo và giữ chỗ → 6.1 | Booking và claim window | trạng thái, deadline, quyền, snapshot T_dispute |
| F183 | D6 · Lịch tiền, giao dịch và hoa hồng → 6.1 | Cọc và giao dịch | số đã thu/hoàn, lệnh giữ |
| F184 | 6.1 → D6 · Lịch tiền, giao dịch và hoa hồng | Giao dịch giữ tiền | lệnh, kết quả, mã PSP, số tiền |
| F185 | D7 · Bàn giao và bằng chứng → 6.1 | Hồ sơ bàn giao liên quan | session, discrepancy, evidence |
| F186 | D8 · Incident, Dispute và khoản giữ → 6.1 | Hồ sơ và hold hiện tại | incident, dispute, số đã giữ, trạng thái |
| F187 | 6.1 → D8 · Incident, Dispute và khoản giữ | Hồ sơ incident/dispute/hold | mô tả, chứng cứ, phân công, hạn, giá trị, trạng thái, liên kết |
| F188 | 6.1 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F189 | EE-01 · Host → 6.2 | Phản hồi và ý kiến hòa giải | nội dung, ảnh, yêu cầu rút, xác nhận đề xuất |
| F190 | 6.2 → EE-01 · Host | Hồ sơ và kết quả tranh chấp | phản hồi, đề xuất, hạn, trạng thái |
| F191 | EE-02 · Renter → 6.2 | Phản hồi và ý kiến hòa giải | nội dung, ảnh, yêu cầu rút, xác nhận đề xuất |
| F192 | 6.2 → EE-02 · Renter | Hồ sơ và kết quả tranh chấp | phản hồi, đề xuất, hạn, trạng thái |
| F193 | EE-05 · Customer Support → 6.2 | Đề xuất và căn cứ hòa giải | yêu cầu bổ sung, chứng cứ, kết luận, quyết định ngoài, lý do chuyển/đóng |
| F194 | 6.2 → EE-05 · Customer Support | Hồ sơ hòa giải | bằng chứng, phản hồi, đồng thuận, trạng thái, cảnh báo |
| F195 | D1 · Tổ chức, tài khoản và quyền → 6.2 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F196 | D4 · Booking, khai báo và giữ chỗ → 6.2 | Booking liên quan | các bên, trạng thái, điều khoản |
| F197 | D8 · Incident, Dispute và khoản giữ → 6.2 | Hồ sơ tranh chấp và khoản giữ | deadline, bằng chứng, phản hồi, hold |
| F198 | 6.2 → D8 · Incident, Dispute và khoản giữ | Kết quả hòa giải và xử lý | đề xuất, xác nhận hai bên, căn cứ quyết định ngoài, Resolved/Escalated/Closed nếu đủ điều kiện, phân bổ |
| F199 | 6.2 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |

### Diagram 7 — Quản lý đánh giá, thông báo và báo cáo
| Mã | Nguồn → đích | Tên luồng | Thành phần |
| --- | --- | --- | --- |
| F200 | EE-01 · Host → 7.1 | Đánh giá và truy vấn uy tín | booking, điểm, nhận xét, đối tác |
| F201 | 7.1 → EE-01 · Host | Đánh giá và chỉ số Host | review, điểm, thống kê, nhãn thiếu dữ liệu |
| F202 | EE-02 · Renter → 7.1 | Đánh giá và truy vấn uy tín | booking, điểm, nhận xét, đối tác |
| F203 | 7.1 → EE-02 · Renter | Đánh giá và chỉ số Renter | review, điểm, thống kê, nhãn thiếu dữ liệu |
| F204 | EE-04 · Platform Administrator → 7.1 | Quyết định gỡ đánh giá | review, lý do |
| F205 | 7.1 → EE-04 · Platform Administrator | Kết quả kiểm duyệt đánh giá | review, trạng thái |
| F206 | D1 · Tổ chức, tài khoản và quyền → 7.1 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F207 | D3 · Cấu hình và phiên bản → 7.1 | Ngưỡng uy tín | N_review |
| F208 | D4 · Booking, khai báo và giữ chỗ → 7.1 | Booking và lịch sử phản hồi | Completed, đối tác, yêu cầu, phản hồi |
| F209 | D8 · Incident, Dispute và khoản giữ → 7.1 | Thống kê tranh chấp | booking, dispute |
| F210 | D9 · Đánh giá và uy tín → 7.1 | Review hiện có | review, tác giả, đối tác, điểm, trạng thái |
| F211 | 7.1 → D9 · Đánh giá và uy tín | Review và uy tín cập nhật | điểm, nhận xét, trạng thái, chỉ số |
| F212 | 7.1 → D11 · Nhật ký và sự kiện nghiệp vụ | Bản ghi sự kiện | mã đối tượng, trạng thái trước/sau, chủ thể, thời điểm, lý do, người nhận liên quan |
| F213 | 7.2 → EE-01 · Host | Thông báo nghiệp vụ | nội dung, đối tượng, thời điểm, trạng thái đọc |
| F214 | 7.2 → EE-02 · Renter | Thông báo nghiệp vụ | nội dung, đối tượng, thời điểm, trạng thái đọc |
| F215 | 7.2 → EE-03 · Nhân sự kho Host | Thông báo nghiệp vụ | nội dung, đối tượng, thời điểm, trạng thái đọc |
| F216 | 7.2 → EE-05 · Customer Support | Thông báo nghiệp vụ | nội dung, đối tượng, thời điểm, trạng thái đọc |
| F217 | EE-09 · Notification Gateway → 7.2 | Kết quả gửi | mã gửi, trạng thái, mã tham chiếu |
| F218 | 7.2 → EE-09 · Notification Gateway | Nội dung thông báo | mã gửi, người nhận, kênh, nội dung |
| F219 | D1 · Tổ chức, tài khoản và quyền → 7.2 | Thông tin người nhận | user_id, quyền, kênh liên hệ |
| F220 | D11 · Nhật ký và sự kiện nghiệp vụ → 7.2 | Sự kiện nghiệp vụ | mã sự kiện, đối tượng, trạng thái, thời điểm, người nhận |
| F221 | D10 · Thông báo và kết quả gửi → 7.2 | Thông báo và lần gửi | mã sự kiện, người nhận, trạng thái, số lần thử |
| F222 | 7.2 → D10 · Thông báo và kết quả gửi | Thông báo và kết quả gửi cập nhật | mã, nội dung, trạng thái đọc/gửi, mã tham chiếu, số lần thử |
| F223 | EE-04 · Platform Administrator → 7.3 | Tiêu chí báo cáo vận hành | khoảng ngày, tổ chức, trạng thái |
| F224 | 7.3 → EE-04 · Platform Administrator | Báo cáo vận hành và doanh thu | số liệu booking, tranh chấp, phản hồi, phí thực nhận/điều chỉnh |
| F225 | EE-06 · Finance / Operations → 7.3 | Tiêu chí báo cáo tài chính | khoảng ngày, tổ chức, trạng thái |
| F226 | 7.3 → EE-06 · Finance / Operations | Báo cáo tài chính | phí Pending/Settled, điều chỉnh, số liệu đối soát |
| F227 | D1 · Tổ chức, tài khoản và quyền → 7.3 | Quyền truy cập | user_id, organization_id, vai trò, quyền, trạng thái, phiên |
| F228 | D4 · Booking, khai báo và giữ chỗ → 7.3 | Số liệu booking | trạng thái, phản hồi, thời điểm |
| F229 | D6 · Lịch tiền, giao dịch và hoa hồng → 7.3 | Số liệu tài chính | giao dịch, hoa hồng, đối soát, điều chỉnh |
| F230 | D8 · Incident, Dispute và khoản giữ → 7.3 | Số liệu tranh chấp | trạng thái, thời điểm |
| F231 | D11 · Nhật ký và sự kiện nghiệp vụ → 7.3 | Lịch sử nghiệp vụ | sự kiện và thay đổi trạng thái |

## 8. Ràng buộc chuyển giao cho ERD và app
1. Booking Accepted, giữ chỗ, Contract Draft và lịch tiền được lưu nguyên tử dù 3.1 và 3.2 tách logic; khóa theo vùng/listing ổn định, tái kiểm BR-03 và H1–H9.
2. FR-031 đọc kết quả ký và thu, chỉ Confirmed nếu Accepted còn hạn, đủ hai chữ ký và cọc + kỳ đầu Paid. Không hồi sinh booking hết hạn.
3. 5.2 ghi nhận xác nhận và In Storage; 5.3 chỉ Checked-out khi trả toàn bộ và hai bên xác nhận, tiếp tục chiếm chỗ nếu quá hạn.
4. 6.1 ghi Incident không giữ tiền; Dispute hợp lệ mới có hold, kiểm tổng giữ/hoàn nguyên tử. 4.3 giải tỏa và đối soát; 4.2 hoàn cọc không giữ khi hết claim; Completed chỉ khi đủ ER-08.
5. Mock PSP, ký điện tử và thông báo được mô hình như các bên ngoài ranh giới logic; adapter cục bộ trong demo không biến chúng thành data store hay actor con người.
6. NFR bảo mật, tính toàn vẹn, hiệu năng, backup… không tạo một process DFD riêng nếu không có biến đổi nghiệp vụ.

## 9. Kết quả kiểm tra cấu trúc
- 75/75 FR có tiến trình chính; 7 tiến trình cha, 20 tiến trình con, 11 kho, 9 EE.
- 18/18 nhóm Context có ít nhất một luồng cha đúng chiều/EE (kiểm tra cấu trúc; đối chiếu thành phần bằng bảng 5 và 7); 126 luồng cha, 231 luồng con; mỗi luồng con qua ranh giới xuất hiện đúng một lần trong mapping cha.
- 11/11 kho có đọc và ghi; mỗi tiến trình con có đầu vào và đầu ra; không có liên kết trực tiếp EE–EE, kho–kho, EE–kho.
- Kiểm tra tự động chứng minh độ phủ và balancing theo ID/cấu trúc; đánh giá đầy đủ ngữ nghĩa và hành vi vẫn phải đối chiếu UML, ERD và test. File Draw.io chưa được mở trực tiếp trong ứng dụng diagrams.net; XML được kiểm tra cấu trúc.
- Phân rã tới mức đủ để chuyển sang UML/ERD, không cố biến từng FR thành một process riêng hoặc tuyên bố mọi tiến trình đã là functionally primitive.
