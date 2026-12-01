### Problem 1: Environment Verification

**Problem:** Before implementing the monitoring solution, we needed to verify the Linux environment and confirm that the required development tools and system resources were available.

**Solution:** We used GitHub Codespaces running Ubuntu 24.04.5 LTS (Noble Numbat). We verified the Python interpreter, APT package manager, available disk space and memory.

**Environment details:**
- OS: Ubuntu 24.04.5 LTS
- Python: 3.14.2
- APT: 2.8.3
- Available disk space: 19 GB
- Available memory: 5.6 GB

**Result:** The development environment was successfully verified and is ready for project implementation.

**Evidence:** `screenshots/01-ubuntu-environment.png`
# linux-package-update-monitoring
Automated Linux package update monitoring with Prometheus and Grafana.
### Screenshot — Ubuntu Environment Verification

![Ubuntu Environment Verification](screenshots/01-ubuntu-environment.png)
### Problem 2: Detecting Pending Linux Package Updates

**Problem:** System administrators need a reliable way to identify outdated Linux packages without manually checking each server.

**Solution:** I used Ubuntu's APT package manager to refresh package metadata and identify packages with available updates.

Commands used:

```bash
sudo apt-get update
apt list --upgradable
```

**Findings:**
- APT successfully retrieved package information.
- Multiple packages were identified as upgradable.
- Installed and available package versions were displayed.
- Security repository information was present in the package sources.

**Result:** Package-update detection was successfully verified. No packages were installed or upgraded.

**Evidence:** `screenshots/02-pending-package-updates.png`
![Screenshot 2 - Pending package updates](screenshots/02-pending-package-updates.png)
![Screenshot 3A - Collector Summary](screenshots/03a-collector-summary.png)
![Screenshot 3B - Collector Package Details](screenshots/03b-collector-package-details.png)