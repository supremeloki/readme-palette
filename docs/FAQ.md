# FAQ

Answers to the things that go wrong while a repository adopts the kit. Each one
is written from a failure the contract actually reports, not from theory.

## The command exits 2 and prints `missing ...`

The contract could not read a file it needs before it could compare anything.
It names the first one it could not open. A repository needs `VERSION`,
`README.md`, `README.fa.md` and `palette/tokens.json` at its root; the scaffold
writes all four. Run it from the repository root, or pass `--root path/to/repo`.

## The status row and the badge disagree

The contract reads them separately on purpose. Fix the number in the status
table and the two badges in the same commit; a near miss is reported as a near
miss, not rounded away.

## `README.fa.md` fails on headings

The English and Persian headings must be the token order, word for word. The
Persian heading is not a translation you choose: it is the `fa` value of the
same section object in `palette/tokens.json`. Change the token, then both pages.

## A shell block is reported even though both pages have it

The two pages must contain the same fenced blocks in the same order. Persian
prose may surround a block; the block itself must be byte-identical.

## `the tree has N tests` but I did not add a test

A module-level function whose name starts with `test` is not a test. Only
methods of a class that inherits `TestCase` count, and so do `async` methods of
such a class. A helper named `test_count()` in a import-time file will not move
the number; a stray `class Foo(SomeTestCase)` will.

## Do I have to install it?

No. Copying is the supported path: the scaffold writes the files into your
repository and nothing is resolved at run time. The wheel exists for a
repository that already carries `palette/` and wants the commands on the PATH:

```bash
pipx install "git+https://github.com/supremeloki/readme-palette"
readme-contract --root .
```

Installed or copied, the rules are the same code. The package ships the tokens,
the fonts and the three commands; it does not ship your pages.

## The banner still animates after I asked for less motion

The showcase pages ship two banners and `<picture>` picks the motionless one
when `prefers-reduced-motion: reduce` matches. A README on GitHub embeds the
animated SVG directly and has no such switch; the animation there is decorative
and the contract does not check it.

## `og:image` is blank in the link preview

Scrapers ignore an SVG. The page points at `docs/brand/social.png`, a 1200×630
raster of the same card. If you regenerate the card, rasterise it again:

```bash
python palette/brand.py --root . --social docs/brand/social.png
```

## The contract passes, but the page still reads badly

That is out of scope by design. The contract checks agreement with the tree —
numbers, order, links, badges, assets — and says so in the limits table on the
front page. It cannot read for you.
