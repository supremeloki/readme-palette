"""The kit that stamps a README pair into a repository.

Three modules, one job each: `contract` compares a page with the tree,
`brand` renders the banner, the link card and the showcase page from the tokens,
and `scaffold` writes all of it into a target repository. Every path takes a
`root`, so the modules work both from this repository and from an installed
package.
"""
