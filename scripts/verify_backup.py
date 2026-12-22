"""Restore a custom-format dump in an isolated database and verify all private files."""

import argparse
import hashlib
import subprocess
import tarfile
import tempfile
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def pg(*args, stdin=None):
    return (
        subprocess.run(
            ["docker", "compose", "exec", "-T", "db", *args],
            stdin=stdin,
            stdout=subprocess.PIPE,
            cwd=ROOT,
            check=True,
        )
        .stdout.decode()
        .strip()
    )


def query(db, sql):
    return pg("psql", "-U", "postgres", "-XAt", "-d", db, "-v", "ON_ERROR_STOP=1", "-c", sql)


def verify(folder, source):
    if not (folder / "COMPLETE").is_file():
        raise ValueError("Incomplete backup")
    start = time.monotonic()
    db = "ws_restore_" + uuid.uuid4().hex
    pg("createdb", "-U", "postgres", db)
    try:
        with (folder / "wareshare.dump").open("rb") as dump:
            pg("pg_restore", "--exit-on-error", "-U", "postgres", "-d", db, stdin=dump)
        tables = query(
            db, "SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY tablename"
        ).splitlines()
        if not tables or not all(t.replace("_", "").isalnum() for t in tables):
            raise ValueError("Invalid schema")
        sql = (
            " UNION ALL ".join(f"""SELECT '{t}',count(*) FROM "{t}" """ for t in tables) + " ORDER BY 1"
        )
        rows = query(db, sql)
        if source and rows != query(source, sql):
            raise ValueError("Row counts differ. Check concurrent writes.")
        assets = query(db, "SELECT storage_key,sha256 FROM file_asset").splitlines()
        with tempfile.TemporaryDirectory() as temp, tarfile.open(folder / "private.tar", "r") as tar:
            for pair in assets:
                key, expected = pair.split("|")
                if not key.isalnum():
                    raise ValueError("Invalid storage key")
                member = tar.getmember("./" + key)
                if not member.isfile():
                    raise ValueError("Not a regular file")
                path = Path(temp) / key
                with tar.extractfile(member) as src, path.open("xb") as out:
                    out.write(src.read())
                if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                    raise ValueError("Checksum mismatch")
        print(
            f"Restore OK: {len(tables)} tables, {sum(int(row.split('|')[1]) for row in rows.splitlines())} rows, {len(assets)} files, {time.monotonic() - start:.2f}s, compare={bool(source)}"
        )
    finally:
        pg("dropdb", "-U", "postgres", db)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument(
        "--compare", help="Source database name, only when no other writes have occurred"
    )
    args = parser.parse_args()
    verify(args.folder, args.compare)
