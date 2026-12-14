#!/usr/bin/env python3
"""Stamp this README format into another repository.

    python palette/scaffold.py --target ../my-project --name my-project \
        --lead My --accent Project --tagline-fa "یک خط که پروژه را می‌گوید" \
        --definition-en "One sentence: what it does, for whom." \
        --definition-fa "یک جمله: چه می‌کند، برای چه کسی."

Add --about path/to/shot.jpg to replace the placeholder picture, and
--live https://my-project.vercel.app when the project has a site of its own;
both land in the one place the format reserves for them.

It writes the two pages, the token files, the contract, its tests, and the two
SVGs. It never overwrites a README that already exists unless --force is given,
and it touches nothing else in the target folder.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
KIT = HERE.parent
sys.path.insert(0, str(HERE))

import brand  # noqa: E402

COPIES = {
    "palette/contract.py": "palette/contract.py",
    "palette/brand.py": "palette/brand.py",
    "palette/tokens.json": "palette/tokens.json",
    "palette/fonts/Anton-Regular.woff2": "palette/fonts/Anton-Regular.woff2",
    "palette/fonts/Vazirmatn-Black.ttf": "palette/fonts/Vazirmatn-Black.ttf",
    "palette/fonts/latin-display.woff2": "palette/fonts/latin-display.woff2",
    "palette/fonts/fa-display.woff2": "palette/fonts/fa-display.woff2",
    "palette/tools/make_fonts.py": "palette/tools/make_fonts.py",
    "tests/test_readme.py": "tests/test_readme.py",
    "docs/brand/hero.jpg": "docs/brand/hero.jpg",
    "docs/brand/about.svg": "template/assets/about-placeholder.svg",
}


def render(template: str, values: dict[str, str]) -> str:
    text = template
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    left = re.findall(r"\{\{[A-Z_]+\}\}", text)
    if left:
        raise SystemExit(f"unfilled placeholder: {left[0]}")
    return text


def retarget_about(target: Path, picture: str) -> None:
    """Make the tokens name the picture that is actually on disk.

    Without --about that is the placeholder; with it, the project's own file.
    A token that points at a file nobody wrote is the drift this kit exists to catch.
    """
    path = target / "palette" / "tokens.json"
    text = path.read_text(encoding="utf-8")
    updated, changes = re.subn(
        r'("about"\s*:\s*")[^"]*(")', lambda found: found.group(1) + picture + found.group(2), text, count=1
    )
    if not changes:
        raise SystemExit("palette/tokens.json has no about entry to retarget")
    path.write_text(updated, encoding="utf-8", newline="\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--lead", required=True, help="first half of the wordmark")
    parser.add_argument("--accent", required=True, help="second half of the wordmark")
    parser.add_argument("--tagline-fa", default="یک خط در بنر")
    parser.add_argument("--subtitle-fa", default="")
    parser.add_argument("--motto-fa", default="")
    parser.add_argument("--definition-en", default="")
    parser.add_argument("--definition-fa", default="")
    parser.add_argument("--version", default="0.1.0")
    parser.add_argument("--about", help="the project's own picture for 'What it is'")
    parser.add_argument("--home", default="", help="repository URL for the showcase page footer")
    parser.add_argument("--live", help="the project's own site, such as a Vercel URL")
    parser.add_argument("--live-label", default="live", help="what the site is: live, demo, docs")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true", help="print the plan and write nothing")
    args = parser.parse_args(argv)

    target = Path(args.target).resolve()
    if target == KIT.resolve():
        raise SystemExit("refusing to stamp the palette over itself")
    if (target / "README.md").exists() and not args.force:
        raise SystemExit(f"{target / 'README.md'} exists; pass --force to replace the README pair")

    if args.dry_run:
        print(f"dry run: would stamp {args.name} into {target}")
        for relative in sorted(COPIES):
            print(f"  {relative}")
        for name in (
            "VERSION",
            "README.md",
            "README.fa.md",
            "docs/brand/banner.svg",
            "docs/brand/social.svg",
        ):
            print(f"  {name}")
        if args.live:
            print("  docs/brand/live.svg")
        print("nothing written")
        return 0

    for relative, source in COPIES.items():
        destination = target / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(KIT / source, destination)
    (target / "VERSION").write_text(args.version.strip() + "\n", encoding="utf-8", newline="\n")
    label = re.sub(r"[^a-z0-9]+", "", args.live_label.lower()) or "live"
    title = args.live_label.strip().capitalize()
    live_badge = ""
    live_card = ""
    live_url = ""
    if args.live:
        live_url = args.live.strip()
        if "//" not in live_url:
            live_url = "https://" + live_url
        host = urlparse(live_url).netloc
        live_badge = f"![{label}](https://img.shields.io/badge/{label}-online-23D4D4?style=flat-square)"
        live_card = f"[![{host}](docs/brand/live.svg)]({live_url})"
    project = {
        "name": args.name,
        "wordmark": {"lead": args.lead, "accent": args.accent},
        "emblem": {"mode": "monogram"},
        "voice": {
            "subtitle_fa": args.subtitle_fa,
            "tagline_fa": args.tagline_fa,
            "motto_fa": args.motto_fa or args.name,
            "definition_en": args.definition_en,
            "definition_fa": args.definition_fa,
            "maker": {"lead": "Cooked Up By", "name": "MK18.Dev"},
        },
    }
    if args.home.strip():
        project["home"] = args.home.strip()
    if live_url:
        project["live"] = live_url
        project["live_label"] = title
    (target / "palette" / "project.json").write_text(
        json.dumps(project, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )

    cut = subprocess.run(
        [sys.executable, str(target / "palette" / "tools" / "make_fonts.py")],
        cwd=target,
        capture_output=True,
        text=True,
    )
    if cut.returncode == 0:
        print("  display faces re-cut for this project's words")
    else:
        missing = "No module named" in cut.stderr or "ModuleNotFoundError" in cut.stderr
        reason = "fonttools or brotli is not installed" if missing else "the cut failed"
        print(f"  note: {reason}, so the faces still carry the palette's words;")
        print("        run palette/tools/make_fonts.py after a tagline change")

    from contract import Contract  # noqa: E402  (after the kit is in place)

    tests = str(Contract(root=target).counted())
    values = {
        "NAME": args.name,
        "LEAD": args.lead,
        "ACCENT": args.accent,
        "VERSION": args.version.strip(),
        "TESTS": tests,
        "TAGLINE_FA": args.tagline_fa,
        "DEFINITION_EN": args.definition_en,
        "DEFINITION_FA": args.definition_fa,
        "LIVE_BADGE": live_badge,
        "LIVE_CARD": live_card,
    }
    for source, destination in (("README.md", "README.md"), ("README.fa.md", "README.fa.md")):
        page = (KIT / "template" / source).read_text(encoding="utf-8")
        (target / destination).write_text(render(page, values), encoding="utf-8", newline="\n")

    picture = "docs/brand/about.svg"
    if args.about:
        source = Path(args.about).resolve()
        if not source.exists():
            raise SystemExit(f"{source} does not exist")
        picture = f"docs/brand/about{source.suffix.lower()}"
        shutil.copyfile(source, target / picture)
        if picture != "docs/brand/about.svg":
            (target / "docs/brand/about.svg").unlink(missing_ok=True)
        for page in ("README.md", "README.fa.md"):
            path = target / page
            path.write_text(
                path.read_text(encoding="utf-8").replace("docs/brand/about.svg", picture),
                encoding="utf-8",
                newline="\n",
            )
        print(f"  {picture}")
    retarget_about(target, picture)

    banner, social = brand.write_assets(target)
    print(f"stamped {args.name} into {target}")
    print(f"  {banner.relative_to(target)}")
    print(f"  {social.relative_to(target)}")
    print(f"  Status rows claim {tests} tests")
    if args.live:
        print(f"  {args.live_label.capitalize()} card: {host}")
    print("next: fill the prose, then python -m unittest discover -s tests -t tests")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
