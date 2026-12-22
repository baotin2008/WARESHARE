"""One foreground Gunicorn master plus one supervised worker on the same volume."""
import os
import signal
import subprocess
import sys
import time

import django
from django.conf import settings
from django.core.management import call_command
from django.db import connections

from .release import check_runtime
from .seed import verify_data


def commands():
    port = os.environ.get("PORT", "")
    if not port.isdecimal() or not 1024 <= int(port) <= 65535:
        raise RuntimeError("Set PORT to an unprivileged TCP port")
    server = [
        sys.executable, "-m", "gunicorn", "config.wsgi:application",
        "--bind", f"0.0.0.0:{port}", "--workers", "1", "--threads", "2",
        "--timeout", "60", "--graceful-timeout", "18", "--forwarded-allow-ips=",
        "--no-control-socket",
    ]
    if settings.MODE == "serve":
        yield [sys.executable, "-m", "railway_deploy.worker"]
    yield server


def supervise(argv):
    children = []
    stopping = False

    def stop(*_):
        nonlocal stopping
        stopping = True

    signal.signal(signal.SIGINT, stop)
    signal.signal(signal.SIGTERM, stop)
    try:
        for cmd in argv:
            if not stopping:
                children.append(subprocess.Popen(cmd, start_new_session=True))
        while not stopping:
            for child in children:
                if child.poll() is not None:
                    print("A required process exited. Restart the service.", file=sys.stderr)
                    return 1
            time.sleep(0.4)
        return 0
    finally:
        for child in children:
            if child.poll() is None:
                child.terminate()
        deadline = time.monotonic() + 22
        for child in children:
            try:
                child.wait(timeout=max(0, deadline - time.monotonic()))
            except subprocess.TimeoutExpired:
                os.killpg(child.pid, signal.SIGKILL)
                child.wait()


def main():
    django.setup()
    check_runtime()
    if settings.MODE != "maintenance":
        verify_data()
    connections.close_all()
    call_command("collectstatic", interactive=False, verbosity=0)
    settings.HEARTBEAT.unlink(missing_ok=True)
    return supervise(commands())


if __name__ == "__main__":
    sys.exit(main())
