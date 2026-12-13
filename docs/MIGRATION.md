# Move an existing README onto the format

The kit does not rewrite your prose. It gives the page a fixed order, one set
of tokens and a test that names the line that drifted. Move an existing page in
four steps, one section at a time.

1. **Start from the scaffold in a scratch folder.** Run
   `python palette/scaffold.py --target ../demo --name demo --lead De --accent Mo --dry-run`
   to see the files it would write without touching anything, then run the same
   command without `--dry-run`.
2. **Keep your prose, take the headings.** Copy each paragraph of the old page
   under the matching heading of the new page. Do not reorder the `##` headings:
   the contract reads them against `palette/tokens.json`.
3. **Move your numbers into the status table.** The version cell must equal
   `VERSION` and the tests cell must equal the count the contract finds in
   `tests/test_*.py`. A number that lives only in prose is a number the test
   cannot see.
4. **Point the page at the files it names.** Every relative link and image must
   exist in the repository; every inline number must come from a file. Run
   `readme-contract --root .` (or `python palette/contract.py --root .`) until it
   prints `OK`.

Two pages, one language each. `README.md` holds English, `README.fa.md` holds
Persian, and each links the other at the top. Do not put a paragraph of one
language into the other page; the split is what keeps the layout predictable.

When the old page and the new one disagree, the contract is right: the page is
behind the tree, not the other way around. If a section does not apply, say so
in one sentence rather than deleting the heading.
