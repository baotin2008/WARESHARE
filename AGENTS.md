# Quy tắc phát triển WARESHARE

Áp dụng cho toàn bộ repository.

1. Chỉ dùng Project Definition, FR/NFR, DFD, UML, ERD và Relational Schema đã được phê duyệt làm căn cứ nghiệp vụ.
2. Không tự ý bổ sung, sửa đổi hoặc loại bỏ yêu cầu nghiệp vụ.
3. Không tự ý thay đổi trạng thái đối tượng, quan hệ dữ liệu, công thức tài chính hoặc quy tắc phân quyền.
4. Không hard-code các tham số nghiệp vụ có thể cấu hình.
5. Không tích hợp dịch vụ thanh toán hoặc ký điện tử thực tế. Chỉ mô phỏng theo đặc tả đã duyệt.
6. Không triển khai AI, Machine Learning, Blockchain, IoT hoặc chức năng quản lý vận hành kho (WMS).
7. Khi tài liệu mâu thuẫn, ghi nhận tài liệu, phiên bản, mục liên quan và điểm mâu thuẫn. Báo cáo Lead System Analyst và chờ kết luận cho phần bị ảnh hưởng. Không tự sửa thiết kế.
8. Mọi chức năng triển khai phải truy vết được về FR/NFR đã duyệt. Ghi rõ mã yêu cầu tương ứng trong mô tả thay đổi hoặc tài liệu kiểm thử.
9. Chỉ tuyên bố hoàn thành chức năng sau khi đã thực thi và kiểm thử. Báo cáo kết quả thực tế và nêu rõ phần chưa kiểm chứng.
10. Không đưa bí mật, API key, mật khẩu hoặc tệp chứa thông tin xác thực vào repository.

## Nền tảng đã duyệt

- Modular Monolith với Python 3.12, Django 5.2 LTS, Django ORM, Psycopg 3 và PostgreSQL 17. Dùng PostgreSQL cho kiểm thử tích hợp và demo chính thức. Không thay bằng SQLite.
- Django Templates, HTML5, CSS3, JavaScript và Bootstrap 5 cục bộ. Dùng Django Authentication, RBAC và kiểm tra quyền trên từng đối tượng theo đặc tả sau này.
- Lưu tệp trong private local storage. Không mở URL công khai cho media. Dùng Docker Compose, Git và Django Test Framework.
- Chỉ mô phỏng Payment, E-signature và Notification sau khi có đặc tả. Không kết nối nhà cung cấp thật.

## Phạm vi hiện tại
Đã được phép triển khai Gate A–E theo docs/wareshare_specs. Ưu tiên Definition, FR/NFR, mô hình và schema, IC-01–06, nghiệm thu, UI rồi prototype. Không thực thi mã trong figma_reference, không tái sử dụng credential hoặc nghiệp vụ prototype. Mỗi Gate phải có commit và ghi nhận kết quả kiểm thử thực trên PostgreSQL. Không xóa volume, backup, không push ra ngoài. Đọc docs/verification.md và README trước khi chạy.
