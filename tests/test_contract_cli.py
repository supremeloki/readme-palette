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


if __name__ == "__main__":
    unittest.main()
