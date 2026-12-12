# Display faces

Two fonts carry the poster type. Both are under the SIL Open Font License 1.1,
so embedding them in an SVG is allowed and no attribution is required at the
size used here; the licence is named anyway.

| File | Source | Upstream | Licence |
|---|---|---|---|
| `Anton-Regular.woff2` | `@fontsource/anton` on jsDelivr | Anton by Vernon Adams | OFL 1.1 |
| `Vazirmatn-Black.ttf` | `rastikerdar/vazirmatn` on GitHub | Vazirmatn by Saber Rastikerdar | OFL 1.1 |
| `latin-display.woff2` | subset of Anton, 6 KB | made by `palette/tools/make_fonts.py` | OFL 1.1 |
| `fa-display.woff2` | subset of Vazirmatn Black, 8 KB | made by `palette/tools/make_fonts.py` | OFL 1.1 |

Only the subset files are embedded, and only the characters the banner draws are
in them. Changing a tagline means re-running the subset step:

```bash
python palette/tools/make_fonts.py
```

That needs `fonttools` and `brotli`; rendering the banner does not.
