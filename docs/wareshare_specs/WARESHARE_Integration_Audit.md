# WARESHARE — Kiểm định tích hợp trước triển khai

## Kết quả kiểm tra cấu trúc thực chạy

| Kiểm tra | Kết quả | Bằng chứng |
|---|---|---|
| FR/NFR IDs | PASS | 75 FR / 28 NFR |
| FR–AD–DFD mapping | PASS | so từng dòng UML với Process Register |
| UC diagram IDs | PASS | 43 |
| AD diagram IDs | PASS | 75 trang XML |
| Context edge endpoints | PASS | all connected endpoints exist |
| DFD edge endpoints | PASS | all connected endpoints exist |
| UC edge endpoints | PASS | all connected endpoints exist |
| AD edge endpoints | PASS | all connected endpoints exist |
| Context boundary | PASS | 18 directed labelled edges |
| DFD labelled flows | PASS | 126 parent, 231 child; bỏ cạnh trang trí |
| Parent/child balance ID | PASS | 229 child cross-boundary; internal not mapped: F047,F064 |
| Relation/column uniqueness | PASS | 64 relations |
| FK target integrity | PASS | 119 FKs |
| Cardinality FK/UQ/NULL | PASS | 119 FK rows match; BR-05 requires ≥1 cargo line per Booking via service |

Đây là kiểm tra tĩnh các file thực tế, không phải kiểm thử app. Balancing theo ID không chứng minh đủ thành phần dữ liệu. Quan hệ cardinality kiểm tra trên bảng schema; không kiểm tra hình học từng đường trên PDF trong lượt này.

## Functional dependencies và chuẩn hóa

Mỗi khóa toàn phần liệt kê dưới đây xác định tất cả thuộc tính còn lại trong quan hệ. Khóa UNIQUE nullable chỉ là uniqueness có điều kiện, không phải candidate key toàn phần. Khóa id không tự chứng minh 3NF. Kiểm 1NF: các tập lặp hoạt động (cargo, role, service, evidence, signature) tách thành quan hệ; JSONB chỉ là document snapshot/lịch sử. 2NF: với khóa ứng viên ghép, thuộc tính mô tả danh mục nằm tại bảng riêng; các bảng nối chỉ chứa ID và thông tin của chính mối liên hệ. 3NF: với mọi FD không tầm thường X→A, X là superkey hoặc A là thuộc tính khóa; các trường dẫn xuất và liên kết dư có ghi chú riêng, không tuyên bố 64 bảng đều đạt 3NF nghiêm ngặt.

| Quan hệ | Khóa toàn phần khai báo | UQ nullable | Nhận xét FD / ràng buộc |
|---|---|---|---|
| user_account | id, email | — | email normalized; Django inherited technical columns not modeled |
| organization | id, enterprise_code | — | No additional non-key FD identified from declared semantics; verify implementation. |
| organization_role | id, (organization_id,role) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| membership | id, (organization_id,user_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| role | id, code | — | No additional non-key FD identified from declared semantics; verify implementation. |
| membership_role | id, (membership_id,role_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| platform_role | id, (user_id,role_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| permission | id, code | — | No additional non-key FD identified from declared semantics; verify implementation. |
| role_permission | id, (role_id,permission_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| login_attempt | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| organization_document | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| warehouse | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| warehouse_document | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| space_listing | id, (warehouse_id,zone_code) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| listing_cargo_policy | id, (listing_id,cargo_group_id,policy) | — | ACCEPT/REJECT mutually exclusive: conditional uniqueness per listing/group |
| service_catalog | id, code | — | No additional non-key FD identified from declared semantics; verify implementation. |
| listing_service | id, (listing_id,service_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| cargo_group | id, code | — | No additional non-key FD identified from declared semantics; verify implementation. |
| compatibility_version | id, version_no, effective_at | — | No additional non-key FD identified from declared semantics; verify implementation. |
| compatibility_rule | id, (version_id,group_a_id,group_b_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| parameter_version | id, version_no, effective_at | — | No additional non-key FD identified from declared semantics; verify implementation. |
| ranking_profile | id, (parameter_version_id,code) | — | 5 weights sum 100; domain equation not independent fact |
| contract_template | id, version_no, effective_at | — | No additional non-key FD identified from declared semantics; verify implementation. |
| booking | id | — | end_date/current status controlled projection, commercial snapshot |
| cargo_declaration_line | id, (booking_id,line_no) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| match_check_result | id | — | immutable JSON history; amendment→booking consistency |
| capacity_reservation | id | amendment_id | amendment_id can imply booking_id via amendment→contract; retain for locking, enforce same booking |
| booking_change | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| booking_change_consent | id, (change_id,party) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| contract | id, booking_id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| amendment | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| amendment_consent | id, (amendment_id,party) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| agreement_document | id | amendment_id | amendment_id can imply contract_id; enforce consistency |
| signature_event | id, request_key | — | partial unique successful event per document/party, not global key |
| insurance_reference | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| payment_schedule_item | id, (booking_id,kind,sequence_no) | — | amendment_id can imply booking_id; enforce consistency |
| financial_obligation | id, business_key | — | hold_id and item link same booking; earmarked allocation invariant |
| payment_transaction | id, request_key, (obligation_id,attempt_no) | — | partial unique pending/success per obligation, not global key |
| reconciliation_record | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| commission_record | id, schedule_item_id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| commission_revision | id, (commission_id,revision_no) | — | host_net = net_rent − fee: derived accounting snapshot; verify, not pure 3NF claim |
| commission_obligation | id, obligation_id | — | revision and obligation refer to same rent item |
| handover_session | id, (booking_id,kind) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| handover_token | id, token_hash | — | partial unique unconsumed/unrevoked per session; no time-based index predicate |
| handover_revision | id, (session_id,revision_no) | — | checklist structured document; no live repeating relation |
| handover_line | id, (revision_id,cargo_line_id) | — | revision and cargo line must belong to same booking |
| handover_evidence | id, (revision_id,file_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| handover_confirmation | id, (revision_id,party) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| incident | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| incident_evidence | id, (incident_id,file_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| dispute_case | id | — | incident/session references imply booking; enforce consistency |
| dispute_block | id, (dispute_id,schedule_item_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| dispute_message | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| dispute_evidence | id, (dispute_id,file_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| mediation_result | id | — | No additional non-key FD identified from declared semantics; verify implementation. |
| mediation_consent | id, (result_id,party) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| dispute_hold | id | — | dispute_id and deposit_item_id imply same booking; check service |
| hold_operation | id, operation_key | — | result and hold must belong to same dispute |
| review | id, (booking_id,author_org_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| notification | id, (event_id,recipient_id) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| delivery_attempt | id, request_key, (notification_id,channel,attempt_no) | — | No additional non-key FD identified from declared semantics; verify implementation. |
| file_asset | id, storage_key | — | No additional non-key FD identified from declared semantics; verify implementation. |
| business_event | id, event_key | — | polymorphic object reference and structured historical JSON; not FK |
| status_change_log | id, event_id | — | event_id unique; object/actor/time reside in business_event |

Các ngoại lệ projection/snapshot và đường tham chiếu dư phải có kiểm tra liên bảng hoặc transaction. Không thêm/xóa cột ở đợt kiểm định này. Chưa kiểm thử migration PostgreSQL, chưa chứng minh tất cả FD ngữ nghĩa độc lập với giả định nghiệp vụ, chưa kiểm tra trực tiếp Draw.io.

## Điểm cần kiểm soát trước khi lập trình

| ID | Phát hiện / rủi ro | Cách chốt |
|---|---|---|
| IA-01 | FK thông thường chỉ đảm bảo mỗi cargo line có Booking, không đảm bảo Booking có >=1 dòng. | Tạo Booking và cargo lines nguyên tử theo BR-05, không dùng CHECK liên hàng. Cardinality 1..N giữ nguyên. |
| IA-02 | Dự báo chiếm chỗ quá hạn có thể bị hiểu thành mọi Booking tương lai đều chặn vô hạn. | Chỉ mở rộng khi đã thực sự quá ngày kết thúc và chưa trả, theo BR-03; test cả trước và sau quá hạn. |
| IA-03 | Dữ liệu search H9/chứng nhận/ưu tiên có thể mất khi đến bước Accept. | Lưu Match Check Result REQUEST input_snapshot đầy đủ; Accept/Extend đọc lại yêu cầu và kiểm hiện hành; không ghi đè kết quả cũ. |
| IA-04 | PDF hợp đồng tạo bất đồng bộ có nguy cơ lấy mẫu mới thay mẫu ở Accepted. | Tạo agreement_document với template_id chốt ngay trong transaction Accepted; tạo file sau nếu cần; không ký trước khi file sẵn sàng. |
| IA-05 | Callback thành công muộn khi item đã Cancelled dễ bị bỏ hoặc hồi sinh Booking. | Ghi nhận PSP thực tế, hoàn theo ER-02, projection item theo thực thu/hoàn; không hồi sinh Booking. |
| IA-06 | Dispute mở nhưng chưa được Support phân công có thể tranh chấp với worker hoàn cọc. | Chặn khoản liên quan ngay khi mở hợp lệ, quyết định số giữ khi có căn cứ; khóa item cọc/booking và không đếm hai lần pending. |
| IA-07 | Database runtime chưa có quyền CREATE, chưa migrate. | Custom user ở migration đầu; role migration riêng, runtime tối thiểu, không superuser. |
| IA-08 | Độ phủ FR không phải bằng chứng ngữ nghĩa hoặc app pass. | 103 yêu cầu NOT RUN, 16 tích hợp bổ sung, gate A–E, kiểm bằng PostgreSQL và UI thực. |

Các lựa chọn diễn giải triển khai được ghi trong Implementation Guide IC-01–06; không thay đổi số bảng/khóa, hình sơ đồ hay phạm vi đề tài. Nếu phát hiện mâu thuẫn khác khi thực thi, báo theo ID và sửa đồng bộ, không tự sửa âm thầm. Nội dung pháp lý kế thừa chưa xác minh toàn văn.
