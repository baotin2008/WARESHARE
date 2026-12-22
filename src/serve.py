"""Loopback demonstration. Keep HTTP and the PostgreSQL-backed worker together."""

import signal
import subprocess
import sys
import time


def main():
    def stop(*_):
        raise SystemExit(0)

    children = []
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    try:
        for args in [["worker"], ["runserver", "0.0.0.0:8000", "--noreload", "--insecure"]]:
            children.append(subprocess.Popen([sys.executable, "manage.py", *args]))
        while all(child.poll() is None for child in children):
            time.sleep(1)
        raise SystemExit(1)
    finally:
        for child in children:
            if child.poll() is None:
                child.terminate()
        for child in children:
            try:
                child.wait(timeout=4)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()


if __name__ == "__main__":
    main()
