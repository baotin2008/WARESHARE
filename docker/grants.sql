GRANT DELETE ON django_session, login_attempt TO wareshare_web;
REVOKE UPDATE ON status_change_log, match_check_result, reconciliation_record, file_asset, handover_revision, handover_confirmation, handover_evidence, handover_line, dispute_message, dispute_evidence, incident_evidence, mediation_consent FROM wareshare_web;
REVOKE INSERT, UPDATE ON django_migrations, auth_permission, auth_group, auth_group_permissions FROM wareshare_web;
