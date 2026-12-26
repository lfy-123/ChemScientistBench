"""Install the pinned Antigravity CLI locally on Linux x64."""
import fcntl
import hashlib
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tarfile
import urllib.request

VERSION = "1.5.0"
SHA256 = "f65e365a67be49abdaf92f5669c3157bd4b9c569f6b9f448340b00ca261b0f01"
URL = f"https://github.com/google-antigravity/antigravity-cli/releases/download/{VERSION}/agy_cli_linux_x64.tar.gz"


def install(root):
    executable = root / f".cache/harness/antigravity-{VERSION}/bin/agy"
    executable.parent.mkdir(parents=True, exist_ok=True)
    with (executable.parent / "install.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if executable.is_file():
            result = subprocess.run([str(executable), "--version"], capture_output=True, text=True, timeout=15)
            if result.returncode == 0 and result.stdout.strip() == VERSION:
                return executable
        if platform.system() != "Linux" or platform.machine() not in {"x86_64", "amd64"}:
            raise SystemExit("This evaluation installation requires Linux x64")
        archive = root / f".cache/downloads/antigravity-{VERSION}-linux-x64.tar.gz"
        archive.parent.mkdir(parents=True, exist_ok=True)
        if not archive.is_file():
            temporary = archive.with_suffix(".download")
            with urllib.request.urlopen(URL, timeout=60) as response, temporary.open("wb") as output:
                shutil.copyfileobj(response, output)
            os.replace(temporary, archive)
        if hashlib.sha256(archive.read_bytes()).hexdigest() != SHA256:
            raise SystemExit("Antigravity archive checksum mismatch; installation stopped")
        temporary = executable.with_suffix(".installing")
        with tarfile.open(archive) as bundle, bundle.extractfile("antigravity") as source, temporary.open("wb") as output:
            shutil.copyfileobj(source, output)
        temporary.chmod(0o755)
        result = subprocess.run([str(temporary), "--version"], capture_output=True, text=True, timeout=15)
        if result.returncode or result.stdout.strip() != VERSION:
            raise SystemExit("Antigravity installed version verification failed")
        os.replace(temporary, executable)
    return executable


if __name__ == "__main__":
    print(install(Path(sys.argv[1]).resolve()))
