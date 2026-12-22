# Vận hành và kịch bản bảo vệ

## Demo có tương tác

1. Dùng hai cửa sổ có phiên tách biệt, ví dụ Chrome thường và cửa sổ ẩn danh. Đăng nhập Renter và Host theo README. Đăng nhập Support trên trình duyệt khác nếu cần trả sớm. Dữ liệu, giấy tờ và mật khẩu đều dành cho mô phỏng.
2. Renter chọn TP. Hồ Chí Minh, 20 m², hôm nay đến trước ngày mai, nhóm G1. Nhập hàng may mặc, đóng thùng, 5 kiện, 8 kg, 2.500.000 VND. Xác nhận không thuộc nhóm loại trừ. Kiểm tra kho Cát Lái, điểm thành phần và lý do các kho bị loại. Ở mức 5.000 VND/m²/ngày, tiền thuê một ngày và cọc mặc định đều là 100.000 VND.
3. Gửi yêu cầu. Khi đang Requested chưa có giữ chỗ. Host mở giao dịch từ tổng quan, chấp nhận và đọc PDF. Khi đã Accepted, cùng xem hạn giữ chỗ và bảng tiền. Nhấn “Cập nhật trạng thái” sau khi worker xử lý. Mỗi bên ký một lần. Renter lần lượt thanh toán cọc và kỳ đầu. Liên hệ đối tác chỉ hiện từ Confirmed.
4. Renter đề nghị nhận kho trong khung giờ chứa thời điểm hiện tại theo giờ Việt Nam. Host xác nhận lịch và cấp QR, giữ mã để nhập khi mở phiên, không lưu mã vào thư mục minh chứng. Host hoặc staff nhập mã một lần và tên thiết bị. Renter xác nhận có mặt. Mở “Ghi biên bản mới”, nhập số đo và bao bì. Tải ít nhất ba ảnh JPEG/PNG khác nội dung, tối đa 5 MB/ảnh. Cả hai bên đọc cùng phiên bản và nhập lại mật khẩu để xác nhận. Một chữ ký chưa chuyển sang In Storage.
5. Muốn trả cùng ngày, một bên đề nghị chấm dứt sớm, bên kia đồng ý và Support ghi nhận thỏa thuận. Kiểm tra Terminated vẫn giữ chỗ. Đặt lịch trả, mở phiên mới, đối chiếu từng dòng với biên bản nhận và xác nhận đã trả toàn bộ. Hai bên xác nhận để sang Checked-out. Nếu dùng lịch bình thường, đợi đến ngày trả đã ký.
6. Có thể báo sự cố hoặc mở tranh chấp trước hạn. Support xác minh bằng chứng, nhận xử lý, đề xuất phân bổ trong giới hạn. Hai bên phải đồng ý cùng phương án. Finance xem các lệnh và kết quả PSP mô phỏng. Có thể kiểm tra thất bại, giải tỏa và giao dịch Completed bằng bài kiểm thử dưới đây. Giao diện dùng thời gian thực, chờ hết 48 giờ mặc định và hoàn tất nghĩa vụ. Không chỉnh giờ máy hoặc sửa DB để bỏ qua thời hạn.
7. Sau Completed, đánh giá một lần mỗi bên. Đăng nhập other để kiểm tra không xem được giao dịch hay tệp riêng bằng đường dẫn của doanh nghiệp khác.

Worker cùng container web kiểm tra mỗi 15 giây giữa các vòng. Lệnh sau giúp xử lý ngay một vòng đã đến hạn. Các lệnh test sau dùng đồng hồ kiểm thử trong database riêng và không đặt lại dữ liệu đang trình bày.

~~~powershell
py -3.12 scripts\manage.py worker --once
py -3.12 scripts\manage.py test tests.test_ui.BrowserJourney.test_http_journey -v 2
py -3.12 scripts\manage.py test tests.test_settlement.Operations.test_it13 -v 2
py -3.12 scripts\manage.py test tests.test_booking.Race.test_it04 -v 2
~~~

## An toàn dữ liệu và vận hành

- Chỉ lắng nghe 127.0.0.1 trên máy demo. PostgreSQL không có cổng host. Không bật DEBUG. Không dùng runserver cho môi trường triển khai công khai. Không công bố log hoặc kết quả đầy đủ của docker compose config. Dùng config --quiet.
- Giữ .env tương ứng với từng cặp volume. Mật khẩu khởi tạo PostgreSQL chỉ áp dụng lần đầu khi tạo dữ liệu. Vai trò wareshare_web không có quyền DDL hoặc tạo database. scripts/manage.py dùng wareshare_migrate riêng cho migrate và test. Quyền session và log nằm trong docker/grants.sql. Không chạy lệnh migrate trực tiếp bằng tài khoản runtime.
- Dùng docker compose stop để tạm dừng và docker compose up -d --wait --no-build --pull never để khởi động lại. docker compose down giữ named volume. Không dùng tùy chọn xóa volume. Không đổi tệp môi trường khi đang dùng volume cũ. Chạy seed_demo nhiều lần không ghi đè tài khoản hoặc dữ liệu. Trong trường hợp không có dữ liệu mẫu, seed_demo ban đầu cần thiết để tạo cấu hình, nhóm hàng và vai trò.
- Muốn một phiên demo trắng, dừng phiên cũ, giải nén ZIP vào thư mục **mới**, đặt tên Compose mới duy nhất trong PowerShell trước khi chạy các bước README. Xác minh tên chưa được dùng bằng docker compose ls -a và docker volume ls. Các lệnh con của Python kế thừa biến này. Giữ tên riêng đó khi quay lại để tránh gắn nhầm cặp volume. Không có chức năng reset xóa dữ liệu qua web.

~~~powershell
$env:COMPOSE_PROJECT_NAME = "wareshare_demo_" + (Get-Date -Format yyyyMMddHHmmss)
$env:COMPOSE_PROJECT_NAME
~~~

Khi hoàn tất, dừng bản demo mới bằng docker compose stop rồi dùng Remove-Item Env:COMPOSE_PROJECT_NAME trong cửa sổ đó, chuyển lại thư mục ban đầu và khởi động bản cũ.

## Sao lưu và kiểm tra khôi phục

Sao lưu ít nhất mỗi ngày trong kỳ demo và trước khi nâng cấp. Không có lịch tự động. Tạm ngừng thao tác, chờ worker xử lý xong, chọn thời gian không có hạn sắp đến. Hai hệ lưu trữ được đọc lần lượt, không có snapshot nguyên tử giữa PostgreSQL và hệ tệp. Giữ bản sao và .env tại nơi bảo mật riêng, ngoài gói nguồn.

~~~powershell
$folder = py -3.12 scripts\backup.py
py -3.12 scripts\verify_backup.py $folder --compare wareshare
~~~

Thư mục backups chứa wareshare.dump dạng custom, private.tar và dấu COMPLETE khi đã ghi cả hai tệp. verify_backup.py nhận bản sao tin cậy của dự án, phục hồi vào database có tên ngẫu nhiên, khôi phục tệp vào thư mục tạm, đối chiếu từng SHA-256, sau đó chỉ thu hồi database thử do script vừa tạo. --compare kiểm đếm các bảng với nguồn chưa đổi, bỏ tùy chọn này nếu kiểm bản cũ. Nếu xuất hiện sai lệch, giữ bản cũ và tạo cặp sao lưu mới. Không ghi đè database gốc.

Để khôi phục **sang bản demo độc lập** dùng project Compose mới như trên, bản sao cũ và .env khớp. Khởi động db sạch, khởi tạo credential bằng scripts/manage.py migrate trên cặp volume trống, rồi dừng web trước khi khôi phục. Khôi phục database vào **tên mới** từ dump bằng pg_restore với các role trong docker/roles.sql, trích private.tar vào volume riêng đã kiểm tra còn trống, kiểm hash, quyền và số dòng trước khi đổi DB_NAME trên bản demo mới. Không nối thư mục media vào static. Quy trình chuyển máy này chưa chạy trên Windows. Để bảo vệ đồ án, ưu tiên tạo mới và seed theo README.
