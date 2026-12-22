# Tệp thay đổi theo Gate

A là thêm tệp, M là sửa tệp. Đường dẫn tính từ gốc repository. Danh sách từ Git, không bao gồm thư mục Figma tham chiếu được giữ ngoài Git.

## Gate A · ea7169d

- M `.env.example`
- M `.gitignore`
- M `AGENTS.md`
- A `docker/grants.sql`
- A `docker/roles.sql`
- A `docs/verification.md`
- A `docs/wareshare_specs/SHA256SUMS`
- A `docs/wareshare_specs/START_HERE.md`
- A `docs/wareshare_specs/WARESHARE_Acceptance_Matrix.md`
- A `docs/wareshare_specs/WARESHARE_Activity_Diagram.drawio`
- A `docs/wareshare_specs/WARESHARE_Activity_Diagram.pdf`
- A `docs/wareshare_specs/WARESHARE_Context_Diagram.drawio`
- A `docs/wareshare_specs/WARESHARE_Context_Diagram.pdf`
- A `docs/wareshare_specs/WARESHARE_Context_Flow_Register.md`
- A `docs/wareshare_specs/WARESHARE_DFD.drawio`
- A `docs/wareshare_specs/WARESHARE_DFD.pdf`
- A `docs/wareshare_specs/WARESHARE_DFD_Data_Dictionary.md`
- A `docs/wareshare_specs/WARESHARE_Design_Decisions.docx`
- A `docs/wareshare_specs/WARESHARE_ERD.pdf`
- A `docs/wareshare_specs/WARESHARE_FR_NFR.docx`
- A `docs/wareshare_specs/WARESHARE_Implementation_Guide.md`
- A `docs/wareshare_specs/WARESHARE_Integration_Audit.md`
- A `docs/wareshare_specs/WARESHARE_Project_Definition.docx`
- A `docs/wareshare_specs/WARESHARE_Relational_Schema.md`
- A `docs/wareshare_specs/WARESHARE_UI_Implementation_Guide.md`
- A `docs/wareshare_specs/WARESHARE_UML_Traceability.md`
- A `docs/wareshare_specs/WARESHARE_Use_Case_Diagram.drawio`
- A `docs/wareshare_specs/WARESHARE_Use_Case_Diagram.pdf`
- A `docs/wareshare_specs/text/WARESHARE_FR_NFR.md`
- A `docs/wareshare_specs/text/WARESHARE_Project_Definition.md`
- M `requirements.txt`
- M `scripts/init-env.ps1`
- M `scripts/init_env.py`
- A `scripts/manage.py`
- M `src/config/settings.py`
- M `src/config/urls.py`
- A `src/identity/__init__.py`
- A `src/identity/auth.py`
- A `src/identity/forms.py`
- A `src/identity/migrations/0001_initial.py`
- A `src/identity/migrations/__init__.py`
- A `src/identity/models.py`
- A `src/market/__init__.py`
- A `src/market/core.py`
- A `src/market/files.py`
- A `src/market/management/__init__.py`
- A `src/market/management/commands/__init__.py`
- A `src/market/management/commands/seed_demo.py`
- A `src/market/management/commands/worker.py`
- A `src/market/migrations/0001_initial.py`
- A `src/market/migrations/__init__.py`
- A `src/market/models.py`
- A `src/templates/login.html`
- A `tests/schema.json`
- A `tests/test_foundation.py`

## Gate B · 02f98b3

- M `docs/verification.md`
- A `src/market/booking.py`
- A `src/market/catalog.py`
- M `src/market/core.py`
- A `src/market/fonts/DejaVuSans.ttf`
- A `src/market/fonts/LICENSE`
- A `src/market/jobs.py`
- M `src/market/management/commands/worker.py`
- A `src/market/matching.py`
- M `src/market/models.py`
- A `src/market/provider.py`
- A `tests/test_booking.py`
- M `tests/test_foundation.py`

## Gate C · ea00635

- M `docs/verification.md`
- A `src/market/cases.py`
- A `src/market/handover.py`
- M `src/market/jobs.py`
- M `src/market/provider.py`
- A `src/market/settlement.py`
- A `tests/test_settlement.py`

## Gate D · 5a66145

- M `docs/verification.md`
- M `src/market/cases.py`
- A `src/market/changes.py`
- M `src/market/handover.py`
- M `src/market/jobs.py`
- A `src/market/support.py`
- A `tests/test_support.py`

## Gate E · HEAD

- M `.env.example`
- M `Dockerfile`
- M `README.md`
- M `compose.yaml`
- M `docker/init.sql`
- A `docs/acceptance.md`
- A `docs/evidence/accessibility.txt`
- A `docs/evidence/benchmark.txt`
- A `docs/evidence/booking-1280.png`
- A `docs/evidence/booking-360.png`
- A `docs/evidence/checkin-1280.png`
- A `docs/evidence/checkin-360.png`
- A `docs/evidence/checkout-1280.png`
- A `docs/evidence/checkout-360.png`
- A `docs/evidence/chromium.txt`
- A `docs/evidence/compose.qa.yaml`
- A `docs/evidence/home-1280.png`
- A `docs/evidence/home-360.png`
- A `docs/evidence/probes.txt`
- A `docs/evidence/schema.md`
- A `docs/evidence/search-1280.png`
- A `docs/evidence/search-360.png`
- A `docs/evidence/tests.txt`
- A `docs/evidence/transaction-ui.txt`
- A `docs/files-by-gate.md`
- M `docs/operations.md`
- M `docs/verification.md`
- A `scripts/check_scenarios.py`
- M `scripts/manage.py`
- A `scripts/verify_backup.py`
- M `src/config/settings.py`
- M `src/config/urls.py`
- M `src/identity/auth.py`
- M `src/identity/models.py`
- M `src/market/booking.py`
- M `src/market/cases.py`
- M `src/market/catalog.py`
- M `src/market/changes.py`
- M `src/market/core.py`
- M `src/market/files.py`
- A `src/market/forms.py`
- M `src/market/handover.py`
- M `src/market/jobs.py`
- M `src/market/management/commands/seed_demo.py`
- M `src/market/management/commands/worker.py`
- M `src/market/matching.py`
- M `src/market/models.py`
- M `src/market/provider.py`
- M `src/market/settlement.py`
- M `src/market/support.py`
- A `src/market/templatetags/__init__.py`
- A `src/market/templatetags/ws.py`
- A `src/market/views.py`
- A `src/serve.py`
- A `src/static/wareshare/app.js`
- A `src/static/wareshare/favicon.png`
- A `src/static/wareshare/style.css`
- A `src/static/wareshare/warehouse-hero.png`
- M `src/templates/base.html`
- A `src/templates/case.html`
- A `src/templates/deal.html`
- A `src/templates/detail.html`
- A `src/templates/home.html`
- M `src/templates/login.html`
- A `src/templates/register.html`
- A `src/templates/search.html`
- A `src/templates/shell.html`
- A `src/templates/space.html`
- A `src/templates/token.html`
- A `src/templates/workspace.html`
- A `tests/benchmark.py`
- A `tests/test_acceptance.py`
- M `tests/test_booking.py`
- M `tests/test_foundation.py`
- A `tests/test_recovery.py`
- M `tests/test_settlement.py`
- M `tests/test_support.py`
- A `tests/test_ui.py`
