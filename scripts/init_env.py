"""Generate local credentials once, without printing or replacing them."""
import os
import secrets
from pathlib import Path

root = Path(__file__).resolve().parents[1]
template = (root / ".env.example").read_text(encoding="utf-8")
for key in ("DJANGO_SECRET_KEY", "POSTGRES_PASSWORD", "APP_DB_PASSWORD", "MIGRATION_PASSWORD","DEMO_PASSWORD"):
    template = template.replace(f"{key}=\n", f"{key}={secrets.token_hex(48)}\n")
with os.fdopen(os.open(root / ".env", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as f:
    f.write(template)
