<p align="center">
  <img src="docs/brand/banner.svg" alt="{{NAME}} - {{TAGLINE_FA}}">
</p>

<div align="center">

# {{NAME}}

**{{TAGLINE_FA}}** · *{{DEFINITION_EN}}*

![tests](https://img.shields.io/badge/tests-{{TESTS}}-23D4D4?style=flat-square)
![version](https://img.shields.io/badge/version-{{VERSION}}-23D4D4?style=flat-square)

</div>

{{DEFINITION_FA}}

<!-- FILL: one paragraph, the problem, the mechanism, the result. No adjectives. -->

## 📊 Status

| | |
|---|---|
| 📦 Version | `{{VERSION}}`, the value in [`VERSION`](VERSION) |
| 🧪 Tests | {{TESTS}} tests, all passing |
| 🐍 Runtime | <!-- FILL: language and version --> |
| ⚡ Entry point | <!-- FILL: the command someone runs --> |
| 📥 Input | <!-- FILL: what it reads, and what it never touches --> |

<!-- FILL: one sentence that starts with "What is not claimed here:". -->

## 🧭 What it is

<!-- FILL: two short paragraphs. What the file or service is, and the one thing it refuses to do. -->

## ⚙ How it works

<!-- FILL: the mechanism in three or four sentences, then a table or a small fenced block if it helps. -->

## ⚡ Quickstart

```bash
python -m unittest discover -s tests -t tests
```

<!-- FILL: what that command does, then how a first real run looks. -->

## 🚫 Limits and non-claims

| Not claimed | Why it matters |
|---|---|
| ❌ <!-- FILL --> | <!-- FILL --> |
| ❌ <!-- FILL --> | <!-- FILL --> |

## 🧪 Tests

<!-- FILL: what the suite covers, and which tests hold this page: version, count, heading order, shell parity, links, badge. -->

## ⭐ Star history

<!-- FILL: replace OWNER/REPO with the real slug once the repository is on GitHub. -->
[![Star History Chart](https://api.star-history.com/svg?repos=OWNER/REPO&type=Date)](https://star-history.com/#OWNER/REPO&Date)

## 🗂 Repository layout

```text
palette/tokens.json     colours, fonts, section order, emojis, banned words
palette/project.json    wordmark, tagline, emblem mode
palette/brand.py        renders docs/brand/banner.svg and social.svg
palette/contract.py     the checks this page must pass
docs/brand/             generated, never edited by hand
```

## 📄 License

<!-- FILL: license or an explicit "no license yet". -->
