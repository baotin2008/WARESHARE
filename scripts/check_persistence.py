"""Restart and recreate the local stack. Only write in a new disposable DB."""
import secrets
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def compose(*args):
    return subprocess.check_output(
        ["docker", "compose", *args], cwd=ROOT, text=True, timeout=150
    ).strip()


def db(*args):
    return compose("exec", "-T", "db", *args)


def check():
    token = secrets.token_hex(12)
    name = "probe_" + token
    psql = ("psql", "-XAt", "-v", "ON_ERROR_STOP=1", "-U", "postgres", "-d", name, "-c")
    up = ("up", "-d", "--wait", "--wait-timeout", "90", "--no-build", "--pull", "never")
    compose(*up)
    original = compose("ps", "-q", "db")
    db("createdb", "-U", "postgres", name)
    try:
        db(*psql, f"CREATE TABLE marker (value text); INSERT INTO marker VALUES ('{token}')")
        compose("restart", "db")
        compose(*up)
        if db(*psql, "SELECT value FROM marker") != token:
            raise RuntimeError("Restart lost the marker")
        print("PASS restart: marker recovered", flush=True)
        compose(*up, "--force-recreate")
        if original == compose("ps", "-q", "db"):
            raise RuntimeError("Database container was not recreated")
        if db(*psql, "SELECT value FROM marker") != token:
            raise RuntimeError("Recreation lost the marker")
        print("PASS recreation: new container, same marker, healthy services", flush=True)
    finally:
        db("dropdb", "-U", "postgres", name)
        print("Disposable database removed")


if __name__ == "__main__":
    check()
