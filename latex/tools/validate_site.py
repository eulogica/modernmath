"""Check frozen output and the independent Sphinx tree before any upload."""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
from threading import Lock

output_lock = Lock()


def validate(lane):
    success = True
    for name, command in lane:
        start = time.monotonic()
        with tempfile.TemporaryFile() as log:
            result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT)
            elapsed = time.monotonic() - start
            log.seek(0)
            # Print each report as a unit, retaining every check's diagnostics.
            with output_lock:
                print(f"::group::{name} ({elapsed:.1f}s, exit {result.returncode})", flush=True)
                shutil.copyfileobj(log, sys.stdout.buffer)
                sys.stdout.buffer.flush()
                print("\\n::endgroup::", flush=True)
        if result.returncode:
            success = False
    return success


def main():
    tmp = Path(os.environ["RUNNER_TEMP"])
    lanes = [
        [("Sphinx", ["./myst/build.sh", str(tmp / "sphinx-check")])],
        [("Internal links", [sys.executable, "latex/tools/check_links.py", "_site"])],
        [("HTML", [sys.executable, "latex/tools/check_site.py", "_site"]),
         ("Local assets", [sys.executable, "latex/tools/libraries.py", "--check", "_site"])],
    ]
    # One CPU each for Sphinx and links. HTML has up to two workers.
    os.environ["MM_SITE_WORKERS"] = "2"
    with ThreadPoolExecutor(max_workers=len(lanes)) as pool:
        results = list(pool.map(validate, lanes))
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
