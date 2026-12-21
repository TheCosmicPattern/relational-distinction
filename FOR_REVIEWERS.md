# For Reviewers — What Stands Alone, What Is Cited, What Is Companion

**Current sources** · [Seven papers](shipping_pack/) · [Monograph](RH_UNIFIED_MANUSCRIPT.md) · [Checks](RESULTS.md) · [Lean proofs](lean/README.md) · [Errata](ERRATA.md) · [Workshop Atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves)

For PDFs, choose the [paper build](https://github.com/TheCosmicPattern/relational-distinction/actions/workflows/release-pdfs.yml) with the same commit as the text you are checking. Download the artifact while signed in. [Tagged editions](https://github.com/TheCosmicPattern/relational-distinction/releases) preserve earlier text.

## If You Have Ten Minutes

**Try to disprove a claim.** Three instruments have correlations $4/7,4/7,-4/7$. Which linear combination would have negative variance? [Check your answer](RESULTS.md#can-these-signals-share-one-recording). Try reversing an instrument, then correcting one reported sign. Why does only the second repair the data?

The contradiction depends on which matrix produced the negative value. You can test that qualification in [the prime calculation](RESULTS.md#which-zeros-survive-a-change-of-scale). There a negative weighted sum of squares rules out a positive measure for the matrix under test. Keeping finitely many Euler factors changes that matrix. Trace the implication in Theorem A(i), then repeat one scale in place of another. Run `python3 scripts/verify_obstruction_transfer_exact.py` and inspect T1.

## How the eight vignettes connect

**Which observations have to hold together for the conclusion to follow?** In the [theta calculation](shipping_pack/theta_cell_flux_and_euler_mellin.tex), any two of three measured amplitudes fit exactly. Fitting all three at their smallest admissible tolerance forces heat time zero. For each experiment below, the first column names what you can vary and the second states what you can conclude. Each paper supplies its own assumptions and proof.

| Try this change | What it settles | Further check |
|---|---|---|
| [Reverse one sign around a square](shipping_pack/obstruction_persistence_and_gram_phase.tex) with edge magnitudes $3/5$ and zero diagonally opposite correlations. | Every proper submatrix keeps its eigenvalues. The full determinant changes from $-11/25$ to $49/625$ and a common recording becomes possible. | §6B · [G3](scripts/verify_notes_exact.py) |
| [Include the Euler factor at 2](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) in a test that fails at order seven. | The first failure moves to sixteen. In the **full** matrix even exact zero cost for a nonzero polynomial would contradict RH. | §§5.1, 5.3 · [transfer](scripts/verify_obstruction_transfer_exact.py) |
| [Vary the heat time](shipping_pack/theta_cell_flux_and_euler_mellin.tex) while retaining every normalized cell share. | All shares agree. Two amplitudes at different nonnegative positions distinguish times on a common scale. Independent gains lose that comparison. | §5.2B · [PF6](scripts/verify_prime_lattice_flux_exact.py) |
| [Remove the middle site](shipping_pack/stieltjes_jacobi_chain_identities.tex) of a three-site chain. | Both fragments read zero. With the site restored, one eigenvalue exceeds 1 exactly when the squared bonds sum to more than 1. | §5.4 · [cut calculation](scripts/verify_chain_identities_exact.py) |
| [Move a third zero](shipping_pack/heat_plane_folds_and_column_tables.tex) to either side of a double zero. | The squared half-gap opens at rate 2. In the cubic example its second derivative is $-8/d^2$. This distinguishes distances to the third zero and permits either sign of $d$. | §5.5 · [gap evolution](scripts/heat_plane.py) · [interval check for the ten measured folds](scripts/verify_arb_certified.py) |
| [Keep both terms carry-free](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) at prime and height two, index 16. | One has ten factors of two, the other thirteen. After removing ten, three low bits survive and the fourth changes. | §4 · [valuation](scripts/honda_height_h_exact.py) |
| [Change the representatives](shipping_pack/obstruction_calculus_and_finite_witnesses.tex) used in addition. | The carry in $47+38$ depends on the representatives. No choice removes every carry. In §6A cancelling a common message still leaves the separate question of which placements agree. | §§2, 6A · [addition](scripts/worked_example.py) |
| [Replace 3 by 19](shipping_pack/collatz_continuation_duality_and_order.tex) in the fourth run. | Both runs follow odd, odd, even, even. Only 3 reaches the common arrival 2. Identifying a rule still leaves global convergence open. | §6 · [order and continuation](scripts/verify_collatz_duality_and_order_exact.py) |

**When measurements have errors, identify which errors can vary together.** In the [four-signal calculation](RESULTS.md#can-these-signals-share-one-recording), a shared calibration can exclude every dimension. In the [moment calculation](RESULTS.md#which-zeros-survive-a-change-of-scale), entries derived from the same measurement must agree. Treating them as independent changes the question in both examples.

**Further reading.** For loss of an intermediate observation see Theorems 2C and 2E. The distance formula in §2 assumes an orthogonal involution. For a separate example of the importance of a hypothesis, try [six shifts with six trained appearances](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/RESEARCH.md#when-does-a-zero-settle-the-question). Which property of the summands prevents a zero total from hiding an uncovered shift?

## Reproducing a result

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
[Open a GitHub issue](https://github.com/TheCosmicPattern/relational-distinction/issues/new) with the passage and what led you to question it. An input, a calculation or a missing hypothesis is enough to start. The [reporting guide](OUTSIDE_REPORTS.md) explains how objections are recorded.

---

*Draft working release · `v7.3.77` · Last updated: `2026-12-14` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
