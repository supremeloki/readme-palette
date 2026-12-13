"""The token file is the only input the renderer trusts; hold it to a shape.

A tokens file that lost a colour or renamed a section fails here with one clear
message, instead of a KeyError from three functions deep in the banner.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOKENS = ROOT / "palette" / "tokens.json"
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
SECTIONS = ("status", "live", "what", "how", "quickstart", "limits", "tests", "stars", "license")
ASSET_SUFFIXES = {".svg", ".png", ".jpg", ".jpeg", ".webp"}


class TokenTests(unittest.TestCase):
    def test_the_tokens_are_complete_and_consistent(self):
        tokens = json.loads(TOKENS.read_text(encoding="utf-8"))

        self.assertEqual(set(tokens["palette"]), {"ink", "paper", "signal", "muted"})
        for name, value in tokens["palette"].items():
            self.assertRegex(value["hex"], HEX, f"palette.{name} is not a six-digit hex colour")

        self.assertEqual(tuple(section["id"] for section in tokens["sections"]), SECTIONS)
        self.assertEqual(len({section["id"] for section in tokens["sections"]}), len(SECTIONS))
        for section in tokens["sections"]:
            self.assertTrue(section["en"].strip() and section["fa"].strip(), section)
            self.assertNotEqual(section["en"].strip(), section["fa"].strip(), section)

        for key in ("fa", "latin"):
            self.assertGreaterEqual(len(tokens["font"][key]), 2, key)

        assets = tokens["assets"]
        self.assertEqual(set(assets), {"banner", "social", "about", "strip"})
        self.assertEqual(len(set(assets.values())), len(assets), "two assets share one path")
        for name, path in assets.items():
            self.assertIn(Path(path).suffix.lower(), ASSET_SUFFIXES, name)
            self.assertTrue((ROOT / path).is_file(), f"{name} points at a missing file")

        self.assertGreaterEqual(len(tokens["banned"]), 5)
        self.assertTrue(all(word.strip() for word in tokens["banned"]))

    def test_the_kit_is_installable_and_names_three_commands(self):
        # The copy-in workflow does not need a wheel, but a repository that has
        # already stamped `palette/` can install the three commands and call them
        # from a hook. The metadata is read as text so Python 3.10 needs no toml
        # parser.
        self.assertTrue((ROOT / "palette" / "__init__.py").is_file())
        pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn("[project.scripts]", pyproject)
        for command, target in (
            ("readme-contract", "palette.contract:main"),
            ("readme-brand", "palette.brand:main"),
            ("readme-scaffold", "palette.scaffold:main"),
        ):
            self.assertIn(f'{command} = "{target}"', pyproject)
        self.assertIn('packages = ["palette"]', pyproject)


if __name__ == "__main__":
    unittest.main()
