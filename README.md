<p align="center">
  <img src="docs/brand/hero.jpg" alt="Readme Palette - MK18.Dev">
</p>

<div align="center">

# Readme Palette

**هر عدد باید از فایل بیاید** · *One README format for every repository.*

[![version](https://img.shields.io/badge/version-1.0.0-23D4D4?style=flat-square)](VERSION)
![tests](https://img.shields.io/badge/tests-11-23D4D4?style=flat-square)
![python](https://img.shields.io/badge/python-3.10%2B-23D4D4?style=flat-square)
![dependencies](https://img.shields.io/badge/dependencies-0-8C9B9F?style=flat-square)
![license](https://img.shields.io/badge/license-none-8C9B9F?style=flat-square)

</div>

یک قالب ریدمی برای همهٔ مخزن‌ها: بنر، جدول وضعیت، هشت سرفصل، آینهٔ فارسی و تستی که وقتی صفحه از کد عقب بیفتد می‌شکند.

A README rots in one way: the page says a number the code stopped moving. This kit gives every repository the same sections, one token file that decides the look, and a contract test that fails when the version, the test count, the heading order, a shell block, a link, a badge or a commit reference drifts. Nothing here writes your prose. It only refuses to let the page lie about the tree.

## 📊 Status

| | | |
|---|---|---|
| 📦 Version | `1.0.0`, the value in [`VERSION`](VERSION) | ![v](https://img.shields.io/badge/-1.0.0-23D4D4?style=flat-square) |
| 🧪 Tests | 11 tests, all passing | ![t](https://img.shields.io/badge/-11%20green-23D4D4?style=flat-square) |
| 🐍 Runtime | Python 3.10 or newer, standard library only | zero dependencies |
| ⚡ Entry point | `python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po` | one command |
| 📥 Input | a repository with a `VERSION` file and a `tests/` folder | no network, no account, no database |

What is not claimed here: it does not write your prose, choose your sections for you, or prove that a number you typed is true. It compares the page with the tree and names the line that disagrees. The numbers still come from you.

## 🧭 What it is

Three files and one test. [`palette/tokens.json`](palette/tokens.json) holds the colours, the fonts, the section order, the emojis and the words the pages may not use. [`palette/brand.py`](palette/brand.py) turns that file and [`palette/project.json`](palette/project.json) into the banner and the link card, deterministically, so a changed SVG is a real change. [`palette/contract.py`](palette/contract.py) reads the pair of pages and returns a list of problems; the test that expects an empty list is the enforcement.

It refuses to approve a page whose count is stale, even when the right number appears somewhere else in the file. That was the first bug this repository found in its own earlier draft: a loose substring check passed a wrong table cell because the correct number was three paragraphs below.

## ⚙ How it works

The order is fixed: tokens, then assets, then prose, then the contract. Editing the SVG by hand is the one move that breaks the drift test, on purpose.

| Step | File | What it decides |
|---|---|---|
| 1️⃣ | `palette/tokens.json` | palette, fonts, motifs, the section names in both languages, banned words |
| 2️⃣ | `palette/project.json` | wordmark, tagline, definition, emblem mode (`monogram`, `image`, `none`) |
| 3️⃣ | `palette/brand.py` | renders `docs/brand/banner.svg` and `docs/brand/social.svg` from the two files |
| 4️⃣ | `README.md`, `README.fa.md` | the prose, the status table, the badge row, the shell blocks |
| 5️⃣ | `palette/contract.py` | ten checks; the test must see an empty list |

A new repository is stamped, not hand-built:

```bash
python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po
```

It writes the pair, the tokens, the contract, its two tests and both SVGs, and it refuses to replace an existing README without `--force`.

## ⚡ Quickstart

```bash
python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po
python -m unittest discover -s tests -t tests
```

The first command stamps the format into another repository. The second runs the contract on this one; a stale number, a reordered heading or a dead commit reference fails it.

## 🚫 Limits and non-claims

| Not claimed | Why it matters |
|---|---|
| ❌ That the prose is good | The contract checks agreement with the tree, never taste. |
| ❌ That the numbers are true | It reads `VERSION` and counts test methods; it cannot know whether the tests test anything. |
| ❌ That both languages say the same thing | Only the heading order and the shell blocks are compared, not the meaning. |
| ❌ That the palette fits every project | It fits a repository with a version file and tests. A documentation-only project has nothing to count. |

## 🧪 Tests

```bash
python -m unittest discover -s tests -t tests
```

Eleven tests: the repository passes all checks; a stale count, a reordered heading, a diverging shell block, a missing link target, a missing image, a dead commit, a wrong badge and a banned word are each reported; the committed banner equals what the tokens render; and the scaffold produces a repository that passes on the first try.

## ⭐ Star history

<a href="https://star-history.com/#supremeloki/readme-palette&Date"><img src="https://api.star-history.com/svg?repos=supremeloki/readme-palette&type=Date" width="820" alt="Star history chart" /></a>

The chart is drawn by [star-history.com](https://star-history.com) from the repository itself, so it stays empty until the first star arrives. Nothing in this file counts stars; the service reads them when the page is opened.

## 🗂 Repository layout

```text
palette/tokens.json     colours, fonts, section order, emojis, banned words
palette/project.json    wordmark, tagline, emblem mode
palette/brand.py        renders docs/brand/banner.svg and social.svg
palette/contract.py     the ten checks this page must pass
palette/scaffold.py     stamps the format into another repository
template/README.md      the skeleton, English
template/README.fa.md   the skeleton, Persian
template/tests/         the two tests a stamped repository starts with
docs/brand/hero.jpg     the wide picture at the top of this page
docs/brand/             generated; never edited by hand
```

## 📄 License

No license file, no release. This repository exists to be copied from; treat it as a template, not as a dependency.
