# Provenance, External Standing, and Revision History

> **Draft Products for Whole Assessment (`v7.3.74`, `2026-12-06`):** [`README.md`](README.md) · [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) ([PDF](https://github.com/TheCosmicPattern/relational-distinction/releases/latest)) · [`shipping_pack/`](shipping_pack/) (`7` standalone `.tex` papers) · [`lean/`](lean/) (`72` zero-`sorry` Lean 4 theorems) · [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) (`python3 verify.py`) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · [`ERRATA.md`](ERRATA.md)

**Single provenance sink for this repository.** All historical comparator context, external standing notes, retired pre-`v7.3.54` claim tags, and pre-`v7` revision history live here (together with [`AI_USE.md`](AI_USE.md), [`ERRATA.md`](ERRATA.md), and [`CHANGELOG.md`](CHANGELOG.md)). Mathematical files (`RH_UNIFIED_MANUSCRIPT.md`, `shipping_pack/*.tex`, `NOTATION.md`) and concise pointer guides (`README.md`, `FOR_REVIEWERS.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `OUTSIDE_REPORTS.md`, `CONTRIBUTING.md`) carry mathematics and direct pointers only.

Which command verifies which result — and the authoritative per-suite check inventory — lives in [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) and Appendix A of [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md). Every cited work, with its public identifier and what was read, is in [`REFERENCES.md`](REFERENCES.md).

## 1. Repository Boundaries and External Standing

- **Authorship and review status.** The manuscript is an AI-assisted mathematical development (see [`AI_USE.md`](AI_USE.md)) and has not undergone journal peer review. Every theorem proved in the manuscript stands on classical mathematics alone; open analytic closure targets are stated explicitly in §4, §5.2–§5.2A, §7 item 6, §8.1, and [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md).
- **Historical comparators (not imported by any proof).** Earlier drafts (`v3`–`v7.3.47`) included comparative digests of two November 2026 external developments. Those digests were retired from the manuscript body by `v7.3.48`/`v7.3.52` so the manuscript presents its native mathematics directly; both works remain cited in [`REFERENCES.md`](REFERENCES.md) strictly as historical context:
  1. **Alpöge–Claude (November 2026).** A Lean 4 development of RH and GRH for Dirichlet $L$-functions, with a public written guide (version 1 of 21 November 2026; condensed edition 25 November 2026). Independent kernel checks were reported by the Lean FRO / Mathlib Initiative (21 November 2026) and A. Sutherland; the written guide notes that it does not itself prove its main inequality (tagged `(M)` in early drafts here), and community mathematical review is ongoing. Neither the Lean development nor `(M)` is imported by any theorem in this repository.
  2. **A. M. Masullo, *The Music of the Primes* (20 November 2026).** Referenced historically for comparison on the prime-dial quotient face; its author describes the posted draft as unfinished (`REFERENCES.md`). Not imported by any theorem in this repository.

## 2. Retired Claim Tags (Pre-`v7.3.54` Archive)

Prior to `v7.3.54`, theorem headers and companion notes carried five dossier tags:

- **`DERIVED`** — proved in the manuscript (and checked by a script on finite instances).
- **`MEASUREMENT`** — computed at stated precision.
- **`SOURCE-P`** — quoted with line citations from the cited Alpöge–Claude written guide (retired in `v7.3.48`).
- **`SOURCE-L`** — quoted from the cited Lean development (retired in `v7.3.48`).
- **`LEAD`** — a stated direction, not proved.
- **`(M)`** — shorthand tag for the external Alpöge–Claude Main Inequality (retired in `v7.3.45`–`v7.3.48`).

From `v7.3.54` onward, every mathematical statement carries its standing directly in plain mathematical words (`unconditional`, `unconditional, exact`, `conditional`, or `measured`; see [`NOTATION.md`](NOTATION.md)), and verification provenance is indexed centrally in Appendix A of `RH_UNIFIED_MANUSCRIPT.md` and [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md).

## 3. Pre-`v7` Revision History

Releases from `v7.3.4` onward are annotated git tags recorded in [`CHANGELOG.md`](CHANGELOG.md); defects and footing corrections are preserved permanently in [`ERRATA.md`](ERRATA.md). Before `v7`, newest first:

- **Version 6 (29 November 2026).** Theorem A made independent of the native positive carrier by the matrix-level inverse continuation $A_Z^{(N)} = \sum_k d(k)k^{-2}D_kA_{M_S}^{(N)}D_k$; Corollary A.2; the heat countermodel $1 + qe^{\tau}\cos x$; the compactness example corrected to both hypotheses.
- **Version 5 (28 November 2026).** The general height-$h$ Honda valuation proved; the footing restated as the combination of readings.
- **Version 4 (27 November 2026).** Theorem A (then conditional) and Theorem F added, the latter replacing an erroneous double-pole model ($F$ is holomorphic at $s = 1$ with a simple pole at $s = 0$); the Gram threshold corrected to $r \le \tfrac12$ (not $1/\sqrt3$); the affine trade law.
- **Version 3 (27 November 2026).** Theorem 5 made independent of Rhin's bound by the offset bound $C_w < W^2$; the extension class and the signature kept as distinct invariants; the exact spectral inertia and interlacing.

The footing of the main theorem changed more than once across these early versions; [`ERRATA.md`](ERRATA.md) (`E-05`, `E-13`, `E-38`, `E-40`) preserves the complete record.

---

*Draft working release · `v7.3.74` · Last updated: `2026-12-06` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
