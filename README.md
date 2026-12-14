<p align="center">
  <img src="docs/brand/banner.svg" alt="Readme Palette - one format for every repository">
</p>

<div align="center">

# Readme Palette

*One README format for every repository*

[English](README.md) · [فارسی](README.fa.md)

[![version](https://img.shields.io/badge/version-1.0.0-23D4D4?style=flat-square)](https://github.com/supremeloki/readme-palette/releases/tag/v1.0.0)
![tests](https://img.shields.io/badge/tests-36-23D4D4?style=flat-square)
![python](https://img.shields.io/badge/python-3.10%2B-23D4D4?style=flat-square)
![dependencies](https://img.shields.io/badge/dependencies-0-8C9B9F?style=flat-square)
![license](https://img.shields.io/badge/license-MIT-8C9B9F?style=flat-square)
[![contract](https://github.com/supremeloki/readme-palette/actions/workflows/contract.yml/badge.svg)](https://github.com/supremeloki/readme-palette/actions/workflows/contract.yml)

</div>

A README rots in one way: the page says a number the code stopped moving. This kit gives every repository the same sections, one token file that decides the look, and a contract test that fails when the version, the test count, the heading order, a shell block, a link, a badge, an asset or a commit reference drifts. Nothing here writes your prose. It only refuses to let the page lie about the tree.

## 📊 Status

| | | |
|---|---|---|
| 📦 Version | `1.0.0`, the value in [`VERSION`](VERSION) | ![v](https://img.shields.io/badge/-1.0.0-23D4D4?style=flat-square) |
| 🧪 Tests | 36 tests, all passing | ![t](https://img.shields.io/badge/tests-36%20green-23D4D4?style=flat-square) |
| 🐍 Runtime | Python 3.10 or newer, standard library only | zero dependencies |
| ⚡ Entry point | `python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po` | one command |
| 📥 Input | a repository with a `tests/` folder; the scaffold writes `VERSION` | no network, no account, no database |

📌 What is not claimed here: it does not write your prose, choose your sections for you, or prove that a number you typed is true. It compares the page with the tree and names the line that disagrees. The numbers still come from you.

## 🌐 Live

> 🌐 **Live** — [supremeloki.github.io/readme-palette](https://supremeloki.github.io/readme-palette/) · the kit's own showcase page, rendered from these tokens

*The line belongs to the format: a project that passes `--live` puts its own address here, and this repository points at the page above.*

## 🧭 What it is

<p align="center">
  <img src="docs/brand/about.jpg" alt="Illustration: a technician assembles a miniature city on a workbench">
</p>

Four files and one test. [`palette/tokens.json`](palette/tokens.json) holds the colours, the fonts, the section order, the emojis and the words the pages may not use. [`palette/brand.py`](palette/brand.py) turns that file and [`palette/project.json`](palette/project.json) into the banner and the link card, deterministically, so a changed SVG is a real change. [`palette/contract.py`](palette/contract.py) reads the pair of pages and returns a list of problems; the test that expects an empty list is the enforcement.

- 🧩 **Pieces** — the token file, the project file, the renderer, the two pages, and one command that stamps all of it into another repository.
- 🔁 **Loop** — edit the tokens, stamp or edit the pages, run the suite. A page that drifted fails in seconds, not in review.
- 🚫 **Refusal** — it will not approve a page whose count is stale, even when the right number appears somewhere else in the file.

That refusal was the first bug this repository found in its own earlier draft: a loose substring check passed a wrong table cell because the correct number was three paragraphs below.

The kit is measured against three existing README projects in [`docs/PRIOR-ART.md`](docs/PRIOR-ART.md): a specification, a visual template and a generator, none of which checks a page after it has been written. To move an existing page onto the format without losing its prose, follow [`docs/MIGRATION.md`](docs/MIGRATION.md).

🎞 The banner is drawn, not photographed: the circuit dashes keep walking, the glow breathes and a soft scan crosses the field, all as SMIL inside the SVG, so it moves even when GitHub serves it as a plain image. The two faces are subset to the glyphs it draws (6 KB and 8 KB) and embedded as data URIs, so the type is the same on a machine that has neither font.

<img src="docs/brand/site.png" alt="The showcase page this kit renders" width="820">

## ⚙ How it works

The order is fixed: tokens, then assets, then prose, then the contract. Editing the SVG by hand is the one move that breaks the drift test, on purpose.

| Step | File | What it decides |
|---|---|---|
| 1️⃣ | `palette/tokens.json` | palette, fonts, motifs, the section names in both languages, banned words, and where each asset lives |
| 2️⃣ | `palette/project.json` | wordmark, tagline, definition, emblem mode (`monogram`, `image`, `none`) |
| 3️⃣ | `palette/brand.py` | renders `docs/brand/banner.svg` and `docs/brand/social.svg` from the two files |
| 4️⃣ | `README.md`, `README.fa.md` | the prose, the status table, the badge row, the shell blocks, the project's own picture and site |
| 5️⃣ | `palette/contract.py` | reads both pages and the tree; any disagreement is a problem, and the test must see none |

🖼 Each repository puts its own picture in 🧭 What it is. The kit ships a placeholder and one flag to replace it:

```bash
python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po --about path/to/shot.jpg
```

🌐 A project with its own site keeps the same shape. One flag puts the link in the fixed place — a line under the status table and a matching badge — so no section is added and two repositories still read alike:

```bash
python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po --live https://repo.vercel.app
```

The line reads `🌐 **Live** — [repo.vercel.app](https://repo.vercel.app)`. Pass `--live-label docs` or `--live-label demo` when the site is not the app itself. Without `--live`, neither the line nor the badge appears.

## ⚡ Quickstart

```bash
pipx install "git+https://github.com/supremeloki/readme-palette"
readme-contract --root ../your-repo
```

```bash
python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po
python -m unittest discover -s tests -t tests
```

🚀 `pipx` puts the three commands on the PATH, so a repository that already carries `palette/` needs no checkout to check itself. The scaffold stamps the format into another repository. 🧪 The test runs the contract on this one; a stale number, a reordered heading, a missing asset or a dead commit reference fails it.

## 🚫 Limits and non-claims

| Not claimed | Why it matters |
|---|---|
| ❌ That the prose is good | The contract checks agreement with the tree, never taste. |
| ❌ That the numbers are true | It reads `VERSION` and counts test methods; it cannot know whether the tests test anything. |
| ❌ That both languages say the same thing | Only the heading order and the shell blocks are compared, not the meaning. |
| ❌ That the picture fits | It checks that the file a token names exists, not that the image is any good. |
| ❌ That the palette fits every project | It fits a repository with a version file and tests. A documentation-only project has nothing to count. |

Questions that come up while adopting it — exit code 2, a heading order failure, why there is no `pip install` — are answered in [`docs/FAQ.md`](docs/FAQ.md).


## 🧪 Tests

```bash
python -m unittest discover -s tests -t tests
python palette/contract.py --root .
```

🧪 Thirty-six tests: the repository passes all checks; a stale count, a reordered heading, a diverging shell block, a missing link target, a missing image, a missing token asset, a dead commit, a wrong badge, a wrong version badge, a banned word, a 🌐 site line that differs between the pages and a license badge that contradicts the LICENSE are each reported; the committed banner equals what the tokens render; the scaffold produces a repository that passes on the first try; the scaffold swaps the placeholder for a project picture and keeps the token pointing at it; the scaffold puts a project's own site on both pages, labels a site that is not the app, refuses to replace a page without `--force` and re-cuts the display faces for a new tagline; both pages must also carry the version badge that `VERSION` names; the writer lands the two SVGs and the page it renders from them; the shipped [`tests/test_readme.py`](tests/test_readme.py) passes here before it is copied into another repository; the contract answers from the command line and as one JSON object, with exit code 1 on a stale count and 2 on a missing page; the committed link card is a 1200×630 PNG that the page points at; the page offers a motionless banner and a keyboard path; the showcase gives each language its own page and the check covers both; the scaffold's `--dry-run` prints the plan and writes nothing; the command line answers `--version`; the kit installs as a package that names three commands; the emblem can be an image or absent; the token file keeps four colours, nine sections in order and four asset paths that exist; and the newest dated entry in [`CHANGELOG.md`](CHANGELOG.md) is the version in `VERSION`.

## ⭐ Star history

<a href="https://star-history.com/#supremeloki/readme-palette&Date"><img src="https://api.star-history.com/svg?repos=supremeloki/readme-palette&type=Date" width="820" alt="Star history chart" /></a>

## 📄 License

Released under the MIT license: see [`LICENSE`](LICENSE). Copyright 2026 S. Mohammad Masoumi. Tag `v1.0.0` names this release; the tags `v1.3.0` and `v1.4.0` stay below it in the history; the version badge points at the current [release](https://github.com/supremeloki/readme-palette/releases), changes are listed in [`CHANGELOG.md`](CHANGELOG.md), the commands a pull request must pass are in [`CONTRIBUTING.md`](CONTRIBUTING.md), and a security report goes to [`SECURITY.md`](SECURITY.md). Copy the files, rename the sections, keep the contract; that is the whole point.

<p align="center">
  <img src="docs/brand/hero.jpg" alt="MK18.Dev maker mark">
</p>

<p align="center">
<p align="center">
  <a href="https://buymeacoffee.com/mk18dev"><img src="https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20coffee&emoji=%E2%98%95&slug=mk18dev&button_colour=23D4D4&font_colour=02080A&font_family=Poppins&outline_colour=02080A&coffee_colour=ffffff" alt="Buy me a coffee" height="44"></a>
</p>

<p align="center">
  📮 <a href="mailto:mk18.dev@gmail.com">mk18.dev@gmail.com</a> · 🧰 part of the MK18.Dev shelf
</p>
