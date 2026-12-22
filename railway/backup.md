# Sao lưu và phục hồi WARESHARE trên Railway

## Cấu hình cần duyệt

Cần bảo vệ đồng thời dữ liệu PostgreSQL và mọi tệp tại `/private_media`. Snapshot của Railway tiêu thụ tín dụng theo dung lượng tăng thêm. Trước khi kích hoạt lịch hoặc tạo bản sao, kiểm tra Usage, hạn mức trên cả hai volume và sự phê duyệt của chủ tài khoản. Bộ cấu hình không tự kích hoạt dịch vụ sao lưu.

| Thành phần | Cấu hình đề nghị trong Service → Backups |
|---|---|
| Postgres · volume dữ liệu | Daily, mỗi 24 giờ, giữ 6 ngày theo chính sách Railway hiện tại |
| WARESHARE · /private_media | Daily, mỗi 24 giờ, cùng khoảng thời gian |
| Cặp sao lưu thủ công | Trước và sau buổi trình diễn, trước migration, trước chuyển gói hoặc phục hồi |

Theo dõi giờ chạy thành công gần nhất cho từng volume. Báo ngay nếu quá 24 giờ, một bên lỗi hoặc thiếu dung lượng. Hai lịch độc lập có thể lệch thời điểm. Dùng cặp thủ công trong thời gian chặn ghi để có điểm khôi phục đồng nhất. Không hứa RPO khi chưa theo dõi đủ chu kỳ.

## Tạo cặp nhất quán

1. Thông báo bảo trì. Chờ các thao tác đã nhận kết thúc. Chuyển riêng service WARESHARE sang `CLOUD_MODE=maintenance`, không chứa thông tin khởi tạo, chờ deploy cũ dừng hoàn toàn. Kiểm tra trang nghiệp vụ trả 503, health vẫn 200, không còn worker hoặc tiến trình khác ghi DB.
2. Qua Railway SSH của service ứng dụng, chạy `cd /app` rồi `python -m railway_deploy.audit`. Lệnh đọc bảng, đối chiếu từng tệp với kích thước và SHA-256. Ghi số tệp, SHA bản triển khai, thời gian UTC và môi trường vào sổ vận hành riêng.
3. Dùng Backups → Create Backup trên volume DB và volume media. Chờ trạng thái thành công ở cả hai rồi ghi hai ID theo cùng một mốc. Không ghi mật khẩu hoặc dữ liệu người dùng vào sổ. Bản sao thủ công chịu giới hạn dung lượng, xem [tài liệu](https://docs.railway.com/volumes/backups). Nếu một bên thất bại, đánh dấu cả cặp chưa dùng được và giữ nguyên cặp cũ.
4. Ghi lại tên biến cần cho phục hồi và phiên bản bí mật trong trình quản lý mật khẩu. Xác nhận đã lưu an toàn thông tin DB, khóa Django và mật khẩu demo ngoài Git. Volume không bảo toàn cấu hình Railway Variables.
5. Sau xác nhận, chuyển lại serve, kiểm tra audit, health và một lần đăng nhập được phép. Không bật API thật. Không dùng các script Docker Compose của localhost để thao tác Railway.

## Khôi phục

- Chỉ thực hiện sau phê duyệt thao tác dữ liệu. Giữ gốc, tránh restore đè trực tiếp. Ưu tiên thử **Restore into a new service** trong cùng project và environment nếu quota và ngân sách cho phép. Kiểm tra thêm dung lượng trước khi tạo từng service. Nếu thiếu quota, dừng để xin phương án, không xóa volume đang hoạt động.
- Giữ môi trường thử cô lập, không domain, không TCP proxy, không worker ghi dữ liệu. Ghép bản DB và media đúng cặp, cùng major PostgreSQL 17 và cùng revision ứng dụng. Trỏ DB_HOST về đúng PostgreSQL khôi phục trong mạng nội bộ. Gắn lại media tại `/private_media`. Kiểm tra thông tin đăng nhập phù hợp với thời điểm backup.
- Dùng `maintenance`, chạy audit, kiểm tra số tệp và migration. Khi đã được phép, thử serve cô lập với một worker, kiểm tra PDF, ảnh, đăng nhập và truy cập chéo. Chỉ mở lại sau khi mọi kiểm tra đạt và chủ dự án chấp thuận.
- Nếu audit lỗi, giữ nguyên cặp backup và môi trường gốc. Không seed bù tệp hoặc tự sửa schema. Với lỗi chỉ liên quan bản phát hành, chọn lại revision triển khai tốt gần nhất tương thích với DB. Không chọn bản main localhost cho Railway.

Snapshot do Railway quản lý phụ thuộc project và thời hạn lưu. Trước khi Trial hết hạn, thống nhất kế hoạch lưu bản ngoại tuyến được mã hóa nếu cần giữ dữ liệu. Không dùng bản sao Railway làm bản duy nhất dài hạn. Không đưa backup lên GitHub hay đính kèm cùng mã nộp bài.
