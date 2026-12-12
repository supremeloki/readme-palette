# Security

## What this project is

A local kit: Python scripts that read a folder and write files into it. It has no
server, no account, no database and no network call of its own. The only remote
reads are the badges and the star chart that GitHub renders on the page.

## Supported versions

The latest release is supported. Older tags stay readable but get no fixes.

## Reporting

Send a private report to **mk18.dev@gmail.com** with the version, the command you
ran and what it wrote. Please do not open a public issue for a report that names
a working attack.

## What matters here

- `palette/scaffold.py --force` overwrites an existing `README.md` pair. A bug
  that widens what it touches is a security bug, not a style bug.
- `palette/contract.py` runs `git cat-file` for commit references found in a page.
  A page from an untrusted repository is data; it may not cause a command to run.
- The fonts are embedded as `data:` URIs. A token file that points an asset at a
  remote URL changes what a page loads, and is out of scope of the format.
