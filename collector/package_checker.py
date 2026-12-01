#!/usr/bin/env python3

import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

OUTPUT_FILE = Path("data/package_updates.json")


def get_timestamp():
    return datetime.now(timezone.utc).isoformat()


def refresh_apt():
    result = subprocess.run(
        ["sudo", "-n", "apt-get", "update"],
        capture_output=True,
        text=True,
        timeout=300
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.strip() or "APT refresh failed"
        )


def check_packages():
    result = subprocess.run(
        ["apt", "list", "--upgradable"],
        capture_output=True,
        text=True,
        timeout=60
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.strip() or "APT check failed"
        )

    packages = []

    for line in result.stdout.splitlines():
        match = re.match(
            r"^([^/]+)/(\S+)\s+(\S+)\s+\S+\s+"
            r"\[upgradable from: (.+)\]$",
            line.strip()
        )

        if not match:
            continue

        package, repository, available, installed = match.groups()

        repositories = repository.split(",")

        has_security = any(
            repo.endswith("-security") for repo in repositories
        )

        has_updates = any(
            repo.endswith("-updates") for repo in repositories
        )

        if has_security and has_updates:
            security_status = "ambiguous_repository"
        elif has_security:
            security_status = "security_repository_only"
        else:
            security_status = "not_indicated"

        packages.append({
            "name": package.split(":")[0],
            "installed_version": installed,
            "available_version": available,
            "repository": repository,
            "security_repository": security_status == "security_repository_only",
            "security_status": security_status
        })

    return packages


def main():
    checked_at = get_timestamp()

    try:
        print("Refreshing APT package information...", flush=True)

        refresh_apt()

        print("Checking available package updates...", flush=True)

        packages = check_packages()

        report = {
            "server": "codespaces-ubuntu",
            "checked_at": get_timestamp(),
            "check_success": True,
            "pending_package_count": len(packages),
            "packages": packages,
            "error": None
        }

    except Exception as error:
        report = {
            "server": "codespaces-ubuntu",
            "checked_at": get_timestamp(),
            "check_success": False,
            "pending_package_count": None,
            "packages": [],
            "error": str(error)
        }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    OUTPUT_FILE.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print(json.dumps(report, indent=4))

    if not report["check_success"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
