# Security Policy

## What this repository is

A mathematics manuscript and its verification scripts.
There is no service, no network listener and no deployed artifact.

## Execution & threat model

- **Dependencies.** Core `verify.py`, `verify_all.py`, `scripts/run_exact_audit.py`, `scripts/audit_consistency.py`, and all 20 standard-library verification suites run on the Python standard library alone.
  `verify_review.py`, the `B10`–`B12` checks, and the high-precision interval/heat-plane scripts additionally need `mpmath >= 1.3`. Optional independent verification layers use `python-flint` (`scripts/verify_arb_certified.py`), `z3-solver` (`scripts/verify_z3_adversarial.py`), `gp` (`scripts/verify_pari_arithmetic.gp`), and Lean 4 (`lean/`), skipping cleanly when absent unless `--strict` is passed.
- **Deterministic local computation.** Every script performs numeric and
  symbolic computation in memory. No script opens a socket, interpolates a
  shell command, calls `eval` or `exec` on untrusted input, or unpickles data.
- **Writes.** The scripts print. The files written are JSON reports under
  `witnesses/` (created on demand, ignored by git), the chain caches under
  `scripts/`, and, for `bin/build_tex.py`, the TeX build under `build/`.
  Nothing is written outside the repository.
- **`sources/`** holds only a page naming the third-party documents the manuscript
  cites; the documents themselves are not stored here and no script reads them.

## Reporting

For a defect in a verifier — an assertion that passes when it should fail, a
precision claim that does not hold at the stated digits, a cache that is used
when stale — open a GitHub issue with the exact command, your Python and
`mpmath` versions, and the output.

For anything with a security dimension (an algorithmic-complexity denial of
service in a script, a CI workflow misconfiguration), use **GitHub Private
Vulnerability Reporting** rather than a public issue.

## A note on mathematical claims

A wrong theorem is not a vulnerability, but it is the defect this repository
most wants reported. Every result carries its standing directly in its statement line
(`unconditional`, `conditional` / `reduction`, or `measured`; defined in
`NOTATION.md` and indexed in `OPEN_STATEMENTS.md`, with retired early-draft
tags archived in `PROVENANCE_AND_STANDING.md`). If you find a result whose footing
is stated more strongly than its proof supports, that is the highest-value bug
report this repository can receive, and it will be recorded with your
attribution.

---

*Draft working release · `v7.3.74` · Last updated: `2026-12-06` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
