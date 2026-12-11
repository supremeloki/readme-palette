<p align="center">
  <img src="docs/brand/banner.svg" width="880" alt="{{NAME}} - {{TAGLINE_FA}}">
</p>

# {{NAME}}

**{{TAGLINE_FA}}** · *{{DEFINITION_EN}}*

{{DEFINITION_FA}}

<!-- FILL: one paragraph, the problem, the mechanism, the result. No adjectives. -->

## Status

| | |
|---|---|
| Version | `{{VERSION}}`, the value in [`VERSION`](VERSION) |
| Tests | {{TESTS}} tests, all passing |
| Runtime | <!-- FILL: language and version --> |
| Entry point | <!-- FILL: the command someone runs --> |
| Input | <!-- FILL: what it reads, and what it never touches --> |

<!-- FILL: one sentence that starts with "What is not claimed here:". -->

## What it is

<!-- FILL: two short paragraphs. What the file or service is, and the one thing it refuses to do. -->

## How it works

<!-- FILL: the mechanism in three or four sentences, then a table or a small fenced block if it helps. -->

## Quickstart

```bash
python -m unittest discover -s tests -t tests
```

<!-- FILL: what that command does, then how a first real run looks. -->

## Limits and non-claims

| Not claimed | Why it matters |
|---|---|
| <!-- FILL --> | <!-- FILL --> |
| <!-- FILL --> | <!-- FILL --> |

## Tests

<!-- FILL: what the suite covers, and which tests hold this page: version, count, heading order, shell parity. -->

## Repository layout

```text
palette/tokens.json     colours, fonts, section order, banned words
palette/project.json    wordmark, tagline, emblem mode
palette/brand.py        renders docs/brand/banner.svg and social.svg
palette/contract.py     the rules this page must pass
docs/brand/             generated, never edited by hand
```

## License

<!-- FILL: license or an explicit "no license yet". -->
