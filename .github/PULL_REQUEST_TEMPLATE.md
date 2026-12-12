Releases come from Dependabot runs and from the version bump described in
[CONTRIBUTING.md](https://github.com/supremeloki/readme-palette/blob/main/CONTRIBUTING.md).

## What changed

<!-- One paragraph. Name the page and the rule it now enforces. -->

## Checks

- [ ] `python -m unittest discover -s tests -t tests` passes
- [ ] `python palette/contract.py --root .` prints `OK:`
- [ ] `python -m ruff check .` is clean
- [ ] both pages carry the same version badge, test count and shell blocks
- [ ] if `VERSION` changed, `CHANGELOG.md` has a matching dated entry
