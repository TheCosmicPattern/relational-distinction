# Revision Lineage, Retired Draft Tags, and Historical Archive

**Archive note for earlier draft conventions.** Mathematical front doors ([`README.md`](README.md), [`RESULTS.md`](RESULTS.md), [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md), [`NOTATION.md`](NOTATION.md), and [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md)) present the mathematics, exact theorem standings, and verification commands directly. This file preserves pre-`v7.3.54` claim-tag translations, retired comparative-digest notes, and pre-`v7` revision milestones so readers inspecting older commits or archived tags can map them cleanly onto the current repository (alongside [`CHANGELOG.md`](CHANGELOG.md), [`ERRATA.md`](ERRATA.md), [`REFERENCES.md`](REFERENCES.md), and [`AI_USE.md`](AI_USE.md)).

## 1. Current Warrant Convention and Non-Imported Historical Context

- **Direct statement-line warrants.** Every mathematical result in [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) and [`RESULTS.md`](RESULTS.md) carries its classical mathematical warrant (`unconditional`, `unconditional, exact`, `conditional` on an explicitly named hypothesis, or `measured`) directly on its statement line, backed by executable verification (`python3 verify.py --full`) and formal Lean 4 proofs (`lean/`). Tooling disclosure lives in [`AI_USE.md`](AI_USE.md).
- **Non-imported November 2026 historical comparators.** Drafts `v3`–`v7.3.47` carried comparative digests of two November 2026 external preprints/announcements: (1) the **Alpöge–Claude** Lean 4 announcement and accompanying study guides (November 2026), and (2) **A. M. Masullo**, *The Music of the Primes* (20 November 2026). Both digests were retired from the monograph body in `v7.3.48`–`v7.3.52` and are cataloged strictly as bibliographic records in [`REFERENCES.md`](REFERENCES.md); neither work is imported by any definition, lemma, or theorem in this repository.

## 2. Retired Claim Tags (Pre-`v7.3.54` Translation Table)

Prior to `v7.3.54`, theorem headers and working notes used five internal dossier tags and one shorthand, `(M)`:

- **`DERIVED`** — proved inline in the manuscript (now `unconditional` or `unconditional, exact`).
- **`MEASUREMENT`** — computed to stated precision on finite inputs (now `measured`).
- **`SOURCE-P` / `SOURCE-L` / `(M)`** — line references to the external November 2026 study guide and Lean archive above (retired in `v7.3.45`–`v7.3.48`).
- **`LEAD`** — an open or conditional analytic direction (now stated explicitly in `§7` and [`RESULTS.md`](RESULTS.md)).

## 3. Pre-`v7` Revision Milestones

Annotated releases from `v7.3.4` onward are recorded in [`CHANGELOG.md`](CHANGELOG.md), and every defect or footing refinement is preserved permanently in [`ERRATA.md`](ERRATA.md). Prior milestones:

- **Version 6 (29 November 2026).** `Theorem A` made independent of the native positive carrier via the matrix-level inverse continuation $A_Z^{(N)} = \sum_k d(k)k^{-2}D_k A_{M_S}^{(N)} D_k$; `Corollary A.2`; heat countermodel $1 + q e^\tau \cos x$.
- **Version 5 (28 November 2026).** General height-$h$ Honda valuation (`Lemma 2`) proved in exact closed form.
- **Version 4 (27 November 2026).** `Theorem F` (uniform vertical radius, replacing an early double-pole model) and sharp $n$-reader Gram threshold $r \le \tfrac12$ established.
- **Version 3 (27 November 2026).** `Theorem 5` made independent of Rhin's irrationality measure via $C_w < W^2$; Level-1 $H^2$ extension class separated from Level-3 Sylvester negative inertia $n_-$.

---

*Historical archive record · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
