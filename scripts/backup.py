"""Stream binary PostgreSQL and private file backups safely on Windows/Linux."""
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def backup():
    folder = ROOT / "backups" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    folder.mkdir(mode=0o700, parents=True, exist_ok=False)
    for filename, service, args in [
        ("wareshare.dump", "db", ["pg_dump", "-U", "postgres", "-Fc", "wareshare"]),
        ("private.tar", "web", ["tar", "-C", "/private_media", "-cf", "-", "."]),
    ]:
        path = folder / filename
        with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as f:
            subprocess.run(["docker", "compose", "exec", "-T", service, *args],
                           cwd=ROOT, stdout=f, check=True)
        if not path.stat().st_size:
            raise RuntimeError(f"Empty backup: {filename}")
    (folder / "COMPLETE").touch()
    print(folder)


if __name__ == "__main__":
    backup()
