# Prior art

Checked on 2026-12-12 by reading each project's own README at the link shown.
This page exists so the kit's claim is measured against neighbours instead of
being asserted in the air.

| Project | What it is | What it enforces by itself |
|---|---|---|
| [standard-readme](https://github.com/RichardLitt/standard-readme) | A written specification, example READMEs and a badge; the README links a linter and says the linter is a work in progress | Nothing in the repository checks a page against the code |
| [Best-README-Template](https://github.com/othneildrew/Best-README-Template) | A visual template to copy; the README lists multi-language support as an unchecked roadmap item | Nothing; the template is text to fill |
| [readme-md-generator](https://github.com/kefranabg/readme-md-generator) | A CLI that asks questions and writes a README once, reading `package.json` and git config for defaults | Nothing after the file is written |

## What this kit adds

1. A **contract** that reads the pages and the tree and returns a list of
   disagreements: version, test count, heading order, shell blocks, the site
   line, assets, links, badges, the license badge and dead commit references.
   The test that expects an empty list is the enforcement, and it runs in CI on
   three Python versions.
2. A **bilingual pair** where the heading order, the shell blocks and the site
   line are compared, not trusted.
3. A **scaffold** that stamps the whole set into an empty repository with one
   command, including the project's own picture and its own site.

## What this kit does not add

It does not lint prose, choose sections per project, prove a number is true, or
replace a human reviewer. The limits table on the main page says the same thing
in fewer words.
