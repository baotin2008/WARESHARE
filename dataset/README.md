# WARESHARE — Synthetic Dataset

Bộ dữ liệu tổng hợp mô phỏng, dùng cho đồ án Phân tích và thiết kế hệ thống thông tin. Không phải dữ liệu khảo sát thị trường, doanh nghiệp thực tế hay dữ liệu cá nhân thật. Không chứa mật khẩu, giao dịch phát sinh trên máy demo hoặc chứng từ thật.

## Nguồn và cách tái tạo

- Các CSV là bản trích chọn lọc, dễ đọc từ [seed_demo.py](../src/market/management/commands/seed_demo.py) trong bản ứng dụng bàn giao commit `5271323`. Chúng không phải bản dump PostgreSQL và không phải file nhập trực tiếp vào DB. Khóa `WH01`/`L01` là mã tham chiếu tài liệu, không phải PK do DB sinh. Các ngày khả dụng được biểu diễn tương đối so với ngày chạy seed (0 và 730 ngày). Ô trống ở nhiệt độ biểu thị NULL (không khai báo). Trọng số và tỷ lệ tính theo phần trăm; đơn giá VND/m²/ngày.
- Để tạo dữ liệu chạy thật, dùng `py -3.12 scripts/manage.py seed_demo` sau khi khởi tạo cấu hình và migration như [README chính](../README.md). Password demo sinh cục bộ, không lưu trong CSV. Seed tạo 7 tài khoản, 3 doanh nghiệp, 3 kho, 3 listing, không tạo booking ban đầu. Các chứng từ an toàn PDF mô phỏng được tạo tự động.
- Dữ liệu kiểm thử tải được tạo trong database kiểm thử riêng bởi [tests/benchmark.py](../tests/benchmark.py): 3 listing seed + 497 listing bổ sung, 4 reservation/listing = 2.000 reservation, 20 người dùng đồng thời. Không nhập tập tải vào database demo; kết quả đo ở [benchmark.txt](../docs/evidence/benchmark.txt). Không tuyên bố CSV này là bản xuất dữ liệu benchmark thực tế.

## Danh mục CSV

| File | Số dòng dữ liệu | Nội dung |
|---|---:|---|
| [organizations.csv](organizations.csv) | 3 | Doanh nghiệp và vai trò |
| [users.csv](users.csv) | 7 | Tài khoản mô phỏng và vai trò |
| [warehouses.csv](warehouses.csv) | 3 | Kho và tọa độ giả lập |
| [space_listings.csv](space_listings.csv) | 3 | Vùng kho, sức chứa, giá thuê, nhiệt độ |
| [cargo_groups.csv](cargo_groups.csv) | 4 | Nhóm hàng |
| [compatibility_rules.csv](compatibility_rules.csv) | 10 | Ma trận tương thích nhóm hàng (cặp không thứ tự) |
| [listing_cargo_policies.csv](listing_cargo_policies.csv) | 12 | Chính sách hàng hóa trên từng listing |
| [services.csv](services.csv) | 1 | Danh mục dịch vụ |
| [listing_services.csv](listing_services.csv) | 2 | Dịch vụ tại listing |
| [business_parameters.csv](business_parameters.csv) | 17 | Tham số nghiệp vụ mặc định |
| [matching_profiles.csv](matching_profiles.csv) | 4 | Cấu hình trọng số Matching |
| [role_permissions.csv](role_permissions.csv) | 13 | Phân quyền theo vai trò |

Các trường `*_hours` tính theo giờ, `*_days` theo ngày, `*_pct*` theo phần trăm; `photo_min`, `review_min` và `notification_max_attempts` là số lượng. Toàn bộ CSV lưu UTF-8 BOM để dễ đọc tiếng Việt trên Windows.
