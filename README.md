# Linux Package Update Monitoring

Automated Linux package update monitoring using Python, Prometheus, and Grafana.

## Project Overview

This project detects pending Linux package updates, collects package information, and prepares monitoring data for visualization through Grafana.

The goal is to help system administrators identify outdated packages, monitor update status, and detect monitoring failures without manually checking servers.

---

## Problem 1: Environment Verification

**Problem:** Before implementing the monitoring solution, we needed to verify the Linux environment and confirm that the required development tools and system resources were available.

**Solution:** We used GitHub Codespaces running Ubuntu 24.04.5 LTS (Noble Numbat). We verified the Python interpreter, APT package manager, available disk space and memory.

**Environment details:**
- OS: Ubuntu 24.04.5 LTS
- Python: 3.14.2
- APT: 2.8.3
- Available disk space: 19 GB
- Available memory: 5.6 GB

**Result:** The development environment was successfully verified and is ready for project implementation.

**Evidence:**

![Screenshot 1 - Ubuntu Environment Verification](screenshots/01-ubuntu-environment.png)

---

## Problem 2: Detecting Pending Linux Package Updates

**Problem:** System administrators need a reliable way to identify outdated Linux packages without manually checking each server.

**Solution:** I used Ubuntu's APT package manager to refresh package metadata and identify packages with available updates.

**Commands used:**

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

**Evidence:**

![Screenshot 2 - Pending Package Updates](screenshots/02-pending-package-updates.png)

---

## Problem 3: Automated Package Update Collector

**Problem:** Manually checking and recording package updates is time-consuming and difficult to monitor consistently.

**Solution:** I developed a Python collector to automatically retrieve pending package updates and generate structured JSON monitoring data.

The collector records:
- Server name
- Check timestamp
- Check success or failure
- Pending package count
- Package names
- Installed versions
- Available versions
- Repository information
- Security repository classification

**Result:** The collector successfully generated structured JSON containing detected package updates.

**Evidence:**

![Screenshot 3A - Collector Summary](screenshots/03a-collector-summary.png)

![Screenshot 3B - Collector Package Details](screenshots/03b-collector-package-details.png)

---

## Problem 4: Automated Tests

**Problem:** The package collector must handle normal update detection and errors reliably.

**Solution:** I created automated unit tests using Python's `unittest` framework and mocked APT command responses.

**Tests performed:**
- Verified detection of pending package updates.
- Verified handling of APT command failures.
- Verified correct handling of ambiguous security repository information.

**Result:** All three automated tests passed successfully.

**Command used:**

```bash
python3 -m unittest discover -s tests -v
```

**Evidence:**

![Screenshot 4 - Automated Test Results](screenshots/04-automated-tests.png)

---

## Technologies Used

- Linux (Ubuntu)
- Python
- APT
- JSON
- Git & GitHub
- Prometheus
- Grafana

---

## Project Status

- [x] Linux environment verification
- [x] Pending package update detection
- [x] Python package collector
- [x] JSON monitoring output
- [x] Automated unit tests
- [ ] Scheduled package checks
- [ ] Prometheus integration
- [ ] Grafana dashboard
- [ ] Monitoring failure and stale-data detection
- [ ] Documentation and handover

