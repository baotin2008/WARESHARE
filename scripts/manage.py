"""Run Django commands without mounting the schema credentials on the web service."""

import subprocess, sys, os
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def run(*args, stdin=None):
    subprocess.run(["docker", "compose", "exec", "-T", *args], input=stdin, check=True, cwd=root)


if __name__ == "__main__":
    cmd = sys.argv[1:]
    if not cmd:
        raise SystemExit("manage.py migrate | seed_demo | test tests | worker --once")
    secrets = dict(
        line.split("=", 1)
        for line in (root / ".env").read_text().splitlines()
        if "=" in line and not line.startswith("#")
    )
    args = []
    if cmd[0] in {"test", "migrate", "makemigrations"}:
        os.environ.update(
            MIGRATION_PASSWORD=secrets["MIGRATION_PASSWORD"],
            DB_PASSWORD=secrets["MIGRATION_PASSWORD"],
            DB_USER="wareshare_migrate",
        )
        args = ["-e", "DB_USER", "-e", "DB_PASSWORD"]
        if cmd[0] == "migrate":
            run(
                "-e",
                "MIGRATION_PASSWORD",
                "db",
                "psql",
                "-U",
                "postgres",
                "-d",
                "wareshare",
                stdin=(root / "docker/roles.sql").read_bytes(),
            )
    if cmd[0] == "seed_demo":
        os.environ["DEMO_PASSWORD"] = secrets["DEMO_PASSWORD"]
        args = ["-e", "DEMO_PASSWORD"]
    run(*args, "web", "python", "manage.py", *cmd)
    if cmd[0] == "migrate":
        run(
            "db",
            "psql",
            "-v",
            "ON_ERROR_STOP=1",
            "-U",
            "postgres",
            "-d",
            "wareshare",
            stdin=(root / "docker/grants.sql").read_bytes(),
        )
