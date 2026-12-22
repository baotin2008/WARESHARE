# Kiểm kê PostgreSQL 17.12

Đọc pg_constraint và pg_index trong schema public. Cột UQ không bao gồm index unique có điều kiện. Loại các bảng kỹ thuật Django khỏi thống kê 64 quan hệ.

| Quan hệ | PK | FK | CHECK | UQ | Unique có điều kiện |
|---|---:|---:|---:|---:|---:|
| agreement_document | 1 | 5 | 0 | 1 | 2 |
| amendment | 1 | 2 | 2 | 0 | 1 |
| amendment_consent | 1 | 2 | 1 | 1 | 0 |
| booking | 1 | 4 | 6 | 0 | 0 |
| booking_change | 1 | 3 | 2 | 0 | 0 |
| booking_change_consent | 1 | 2 | 1 | 1 | 0 |
| business_event | 1 | 1 | 1 | 1 | 0 |
| capacity_reservation | 1 | 2 | 3 | 1 | 1 |
| cargo_declaration_line | 1 | 2 | 5 | 1 | 0 |
| cargo_group | 1 | 0 | 1 | 1 | 0 |
| commission_obligation | 1 | 2 | 0 | 1 | 0 |
| commission_record | 1 | 1 | 1 | 1 | 0 |
| commission_revision | 1 | 1 | 5 | 1 | 0 |
| compatibility_rule | 1 | 3 | 1 | 1 | 0 |
| compatibility_version | 1 | 1 | 1 | 2 | 0 |
| contract | 1 | 1 | 1 | 1 | 0 |
| contract_template | 1 | 1 | 1 | 2 | 0 |
| delivery_attempt | 1 | 1 | 3 | 2 | 0 |
| dispute_block | 1 | 2 | 0 | 1 | 0 |
| dispute_case | 1 | 5 | 2 | 0 | 0 |
| dispute_evidence | 1 | 2 | 0 | 1 | 0 |
| dispute_hold | 1 | 2 | 2 | 0 | 0 |
| dispute_message | 1 | 2 | 0 | 0 | 0 |
| file_asset | 1 | 1 | 1 | 1 | 0 |
| financial_obligation | 1 | 2 | 3 | 1 | 0 |
| handover_confirmation | 1 | 2 | 3 | 1 | 0 |
| handover_evidence | 1 | 2 | 0 | 1 | 0 |
| handover_line | 1 | 2 | 2 | 1 | 0 |
| handover_revision | 1 | 2 | 1 | 1 | 0 |
| handover_session | 1 | 4 | 3 | 1 | 0 |
| handover_token | 1 | 1 | 1 | 1 | 1 |
| hold_operation | 1 | 2 | 3 | 1 | 1 |
| incident | 1 | 2 | 1 | 0 | 0 |
| incident_evidence | 1 | 2 | 0 | 1 | 0 |
| insurance_reference | 1 | 3 | 2 | 0 | 0 |
| listing_cargo_policy | 1 | 2 | 1 | 1 | 0 |
| listing_service | 1 | 2 | 0 | 1 | 0 |
| login_attempt | 1 | 0 | 0 | 0 | 0 |
| match_check_result | 1 | 4 | 1 | 0 | 0 |
| mediation_consent | 1 | 2 | 1 | 1 | 0 |
| mediation_result | 1 | 3 | 4 | 0 | 0 |
| membership | 1 | 2 | 1 | 1 | 0 |
| membership_role | 1 | 2 | 0 | 1 | 0 |
| notification | 1 | 2 | 0 | 1 | 0 |
| organization | 1 | 0 | 1 | 1 | 0 |
| organization_document | 1 | 3 | 1 | 0 | 0 |
| organization_role | 1 | 1 | 2 | 1 | 0 |
| parameter_version | 1 | 1 | 17 | 2 | 0 |
| payment_schedule_item | 1 | 2 | 4 | 1 | 1 |
| payment_transaction | 1 | 1 | 3 | 2 | 2 |
| permission | 1 | 0 | 0 | 1 | 0 |
| platform_role | 1 | 2 | 0 | 1 | 0 |
| ranking_profile | 1 | 1 | 7 | 1 | 0 |
| reconciliation_record | 1 | 2 | 1 | 0 | 0 |
| review | 1 | 4 | 2 | 1 | 0 |
| role | 1 | 0 | 1 | 1 | 0 |
| role_permission | 1 | 2 | 0 | 1 | 0 |
| service_catalog | 1 | 0 | 0 | 1 | 0 |
| signature_event | 1 | 2 | 2 | 1 | 3 |
| space_listing | 1 | 2 | 7 | 1 | 0 |
| status_change_log | 1 | 1 | 1 | 1 | 0 |
| user_account | 1 | 0 | 1 | 1 | 0 |
| warehouse | 1 | 1 | 2 | 0 | 0 |
| warehouse_document | 1 | 3 | 2 | 0 | 0 |
| **Tổng** | 64 | 119 | 121 | 54 | 12 |

Bảng kỹ thuật Django gồm auth_group, auth_group_permissions, auth_permission, django_content_type, django_migrations, django_session, user_account_groups, user_account_user_permissions.

## Migration đã áp dụng

- contenttypes.0001_initial
- contenttypes.0002_remove_content_type_name
- auth.0001_initial
- auth.0002_alter_permission_name_max_length
- auth.0003_alter_user_email_max_length
- auth.0004_alter_user_username_opts
- auth.0005_alter_user_last_login_null
- auth.0006_require_contenttypes_0002
- auth.0007_alter_validators_add_error_messages
- auth.0008_alter_user_username_max_length
- auth.0009_alter_user_last_name_max_length
- auth.0010_alter_group_name_max_length
- auth.0011_update_proxy_permissions
- auth.0012_alter_user_first_name_max_length
- identity.0001_initial
- market.0001_initial
- sessions.0001_initial

## Đặc quyền

| Role | Superuser | Tạo DB | Tạo bảng trong public |
|---|---|---|---|
|wareshare_migrate|f|t|t|
|wareshare_web|f|f|f|
