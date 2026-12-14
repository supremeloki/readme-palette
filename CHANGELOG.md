# Changelog

Every release is a tag, a release page and an entry here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); the numbers follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). The top dated entry
must equal `VERSION`, and the suite fails when it does not.

## [Unreleased]

## [1.0.0] - 2026-12-13

### Changed

- The project is presented as one 1.0.0 release again: `VERSION`, both front
  pages, the banners and the release tag name the same number, and `v1.0.0`
  points at this commit. Nothing is deleted: the entries below, the tags
  `v1.3.0` and `v1.4.0` and their release pages stay as the record of the
  builds that led here.
- The showcase is two pages now: `docs/index.html` in English and
  `docs/fa/index.html` in Persian, each with its own `lang`, `dir`, metadata
  and a link to the other. The README pair drops the other language's prose.
- The Live section is a rounded bubble drawn as `docs/brand/live.svg` — label,
  host, ticks and version from the same tokens — and linked to the site, so the
  address reads as a card instead of a line of prose.
- `palette/scaffold.py --dry-run` prints the files it would write and touches
  nothing.
- `docs/MIGRATION.md` describes moving an existing page onto the format.

## [1.4.0] - 2026-12-13

### Added

- A real install path: `pipx install "git+https://github.com/supremeloki/readme-palette"`
  puts `readme-contract`, `readme-brand` and `readme-scaffold` on the PATH. The
  wheel carries the tokens, the fonts and the three commands; `--version` reads
  the package metadata when there is no checkout to read.
- `docs/brand/site.png`, a screenshot of the showcase page, on both front pages.
- Two tests: the emblem can be an image or absent, and the packaging metadata
  names the three commands.

### Changed

- The suite is 33 tests; the coverage of `palette/` is 90%.

## [1.3.0] - 2026-12-13

### Added

- A second, motionless banner and a `<picture>` switch; the showcase page now
  honours `prefers-reduced-motion`, which a media query cannot do inside an SVG
  loaded by `<img>`.
- A skip link, a visible focus ring and an accessible name for the wordmark
  heading.
- `python palette/contract.py --version`, which answers without a repository.
- `docs/FAQ.md`, linked from the limits section of both pages.

### Changed

- Three new tests: the still banner, the keyboard path and the version flag. The
  suite is 31 tests.

## [1.2.1] - 2026-12-13

### Fixed

- The showcase page pointed `og:image` at an SVG, which the scrapers behind
  every link preview ignore. `python palette/brand.py --social
  docs/brand/social.png` now rasterises the same card to a 1200×630 PNG and the
  page points at that.
- The command line is tested on both remaining exit codes: `1` with `--json`
  and the problems listed, and `2` naming the missing file.

### Added

- `.pre-commit-hooks.yaml`, so the contract runs as a pre-commit hook.
- `.github/CODEOWNERS`.

### Changed

- The coverage gate is 88%, and the suite covers the JSON failure path and the
  missing-page path. 29 tests.

## [1.2.0] - 2026-12-13

### Added

- `python palette/contract.py --root . --json` prints one object — root,
  version, test count, `ok` and the problems — for a hook that already speaks
  JSON.
- A CodeQL workflow on push, pull request and a weekly schedule, with the
  security-extended queries.
- A coverage gate: the contract workflow fails under 85%, and pip wheels are
  cached between runs.
- `CODE_OF_CONDUCT.md`, adopting the Contributor Covenant 2.1.

### Changed

- The showcase page carries a favicon drawn from the ink and signal colours, so
  neither the page nor the browser tab is blank.

## [1.1.1] - 2026-12-13

### Fixed

- The Python 3.10 job failed at the coverage step: coverage could not read
  `pyproject.toml` without its `toml` extra on that version. The workflow now
  installs `coverage[toml]`, and all six matrix legs pass.

## [1.1.0] - 2026-12-13

### Added

- `python palette/contract.py --root ../repo`: the same checks as the suite with
  an exit code, so a CI job, a pre-commit hook or a release script can gate on
  it without a test runner.
- `tests/test_readme.py` now lives in this repository and is the file the
  scaffold copies, so the test that ships to every target runs here first.
- A token-shape test: the four colours, the eight section ids in order, the font
  stacks and the four asset paths are checked before the renderer needs them.
- A changelog guard: the newest dated entry must equal `VERSION`, and `v1.0.0`
  must stay listed.
- Windows and macOS legs, a `ruff` lint job, a coverage report and a
  `concurrency` cancel rule in the contract workflow.
- `CONTRIBUTING.md`, `SECURITY.md`, issue forms, a pull request template,
  Dependabot, `.gitattributes`, `.editorconfig` and `pyproject.toml`.

### Changed

- `VERSION` is 1.1.0 and the version badge on both pages points at this release.
- The scaffold copies `tests/test_readme.py` from the kit root instead of from
  `template/`, which had no `palette/` folder and could not run there.
- The showcase page carries a description, Open Graph tags and a theme colour.

### Fixed

- The badge and the tree had drifted: `v1.0.0` was tagged five commits behind the
  pages it described and had no release page. This release is tagged at the
  commit the pages describe, and the release notes are these notes.

## [1.0.0] - 2026-12-12

### Added

- One token file for colour, type, section order, emojis and banned words.
- A deterministic banner and link card drawn as SVG with SMIL, no image assets.
- A contract that compares both pages with the tree: version, test count,
  heading order, shell blocks, links, badges, assets and commit references.
- An eight-section format with a Persian mirror that shares the same shell blocks
  and the same site line.
- A scaffold that stamps all of it into another repository with one command.
- GitHub Actions from Python 3.10 to 3.13 and an MIT licence.

[Unreleased]: https://github.com/supremeloki/readme-palette/compare/v1.4.0...HEAD
[1.4.0]: https://github.com/supremeloki/readme-palette/releases/tag/v1.4.0
[1.3.0]: https://github.com/supremeloki/readme-palette/releases/tag/v1.3.0
[1.2.1]: https://github.com/supremeloki/readme-palette/releases/tag/v1.2.1
[1.2.0]: https://github.com/supremeloki/readme-palette/releases/tag/v1.2.0
[1.1.1]: https://github.com/supremeloki/readme-palette/releases/tag/v1.1.1
[1.1.0]: https://github.com/supremeloki/readme-palette/releases/tag/v1.1.0
[1.0.0]: https://github.com/supremeloki/readme-palette/releases/tag/v1.0.0
