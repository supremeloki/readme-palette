#!/usr/bin/env python3
"""Render a repository's README banner and link card from one token file.

The look is the family style: ink field, one turquoise signal, a faint grid, a
symmetric wave and a glow. The emblem is a monogram tile by default, so a
project with no mark can still open its README with the same composition.

    python palette/brand.py                      # write both SVGs in place
    python palette/brand.py --png preview.png    # plus a screenshot of the banner
    python palette/brand.py --root PATH          # render another repository

Output is deterministic: same tokens, same bytes.
"""

from __future__ import annotations

import argparse
import base64
import json
import math
import tempfile
import xml.etree.ElementTree as ET  # nosec B405 - parses our own markup only
from pathlib import Path

BANNER = (880, 230)
SOCIAL = (1200, 630)
HERE = Path(__file__).resolve().parent


def load(root: Path) -> tuple[dict[str, object], dict[str, object]]:
    tokens = json.loads((root / "palette" / "tokens.json").read_text(encoding="utf-8"))
    project = json.loads((root / "palette" / "project.json").read_text(encoding="utf-8"))
    for name, data in (("tokens.json", tokens), ("project.json", project)):
        if not isinstance(data, dict):
            raise ValueError(f"{name} must be an object")
    return tokens, project


def version(root: Path, tokens: dict[str, object]) -> str:
    return (root / str(tokens.get("version_source", "VERSION"))).read_text(encoding="utf-8").strip()


def colors(tokens: dict[str, object]) -> dict[str, str]:
    palette = tokens["palette"]
    assert isinstance(palette, dict)
    return {name: str(entry["hex"]) for name, entry in palette.items() if isinstance(entry, dict)}


def font(tokens: dict[str, object], key: str) -> str:
    families = tokens["font"][key]  # type: ignore[index]
    assert isinstance(families, list)
    return ", ".join(f"'{name}'" if " " in str(name) else str(name) for name in families)


def defs(colors: dict[str, str], step: int) -> str:
    return f"""  <defs>
    <radialGradient id="glow" cx="0.14" cy="0.35" r="0.62">
      <stop offset="0" stop-color="{colors["signal"]}" stop-opacity="0.18"/>
      <stop offset="1" stop-color="{colors["signal"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="{step}" height="{step}" patternUnits="userSpaceOnUse">
      <path d="M {step} 0 L 0 0 0 {step}" fill="none" stroke="{colors["paper"]}" stroke-opacity="0.035" stroke-width="1"/>
    </pattern>
  </defs>
"""


def wave(width: int, mid: float, amplitude: float, wavelength: float, phase: float) -> str:
    points: list[str] = []
    for x in range(0, width + 1, 4):
        envelope = math.exp(-(((x - width / 2) / (width * 0.32)) ** 2))
        y = mid + amplitude * envelope * math.sin((x - width / 2) / wavelength + phase)
        points.append(f"{x} {y:.1f}")
    return "M " + " L ".join(points)


def emblem(root: Path, project: dict[str, object], cx: float, cy: float, radius: float,
           colors: dict[str, str], latin: str) -> str:
    """Two official modes: a monogram tile, or an image the project already has."""
    mark = project.get("emblem")
    mode = str((mark or {}).get("mode", "monogram")) if isinstance(mark, dict) else "monogram"
    size = radius * 2
    tile = (
        f'  <rect x="{cx - radius}" y="{cy - radius}" width="{size}" height="{size}" '
        f'rx="{radius * 0.34}" fill="{colors["paper"]}" fill-opacity="0.04"/>\n'
        f'  <rect x="{cx - radius}" y="{cy - radius}" width="{size}" height="{size}" '
        f'rx="{radius * 0.34}" fill="none" stroke="{colors["signal"]}" stroke-opacity="0.35" stroke-width="1.4"/>\n'
    )
    if mode == "image" and isinstance(mark, dict) and mark.get("path"):
        body = base64.b64encode((root / str(mark["path"])).read_bytes()).decode("ascii")
        suffix = str(mark["path"]).rsplit(".", 1)[-1].lower()
        mime = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "webp": "image/webp"}.get(suffix, "image/png")
        return tile + (
            f'  <image x="{cx - radius * 0.72}" y="{cy - radius * 0.72}" width="{radius * 1.44}" '
            f'height="{radius * 1.44}" href="data:{mime};base64,{body}"/>\n'
        )
    if mode == "none":
        return ""
    wordmark = project["wordmark"]
    assert isinstance(wordmark, dict)
    letters = f"{str(wordmark['lead'])[0]}{str(wordmark['accent'])[0]}"
    return tile + (
        f'  <text x="{cx}" y="{cy + radius * 0.26}" text-anchor="middle" font-family="{latin}" '
        f'font-size="{radius * 0.78:.0f}" font-weight="600" fill="{colors["signal"]}">{letters}</text>\n'
    )


def mark_text(project: dict[str, object], colors: dict[str, str]) -> tuple[str, str]:
    wordmark = project["wordmark"]
    assert isinstance(wordmark, dict)
    return str(wordmark["lead"]), str(wordmark["accent"])


def banner_svg(root: Path, tokens: dict[str, object], project: dict[str, object]) -> str:
    palette = colors(tokens)
    voice = project["voice"]
    assert isinstance(voice, dict)
    maker = voice["maker"]
    assert isinstance(maker, dict)
    lead, accent = mark_text(project, palette)
    width, height = BANNER
    latin = font(tokens, "latin")
    persian = font(tokens, "fa")
    version_label = version(root, tokens)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
  <title id="title">{lead} {accent}</title>
  <desc id="desc">{voice["tagline_fa"]} - v{version_label}</desc>
{defs(palette, 40)}  <rect width="{width}" height="{height}" rx="20" fill="{palette["ink"]}"/>
  <rect width="{width}" height="{height}" rx="20" fill="url(#grid)"/>
  <rect width="{width}" height="{height}" rx="20" fill="url(#glow)"/>
  <path d="{wave(width, 197, 15, 62, 0)}" fill="none" stroke="{palette["signal"]}" stroke-opacity="0.12" stroke-width="1.6"/>
{emblem(root, project, 96, 100, 48, palette, latin)}  <text x="164" y="95" font-family="{latin}" font-size="38" font-weight="600" letter-spacing="-0.4"><tspan fill="{palette["paper"]}">{lead} </tspan><tspan fill="{palette["signal"]}">{accent}</tspan></text>
  <text x="166" y="120" font-family="{latin}" font-size="11.5" letter-spacing="0.2" fill="{palette["muted"]}">{voice.get("banner_en", voice["definition_en"])}</text>
  <text x="852" y="96" text-anchor="start" direction="rtl" font-family="{persian}" font-size="20" fill="{palette["paper"]}" fill-opacity="0.94">{voice["tagline_fa"]}</text>
  <path d="M 164 148 L 852 148" stroke="{palette["paper"]}" stroke-opacity="0.07" stroke-width="1"/>
  <circle cx="20" cy="201" r="2.4" fill="{palette["signal"]}"/>
  <text x="30" y="205" font-family="{latin}" font-size="10" letter-spacing="1.4" fill="{palette["muted"]}">v{version_label}</text>
  <text x="852" y="205" text-anchor="end" font-family="{latin}" font-size="9.5" letter-spacing="2.4" fill="{palette["muted"]}">{str(maker["lead"]).upper()} {str(maker["name"]).upper()}</text>
</svg>
"""


def social_svg(root: Path, tokens: dict[str, object], project: dict[str, object]) -> str:
    palette = colors(tokens)
    voice = project["voice"]
    assert isinstance(voice, dict)
    maker = voice["maker"]
    assert isinstance(maker, dict)
    lead, accent = mark_text(project, palette)
    width, height = SOCIAL
    latin = font(tokens, "latin")
    persian = font(tokens, "fa")
    version_label = version(root, tokens)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
  <title id="title">{lead} {accent}</title>
  <desc id="desc">{voice["tagline_fa"]} - {voice["definition_en"]}</desc>
{defs(palette, 56)}  <rect width="{width}" height="{height}" fill="{palette["ink"]}"/>
  <rect width="{width}" height="{height}" fill="url(#grid)"/>
  <rect width="{width}" height="{height}" fill="url(#glow)"/>
  <path d="{wave(width, 585, 22, 92, 0)}" fill="none" stroke="{palette["signal"]}" stroke-opacity="0.14" stroke-width="2.4"/>
{emblem(root, project, 128, 124, 68, palette, latin)}  <text x="232" y="118" font-family="{latin}" font-size="52" font-weight="600" letter-spacing="-0.8"><tspan fill="{palette["paper"]}">{lead} </tspan><tspan fill="{palette["signal"]}">{accent}</tspan></text>
  <text x="236" y="150" font-family="{latin}" font-size="15" fill="{palette["muted"]}">{voice["definition_en"]}</text>
  <text x="1100" y="118" text-anchor="start" direction="rtl" font-family="{persian}" font-size="24" fill="{palette["muted"]}">{voice["subtitle_fa"]}</text>
  <text x="1100" y="286" text-anchor="start" direction="rtl" font-family="{persian}" font-size="58" fill="{palette["paper"]}">{voice["tagline_fa"]}</text>
  <text x="1100" y="344" text-anchor="start" direction="rtl" font-family="{persian}" font-size="20" fill="{palette["muted"]}">{voice["definition_fa"]}</text>
  <text x="96" y="540" font-family="{latin}" font-size="15" letter-spacing="0.4" fill="{palette["muted"]}">{maker["lead"]}</text>
  <text x="96" y="564" font-family="{latin}" font-size="19" letter-spacing="0.4" fill="{palette["paper"]}">{maker["name"]}</text>
  <g>
    <rect x="1028" y="512" width="164" height="44" rx="22" fill="none" stroke="{palette["signal"]}" stroke-opacity="0.35"/>
    <text x="1110" y="541" text-anchor="middle" direction="rtl" font-family="{persian}" font-size="19" fill="{palette["signal"]}">{voice["motto_fa"]}</text>
  </g>
  <text x="1100" y="590" text-anchor="end" font-family="{latin}" font-size="13" letter-spacing="1.6" fill="{palette["muted"]}">v{version_label}</text>
</svg>
"""


def write_assets(root: Path) -> tuple[Path, Path]:
    tokens, project = load(root)
    markup = (("banner.svg", banner_svg(root, tokens, project)), ("social.svg", social_svg(root, tokens, project)))
    for name, svg in markup:
        try:
            ET.fromstring(svg)
        except ET.ParseError as error:
            raise SystemExit(f"{name} is not well-formed XML: {error}")
    folder = root / str(tokens["assets"]["banner"])  # type: ignore[index]
    folder = folder.parent
    folder.mkdir(parents=True, exist_ok=True)
    for name, svg in markup:
        (folder / name).write_text(svg, encoding="utf-8", newline="\n")
    return folder / "banner.svg", folder / "social.svg"


def rasterise(svg_path: Path, png_path: Path, width: int, height: int, scale: float) -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise SystemExit("rasterise needs playwright: pip install playwright && playwright install chromium")
    html = (
        "<!doctype html><meta charset='utf-8'>"
        "<style>html,body{margin:0;background:transparent}"
        f"img{{display:block;width:{width}px;height:{height}px}}</style>"
        f"<img src='{svg_path.name}'>"
    )
    with tempfile.TemporaryDirectory() as folder:
        page_path = Path(folder) / "page.html"
        page_path.write_text(html, encoding="utf-8")
        (Path(folder) / svg_path.name).write_bytes(svg_path.read_bytes())
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=scale)
            page.goto(page_path.as_uri())
            page.screenshot(path=str(png_path), omit_background=True)
            browser.close()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(HERE.parent), help="repository that holds palette/ and VERSION")
    parser.add_argument("--png", metavar="PATH", help="also write a preview PNG of the banner")
    parser.add_argument("--social", metavar="PATH", help="also write a preview PNG of the link card")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    banner, social = write_assets(root)
    print(f"wrote {banner.relative_to(root)}")
    if args.png:
        rasterise(banner, Path(args.png), *BANNER, 2)
        print(f"wrote {args.png}")
    if args.social:
        rasterise(social, Path(args.social), *SOCIAL, 1)
        print(f"wrote {args.social}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
