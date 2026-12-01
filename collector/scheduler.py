import os
import schedule
import subprocess
import sys
import time
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
CHECKER = PROJECT_DIR / "collector" / "package_checker.py"

CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL_SECONDS", "3600"))


def run_package_check():
    print("Starting scheduled package check...", flush=True)

    result = subprocess.run(
        [sys.executable, str(CHECKER)],
        cwd=PROJECT_DIR
    )

    if result.returncode == 0:
        print("Package check completed successfully.", flush=True)
    else:
        print("Package check failed.", flush=True)


schedule.every(CHECK_INTERVAL).seconds.do(run_package_check)

print("Package monitoring scheduler started.", flush=True)
print(f"Package checks scheduled every {CHECK_INTERVAL} seconds.", flush=True)

while True:
    schedule.run_pending()
    time.sleep(1)