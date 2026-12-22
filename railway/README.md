# WARESHARE · Triển khai thử nghiệm trên Railway

Cấu hình chỉ dành cho nhánh `deploy/railway`, bắt đầu từ `50ecdd02b57e9fce4505a3b56c28021a81d6dce6`. Bản Docker Desktop tiếp tục dùng `main`. Không ghép nhánh này vào main. Chỉ triển khai sau khi chủ tài khoản xác nhận gói, hạn mức và thời gian trình diễn. Dữ liệu, giao dịch, ký và gửi thông báo đều là mô phỏng.

## 1. Đưa bản cấu hình lên GitHub

1. Mở [repository](https://github.com/baotin2008/WARESHARE). Kiểm tra HEAD của main. Nếu main đã tiến lên, mở [đúng cây mã gốc](https://github.com/baotin2008/WARESHARE/tree/50ecdd02b57e9fce4505a3b56c28021a81d6dce6) để tạo nhánh từ SHA này, hoặc dùng cách Git bên dưới.
2. Trong bộ chọn nhánh, tạo `deploy/railway`. Xác nhận nhánh trên thanh điều hướng và commit gốc. Nếu nhánh đã tồn tại, đối chiếu lịch sử trước khi thay đổi.
3. Giải nén ZIP cấu hình vào thư mục trống. Từ **gốc** nhánh mới, chọn **Add file → Upload files**. Kéo hai tệp `Dockerfile.railway`, `railway.toml` cùng hai thư mục `railway` và `src` vào một lần. GitHub bổ sung `src/railway_deploy/` và giữ các tệp src cũ. Không tải ZIP, patch hoặc thư mục cha lên GitHub.
4. Kiểm tra danh sách chỉ có tệp mới, không có tệp bị sửa hoặc bị xóa. Commit trực tiếp vào `deploy/railway`. Không mở hay merge PR vào main. GitHub tạo SHA mới cho commit bằng giao diện web.
5. Giữ Railway chưa kết nối hoặc tắt autodeploy đến khi biến, volume và ngân sách đã sẵn sàng. Nếu trình duyệt làm phẳng thư mục, hủy thao tác upload rồi dùng Git.

Phương án Git cho Windows khi có quyền ghi GitHub. Đặt patch ở thư mục cha, dùng một clone mới và tránh tác động bản demo Windows.

~~~powershell
git clone https://github.com/baotin2008/WARESHARE.git WARESHARE-Railway
Set-Location WARESHARE-Railway
git switch -c deploy/railway 50ecdd02b57e9fce4505a3b56c28021a81d6dce6
git apply --check ..\WARESHARE-5B.patch
git am ..\WARESHARE-5B.patch
git diff --name-status HEAD~1 HEAD
git push -u origin deploy/railway
~~~

Dừng nếu bất kỳ lệnh nào báo lỗi. Chỉ dùng một trong hai cách. Không force push. Không đưa token, .env, PDF hoặc bản sao DB vào Git.

## 2. Kiểm tra giới hạn trước khi tạo dịch vụ

- Xác nhận Trial còn tín dụng, đủ thời gian chấm, cho phép hai volume trong cùng một project. Nếu tài khoản chỉ cho phép một volume, dừng. Không lưu media trên đĩa tạm và không tự nâng gói.
- Dùng một môi trường cô lập, một PostgreSQL và một service ứng dụng, mỗi service một volume. Không thêm dịch vụ không tin cậy vào mạng riêng. Worker truy vấn mỗi 15 giây nên service có thể thức liên tục. Theo dõi Usage hằng ngày, đặt thông báo và giới hạn nếu tài khoản hỗ trợ.
- Chỉ khi đã được duyệt mới tạo tài nguyên và cho Railway build. Không dùng nút deploy nhanh từ main. Tắt autodeploy và để các thay đổi ở trạng thái chờ cho đến khi hoàn tất cấu hình.

## 3. PostgreSQL 17 và vai trò

1. Tạo PostgreSQL chuyên biệt, tên service `Postgres`. Kiểm tra image trước lần chạy đầu. Chọn bản hỗ trợ SSL major 17, ví dụ `ghcr.io/railwayapp-templates/postgres-ssl:17`. Không đổi major cho volume đã khởi tạo. PostgreSQL 17 dùng volume tại `/var/lib/postgresql/data`, kiểm tra `PGDATA` nằm trên volume này. Giữ mạng riêng, không tạo TCP proxy hoặc public domain cho DB.
2. Đăng nhập Railway CLI trên máy cá nhân sau khi được duyệt. Liên kết đúng project và environment bằng `railway link`. Mở shell trong container DB bằng `railway ssh --service Postgres`. Nếu tài khoản không cho phép shell, dừng cho đến khi có kênh quản trị nội bộ. Không mở DB ra Internet để thay thế.
3. Trong shell Linux của DB, chạy `psql -X -U "$POSTGRES_USER" -d "$POSTGRES_DB"`. Kiểm tra `SELECT current_database(), current_user, version();` và `SHOW ssl;`. Chỉ tiếp tục với DB rỗng, đúng chủ sở hữu, phiên bản 17 và SSL bật.
4. Sao chép toàn bộ [roles.sql](roles.sql) vào psql đúng một lần. Kiểm tra COMMIT thành công. Tệp này tạo hai login không có quyền quản trị, khóa schema và quyền tạo DB. Không chạy các script init của Docker Compose trên Railway.
5. Chạy từng lệnh dưới đây riêng lẻ. Nhập hai mật khẩu độc lập bằng lời nhắc ẩn của psql, lưu trong trình quản lý mật khẩu. Không đặt giá trị trong SQL, tham số CLI hoặc ảnh chụp.

~~~text
\password wareshare_migrate
\password wareshare_web
\q
~~~

Nếu vai trò đã tồn tại, kiểm tra DB và quyền hiện hữu. Không chạy lại tệp tạo vai trò. Không cấp quyền chủ DB cho ứng dụng.

## 4. Service ứng dụng và biến

Tạo một Empty Service tên `WARESHARE`, gắn volume thứ hai tại `/private_media` trước lần khởi động. Chọn GitHub App với quyền trên đúng repository, chọn `deploy/railway`, Root Directory là `/` và Config File là `/railway.toml`. Kiểm tra nguồn build dùng `Dockerfile.railway`. Để trống Start Command cho image dùng CMD. Tránh override trực tiếp thành Gunicorn vì khi đó thiếu bước kiểm tra volume và worker.

| Biến ứng dụng | Cấu hình |
|---|---|
| `RAILWAY_DOCKERFILE_PATH` | `Dockerfile.railway`, trùng với railway.toml |
| `CLOUD_MODE` | Bắt buộc. Lần đầu dùng `setup`. Sau đó dùng `serve` hoặc `maintenance` |
| `DJANGO_SECRET_KEY` | Chuỗi ngẫu nhiên mới có ít nhất 50 ký tự. Giữ ổn định giữa các lần khởi động |
| `DB_HOST` | `${{Postgres.RAILWAY_PRIVATE_DOMAIN}}`, bắt buộc kết thúc bằng `.railway.internal` |
| `DB_NAME` | `${{Postgres.PGDATABASE}}` hoặc tên chính xác của DB chuyên biệt đã kiểm tra |
| `DB_PORT` | `5432` nếu DB dùng cổng mặc định, hoặc tham chiếu cổng nội bộ |
| `DB_PASSWORD` | Mật khẩu riêng của `wareshare_web`, ít nhất 16 ký tự. Không dùng PGPASSWORD của chủ DB |
| `APP_HOST` | Tùy chọn. Một hostname viết thường, không scheme, cổng, wildcard hay đường dẫn. Mặc định dùng RAILWAY_PUBLIC_DOMAIN, rồi RAILWAY_PRIVATE_DOMAIN nếu chưa có domain công khai |
| `DEMO_ACCOUNTS` | Mặc định trống. Chỉ chọn tên trong `renter,host,staff,other`, phân tách bằng dấu phẩy. Mở ít nhất có thể |
| `PRIVILEGED_ACCOUNTS` | Mặc định trống. Chỉ chọn trong `admin,support,finance` khi chủ dự án đồng ý, thu hồi ngay sau buổi thử |
| `MIGRATION_PASSWORD` | Chỉ cho setup. Mật khẩu của `wareshare_migrate`, ít nhất 16 ký tự |
| `DEMO_RENTER_PASSWORD`, `DEMO_HOST_PASSWORD`, `DEMO_STAFF_PASSWORD`, `DEMO_OTHER_PASSWORD` | Chỉ khi tạo dữ liệu lần đầu |
| `DEMO_ADMIN_PASSWORD`, `DEMO_SUPPORT_PASSWORD`, `DEMO_FINANCE_PASSWORD` | Chỉ khi tạo dữ liệu lần đầu |

Dùng trình quản lý mật khẩu tạo riêng từng bí mật. Mỗi mật khẩu tài khoản dài 16–128 ký tự, ưu tiên chuỗi ngẫu nhiên 24–32 ký tự, khác nhau và khác bí mật hệ thống. Lưu từng mục theo email dạng `<tên>@demo.invalid`. Chỉ gửi riêng tài khoản cần cho người được phép. Không dùng `DEMO_PASSWORD` chung. Không nhập thông tin bí mật vào nhánh GitHub.

Railway tự cấp `PORT`, `RAILWAY_VOLUME_MOUNT_PATH` và các domain hệ thống. Để nguyên, không gán giả đường dẫn mount. Image đặt `DJANGO_SETTINGS_MODULE=railway_deploy.settings`. Web chỉ sử dụng `wareshare_web`, thư mục media cố định. Không khai báo DATABASE_URL quản trị, PGHOSTADDR, GUNICORN_CMD_ARGS hoặc thông tin nhà cung cấp thật.

## 5. Khởi động và mở quyền theo từng bước

1. **Setup, chưa có URL công khai.** Kiểm tra đúng nhánh, volume, chế độ setup và biến một lần. Khi đã duyệt, triển khai. Pre-deploy chạy `python -m railway_deploy.release` qua mạng riêng với TLS. Bước này kiểm tra PG17, chạy migration hiện có và cấp quyền. Không ghi volume trong pre-deploy.
2. CMD kiểm tra mount thật, đặt quyền 0700 ở gốc volume, hạ xuống UID 10001 và kiểm tra ghi. Dữ liệu mô phỏng chỉ được tạo khi chưa có user. Bảy tài khoản được đặt mật khẩu riêng trong cùng transaction. Lần chạy sau kiểm tra dữ liệu, không tự đặt lại mật khẩu. Nếu gặp DB có dữ liệu và thiếu media, dừng để kiểm tra cặp backup. Không xóa volume hoặc chạy seed cưỡng bức.
3. Trong setup, Gunicorn chỉ phục vụ health và tài nguyên tĩnh, mọi màn hình nghiệp vụ trả 503. Worker chưa chạy. Kiểm tra deploy healthy và chạy `railway ssh --service WARESHARE`, sau đó `cd /app` và `python -m railway_deploy.audit`. Khi dùng shell, không in danh sách biến môi trường.
4. **Chuyển sang serve.** Xóa 7 biến DEMO_*_PASSWORD và MIGRATION_PASSWORD cùng lúc với việc đổi CLOUD_MODE sang serve. Chọn danh sách tài khoản tối thiểu. Áp dụng trong một lần redeploy. Nếu còn bí mật khởi tạo, service sẽ từ chối chạy. Khi cần migration lần sau, chạy lại setup với MIGRATION_PASSWORD, không cấp lại 7 mật khẩu nếu seed đã đủ.
5. Serve kiểm tra migration và quyền, chạy collectstatic, một Gunicorn và một worker cùng volume, một replica. Worker tái dùng lệnh hiện có sau mỗi 15 giây. Probe trả 503 nếu chưa có lần xử lý thành công hoặc tín hiệu quá 120 giây. Ba lỗi liên tiếp khiến worker thoát. Khi một tiến trình mất, PID 1 dừng tiến trình còn lại và trả lỗi để Railway khởi động lại. Không tạo thêm service worker.
6. Chạy lại audit và kiểm tra log. Chỉ sau phê duyệt công khai mới tạo Railway Domain trên service ứng dụng. Cập nhật APP_HOST hoặc dùng RAILWAY_PUBLIC_DOMAIN sau redeploy. Chỉ đi qua proxy HTTPS của Railway. Proxy phải ghi đè X-Forwarded-Proto, không chuyển tiếp giá trị do trình duyệt tự khai báo. Không dùng proxy bổ sung hoặc TCP public trỏ thẳng vào Gunicorn.
7. Kiểm tra URL HTTPS, đăng nhập, đăng xuất, từ chối truy cập trái quyền, thử đọc tệp sau redeploy và kiểm tra worker trước khi nộp URL. Cloud chỉ cho phép các tài khoản được liệt kê, chặn tự đăng ký. Các kiểm tra RBAC và quyền trên từng đối tượng vẫn do ứng dụng gốc thực thi. Không dùng thông tin hoặc giao dịch thật.

## 6. Kiểm tra và xử lý sự cố

- `python manage.py check --database default` và `python manage.py check --deploy` trong /app. HSTS 3.600 giây cho đúng hostname. W005 và W021 là cảnh báo dự kiến do không áp dụng HSTS cho mọi tên miền con và không đăng ký preload cho miền tạm. Không bỏ qua cảnh báo khác.
- `python -m railway_deploy.audit` chỉ đọc. Lệnh kiểm tra mount, TLS, quyền, migration, hash từng tệp, tài khoản, probe, static và chặn khách ẩn danh. Cần kiểm tra thêm từ trình duyệt qua proxy thật.
- Host riêng `healthcheck.railway.app` chỉ nhận GET hoặc HEAD đúng `/health/`, không query. Mọi đường dẫn ứng dụng trên host này đều bị chặn. Host công khai vẫn chuyển HTTP sang HTTPS cho cả `/health/`. Nếu gặp vòng lặp hoặc 400, kiểm tra domain, X-Forwarded-Proto và cấu hình Railway, không đặt ALLOWED_HOSTS thành wildcard hoặc loại trừ /health/ toàn cục.
- Nếu setup dừng do quyền volume, kiểm tra mount, image CMD và UID. Không để Django chạy root. Nếu tài khoản hoặc tín dụng không đủ, dừng triển khai và dùng demo Windows đã nghiệm thu.
- Khi cần khóa phiên trình diễn, chuyển sang `maintenance`, xóa hai danh sách quyền và gỡ domain công khai nếu đã được phép. Chế độ này không chạy worker. Xem [hướng dẫn sao lưu](backup.md) trước thay đổi DDL hay phục hồi.

Tài liệu chính thức · [Dockerfile](https://docs.railway.com/builds/dockerfiles) · [Health check](https://docs.railway.com/deployments/healthchecks) · [Pre-deploy](https://docs.railway.com/deployments/pre-deploy-command) · [PostgreSQL SSL](https://github.com/railwayapp-templates/postgres-ssl) · [Volumes](https://docs.railway.com/volumes/reference).
