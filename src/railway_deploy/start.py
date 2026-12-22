"""Image entry point. The mounted volume must exist before any database seed."""
import os
from pathlib import Path
import pwd
import subprocess
import sys
import tempfile

from .policy import ACCOUNTS, password_key


def require_mount(path):
    if (path != Path("/private_media") or path.is_symlink()
            or os.environ.get("RAILWAY_VOLUME_MOUNT_PATH") != str(path)
            or not any(line.split()[4] == str(path)
                       for line in Path("/proc/self/mountinfo").read_text().splitlines())):
        raise RuntimeError("Missing persistent Railway mount at /private_media")


def drop_privileges(path):
    user = pwd.getpwnam("web")
    if os.geteuid() == 0:
        os.chown(path, user.pw_uid, user.pw_gid, follow_symlinks=False)
        os.setgroups([])
        os.setgid(user.pw_gid)
        os.setuid(user.pw_uid)
    if os.geteuid() != user.pw_uid or os.geteuid() == 0:
        raise RuntimeError("Expected unprivileged web account")
    path.chmod(0o700)
    with tempfile.TemporaryFile(dir=path) as probe:
        probe.write(b"ok")
        probe.flush()


def main():
    os.umask(0o077)
    path = Path("/private_media")
    require_mount(path)
    drop_privileges(path)
    if os.getenv("CLOUD_MODE") == "setup":
        subprocess.run([sys.executable, "-m", "railway_deploy.seed"], check=True)
        for key in ["MIGRATION_PASSWORD", *(password_key(name) for name in ACCOUNTS)]:
            os.environ.pop(key, None)
    # Replace PID 1 to keep one-off credentials out of the server and its descendants.
    os.execv(sys.executable, [sys.executable, "-m", "railway_deploy.supervise"])


if __name__ == "__main__":
    main()
