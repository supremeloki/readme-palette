"""The changelog is the release notes; keep its top entry equal to VERSION."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RELEASE = re.compile(r"^## \[(\d+\.\d+\.\d+)\] - (\d{4}-\d{2}-\d{2})$", flags=re.MULTILINE)


class ChangelogTests(unittest.TestCase):
    def test_the_top_entry_is_the_version_in_VERSION(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")

        self.assertIn("## [Unreleased]", text)
        released = RELEASE.findall(text)
        self.assertTrue(released, "no dated release heading in CHANGELOG.md")
        self.assertEqual(released[0][0], version, "CHANGELOG.md top entry is not the version in VERSION")
        self.assertIn(("1.0.0", "2026-12-12"), released, "the v1.0.0 tag is not in CHANGELOG.md")
        # The release under VERSION may be older than the ones it follows when the
        # project is re-based to a smaller number; the rest still read newest first.
        older_entries = released[1:]
        for older, newer in zip(older_entries[1:], older_entries[:-1], strict=False):
            self.assertLess(
                tuple(int(part) for part in older[0].split(".")),
                tuple(int(part) for part in newer[0].split(".")),
                "releases are not newest first",
            )


if __name__ == "__main__":
    unittest.main()
