
import unittest
from unittest.mock import patch, MagicMock

from collector.package_checker import check_packages


class TestPackageChecker(unittest.TestCase):

    # Test 1: Detect pending package updates
    @patch("collector.package_checker.subprocess.run")
    def test_detects_pending_packages(self, mock_run):
        mock_run.return_value = MagicMock(
            returncode=0,
            stdout=(
                "Listing...\n"
                "zip/noble-security 3.0-13ubuntu0.3 amd64 "
                "[upgradable from: 3.0-13ubuntu0.2]\n"
            ),
            stderr=""
        )

        packages = check_packages()

        self.assertEqual(len(packages), 1)
        self.assertEqual(packages[0]["name"], "zip")
        self.assertEqual(
            packages[0]["installed_version"],
            "3.0-13ubuntu0.2"
        )
        self.assertEqual(
            packages[0]["available_version"],
            "3.0-13ubuntu0.3"
        )
        self.assertEqual(
            packages[0]["security_status"],
            "security_repository_only"
        )

    # Test 2: Detect APT command failure
    @patch("collector.package_checker.subprocess.run")
    def test_detects_apt_failure(self, mock_run):
        mock_run.return_value = MagicMock(
            returncode=100,
            stdout="",
            stderr="Temporary repository error"
        )

        with self.assertRaises(RuntimeError) as error:
            check_packages()

        self.assertIn(
            "Temporary repository error",
            str(error.exception)
        )

    # Test 3: Handle ambiguous security repository
    @patch("collector.package_checker.subprocess.run")
    def test_handles_ambiguous_security_repository(self, mock_run):
        mock_run.return_value = MagicMock(
            returncode=0,
            stdout=(
                "Listing...\n"
                "apt/noble-updates,noble-security "
                "2.8.4ubuntu0.1 amd64 "
                "[upgradable from: 2.8.3]\n"
            ),
            stderr=""
        )

        packages = check_packages()

        self.assertEqual(len(packages), 1)
        self.assertEqual(
            packages[0]["security_status"],
            "ambiguous_repository"
        )
        self.assertFalse(
            packages[0]["security_repository"]
        )


if __name__ == "__main__":
    unittest.main()
