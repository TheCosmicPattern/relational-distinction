# For Reviewers — What Stands Alone, What Is Cited, What Is Companion

> **Draft Products for Whole Assessment (`v7.3.77`, updated `2026-12-14`):** [`README.md`](README.md) · [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) ([PDF](https://github.com/TheCosmicPattern/relational-distinction/releases/tag/v7.3.77)) · [`shipping_pack/`](shipping_pack/) (`7` standalone `.tex` papers) · [`lean/`](lean/README.md) (`147` zero-`sorry` Lean 4 theorems) · [`RESULTS.md`](RESULTS.md) (`python3 verify.py`) · [`ERRATA.md`](ERRATA.md)

## If You Have Ten Minutes

**Try to disprove a claim.** Three instruments have correlations $4/7,4/7,-4/7$. Which linear combination would have negative variance? [Check your answer](RESULTS.md#can-these-signals-share-one-recording). Try reversing an instrument, then correcting one reported sign. Why does only the second repair the data?

In [the prime calculation](RESULTS.md#which-zeros-survive-a-change-of-scale), a negative weighted sum of squares rules out a positive measure. A calculation with finitely many Euler factors tests a different matrix. Trace the implication in Theorem A(i). To challenge the fixed-order argument, repeat one scale in place of another. Run `python3 scripts/verify_obstruction_transfer_exact.py` and inspect T1.

## How the eight vignettes connect

The older subject guide and the [paper index](README.md#4-the-eight-areas-paper-lean-kernel--isolated-check) group the work differently. Match them by what a calculation permits you to conclude.

| Question to try | What makes the difference? | Where to check |
|---|---|---|
| Can three instruments share a recording? | Signs around a loop can contradict a common recording even when every smaller report works. | §6B, [G2–G4](scripts/verify_notes_exact.py) |
| Can one finite calculation settle RH? | One negative direction in the full moment matrix would suffice. A passing order leaves higher orders open. | §§5.1, 5.3, [Theorem R](RESULTS.md#what-is-open) |
| Can positive cells establish that global sign? | Each theta cell can stay positive while the relative contributions across cells vary. Keep the cross terms. | §5.2B, [prime lattice](scripts/verify_prime_lattice_flux_exact.py) |
| What does a cut in a chain omit? | Restoring a neighboring site changes the effective diagonal. Check the coupling term in the continued fraction. | §5.4, [chain identities](scripts/verify_chain_identities_exact.py) |
| What does a collision of zeros establish? | A certified fold locates a local change. The time range and the particular function limit the conclusion. | §5.5, [interval checks](scripts/verify_arb_certified.py) |
| Could cancellation erase the leading digit? | In the Honda calculation one term has strictly smaller valuation than all the others. | §4, [Lemma 2](scripts/honda_height_h_exact.py) |
| Can the same message conceal a changed placement? | In $s_a-s_b=(b-a)p$ the common message cancels. Recovering $p$ still depends on multiplication by $b-a$ in the given ring. | §6A, [carry example](scripts/worked_example.py) and Proposition 6A.1 |
| Does identifying a rule settle every trajectory? | Reconstructing the rule in Proposition 5C leaves the unbounded trajectory question open. | §6, [order and continuation](scripts/verify_collatz_duality_and_order_exact.py) |

For a proposed transfer, name the common quantity and an alteration that would invalidate the inference. Check the hypotheses of Theorems 2C and 2E when an intermediate observation is suppressed. The §2 distance formula requires an orthogonal involution. Each numerical example tests its own assumptions. [Results](RESULTS.md) separates proofs, conditional reductions and measurements.

Read **this repository at its current commit**, not a prior upload. The full flagship manuscript is [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md), accompanied by seven self-contained LaTeX companion papers in `shipping_pack/`:
- `obstruction_calculus_and_finite_witnesses.tex`
- `honda_valuation_and_fixed_tile_exclusion.tex`
- `theta_cell_flux_and_euler_mellin.tex`
- `stieltjes_jacobi_chain_identities.tex`
- `heat_plane_folds_and_column_tables.tex`
- `obstruction_persistence_and_gram_phase.tex`
- `collatz_continuation_duality_and_order.tex`

Computational claims are reproduced from the single entry point `python3 verify.py` (`python3 verify.py --full` adds Lean 4, Arb, Z3, and PARI/GP; `python3 verify.py --review` runs the extended high-precision review suite). The authoritative per-suite inventory, evidence taxonomy, and exact check counts live in [`RESULTS.md`](RESULTS.md); Appendix A of the manuscript gives the commands and tallies and points there. Cited external literature and historical context are cataloged in [`REFERENCES.md`](REFERENCES.md). Each tagged release ships a freshly compiled `RH_UNIFIED_MANUSCRIPT.pdf` matching that tag; check the PDF against the repository tag and run the verifiers from the matching source tree.

## What Is Reproducible from the Manuscript and This Repository Alone
- **Executable verification:** `verify.py` (core Python + stdlib exact audit + consistency/boundary gate), `verify_all.py --strict`, `verify.py --review`, and the independent toolchains in `lean/` and `scripts/` read no external files at run time.
- **Unconditional inline theorems (indexed result-by-result in [`RESULTS.md`](RESULTS.md)):**
  - *Operator calculus & packing spine (`§§2, 6A–6B, 8.1`):* **Theorems 2A–2G**, **Corollaries 2A.1, 2G.1**, and continuity laws `(2.4)–(2.5b)`; **Proposition 6A.1** & **Theorem 6A.2**; **Theorems 6–8, 6B.2–6B.4, 8B**, **Corollary 8.1**, & **Proposition 6B.1**; **Theorem 8A** & **Corollary 8A.1**.
  - *Analytic, $p$-adic, spectral, & heat realizations (`§§3–5.5, 6C`):* **Theorem 1′**, **Corollary 1.1**, & **Theorem F** (§3); **Lemma 2**, **Corollary 2.1**, **Proposition 3**, & **Proposition 4.1(1)–(2)** (§4); **Lemma A.0**, **Theorems 4, A, A+**, & **Corollaries A.1–A.3** (§5.1, extended to real primitive $\chi$ in §6C); **Theorem E** (§5.2); **Lemma D0**, **Proposition D1**, & **Theorems D3-L, D3-0+, D3-M, D3-T** (§5.2A); **Theorems P1, P2, P2+** & **Remark P2.1** (§5.2B); **Theorems T, C, R, N, N+** & **Corollary T.1** (§5.3); **Propositions 5.4.1, 5.4.6, 5.4.7** & **Theorems 5.4.2–5.4.5** (§5.4; `5.4.5(1)` unconditional, `5.4.5(2)` under `(P)`); **Theorems 5.5.1, 5.5.2** & **Propositions 5.5.3, 5.5.4** (§5.5).
  - *Discrete dynamics & conditional reductions (`§§4, 6`):* **Theorems 5, 5B** & **Propositions 5A, 5C** (§6, with zero-monotonicity all-map halving uniqueness in `Prop. 5A(d)`). **Theorem 1A** and **Proposition 4.1(3)** (§4) are explicit conditional reductions naming their window/minor hypotheses on their statement lines.

## Classical Inputs Cited
Every proved theorem in this repository uses classical mathematics only:
- the functional equation and Hadamard factorization of $\xi$;
- Euler–Maclaurin, Legendre, Lagrange inversion, Wilson, Cauchy interlacing, Hurwitz, and Pólya;
- **de Bruijn–Newman / Rodgers–Tao / Polymath / Platt–Trudgian** terminal-zero results (`arXiv:1801.05914`, `arXiv:1904.12438`, `arXiv:2004.09765`) for the heat-flow comparison beside Theorem 8A(c2).

Every cited work and non-imported historical reference is documented in [`REFERENCES.md`](REFERENCES.md). Primary-source files are not redistributed; see `sources/README.md`.

## Independence of the Analytic and Discrete Realizations
The RH reductions and $7$-way equivalence circuit of §§1–5 and §8.1 have **zero logical dependency** on §6's discrete Collatz dynamics: §6 and §6A are self-contained realizations of the same §2 operator calculus (`Theorems 5, 5B, 6A.2`, `Propositions 5A, 5C`), proved inline and verified independently by `scripts/verify_collatz_duality_and_order_exact.py` and `lean/ResidualObstruction/`.

## Three Common Review Questions — and Where Each Is Settled
1. *"Does the Honda valuation proof have to rule out cancellation between Lagrange–Bürmann terms?"* **Lemma 2** proves that $k = (m, 0, 0, \dots)$ attains strictly smaller $p$-adic valuation than every other summand (by base-$p$ digit-sum carry nonnegativity and $e_j - q_j e_1 = q_j - j > 0$ for $j \ge 2$), so the ultrametric triangle inequality fixes the valuation and leading digit with zero cancellation ambiguity; `scripts/honda_height_h_exact.py` and `lean/ResidualObstruction/` verify the carry deficit directly.
2. *"Why doesn't the two's-complement mirror $x \mapsto -1 - x$ force any Collatz argument to apply equally to $3x - 1$'s positive cycles?"* Because clean parity-preserving conjugacy between $3x + 1$ and $3x - 1$ is sign reversal $S(x) = -x$, whereas bitwise two's-complement $V(x) = -1 - x = S(x) - 1$ reverses every single-residue parity word and deposits a uniform nonzero $2$-adic carry defect of $-2$ (lowest bit $\lambda(\mathbf{1}) = 1$) at every odd step $(x, 2x+1)$ (**Theorem 6A.2(2)**), breaking the mirror at $n = 0$.
3. *"What is proved unconditionally vs. what remains open for RH?"* The five-stage certificate in §8.1 (**Compatibility $\to$ Detection $\to$ Transfer $\to$ Closure $\to$ Reconstruction**) establishes unconditionally the four-nature exclusion `(F1)–(F4)` of all four named rival classes on $\mathcal{A}$, the $7$-way RH equivalence, the quantitative reflection-defect bound (**Corollary 8A.1**), finite-witness detection, and the scale-native prime, Möbius, and finite-table Báez-Duarte equivalences (**Lemma D0**, **Proposition D1**, **Theorems D3-L, D3-0+, D3-M, D3-T**). Deciding State `(1, 0)` ($\mathfrak{D}(\zeta) = 0$) on $\zeta$'s fibre $S = \mathbf{q}^{-1}(\mathbf{1})$ remains explicitly open in §7 item 6 and [`RESULTS.md`](RESULTS.md).

## Reporting a Defect
File any objection, counterexample, or footing challenge in [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md). An objection need not be a pull request, need not be certain, and need not be polite about the work.

---

*Draft working release · `v7.3.77` · Last updated: `2026-12-14` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
