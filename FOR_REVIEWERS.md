# For Reviewers — What Stands Alone, What Is Cited, What Is Companion

> **Draft Products for Whole Assessment (`v7.3.74`, `2026-12-06`):** [`README.md`](README.md) · [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) ([PDF](https://github.com/TheCosmicPattern/relational-distinction/releases/latest)) · [`shipping_pack/`](shipping_pack/) (`7` standalone `.tex` papers) · [`lean/`](lean/) (`72` zero-`sorry` Lean 4 theorems) · [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) (`python3 verify.py`) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · [`ERRATA.md`](ERRATA.md)

Read **this repository at its current commit**, not a prior upload. The full flagship manuscript is [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md), accompanied by seven self-contained LaTeX companion papers in `shipping_pack/`:
- `obstruction_calculus_and_finite_witnesses.tex`
- `honda_valuation_and_fixed_tile_exclusion.tex`
- `theta_cell_flux_and_euler_mellin.tex`
- `stieltjes_jacobi_chain_identities.tex`
- `heat_plane_folds_and_column_tables.tex`
- `obstruction_persistence_and_gram_phase.tex`
- `collatz_continuation_duality_and_order.tex`

Computational claims are reproduced from the single entry point `python3 verify.py` (`python3 verify.py --full` adds Lean 4, Arb, Z3, and PARI/GP; `python3 -B verify_review.py` runs the extended high-precision review suite). The authoritative per-suite inventory, evidence taxonomy, and exact check counts live in [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) and Appendix A of the manuscript. Provenance, external standing, and historical comparator context live exclusively in [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md) and [`REFERENCES.md`](REFERENCES.md). Each tagged release ships a freshly compiled `RH_UNIFIED_MANUSCRIPT.pdf` matching that tag; check the PDF against the repository tag and run the verifiers from the matching source tree.

## What Is Reproducible from the Manuscript and This Repository Alone
- **Executable verification:** `verify.py` (core Python + stdlib exact audit + consistency/boundary gate), `verify_all.py --strict`, `verify_review.py`, and the independent toolchains in `lean/` and `scripts/` read no external files at run time.
- **Unconditional inline theorems:** **Theorem 2A(1)–(4)**, **Corollary 2A.1**, and the three continuity laws (residual `(2.4)`, scene `(2.5)`, base `(2.5b)`, §2); **Theorem 1′**, **Corollary 1.1**, and **Theorem F** (§3); **Lemma 2** (§4); **Lemma A.0**, **Theorems A & A+**, **Corollaries A.1–A.3**, and **Theorem 4** (implication from the native positive carrier; Corollary A.1 adaptive without it, §5.1); **Theorem E** (§5.2); **Lemma D0**, **Proposition D1**, and **Theorems D3-L, D3-0+, D3-M, D3-T** (§5.2A); **Theorems P1, P2, P2+** and **Remark P2.1** (§5.2B); **Theorems T, C, R, N, N+** (§5.3); **Theorem 5** and **Proposition 5A** (§6); **Proposition 6A.1** (§6A); **Theorems 6–8** and **§6C** (§6B–§6C); and **Theorem 8A**, the reciprocal reflection identity, and **Corollary 8A.1** (§8.1). Each result carries its mathematical standing directly in its statement line and in the **Main Results** table.

## Classical Inputs Cited
Every proved theorem in this repository uses classical mathematics only:
- the functional equation and Hadamard factorization of $\xi$;
- Euler–Maclaurin, Legendre, Lagrange inversion, Wilson, Cauchy interlacing, Hurwitz, and Pólya;
- **de Bruijn–Newman / Rodgers–Tao / Polymath** terminal-zero results (`arXiv:1801.05914`, `arXiv:1904.12438`) for the heat-flow comparison beside Theorem 8A(c2).

Historical comparators and non-imported external references are documented in [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md) and [`REFERENCES.md`](REFERENCES.md). Primary-source files are not redistributed; see `sources/README.md`.

## What Is a Companion, Not a Dependency
The separate Collatz closure study (`M° = ∅`) is not shipped or claimed here; **the RH reductions and equivalences of §§1–5 and §8.1 do not rest on it.** What is proved in this repository about Collatz is **Theorem 5** (all-scope continuation, scope-2 strictness, variable-word triangular transport, autonomous residual permutation), **Proposition 5A** (generalized odd-$a$ involution duality, universal square settling, $B=1$ anchor descent, downward inversion count), the scene law, and the §6A necklace cycle reduction.

## Three Common Misreads — and Where Each Is Settled
1. *"The Honda valuation proof must rule out cancellation between Lagrange–Bürmann terms."* The proof of **Lemma 2** shows that the $k = (m, 0, 0, \dots)$ term has strictly smaller $p$-adic valuation than every other term, so the sum takes that unique minimal valuation with no cancellation to resolve; `scripts/honda_height_h_exact.py` verifies it exactly.
2. *"The companion Collatz closure is unsupplied."* Correct that it is separate, and it is not load-bearing for RH (above).
3. *"What is claimed unconditionally vs. what remains open for RH?"* The five-stage certificate in §8.1 (**Compatibility $\to$ Detection $\to$ Transfer $\to$ Closure $\to$ Reconstruction**) proves unconditionally the four-predicate exclusion `(F1)–(F4)` of all four named rival classes on $\mathcal{A}$, the $7$-way RH equivalence, the quantitative reflection-defect bound (**Corollary 8A.1**), finite-witness closure, and the scale-native prime, Möbius, and finite-table Báez-Duarte reductions (**Lemma D0**, **Proposition D1**, **Theorems D3-L, D3-0+, D3-M, D3-T** alongside **Theorems 1A, E(d)**). The global prime-side coupling bound establishing RH remains explicitly open in §7 item 6, §8.1, and [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md). Historical context on retired early-draft comparators lives in [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md).

## Reporting a Defect
File any objection, counterexample, or footing challenge in [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md). An objection need not be a pull request, need not be certain, and need not be polite about the work.

---

*Draft working release · `v7.3.74` · Last updated: `2026-12-06` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
