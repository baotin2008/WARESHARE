# WARESHARE

**Không gian kho trống hôm nay — Cơ hội kinh doanh ngày mai.**

Nền tảng B2B cho thuê không gian kho ngắn hạn. Bản đồ án chạy cục bộ. Các giao dịch, chữ ký, ghi nhận cọc, đối soát và thông báo ra ngoài đều là **SIMULATION**. Không dùng tiền, thông tin cá nhân hay chứng từ thật.

## Hồ sơ nộp đồ án

- [Dataset mô phỏng (CSV và mã tái tạo)](dataset/README.md)
- [Đặc tả hệ thống](docs/wareshare_specs/START_HERE.md) · [Ma trận nghiệm thu](docs/acceptance.md) · [Báo cáo kiểm thử](docs/verification.md)
- Repository này chứa mã nguồn, tài liệu và dữ liệu mẫu; không chứa Docker image offline 209 MiB. Nếu chỉ clone repository, dùng phần **Tự build khi có mạng** bên dưới. Gói offline riêng đã được chuẩn bị cho máy demo.
- Kết quả theo hồ sơ Codex: 75/75 FR và 21/28 NFR PASS; 7 NFR chưa đủ bằng chứng. Không phải hệ thống production.

## Khởi động offline trên Windows 10/11 x64

Chuẩn bị Docker Desktop đã khởi tạo ở chế độ Linux containers, Docker Compose v2, Python 3.12 có lệnh `py -3.12` và cổng 8765 còn trống. Các script phía máy cá nhân chỉ dùng thư viện chuẩn Python. Đặt ba tệp sau cùng thư mục, mở PowerShell ở đó.

- WARESHARE-application.zip
- WARESHARE-application-linux-amd64.tar.gz
- WARESHARE-application-SHA256SUMS

~~~powershell
Get-Content .\WARESHARE-application-SHA256SUMS | ForEach-Object {
    $hash, $file = $_ -split '\s+', 2
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $file).Hash -ne $hash) {
        throw "SHA-256 khong khop $file"
    }
}
Expand-Archive .\WARESHARE-application.zip -DestinationPath .\Demo
docker image load -i .\WARESHARE-application-linux-amd64.tar.gz
Set-Location .\Demo\WARESHARE
py -3.12 scripts\init_env.py
docker compose config --quiet
docker compose up -d --wait --no-build --pull never
py -3.12 scripts\manage.py migrate
py -3.12 scripts\manage.py seed_demo
docker compose ps
Invoke-RestMethod http://127.0.0.1:8765/health/
~~~

Chỉ tạo .env ở lần khởi tạo mới. Nếu máy đã có dự án Compose tên wareshare, xem cách tách phiên bản trong [vận hành](docs/operations.md) trước khi chạy. Mở http://127.0.0.1:8765/ khi cả hai dịch vụ healthy và đã chạy migrate, seed. Health chỉ kiểm tra kết nối PostgreSQL. Khi khởi động trên DB trống, web có thể báo chưa migrate cho đến khi hoàn tất bước này. Dùng Chrome hoặc Edge trên máy trình bày. Không chuyển tiếp cổng ra Internet.

Xem mật khẩu demo trên máy của mình trước khi chia sẻ màn hình. Không đưa đầu ra lệnh sau vào ảnh chụp hoặc Git.

~~~powershell
((Get-Content .env | Where-Object { $_ -like 'DEMO_PASSWORD=*' }) -split '=',2)[1]
~~~

| Tài khoản mô phỏng | Quyền dùng trong demo |
|---|---|
| renter@demo.invalid | Tìm, gửi yêu cầu, ký, thanh toán và nhận hoặc trả kho |
| host@demo.invalid | Quản lý kho, phản hồi, ký, bàn giao và xem hoa hồng |
| staff@demo.invalid | Nhân sự kho được ủy quyền bàn giao |
| other@demo.invalid | Renter độc lập để kiểm tra cách ly |
| admin@demo.invalid | Duyệt hồ sơ và tin, cấu hình, kiểm duyệt, nhật ký, báo cáo |
| support@demo.invalid | Sự cố, tranh chấp, quá hạn, thỏa thuận |
| finance@demo.invalid | Đối soát, thử lại lệnh đã thất bại và báo cáo |

## Chạy lại và kiểm thử

~~~powershell
docker compose stop
docker compose up -d --wait --no-build --pull never
py -3.12 scripts\manage.py check --database default
py -3.12 scripts\manage.py test tests -v 2
py -3.12 scripts\manage.py test tests.benchmark -v 1
~~~

Không chạy hai test runner cùng lúc trên một cụm. Test runner tạo và thu hồi database test_wareshare riêng. Các bài kiểm thử dùng đúng PostgreSQL. Đọc [kịch bản demo và sao lưu](docs/operations.md), [báo cáo từng Gate và IT-01–16](docs/verification.md), [ma trận 103 yêu cầu](docs/acceptance.md) và [kiểm kê schema](docs/evidence/schema.md).

## Tự build khi có mạng

Từ thư mục dự án sạch trên Linux, dùng các lệnh dưới đây. Trên Windows thay python3 bằng py -3.12. Nếu đã có .env thì bỏ bước khởi tạo. Các file src và tests được đóng trong image. Sau khi thay đổi mã, build lại web rồi chạy up và kiểm tra migration.

~~~sh
python3 scripts/init_env.py
docker compose pull db
docker compose build web
docker compose up -d --wait --no-build --pull never
python3 scripts/manage.py migrate
python3 scripts/manage.py seed_demo
~~~

## Thành phần

- Python 3.12, Django 5.2 LTS, Psycopg 3, PostgreSQL 17, Django ORM, Django Test Framework. Phiên bản cụ thể trong requirements.txt, Dockerfile và compose.yaml.
- Modular Monolith. src/identity quản lý đăng nhập và phiên. src/market cung cấp dịch vụ nghiệp vụ, phân quyền theo đối tượng, đồng hồ, worker và các bộ mô phỏng. src/templates và src/static chứa giao diện Django, Bootstrap 5.3.9 và tài nguyên cục bộ.
- docs/wareshare_specs chứa đặc tả gốc. Bản tham chiếu figma_reference chỉ nằm trong thư mục làm việc trên Cloud và ZIP đầu vào của nhóm, vì chứa thông tin đăng nhập của prototype. SHA256SUMS tại đó áp dụng cho gói đặc tả **đầy đủ**. Dùng WARESHARE-application-SHA256SUMS để kiểm gói bàn giao.
- Không có frontend riêng, dịch vụ thanh toán thật, tài khoản thật, SQLite hay CDN. Các bản sao dữ liệu vận hành và .env nằm ngoài Git và gói chuyển máy.
