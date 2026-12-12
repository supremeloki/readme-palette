#!/usr/bin/env python3
"""Render the small showcase page that GitHub Pages serves for this kit.

The page carries only what the token files already say: the wordmark, the two
definitions, the four palette colours and the version. Rendering it from the
same files means the site cannot drift from the README.

    python palette/site.py            # write docs/index.html
    python palette/site.py --check    # exit 1 if the committed page is stale
"""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "docs" / "index.html"

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · {tagline_en}</title>
<style>
  :root {{
    --ink: {ink};
    --paper: {paper};
    --signal: {signal};
    --muted: {muted};
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--ink);
    color: var(--paper);
    font-family: {latin};
    line-height: 1.6;
  }}
  main {{ width: min(880px, calc(100% - 48px)); margin: 0 auto; padding: 56px 0 72px; }}
  img.banner {{ display: block; width: 100%; height: auto; border-radius: 14px; }}
  h1 {{ margin: 40px 0 8px; font-size: clamp(2.2rem, 7vw, 4rem); line-height: 1.05; letter-spacing: -0.02em; }}
  h1 span {{ color: var(--signal); }}
  .tag {{ margin: 0 0 28px; color: var(--muted); font-size: 1.05rem; }}
  .defs {{ display: grid; gap: 18px; margin: 0 0 40px; }}
  .defs p {{ margin: 0; }}
  .defs .fa {{ direction: rtl; text-align: right; font-family: {fa}; }}
  h2 {{ margin: 0 0 14px; font-size: 0.8rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); font-weight: 600; }}
  .swatches {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin: 0 0 44px; }}
  .swatch {{ border: 1px solid rgb(247 247 247 / 12%); border-radius: 10px; overflow: hidden; }}
  .swatch .chip {{ height: 72px; }}
  .swatch .meta {{ padding: 9px 11px; font-size: 0.78rem; color: var(--muted); }}
  .swatch .meta b {{ display: block; color: var(--paper); font-weight: 600; }}
  footer {{ border-top: 1px solid rgb(247 247 247 / 12%); padding-top: 22px; display: flex; flex-wrap: wrap; gap: 10px 22px; font-size: 0.92rem; }}
  a {{ color: var(--signal); text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
  .version {{ color: var(--muted); }}
  @media (max-width: 560px) {{ .swatches {{ grid-template-columns: repeat(2, 1fr); }} }}
</style>
</head>
<body>
<main>
  <img class="banner" src="brand/banner.svg" alt="{title} banner">
  <h1>{lead}<span>{accent}</span></h1>
  <p class="tag">{tagline_fa} · {tagline_en}</p>
  <div class="defs">
    <p>{definition_en}</p>
    <p class="fa" lang="fa" dir="rtl">{definition_fa}</p>
  </div>
  <h2>Palette</h2>
  <div class="swatches">
{swatches}
  </div>
  <footer>
    <a href="https://github.com/{owner}/{repo}">GitHub repository</a>
    <a href="https://github.com/{owner}/{repo}/blob/main/README.md">README</a>
    <a href="https://github.com/{owner}/{repo}/blob/main/README.fa.md">README (فارسی)</a>
    <a href="https://github.com/{owner}/{repo}/blob/main/LICENSE">MIT license</a>
    <span class="version">v{version}</span>
  </footer>
</main>
</body>
</html>
"""


def build(root: Path) -> str:
    tokens = json.loads((root / "palette" / "tokens.json").read_text(encoding="utf-8"))
    project = json.loads((root / "palette" / "project.json").read_text(encoding="utf-8"))
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    palette = tokens["palette"]
    voice = project["voice"]
    wordmark = project["wordmark"]
    swatches = "\n".join(
        '    <div class="swatch"><div class="chip" style="background:{hex}"></div>'
        '<div class="meta"><b>{name}</b>{hex}</div></div>'.format(
            hex=palette[key]["hex"], name=key
        )
        for key in ("ink", "paper", "signal", "muted")
    )
    return TEMPLATE.format(
        title=html.escape(f"{wordmark['lead']} {wordmark['accent']}"),
        lead=html.escape(str(wordmark["lead"])),
        accent=html.escape(str(wordmark["accent"])),
        tagline_en=html.escape(str(voice["banner_en"])),
        tagline_fa=html.escape(str(voice["subtitle_fa"])),
        definition_en=html.escape(str(voice["definition_en"])),
        definition_fa=html.escape(str(voice["definition_fa"])),
        ink=palette["ink"]["hex"],
        paper=palette["paper"]["hex"],
        signal=palette["signal"]["hex"],
        muted=palette["muted"]["hex"],
        latin=", ".join(tokens["font"]["latin"]),
        fa=", ".join(tokens["font"]["fa"]),
        swatches=swatches,
        owner="supremeloki",
        repo=project["name"],
        version=version,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT), help="repository that holds palette/ and VERSION")
    parser.add_argument("--check", action="store_true", help="compare with the committed page instead of writing")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    page = build(root)
    target = root / "docs" / "index.html"
    if args.check:
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        if current != page:
            print("docs/index.html is stale; run python palette/site.py")
            return 1
        print("docs/index.html matches the tokens")
        return 0
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8", newline="\n")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
