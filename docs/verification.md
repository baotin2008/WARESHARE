# Nhật ký kiểm thử WARESHARE

## Gate A
Nền 7cd40b8, Docker Linux / PostgreSQL 17.12. ZIP 33/33 SHA-256. Thư mục figma_reference giữ cục bộ vì có mật khẩu prototype. Dùng Python scripts/manage.py để tách quyền migrate và web. Áp dụng identity.0001_initial và market.0001_initial cùng 15 migration tích hợp. Introspection schema public, loại quan hệ Django, 64 PK, 119 FK, 121 CHECK, 54 UNIQUE constraint ngoài các index có điều kiện. Các cột, kiểu, nullable và đích FK được kiểm tra trong tests/test_foundation.py. runtime không có quyền tạo bảng/database. Chạy seed hai lần.

9/9 PASS gồm 6 bài hạ tầng và Foundation.test_schema, test_constraints, test_access. Kiểm FR-002, NFR-009, phần nền FR-005, NFR-010/013/015 và kiểm khóa hai phiên. IT-01–16 chưa chạy trọn kịch bản. Giao diện đăng nhập Django cơ bản. Chưa có màn hình giao dịch. Chưa sẵn sàng demo. Tệp từng Gate xem git show --stat. Còn 1,2 GiB. Không build image trung gian. Các thay đổi được đồng bộ vào thư mục tạm trong container, kiểm thử PostgreSQL riêng qua role migration. Bản nền đang chạy ở cổng 8765 chỉ cung cấp health cho đến Gate E.

## Gate B
Không có migration mới. 8/8 PASS trên PostgreSQL sau khi sửa import, tọa độ theo Warehouse, cô lập dữ liệu TestCase. FR-001/003/004 → catalog → CatalogChecks. FR-011–031/042/051 → matching, booking, provider → BookingChecks và Race. IT-01 đến 04, 06, 07 đạt ở mức service (IT-01 còn cần kiểm màn hình). IT-04 chạy 20 cặp kết nối và rollback. IT-09,10 chỉ kiểm số tiền thuê, lịch và hoàn trước Gate C. Các IT còn lại chưa chạy. Chưa chốt UI và demo. Mẫu Django sẽ dùng các service ở Gate E. 1,2 GiB trống.

## Gate C
Không có migration mới. 6/6 PASS trên PostgreSQL. FR-033–039/044–046 → handover → Operations.test_it05_08. FR-048–056 → settlement/provider → test_it09/10/11. FR-057–063 → cases → test_it12/13. IT-05,08–13 chạy với clock test, ảnh PNG, hai bên đăng nhập lại, PSP lỗi rồi thử lại. IT-11 kiểm hoàn qua service kỹ thuật, chưa cung cấp yêu cầu hoàn tùy ý. Giao diện dành cho Gate E. Chưa có IT-14–16. 1,2 GiB trống.

## Gate D
5/5 PASS • tests.test_support.SupportTests. FR-040/041 → changes → test_it15 xung đột, hết hạn và thành công. FR-068/069 → support → test_it14 và test_staff_gateway (mô phỏng khởi động lại bằng gọi lại worker, chưa dừng process). FR-074/NFR-015 → test_it16 kiểm log, đọc file trái quyền và sửa byte. Kiểm mẫu, ma trận, báo cáo và quyền nhân viên. Chưa kiểm trọn các nhánh gia hạn, chấm dứt, bảo hiểm, khiếu nại, kiểm thử NFR, trình duyệt. Không đổi schema, chưa build image. Còn 1,2 GiB.

## Gate E • Bản bàn giao ngày 20/12/2026

Các phần A–D ở trên mô tả thời điểm từng Gate. Kết quả dưới đây thay thế các trạng thái tạm thời trước đó. Xem [ma trận FR/NFR, BR, ER](acceptance.md), [tệp thay đổi từng Gate](files-by-gate.md), [kiểm kê PostgreSQL](evidence/schema.md) và [hướng dẫn vận hành](operations.md).

| Gate | Commit cục bộ | Số bài tại thời điểm kiểm | Thời gian test runner |
|---|---|---:|---:|
| A | ea7169d | 9 PASS | 1,721 giây |
| B | 02f98b3 | 8 PASS | 5,566 giây |
| C | ea00635 | 6 PASS | 6,452 giây |
| D | 5a66145 | 5 PASS | 2,924 giây |
| E | HEAD trong bản bàn giao, xem mã trong phản hồi và comment ZIP | 49 PASS, cộng 2 bài đo tải PASS | 62,588 và 18,145 giây |

Bài ở các Gate trước có chạy lại ở Gate E. Không cộng dồn số bài. Các phần hoàn thiện ở E gồm màn hình, chỉnh sửa hồ sơ và điều khoản, tham chiếu bảo hiểm tự khai, mở lại biên bản, sự cố, xử lý giữ tiền, nhắc quá hạn, đối soát, truy vết và kiểm tra quyền. Không có migration mới sau A. Tổng 17 migration, 64 bảng nghiệp vụ/hỗ trợ và 8 bảng kỹ thuật. 64 PK, 119 FK, 121 CHECK, 54 UNIQUE và 12 unique index có điều kiện thuộc phần nghiệp vụ/hỗ trợ.

**Kết quả theo ma trận** gồm 75 FR đạt tiêu chí đã kiểm, 21 NFR đạt, 7 NFR chưa kiểm trọn và không có bài FAIL còn tồn tại trong lần chạy cuối. Không coi đây là chứng nhận vận hành thực tế. Chưa kiểm đủ cả NFR-020 thuộc Must.

### Môi trường và cách tái kiểm

Linux x86_64, Docker Engine 29.9.2 với VFS, Compose 2.40.3, Python 3.12.16, Django 5.2.20, Psycopg 3.3.10, PostgreSQL 17.12 bookworm, Bootstrap 5.3.9 và Chromium 156.0.8078.79. Image web d53ed1904194, PostgreSQL e6553d0c058e. Trước khi triển khai đã kiểm HEAD 7cd40b8, fsck, Docker, DB chưa có migration nghiệp vụ, dung lượng và đủ 33/33 checksum đặc tả. Không sửa nội dung ZIP đầu vào.

~~~sh
docker compose config --quiet
docker compose up -d --wait --no-build --pull never
python3 scripts/manage.py migrate
python3 scripts/manage.py seed_demo
python3 scripts/manage.py check --database default
python3 scripts/manage.py makemigrations --check --dry-run
docker compose exec -T web python -m pip check
python3 scripts/manage.py test tests -v 2
python3 scripts/manage.py test tests.benchmark -v 1
~~~

Đã kiểm config, check, pip, migration không lệch model và seed lặp. Các bài chạy bằng PostgreSQL thật trên DB test_wareshare độc lập. Các bài có mốc tương lai dùng clock kiểm thử. [Log 49 bài](evidence/tests.txt), [log tải](evidence/benchmark.txt) và [kiểm tra bổ sung](evidence/probes.txt).

| Kịch bản | Kết quả | Bằng chứng và hành vi đã quan sát |
|---|---|---|
| IT-01 | PASS | test_it01_registration, test_it01, test_http_journey, probes. Từ chối trước duyệt, sai vai trò, truy cập chéo và ký bằng staff. |
| IT-02 | PASS | test_it02, test_versions. C0, các mã X, G2/G4, G3, vùng, hạn chứng từ và thiếu cặp ma trận. |
| IT-03 | PASS | test_it03. Vùng 100 m², hai đoạn 60 m² không giao ngày, còn 40 m². |
| IT-04 | PASS | Race.test_it04. 20 lần hai kết nối yêu cầu 60+60 trên 100 m², mỗi lần chỉ một Accepted. Chèn lỗi trong transaction và kiểm rollback. |
| IT-05 | PASS | test_it05_08 và test_overdue_conflict. Chỉ kéo dài khi đã quá hạn, không tự nhả. Xung đột 20 m² có cảnh báo Support. |
| IT-06 | PASS | test_it06_and_09, test_versions, test_request. Đổi phiên bản, đủ chữ ký vẫn cần cọc và kỳ đầu. |
| IT-07 | PASS | test_it07, test_it07_cancel_pending, test_request. Sai HMAC, mã, số tiền, chưa phản hồi, lặp 10 lần, hết hạn hay hủy rồi thu muộn. Hoàn thực thu, không hồi sinh. |
| IT-08 | PASS | test_it05_08, test_it08_reopen và probes. QR hết hạn ngay mốc, sai phiên, thu hồi, đã dùng. Chặn thiếu ảnh, trùng ảnh, chữ ký ở bản cũ. |
| IT-09 | PASS | test_it06_and_09, Operations.test_it09. 35 ngày có 15 triệu và 2,5 triệu, cọc 15 triệu. Phí 1,75 triệu, Host 15,75 triệu. |
| IT-10 | PASS | test_it10 ở booking và settlement. Hủy trước 5 ngày, hoàn 36 triệu, Host 3,6 triệu, phí 0,4 triệu. |
| IT-11 | PASS | test_it11 và test_payout. Hoàn 5 triệu sau chi, thu hồi 4,5 triệu từ Host và 0,5 triệu phí. Thử thêm hai lần hoàn nhỏ và làm tròn. |
| IT-12 | PASS | test_it12, test_it12_external. Hai yêu cầu 12 triệu trên cọc 20 triệu, chặn đúng 20 triệu, kiểm hai phía deadline và Incident độc lập. |
| IT-13 | PASS | test_it13, test_it12_external. Lỗi hoàn, chuyển ngoài hoặc lệnh giải tỏa lỗi đều chưa hoàn tất. Sau đối soát thành công mới Completed. |
| IT-14 | PASS | test_it14_process_restart. Dừng đột ngột tiến trình sau commit trước callback, chạy tiến trình worker mới. 20 mốc deadline và outbox trong 2,799 giây. Không hoàn trùng. |
| IT-15 | PASS | test_it15. Xung đột, hết hạn ký và gia hạn thành công. Kỳ cũ giữ nguyên, khoản tăng 300.000 VND. |
| IT-16 | PASS | test_it16, test_http_journey, probes. Đánh giá trước hạn bị chặn, không đọc chéo ảnh và PDF, phát hiện thay byte và đối chiếu 83 log BR-32. |

### Giao diện và kiểm thử thao tác

Trang chủ công khai, đăng ký doanh nghiệp, đăng nhập, tổng quan doanh nghiệp, hồ sơ và thành viên, kho và vùng cho thuê, tìm kiếm nhiều dòng hàng, danh sách có phân trang, chi tiết, timeline giao dịch, tài liệu, lịch tiền, gia hạn, hủy, bàn giao, tranh chấp, đánh giá và thông báo. Không gian nền tảng có xét duyệt, cấu hình, tra cứu log, hỗ trợ, tài chính và báo cáo. Các tác vụ liên quan dùng chung màn hình với quyền kiểm tra phía máy chủ.

Dùng ảnh warehouse-hero.png và favicon từ gói gốc, dựng lại dấu hiệu kho bằng SVG, chữ WareShare, slogan, hero, thanh tìm kiếm nổi, thẻ kết quả, thanh bên, timeline, bảng, hộp thoại và nhãn trạng thái bằng Django Templates, Bootstrap và CSS cục bộ. Không sao chép React, dữ liệu hay đăng nhập mẫu, localStorage, giá theo tháng hoặc logic đặt chỗ của prototype. Dùng giá VND/m²/ngày, điểm theo dữ liệu thật, biểu mẫu có CSRF và xác nhận ở server. Không cài hoặc chạy dependency Figma.

- [Điều hướng](evidence/chromium.txt) và [hai giao dịch](evidence/transaction-ui.txt) qua Chromium headless, 360×870 và 1280×870. Đo scrollWidth trên các bước chính, thử phân vai, đăng nhập, tìm, đặt, duyệt, ký, thu, QR, ba ảnh, xác nhận, thỏa thuận trả sớm qua Support và trả kho. Trình duyệt đến Checked-out. Bài test_http_journey đi tiếp đến Completed và đánh giá trong DB riêng. Trình duyệt không tua thời gian Claim Window.
- Minh chứng gồm [trang chủ](evidence/home-1280.png), [tìm trên điện thoại](evidence/search-360.png), [booking](evidence/booking-360.png), [nhận](evidence/checkin-1280.png), [trả](evidence/checkout-360.png). Ảnh chỉ dùng minh chứng.
- [Trợ năng](evidence/accessibility.txt) kiểm nhãn, Tab, Enter, focus đăng nhập và các cặp màu trên nền đơn sắc. Tỷ lệ nhỏ nhất 5,17 trên 1. Chưa đo chữ trên ảnh và nền chuyển màu.
- [Kiểm tra sau khi cài](evidence/probes.txt) chạy scripts/check_scenarios.py ở vai trò runtime trên hai giao dịch QA, không tác động volume gốc. Thử 7 danh tính, 42 lượt đọc, 23 lượt ghi trái quyền, lặp callback, sai phiên, tự thuê, HTML và chuỗi log 7 loại. Script yêu cầu project tạm wareshare_offline_qa và cả hai mount tmpfs. Tại Linux dùng COMPOSE_FILE gồm compose.yaml và docs/evidence/compose.qa.yaml ngăn bằng dấu hai chấm, thực hiện hai luồng trình duyệt trả sớm trên dữ liệu seed mới rồi chạy script. Tùy chọn QA dùng mạng nội bộ, cổng máy chủ có thể không khả dụng. Không dùng cấu hình này cho dữ liệu cần lưu.

### Kết quả vận hành và vấn đề đã xử lý

- Lần đo đầu bằng Django Test Client có p95 tìm kiếm 4,687 giây, vượt ngưỡng. Đã giảm số truy vấn lặp, gom dữ liệu lọc và phân trang sau xếp hạng. Lần đo cuối dùng Django LiveServer qua HTTP loopback, 20 người dùng, sau làm nóng có 100 lượt mỗi nhóm. NFR-001 đạt 1,867 giây, NFR-002 đạt 0,290 giây cho đọc và đánh dấu thông báo. Hai bộ đo khác nhau nên không quy toàn bộ chênh lệch cho tối ưu. Ngưỡng tìm kho chỉ dư 0,133 giây. Tải 20 ảnh PNG 5 MB có p95 0,109 giây, từ chối 5.000.001 byte.
- Đã sửa điều kiện kiểm thử ngày quá khứ trước lúc cấu hình có hiệu lực, kiểm tra giữ nguyên trạng thái Terminated sau một xác nhận, phân biệt thông báo xác minh chính tổ chức với thông báo chéo. Thêm kiểm thử độc lập cho quá hạn trả và nhắc tranh chấp. Trước khi đóng gói chỉ thu hồi đúng image và cache trung gian do phiên xây dựng này tạo, giữ image nền, kho Git, hai volume và các bản sao trước.
- Đã phục hồi bản sao DB chính và media trên Cloud trong DB và thư mục tạm. 72 bảng, 502 dòng, 3 tệp trong 1,67 giây. Cặp bản sao QA độc lập sau hai giao dịch có 72 bảng, 1.162 dòng, 19 tệp trong 1,04 giây. Tất cả số dòng và SHA-256 khớp. Đây là thời gian kiểm tra phục hồi, chưa tính thời gian xử lý sự cố trên Windows.
- Nạp lại archive Linux/amd64 bằng docker image load, khởi động từ cấu hình đã giải nén, không build/pull. Đã thử từ DB trống dùng override tmpfs và mạng Docker internal. Cổng 8765 trên host bị chặn trong mạng internal. Xác minh health trong container và thử Chromium qua cầu nối docker exec giới hạn loopback. Kiểm tra riêng cấu hình Compose chuẩn tại 127.0.0.1:8765. Không triển khai lên Internet.
- Xem [README](../README.md) để chạy trên Windows và [vận hành](operations.md) để chia phiên, sao lưu và kiểm tra restore. Bản đóng gói không chứa .env, Git, backup DB, media riêng hay mật khẩu prototype. Mã nguồn và image cần tải cùng checksum trước khi ngắt mạng.

### Điều kiện nghiệm thu còn mở

| ID | Việc chưa xác minh đầy đủ |
|---|---|
| NFR-003 | Đo tải tệp trên LAN của máy trình bày. Cloud mới đo HTTP loopback. |
| NFR-008 | Xác nhận lịch sao lưu duy trì RPO tối đa 24 giờ. Đã phục hồi thử, chưa vận hành theo dõi đủ chu kỳ. |
| NFR-020 | Kiểm đủ nội dung lỗi, lý do và chỉ dẫn cho tất cả nhánh. Có hộp thoại và lỗi nghiệp vụ, một số thông báo chung. |
| NFR-021 | Cần 5 người thật thử quy trình trong 10 phút mỗi người. |
| NFR-022 | Đo thêm độ tương phản chữ trên nền ảnh hoặc gradient và bàn phím xuyên toàn luồng. |
| NFR-026 | Cần người thứ hai cài theo README trên máy khác và đo ngưỡng 30 phút. |
| NFR-027 | Chạy thử offline trên Windows 10/11 và phiên bản Chrome, Edge của nhóm. |

Các quyết định kỹ thuật cần lưu ý gồm công bố cấu hình có hiệu lực ngay, cấp nhân sự bằng tài khoản đã có, tỷ lệ phản hồi theo các yêu cầu có log quyết định Host chia tổng yêu cầu trong tập lọc. Lead cần xác nhận cách tính tỷ lệ báo cáo nếu muốn loại yêu cầu rút. Phần kiểm tra tệp PDF xác minh loại, kích thước và dấu định dạng, không kiểm chứng pháp lý hay quét mã độc. Tình huống sau chi được kiểm qua service nội bộ. Không có giao diện phát lệnh hoàn tùy ý. Đây là bản mô phỏng cục bộ, chưa đủ cơ sở nghiệm thu toàn bộ NFR.
