"""The contract answers from the command line too, with exit codes a CI job reads."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "palette" / "contract.py"
sys.path.insert(0, str(ROOT / "palette"))

from contract import Contract  # noqa: E402


class CommandLineTests(unittest.TestCase):
    def test_the_cli_passes_here_and_fails_on_a_stale_count(self):
        clean = subprocess.run(
            [sys.executable, str(CLI), "--root", str(ROOT)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(clean.returncode, 0, clean.stdout + clean.stderr)
        self.assertIn("OK:", clean.stdout)

        machine = subprocess.run(
            [sys.executable, str(CLI), "--root", str(ROOT), "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(machine.returncode, 0, machine.stdout + machine.stderr)
        report = json.loads(machine.stdout)
        self.assertEqual(report["problems"], [])
        self.assertTrue(report["ok"])
        self.assertEqual(report["version"], (ROOT / "VERSION").read_text(encoding="utf-8").strip())

        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "repo"
            shutil.copytree(
                ROOT,
                copy,
                ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"),
            )
            page = (copy / "README.md").read_text(encoding="utf-8")
            actual = Contract(root=copy).counted()
            (copy / "README.md").write_text(
                re.sub(r"(\|\s*[^|\n]*Tests\s*\|\s*)\d+", rf"\g<1>{actual + 3}", page),
                encoding="utf-8",
            )
            dirty = subprocess.run(
                [sys.executable, str(CLI), "--root", str(copy)],
                capture_output=True,
                text=True,
            )
        self.assertEqual(dirty.returncode, 1, dirty.stdout + dirty.stderr)
        self.assertIn("Status row says", dirty.stdout)

    def test_the_json_answer_carries_the_problems_and_exits_one(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
            page = (copy / "README.md").read_text(encoding="utf-8")
            actual = Contract(root=copy).counted()
            (copy / "README.md").write_text(
                page.replace(f"badge/tests-{actual}-", f"badge/tests-{actual + 5}-"), encoding="utf-8"
            )
            dirty = subprocess.run(
                [sys.executable, str(CLI), "--root", str(copy), "--json"],
                capture_output=True,
                text=True,
            )
        self.assertEqual(dirty.returncode, 1, dirty.stdout + dirty.stderr)
        report = json.loads(dirty.stdout)
        self.assertFalse(report["ok"])
        self.assertTrue(any("badge says" in problem for problem in report["problems"]), report)

    def test_the_cli_answers_its_own_version_without_a_repository(self):
        done = subprocess.run(
            [sys.executable, str(CLI), "--version"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(
            done.stdout.strip(),
            "readme-palette " + (ROOT / "VERSION").read_text(encoding="utf-8").strip(),
        )

    def test_a_missing_page_exits_two_and_says_which_file(self):
        with tempfile.TemporaryDirectory() as folder:
            done = subprocess.run(
                [sys.executable, str(CLI), "--root", folder],
                capture_output=True,
                text=True,
            )
        self.assertEqual(done.returncode, 2, done.stdout + done.stderr)
        self.assertIn("missing", done.stderr)


if __name__ == "__main__":
    unittest.main()
