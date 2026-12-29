import os
from pathlib import Path
import subprocess
import tempfile
import unittest


REPO_ROOT = Path(__file__).resolve().parents[2]
DIAGNOSE = REPO_ROOT / "skills/apple-container-skill/scripts/diagnose.sh"
IMAGE = "docker.io/library/alpine:3.22"


class DiagnoseTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.log = self.root / "invocations"
        self.env = dict(
            os.environ,
            PATH=str(self.root),
            DIAGNOSE_TEST_LOG=str(self.log),
            DIAGNOSE_TEST_FAILURE="",
        )
        self.stub("uname", 'case "$1" in -s) echo Darwin ;; -m) echo arm64 ;; esac')
        self.stub("sw_vers", "echo 27.2.1")
        self.stub(
            "container",
            """
printf '%s\\n' "$*" >> "$DIAGNOSE_TEST_LOG"
case "$1:$2" in
  --version:) echo 'container CLI version 1.5.0' ;;
  system:status) check=service ;;
  image:pull) check=pull ;;
  run:--rm) check=dns; [[ "$4" != wget ]] || check=https ;;
  *) exit 99 ;;
esac
[[ -z ${check:-} || "$check" != "$DIAGNOSE_TEST_FAILURE" ]] || exit 23
""",
        )

    def stub(self, name, body):
        path = self.root / name
        path.write_text(f"#!/bin/bash\n{body}\n")
        path.chmod(0o755)

    def run_diagnose(self, *args, failure=""):
        self.env["DIAGNOSE_TEST_FAILURE"] = failure
        return subprocess.run(
            ["/bin/bash", str(DIAGNOSE), *args],
            cwd=self.root,
            env=self.env,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_default_is_status_only_from_another_directory(self):
        result = self.run_diagnose()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.log.read_text().splitlines(), ["--version", "system status"])

    def test_unsupported_os_skips_cli(self):
        self.stub("sw_vers", "echo 15.7")
        result = self.run_diagnose()
        self.assertEqual(result.returncode, 1)
        self.assertIn("outside the current", result.stderr)
        self.assertFalse(self.log.exists())

    def test_stopped_service_skips_probe(self):
        result = self.run_diagnose("--probe", IMAGE, failure="service")
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAILED: Service status", result.stderr)
        self.assertEqual(self.log.read_text().splitlines(), ["--version", "system status"])

    def test_pull_failure_skips_guest_checks(self):
        result = self.run_diagnose("--probe", IMAGE, failure="pull")
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAILED: Image pull", result.stderr)
        self.assertNotIn("run --rm", self.log.read_text())

    def test_dns_failure_is_reported_even_when_https_succeeds(self):
        result = self.run_diagnose("--probe", IMAGE, failure="dns")
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAILED: Guest DNS", result.stderr)
        self.assertIn("OK: Guest HTTPS", result.stdout)

    def test_https_failure_is_distinguished_from_dns(self):
        result = self.run_diagnose("--probe", IMAGE, failure="https")
        self.assertEqual(result.returncode, 1)
        self.assertIn("OK: Guest DNS", result.stdout)
        self.assertIn("FAILED: Guest HTTPS", result.stderr)

    def test_invalid_probe_image_skips_cli(self):
        result = self.run_diagnose("--probe", "--help")
        self.assertEqual(result.returncode, 2)
        self.assertFalse(self.log.exists())


if __name__ == "__main__":
    unittest.main()
