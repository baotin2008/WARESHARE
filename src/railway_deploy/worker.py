"""Reuse WARESHARE's existing single-tick command. Never fork another scheduler."""
import fcntl
import os
import sys
import time

import django
from django.conf import settings
from django.core.management import call_command
from django.db import connections


def main():
    django.setup()
    if settings.MODE != "serve":
        raise RuntimeError("Worker requires serve mode")
    lock = os.open(settings.MEDIA_ROOT, os.O_DIRECTORY | os.O_RDONLY)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        failures = 0
        while True:
            try:
                call_command("worker", once=True, skip_checks=True)
                temp = settings.HEARTBEAT.with_suffix(".tmp")
                temp.write_text(str(time.monotonic()))
                temp.replace(settings.HEARTBEAT)
                failures = 0
            except Exception as exc:
                failures += 1
                print(f"Worker tick failed ({type(exc).__name__})", file=sys.stderr)
                if failures >= 3:
                    return 1
            finally:
                connections.close_all()
            time.sleep(15)
    finally:
        os.close(lock)


if __name__ == "__main__":
    sys.exit(main())
