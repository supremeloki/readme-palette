# Contributing

The kit is small on purpose: five Python files, one token file, two pages and one
test that ships to every repository. Keep it that way.

## Before you open a pull request

```bash
python -m unittest discover -s tests -t tests
python palette/contract.py --root .
python -m ruff check .
```

All three must pass. The suite and the command line run the same rules; the
first is the gate, the second is the same answer for a hook.

`.pre-commit-hooks.yaml` wires that command into `pre-commit` for a repository
the kit has been stamped into:

```bash
pip install pre-commit
pre-commit install
```

The hook has no `files` pattern and always runs: a page drifting from the tree is
not a change to one file, and the check is fast.

## The one rule

A page may not claim what the tree does not show. If you change a number in a
sentence, change the file it comes from, or let the contract fail. Do not make
the test pass by adding the right number somewhere else in the page: the check
reads the status table, the badges and the test count separately, and it is
expected to fail on a near miss.

## Adding a section

1. Add the `id`, the English heading and the Persian heading to
   `palette/sections` in `palette/tokens.json`, in the order you want them read.
2. Add the same headings to `README.md` and `README.fa.md`, in that order.
3. Keep the shell blocks identical between the two pages. The Persian page may
   explain them in Persian; it may not run different commands.
4. Run the suite. `tests/test_tokens.py` asserts the eight section ids in order, so
   extend that tuple in the same commit; the contract then names the page whose
   headings fell out of line.

## Changing the look

Colours, type stacks, motifs and asset paths live in `palette/tokens.json`. The
banner and the link card are rendered from it, never edited by hand:

```bash
python palette/brand.py --root .
python palette/brand.py --root . --site
python palette/brand.py --root . --site-check
```

The committed SVGs and both showcase pages (`docs/index.html` and
`docs/fa/index.html`) must equal that output; the suite
compares them.

## Bumping a version

A release is four edits and one tag:

1. `VERSION` — the new number.
2. Both pages: the version badge, the status row, and the paragraph in License
   that names the tag.
3. `CHANGELOG.md` — a dated `## [x.y.z] - YYYY-MM-DD` entry above the older ones.
4. `git tag -a vX.Y.Z` on the commit the pages describe, then a GitHub release
   with the same notes.

`tests/test_changelog.py` fails when the top entry and `VERSION` disagree.
`tests/test_palette.py` fails when a badge keeps an old number.

## Style

The pages are read by people who are deciding whether to copy the files. Say what
the kit does, what it refuses to do, and where the limit is. The banned-word list
in `palette/tokens.json` is enforced by the contract; adding a word there is a
cheap way to keep the next paragraph honest.

## Licence

By contributing you agree that your work is released under the MIT licence in
[`LICENSE`](LICENSE).
