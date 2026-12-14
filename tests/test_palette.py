"""Hold the palette to itself.

Every rule gets one test that must fail, plus two that keep the generated
banner and the scaffold honest.
"""

from __future__ import annotations

import base64
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "palette"))

import brand  # noqa: E402
from contract import Contract  # noqa: E402

FILES = (
    "VERSION",
    "LICENSE",
    "README.md",
    "README.fa.md",
    "CHANGELOG.md",
    "palette/tokens.json",
    "palette/project.json",
    "palette/brand.py",
    "palette/contract.py",
    "docs/brand/banner.svg",
    "docs/brand/banner-static.svg",
    "docs/brand/social.svg",
    "docs/brand/social.png",
    "docs/brand/hero.jpg",
    "docs/brand/about.jpg",
)


def copied(folder: str) -> Path:
    copy = Path(folder)
    for name in FILES:
        (copy / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / name, copy / name)
    for path in sorted((ROOT / "tests").glob("test_*.py")):
        (copy / "tests" / path.name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(path, copy / "tests" / path.name)
    return copy


class ContractTests(unittest.TestCase):
    def test_the_repository_passes_every_rule(self):
        self.assertEqual(Contract(root=ROOT).problems(), [])

    def test_a_stale_count_is_reported(self):
        actual = Contract(root=ROOT).counted()
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.md").read_text(encoding="utf-8")
            row = next(line for line in page.splitlines() if " Tests |" in line)
            (copy / "README.md").write_text(
                page.replace(row, f"| Tests | {actual + 1} tests, all passing |"), encoding="utf-8"
            )
            problems = Contract(root=copy).problems()
        self.assertTrue(any(f"Status row says {actual + 1}" in problem for problem in problems), problems)

    def test_a_reordered_heading_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.md").read_text(encoding="utf-8")
            first = page.index("\n## ")
            (copy / "README.md").write_text(
                page[:first] + "\n## State" + page[page.index("\n", first + 1):], encoding="utf-8"
            )
            problems = Contract(root=copy).problems()
        self.assertTrue(any("headings do not follow" in problem for problem in problems), problems)

    def test_a_diverging_shell_block_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.fa.md").read_text(encoding="utf-8")
            (copy / "README.fa.md").write_text(page.replace("discover -s tests -t tests", "discover"), encoding="utf-8")
            problems = Contract(root=copy).problems()
        self.assertTrue(any("shell block differs" in problem for problem in problems), problems)

    def test_a_site_line_that_diverges_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.md").read_text(encoding="utf-8")
            line = "🌐 **Live** — [one.vercel.app](https://one.vercel.app) · a site of its own, checked by hand\n"
            (copy / "README.md").write_text(page + "\n" + line, encoding="utf-8")
            problems = Contract(root=copy).problems()
        self.assertTrue(any("site line differs" in problem for problem in problems), problems)

    def test_a_missing_link_target_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.md").read_text(encoding="utf-8")
            (copy / "README.md").write_text(page + "\nSee [the old table](docs/table.md).\n", encoding="utf-8")
            problems = Contract(root=copy).problems()
        self.assertTrue(any("docs/table.md" in problem for problem in problems), problems)

    def test_a_dead_commit_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            subprocess.run(["git", "init", "-q"], cwd=copy, check=True)
            subprocess.run(
                [
                    "git", "-c", "user.name=t", "-c", "user.email=t@example.com",
                    "commit", "-q", "--allow-empty", "-m", "one",
                ],
                cwd=copy,
                check=True,
            )
            page = (copy / "README.md").read_text(encoding="utf-8")
            (copy / "README.md").write_text(page + "\nPinned at `deadbee`.\n", encoding="utf-8")
            problems = Contract(root=copy).problems()
        self.assertTrue(any("deadbee" in problem for problem in problems), problems)

    def test_a_banned_word_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.md").read_text(encoding="utf-8")
            (copy / "README.md").write_text(page + "\nA powerful format.\n", encoding="utf-8")
            problems = Contract(root=copy).problems()
        self.assertTrue(any("banned word" in problem for problem in problems), problems)

    def test_a_wrong_badge_is_reported(self):
        actual = Contract(root=ROOT).counted()
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.md").read_text(encoding="utf-8")
            (copy / "README.md").write_text(
                page.replace(f"badge/tests-{actual}-", f"badge/tests-{actual + 7}-"), encoding="utf-8"
            )
            problems = Contract(root=copy).problems()
        self.assertTrue(any("badge says" in problem for problem in problems), problems)

    def test_a_wrong_version_badge_is_reported(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.md").read_text(encoding="utf-8")
            (copy / "README.md").write_text(
                page.replace(f"badge/version-{version}-", "badge/version-9.9.9-"), encoding="utf-8"
            )
            problems = Contract(root=copy).problems()
        self.assertTrue(any("version badge says 9.9.9" in problem for problem in problems), problems)

    def test_a_missing_image_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.md").read_text(encoding="utf-8")
            (copy / "README.md").write_text(page + '\n<img src="docs/brand/ghost.png">\n', encoding="utf-8")
            problems = Contract(root=copy).problems()
        self.assertTrue(any("ghost.png" in problem for problem in problems), problems)

    def test_a_missing_token_asset_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            (copy / "docs/brand/about.jpg").unlink()
            problems = Contract(root=copy).problems()
        self.assertTrue(any("about.jpg" in problem for problem in problems), problems)

    def test_a_license_badge_that_contradicts_the_file_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            page = (copy / "README.md").read_text(encoding="utf-8")
            (copy / "README.md").write_text(page.replace("license-MIT", "license-GPL-3.0"), encoding="utf-8")
            problems = Contract(root=copy).problems()
        self.assertTrue(any("does not match LICENSE" in problem for problem in problems), problems)


class AssetTests(unittest.TestCase):
    def test_the_committed_banner_matches_the_tokens(self):
        tokens, project = brand.load(ROOT)
        self.assertEqual(
            (ROOT / "docs/brand/banner.svg").read_text(encoding="utf-8"),
            brand.banner_svg(ROOT, tokens, project),
        )
        self.assertEqual(
            (ROOT / "docs/brand/social.svg").read_text(encoding="utf-8"),
            brand.social_svg(ROOT, tokens, project),
        )
        site = subprocess.run(
            [sys.executable, str(ROOT / "palette/brand.py"), "--site-check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(site.returncode, 0, site.stdout + site.stderr)

    def test_the_emblem_can_be_an_image_or_nothing(self):
        tokens, project = brand.load(ROOT)
        mark = dict(project.get("emblem") or {})
        mark.update({"mode": "image", "path": "docs/brand/about.jpg"})
        project["emblem"] = mark
        with_image = brand.banner_svg(ROOT, tokens, project)
        self.assertIn("data:image/jpeg;base64,", with_image)
        mark["mode"] = "none"
        project["emblem"] = mark
        absent = brand.banner_svg(ROOT, tokens, project)
        self.assertNotIn("<image ", absent)

    def test_the_page_offers_a_still_banner_and_a_keyboard_path(self):
        # A media query cannot reach inside an SVG loaded by <img>, so the page
        # ships a second, motionless banner and lets <picture> choose it.
        page = brand.site_page(ROOT)
        self.assertIn('media="(prefers-reduced-motion: reduce)"', page)
        self.assertIn('srcset="brand/banner-static.svg"', page)
        self.assertIn('class="skip" href="#content"', page)
        self.assertIn('id="content"', page)
        self.assertIn("a:focus-visible", page)
        self.assertIn("aria-label=", page)
        static = (ROOT / "docs/brand/banner-static.svg").read_text(encoding="utf-8")
        self.assertNotIn("<animate", static)
        tokens, project = brand.load(ROOT)
        self.assertEqual(static, brand.motion(brand.banner_svg(ROOT, tokens, project)))

    def test_the_link_card_is_a_raster_a_scraper_accepts(self):
        # An SVG og:image is ignored by the scrapers behind every link preview;
        # the committed PNG is what they read, so its size must be the 1200x630
        # the card is drawn at and the page must point at it.
        data = (ROOT / "docs/brand/social.png").read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual((int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")), (1200, 630))
        page = brand.site_page(ROOT)
        self.assertIn('property="og:image"', page)
        self.assertIn("docs/brand/social.png", page)

    def test_the_live_card_is_a_rounded_bubble(self):
        tokens, project = brand.load(ROOT)
        svg = brand.live_card_svg(ROOT, tokens, project)
        self.assertTrue(svg.startswith("<svg"))
        self.assertIn("Q 556 4 556 32", svg)
        self.assertIn("L 38 122", svg)
        self.assertIn("supremeloki.github.io", svg)
        self.assertNotIn("<animate", svg)

    def test_the_two_languages_live_on_separate_pages(self):
        # One page per language: no Persian paragraph on the English page and
        # no English paragraph on the Persian page, only a link between them.
        en = brand.site_page(ROOT, "en")
        fa = brand.site_page(ROOT, "fa")
        _, project = brand.load(ROOT)
        voice = project["voice"]
        self.assertIn('<html lang="en" dir="ltr">', en)
        self.assertIn('<html lang="fa" dir="rtl">', fa)
        self.assertNotIn(str(voice["definition_fa"]), en)
        self.assertNotIn(str(voice["definition_en"]), fa)
        self.assertIn('href="fa/"', en)
        self.assertIn('href="../"', fa)
        self.assertIn('hreflang="fa"', en)
        self.assertIn('hreflang="en"', fa)

    def test_site_check_covers_both_languages(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            written = subprocess.run(
                [sys.executable, str(copy / "palette/brand.py"), "--site"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(written.returncode, 0, written.stderr)
            mirror = copy / "docs" / "fa" / "index.html"
            self.assertTrue(mirror.exists())
            self.assertEqual(mirror.read_text(encoding="utf-8"), brand.site_page(copy, "fa"))
            checked = subprocess.run(
                [sys.executable, str(copy / "palette/brand.py"), "--site-check"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
            mirror.write_text("stale", encoding="utf-8")
            stale = subprocess.run(
                [sys.executable, str(copy / "palette/brand.py"), "--site-check"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(stale.returncode, 1)
            self.assertIn("docs/fa/index.html", stale.stdout.replace("\\", "/"))

    def test_the_writer_lands_both_svgs_and_the_page(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = copied(folder)
            banner, social = brand.write_assets(copy)
            self.assertTrue(banner.read_text(encoding="utf-8").startswith("<svg"))
            self.assertTrue(social.read_text(encoding="utf-8").startswith("<svg"))
            page = brand.site_page(copy)
            version = (copy / "VERSION").read_text(encoding="utf-8").strip()
            self.assertIn("<title>Readme Palette", page)
            self.assertIn('property="og:title"', page)
            self.assertIn(f"v{version}", page)
            self.assertTrue((copy / "docs/brand/live.svg").exists())

    def test_scaffold_writes_a_repository_that_passes(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "demo"
            done = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "palette/scaffold.py"),
                    "--target", str(target),
                    "--name", "demo",
                    "--lead", "Demo",
                    "--accent", "Repo",
                    "--tagline-fa", "یک خط برای بنر",
                    "--definition-en", "One sentence about the demo.",
                    "--definition-fa", "یک جمله دربارهٔ نمونه.",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(Contract(root=target).problems(), [])
            self.assertTrue((target / "docs/brand/banner.svg").exists())

    def test_scaffold_gives_a_project_its_own_site(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "demo"
            done = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "palette/scaffold.py"),
                    "--target", str(target),
                    "--name", "demo",
                    "--lead", "Demo",
                    "--accent", "Repo",
                    "--live", "https://demo-app.vercel.app",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(done.returncode, 0, done.stderr)
            page = (target / "README.md").read_text(encoding="utf-8")
            mirror = (target / "README.fa.md").read_text(encoding="utf-8")
            self.assertIn(
                "[![demo-app.vercel.app](docs/brand/live.svg)](https://demo-app.vercel.app)",
                page,
            )
            self.assertIn("badge/live-online", page)
            self.assertIn("](https://demo-app.vercel.app)", mirror)
            self.assertTrue((target / "docs/brand/live.svg").exists())
            self.assertEqual(Contract(root=target).problems(), [])

    def test_scaffold_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "demo"
            done = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "palette/scaffold.py"),
                    "--target", str(target),
                    "--name", "demo",
                    "--lead", "Demo",
                    "--accent", "Repo",
                    "--dry-run",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertFalse(target.exists())
            self.assertIn("dry run", done.stdout)
            self.assertIn("nothing written", done.stdout)

    def test_scaffold_refuses_to_replace_an_existing_page(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "demo"
            command = [
                sys.executable,
                str(ROOT / "palette/scaffold.py"),
                "--target", str(target),
                "--name", "demo",
                "--lead", "Demo",
                "--accent", "Repo",
            ]
            first = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            (target / "README.md").write_text("# mine\n", encoding="utf-8")
            blocked = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(blocked.returncode, 0)
            self.assertIn("--force", blocked.stderr)
            self.assertEqual((target / "README.md").read_text(encoding="utf-8"), "# mine\n")
            forced = subprocess.run(command + ["--force"], capture_output=True, text=True)
            self.assertEqual(forced.returncode, 0, forced.stderr)
            self.assertIn("# demo", (target / "README.md").read_text(encoding="utf-8"))

    def test_scaffold_labels_a_site_that_is_not_the_app(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "demo"
            done = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "palette/scaffold.py"),
                    "--target", str(target),
                    "--name", "demo",
                    "--lead", "Demo",
                    "--accent", "Repo",
                    "--live", "https://demo.readthedocs.io",
                    "--live-label", "docs",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(done.returncode, 0, done.stderr)
            page = (target / "README.md").read_text(encoding="utf-8")
            self.assertIn("badge/docs-online", page)
            self.assertIn(
                "[![demo.readthedocs.io](docs/brand/live.svg)](https://demo.readthedocs.io)",
                page,
            )
            self.assertEqual(Contract(root=target).problems(), [])

    def test_scaffold_recuts_the_display_faces_for_new_words(self):
        try:
            from fontTools.ttLib import TTFont
        except ImportError:
            self.skipTest("fonttools is needed to re-cut the faces")
        tagline = "خط تازه برای بنر"
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "demo"
            done = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "palette/scaffold.py"),
                    "--target", str(target),
                    "--name", "demo",
                    "--lead", "Demo",
                    "--accent", "Repo",
                    "--tagline-fa", tagline,
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn("re-cut", done.stdout)
            cmap = TTFont(target / "palette/fonts/fa-display.woff2").getBestCmap()
            missing = [character for character in tagline if character.strip() and ord(character) not in cmap]
            self.assertEqual(missing, [])
            self.assertEqual(Contract(root=target).problems(), [])

    def test_scaffold_swaps_the_placeholder_for_the_project_picture(self):
        one_pixel = base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="
        )
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            picture = base / "shot.png"
            picture.write_bytes(one_pixel)
            target = base / "demo"
            done = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "palette/scaffold.py"),
                    "--target", str(target),
                    "--name", "demo",
                    "--lead", "Demo",
                    "--accent", "Repo",
                    "--about", str(picture),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(Contract(root=target).problems(), [])
            tokens = (target / "palette/tokens.json").read_text(encoding="utf-8")
            self.assertIn('"docs/brand/about.png"', tokens)
            self.assertIn("docs/brand/about.png", (target / "README.md").read_text(encoding="utf-8"))
            self.assertFalse((target / "docs/brand/about.svg").exists())


if __name__ == "__main__":
    unittest.main()
