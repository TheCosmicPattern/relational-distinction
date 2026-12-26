# Relational Distinction — Mathematics of Admissible Relations

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [Scene Atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-can-i-check-a-claim) › **`relational-distinction`** (Research Monograph & Lean 4 Kernel) · [Results Ledger](RESULTS.md) · [Reviewer Guide](FOR_REVIEWERS.md) · [Lean 4](lean/README.md) · [Interactive Reader](https://thecosmicpattern.github.io/relational-distinction/)

**Quantifiable relational discernment of qualitative nature:** use measurable effects to discern how participants may relate, then let the attained rules participate in further relating. An offset can diminish the alternatives a reading leaves open. It can also change the operation that produces them. The relation includes what takes place before and after that displacement. A scene includes the participants, times, readings and transformations of its incidents; the same reading need not have the same meaning in different scenes.

**What happens when a rule becomes a participant?** The carry in `47 + 38` belongs to an addition. Use the result again, and where the carry disappears depends on which occurrence the next calculation uses. [Change one representative, both copies, or the whole operation](NOTATION.md#where-a-carry-cancels). [Apply that question to the premises of a proof](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/RESEARCH.md#when-the-rule-is-also-an-attained-result).

**Every pair of measurements can be consistent (`7/16 > 0`) while their joint system is impossible (`det = −49/32`), and even [strict positivity along the whole real axis](RH_UNIFIED_MANUSCRIPT.md#L1349-L1352) can conceal infinitely many nonreal zeros in an even entire function.** Across eight mathematical domains, this monograph turns joint incompatibilities, coordinate changes, evaluation-order bugs, and spectral obstructions into **190 zero-`sorry` Lean 4 theorems (bare `Init`, zero Mathlib)**, **7 standalone LaTeX papers**, **22 Arb ball-arithmetic enclosures**, **21 Z3 SMT proofs**, **8 PARI/GP checks**, and stdlib-only exact verifiers. Two partial solvers that each leave at most a tenth of their input leave at most a hundredth together when their residual operators compose.

The [four calculations below](#3-three-guiding-rules-four-small-calculations--theorem-2a) expose the joint obstruction and stability margin; [`RESULTS.md`](RESULTS.md) connects the laws to their proofs and executable checks. Every theorem carries its standing (`unconditional`, `conditional`, or `measured`) directly on its statement line. The global Riemann native-fibre decision and universal Collatz termination remain explicit open obligations in [`RESULTS.md`](RESULTS.md#what-is-open): **a proved transport law or detector retains its force without being mistaken for a proof that its obstruction never occurs.**

**What if the description itself moves?** [Changing-carrier consequences across the workshop](RESULTS.md#cross-repository-return-when-the-carrier-itself-moves) connect the monograph's retained relations to exact fluid trajectory estimates, including the original-data signed weighted return. The actual evolution is not inferred from invertibility. A complementary relation emerges without changing the flow: [exact shear energy Gram rank](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md#let-the-energy-readings-discern-how-many-shells-are-occupied) can discern the occupied-shell count without an assumed bound, while [unread Gram contacts](https://github.com/TheCosmicPattern/yang-mills/blob/main/SCENE.md#when-the-omitted-contacts-are-unread-rather-than-zero) permit completions that a prescribed zero excludes.

> **Draft Research Release `v7.3.77` · Apache-2.0:** [**Interactive Reader**](https://thecosmicpattern.github.io/relational-distinction/) · [**Compiled Monograph PDF (`v7.3.77`)**](https://github.com/TheCosmicPattern/relational-distinction/releases/tag/v7.3.77) · [**Result Ledger (`RESULTS.md`)**](RESULTS.md) · [**Reviewer Guide (`FOR_REVIEWERS.md`)**](FOR_REVIEWERS.md) · [**Lean 4 Kernel (`lean/`)**](lean/README.md) · [**7 Standalone Papers (`shipping_pack/`)**](shipping_pack/) · `python3 verify.py` (`--full` adds Lean 4, Arb `22/22`, Z3 `21/21`, PARI/GP `8/8`)

---

## Outstanding Findings — Eight Areas, Seven Papers & Lean 4 Kernel

Each area appears **once** below with its headline theorem, standing, standalone LaTeX extract, Lean 4 module, and exact verifier (full theorem-by-theorem index in [`RESULTS.md`](RESULTS.md)):

| Area / Field | Headline Theorem & Core Unconditional Results | Standalone Paper, Lean 4 & Verifier |
| :--- | :--- | :--- |
| **1. Residual Homotopy, Three-NOTs & Hilbert Duality** *(Algebra, Topology, Formal Methods)* | **Sharp joint Hilbert displacement duality `(2.7d)` & four-law calculus (`Theorems 2A–2G`, `Cor. 2G.1`):** constraining $r$ across the full annihilator scene yields exact equality $C(P) = \sup_{h \in W^\perp}\lvert\langle f,h\rangle\rvert^2/\lVert(I-P)h\rVert^2$ and Pythagorean conservation across nested scopes; two partial solvers that each leave at most a tenth of their input leave at most a hundredth together when their residual operators compose. Also covers fiber packing, Mac Lane $2$-cocycle, strict $2$-category $\mathbf{Ho}(\mathsf{Ret})$, cumulative observability (`Thm 2C(4)`), Dalzell $\pi$-dissolution ($\eta = \frac{22}{7} - \pi$), transitive operator transport ($G, B, \det, \mathrm{adj}, \mathrm{tr}$), three-NOT separation, $`\mathcal{S}_V(r) = \lVert P_- r\rVert^2`$, Koszul torsion–inertia (`Thm 8B`), and $V_4$ syzygies (`Thm 8A`, `Cor. 8A.1`). | [`obstruction_calculus_and_finite_witnesses.tex`](shipping_pack/obstruction_calculus_and_finite_witnesses.tex) · `§2, §8.1` · [`ObstructionCalculus.lean`](lean/ResidualObstruction/ObstructionCalculus.lean) · `scripts/verify_obstruction_calculus_exact.py` (`136/136`) |
| **2. Riemann Zeta, Prime Tiles & 7-Way RH Circuit** *(Analytic Number Theory)* | **Every finite prime truncation eventually fails Hankel positivity (`Thms 4, A, A+`, `Cor. A.3`, `92/91` Arb-enclosed):** zero primes fail at order `7`, adding `p = 2` passes `7` and fails later; four structural faces `(F1)–(F4)` exclude all named rival classes, and zero-`gcd` divisor-poset resolvents (`Thm E`) plus zero-`log` / pure-integer Mertens & Báez-Duarte head-cost criteria (`Lemma D0`, `Thms D3-L–D3-T`) form an **unconditional 7-way RH equivalence circuit** (global native-fibre decision isolated in [`RESULTS.md`](RESULTS.md)). | [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) · `§§1, 3, 5.1–5.3` · [`EulerCocycle.lean`](lean/ResidualObstruction/EulerCocycle.lean) · `scripts/verify_prime_lattice_flux_exact.py` (`28/28`) · `scripts/verify_arb_certified.py` (`22/22`) |
| **3. $p$-Adic Honda Formal Groups & CM Lattices** *(Arithmetic Geometry)* | **Exact $p$-adic valuation at arbitrary height $h \ge 1$ (`Lemma 2`):** $`v_p(c_{1+mq}) = m\frac{p^h - p}{p - 1}`$ with leading digit $(-1)^{m(h+1)}$, explaining in one closed formula why height $h = 1$ stalls while every $h \ge 2$ unlocks linear derivative gain, plus CM top-slope bound (`Prop. 4.1`; extended to live elliptic-curve descent in [`bsd`](https://github.com/TheCosmicPattern/bsd)). | [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) · `§4` · `scripts/honda_height_h_exact.py` · `scripts/verify_pari_arithmetic.gp` (`8/8`) |
| **4. Theta-Cell Flux & Radix Euler–Mellin** *(Special Functions & Modular Forms)* | **All-order theta-cell alternant with exact limit $`Q_\infty(X) = e^{-\pi^2/(4X)}`$,** local Euler factors from radix-cycle permutations, oriented phase-index $`\Gamma_{\mathbb{R}}(s)`$ lift, cycle Laplacian $`\det'(H_L) = L^2`$, and single-cell positivity scope guard (`Thms P1, P2, P2+`, `Remark P2.1`). | [`theta_cell_flux_and_euler_mellin.tex`](shipping_pack/theta_cell_flux_and_euler_mellin.tex) · `§5.2B` · [`NonsymmetricPrimeFlux.lean`](lean/ResidualObstruction/NonsymmetricPrimeFlux.lean) · `scripts/verify_prime_lattice_flux_exact.py` |
| **5. Stieltjes–Jacobi Chains & Spectral Detectors** *(Orthogonal Polynomials)* | **Constructive halting witnesses for any off-line zero (`Thms T, C, R, N, N+`, `5.4.5`):** bond-flux identities, Sturm count, parity-tower step, site-cut self-energy, prefix/tail Wronskian continued-fraction criteria (`Prop. 5.4.6`), and exact negative-inertia saturation. | [`stieltjes_jacobi_chain_identities.tex`](shipping_pack/stieltjes_jacobi_chain_identities.tex) · `§5.3–§5.4` · [`PositiveTransfer.lean`](lean/ResidualObstruction/PositiveTransfer.lean) · `scripts/verify_chain_identities_exact.py` · `scripts/verify_obstruction_transfer_exact.py` |
| **6. Heat-Plane Zero Folds & Moving Carriers** *(Complex Dynamics & Rigorous Numerics)* | **Universal backward-heat collision rate `2` & Krawczyk interval boxes enclosing all ten primary folds below height `101` (`Thms 5.5.1, 5.5.2`):** $m$-fold Hermite unfolding raises negative inertia by $\lfloor m/2\rfloor$; [changing-carrier returns](RESULTS.md#cross-repository-return-when-the-carrier-itself-moves) extend the same machinery to [fluid shear Gram rank](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md#let-the-energy-readings-discern-how-many-shells-are-occupied) and [unread gauge contacts](https://github.com/TheCosmicPattern/yang-mills/blob/main/SCENE.md#when-the-omitted-contacts-are-unread-rather-than-zero). | [`heat_plane_folds_and_column_tables.tex`](shipping_pack/heat_plane_folds_and_column_tables.tex) · `§5.5` · `scripts/heat_plane.py` · `scripts/verify_arb_certified.py` |
| **7. Collatz Continuation, Base-2 Lock & Virtual-Lens Collapse** *(Discrete Dynamics)* | **Unrestricted all-base ($b \ge 2$) pure-order uniqueness (`Prop. 5A`):** downward inversions uniquely select $T_b$ among all maps $F(bk) = k$ with zero affine assumptions; prismatic exclusivity locks $(b, a, q) = (2, 3, 1)$; two's-complement deposits a uniform `-2` carry defect (`Thm 6A.2`); all-scope descent off cycles (`Thms 5, 5B`), $4$-branch inward coalescence (`Thm 2E`, `Prop. 5C(4)`), and cone-free collapse (`Prop. 5C`, equating $`\mathcal{M}^\circ(T_{3,1}) = \varnothing`$ to $`[y] \sqsubseteq [R(y)]`$ / $`b_{6k+4} \le 0`$ / odd-even $(u, 3u+1)$ collapse; universal termination isolated in `§6` and [`collatz`](https://github.com/TheCosmicPattern/collatz)). | [`collatz_continuation_duality_and_order.tex`](shipping_pack/collatz_continuation_duality_and_order.tex) · `§6` · [`CollatzOrder.lean`](lean/ResidualObstruction/CollatzOrder.lean) · `scripts/verify_collatz_duality_and_order_exact.py` (`31/31`) |
| **8. Loop Holonomy & Joint Constraints** *(Operator Theory & Coding Theory)* | **Sharp $n$-reader loop phase threshold $r \le \frac{1}{2}$ (`Thms 6–8`):** every pairwise minor stays positive up to $r < 1$ while joint positivity collapses above $r = \frac{1}{2}$ (`7/16` vs. `−49/32`), with persistence trichotomy, base-free offset-pinned syndromes (`Prop. 6A.1`), rank-free horizon chart $`H_\infty`$, nonlinear $`E_{\min}`$ (`42` Fano defects), nonsymmetric $\mathbb{Z}/7$ cross-incidence $`BB^\top = 4I + 11J`$ (shared with [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens)), and Mod-24 intertwiner (`Thm 6A.2`). | [Which distinctions survive identification?](RH_UNIFIED_MANUSCRIPT.md#which-distinctions-survive-identification) · [`obstruction_persistence_and_gram_phase.tex`](shipping_pack/obstruction_persistence_and_gram_phase.tex) · `§6A–§6B` · `scripts/verify_notes_exact.py` (`62/62`) · `verify_all.py` (`B14`) |

---

## 1. The Idea on One Example (Under a Second)

Take the integer `47` and read only its last digit:

1. **A reading and what it leaves out.** The reading shows `7` and leaves out `40`. Retaining the latter makes reconstruction exact: `7 + 40 = 47`. The reading alone does not distinguish 47 from 57.
2. **The left-out part obeys a rule.** Add `47 + 38`. The digits `7` and `8` give `5`. The left-out parts, `40` and `30`, sum to `70`, yet `85` leaves out `80`. The missing `10` is the **carry**. Keep it and the sum is exact; drop it and `47 + 38` reads `75`.
3. **Changing the description moves it, exactly, and cannot erase it.** Write digits as `-5 … 4` instead of `0 … 9`. Now `7 + 8` no longer carries, while `1 + 4` does. Total the carries of `1 + 0, …, 1 + 9` in any digit system and the result is always `10` more than a multiple of `100`, never zero. Carrying belongs to the integers and their last digit, not to how the digit is written.
4. **A reading of zero deletes nothing.** `30` reads `0`. All of `30` is still there in what the reading left out, and the tens digit shows it as `3`.
5. **Two readings together know more than either.** Read `0 … 11` by remainder mod `4` and mod `6`. Each reading takes all of its values, and the pair tells the twelve numbers apart. Yet of `24` possible pairs only `12` occur, because both remainders share parity. That constraint lives in neither reading alone; it lives in their joint scene.

```bash
python3 scripts/worked_example.py    # runs all five steps, plus a sixth, computed and asserted
```

The carry illustrates the section-change law in §2. Zeta continuation also uses the fractional part. Its identity and the conclusions available from a zero or a finite prime selection have their own proofs in Theorems 2C and A.

There is no one formula for what composition does. In Theorem 2G the Gram matrix pulls back, adjugates multiply in reverse order, determinants multiply, and the trace permits cyclic rearrangement. The tenth-times-tenth estimate applies when the residual operators themselves compose. [Find each statement and its check in the results ledger](RESULTS.md).

The introductory example uses three recurring terms; their mathematical definitions and scope are in **[`NOTATION.md`](NOTATION.md)**:
- A **reading** is a partial projection or shadow (a quotient map $q$, coordinate view, or test).
- In an additive sectioned scene a **residual** is what the selected representative leaves out ($r = x - s(q(x))$). Other scenes require their own retained relation.
- A **scene** is the whole together with all its coupled readings, including the descriptive frame chosen.

---

## Empowering the Remainder: One Functional Across Eight Scenes

Read flat — stripped of its surrounding scene, or collapsing containment-NOT, distinction-NOT, and relation-NOT into one undifferentiated "not" — a remainder looks like discarded error or a symmetric mirror wall. **Empowered with its scene** under an orthogonal involution $V$ ($V^2 = I$, $`P_\pm := \tfrac12(I \pm V)`$), the remainder splits total energy cleanly into kept packing and lost residual (`Theorems 2A–2G`, `Corollary 2G.1`):

```math
\lVert r\rVert^2 \;=\; \lVert P_+ r\rVert^2 + \lVert P_- r\rVert^2 \;=\; \mathrm{KEPT}(r) + \mathrm{LOST}(r), \qquad \mathcal{S}_V(r) \;:=\; \mathrm{dist}(r, \mathrm{Packing})^2 \;=\; \lVert P_- r\rVert^2 \;\ge\; 0.
```

For an orthogonal involution this measures the cost of imposing its symmetry. Other questions require other tests. A negative variance can rule out three reported correlations. A vanishing digit difference can leave a carry undecided. [Try the eight examples and follow each to its own proof](FOR_REVIEWERS.md#how-the-eight-vignettes-connect).
For zeta's reciprocal zero reading the specific reflection cost is zero exactly on the RH condition (Corollary 8A.1); that does not establish that the cost vanishes. In Collatz, exact parity-word and carry comparisons distinguish ordinary negation from bitwise NOT, while universal termination is a different obligation. Codes, formal groups and loop thresholds have their own proofs; the projection norm is not a compulsory model for them. The [eight-area map](#outstanding-findings--eight-areas-seven-papers--lean-4-kernel) locates those results, and [RESULTS.md](RESULTS.md) gives their statements and evidence.

Comparing the full scene with early masking can expose coalescence defects (Theorem 2E). Exclusion of the named alternative dynamics or zeta models is not evaluation of the remaining native scene. Those two open questions are stated directly in the [results and standing](RESULTS.md#what-is-open).

### What does it cost to go back?

The [shared auxiliary reading after Theorem 2C(4)](RH_UNIFIED_MANUSCRIPT.md) gives the exact alphabet size for recovering either of two readings from the other with one common message. Count distinct neighbors for label recovery and parallel occurrences for source recovery. In the [Boolean gate example](https://github.com/TheCosmicPattern/p-vs-np), the costs are one and three bits respectively. In [Rubicon](https://github.com/TheCosmicPattern/Rubicon), moving the bit positions before comparing syndromes changes the support graph itself.

---

## 2. Proper Hubs Inside This Repository

| If you are… | Open this hub directly |
| :--- | :--- |
| **Checking every proved theorem, standing label, & what stays open** | **[`RESULTS.md`](RESULTS.md)** *(single-source ledger + per-claim commands)* |
| **Reviewing proofs in ten minutes** (two wards, 3 common review questions) | **[`FOR_REVIEWERS.md`](FOR_REVIEWERS.md)** |
| **Reading the full monograph or a focused 5–12 page paper** | **[Compiled PDF (`v7.3.77`)](https://github.com/TheCosmicPattern/relational-distinction/releases/tag/v7.3.77)** · **[`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md)** · **[`shipping_pack/`](shipping_pack/)** (`7` `.tex` extracts) |
| **Checking machine-verified Lean 4 proofs** (`190` theorems, zero `sorry`, zero Mathlib; [`CROSS_KERNEL_MAP.md`](lean/CROSS_KERNEL_MAP.md) covers `16/16` repos) | **[`lean/README.md`](lean/README.md)** *(Proposition Ledger)* · **[`lean/Main.lean`](lean/Main.lean)** · **[`lean/ResidualObstruction/`](lean/ResidualObstruction/)** |
| **Looking up symbols, files, literature, or defect records** | **[`NOTATION.md`](NOTATION.md)** · **[`MAP.md`](MAP.md)** · **[`REFERENCES.md`](REFERENCES.md)** · **[`ERRATA.md`](ERRATA.md)** |
| **Filing a counterexample or objection** | **[`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md)** · **[`CONTRIBUTING.md`](CONTRIBUTING.md)** · **[`AI_USE.md`](AI_USE.md)** |

---

## 3. Three Guiding Rules, Four Small Calculations, & Theorem 2A

Three continuity rules hold across every transition (`§2`):
1. **Never throw the dropped part away (*residual continuity*, `(2.4)`):** changing coordinates shifts the residual by an exact coboundary so the remainder of one step feeds the next.
2. **Keep the whole context together (*scene continuity*, `(2.5)`):** adding a reading only sharpens what is ruled out; crossing into another setting requires an explicit bridge preserving incompatibilities.
3. **Never mistake a chosen ruler for the object (*base continuity*, `(2.5b)`):** pair two coupled actions on one object and their shared background cancels identically, isolating their **relational distinction**.

Four two-line calculations force the four-law shape of **Theorem 2A**:

**1. Cancellation without disappearance (Genesis):**

```math
(b - a) + (c - b) \;=\; c - a, \qquad \Delta_u \Delta_v F(x) \;=\; F(x + u + v) - F(x + u) - F(x + v) + F(x).
```

Three points carry two independent steps: $b$ cancels from the sum without leaving the geometry, while two commuting shifts produce the four-corner contrast.

**2. Pairwise valid, globally impossible (Collective conflict):**

```math
G \;=\; \begin{pmatrix} 1 & -3/4 & -3/4 \\ -3/4 & 1 & -3/4 \\ -3/4 & -3/4 & 1 \end{pmatrix}
```

Every $1 \times 1$ principal minor ($1$) and $2 \times 2$ principal minor ($\frac{7}{16}$) is positive, yet $\det G = -\frac{49}{32} < 0$ (eigenvalues $\frac{7}{4}, \frac{7}{4}, -\frac{1}{2}$). Nothing fails between any two coordinates; the conflict lives strictly in their joint scene (`§6B`).

**3. Exactness is not enough (The stability margin):**

```math
M_\varepsilon \;=\; \begin{pmatrix} 1 & 1 + \varepsilon \\ 1 + \varepsilon & 1 \end{pmatrix}
```

has eigenvalues $2 + \varepsilon$ and $-\varepsilon$. Any $\varepsilon > 0$ crosses positivity, so exact identities must carry explicit stability margins (`Corollary A.3`) and tail bounds (`Theorem D3-T`).

**4. Turning the action back onto the test (Eversion):**

```math
(GF)^{\ast} Q (GF) \;=\; F^{\ast}(G^{\ast} Q G)F.
```

Fold the action backward onto the measurement form $Q$ itself, converting hidden spectral locations into finite-order matrix witnesses and direct arithmetic bounds (`Theorem T`, `Theorem D3-T(7)`).

In `§2`, those four anchors become **Theorem 2A**:

**Law 1 (Packing & Composition):** On arbitrary sets — with no linearity assumed — joint readings $`\mathbf{q} = (q_1, \dots, q_n): X \to \prod_i S_i`$ track shared shadows ($`E_{\mathbf{q}} = \bigcap_i E_{q_i}`$) and omitted targets ($`O_{\mathbf{q}} = \prod_i S_i \setminus \mathbf{q}(X)`$). Under composition $X \xrightarrow{f} Y \xrightarrow{g} Z$, omitted targets split disjointly:

```math
Z \setminus (gf)(X) \;=\; \bigl(Z \setminus g(Y)\bigr) \;\sqcup\; \bigl(g(Y) \setminus g(f(X))\bigr),
```

recovering linear $\ker$, $\mathrm{coker}$, and the 6-term exact sequence as a special case.

**Law 2 (Rectangular Comparison):** Mismatches around composed squares obey $`\delta_{GF} = \delta_G F + G'\delta_F + \mathcal{K}_{G'}(F'S, \delta_F)`$ (graded $\delta^2 = 0$), giving section-change conjugation $`\mathcal{T}'_f = U(h_Y)\mathcal{T}_f U(h_X)^{-1}`$ in one line.

**Law 3 (Dynamic-Base Splitting):** Commuting finite-order symmetries of bases $`\mathbf{d} = (d_1, \dots, d_k)`$ (invertible in the coefficient ring, or passing to a nilpotent augmentation filtration when $p \mid d_j$) split objects into orthogonal channels with exact convolution $`P_\eta(xy) = \sum_{\chi\psi=\eta} x_\chi y_\psi`$.

**Law 4 (Eversion, Sharp Joint Displacement, & Elimination):** Compositional Schur elimination $`S_y(S_x(M)) = S_{x,y}(M)`$ and the **sharp joint Hilbert displacement equality** `(2.7d)`:

```math
C(P) \;:=\; \inf\bigl\{\lVert f - v\rVert_{\mathcal{H}}^2 : v \in W,\ P(f - v) = 0\bigr\} \;=\; \sup_{h \in W^\perp} \frac{\lvert\langle f, h\rangle\rvert^2}{\lVert(I - P)h\rVert_{\mathcal{H}}^2}.
```

Holding the entire annihilator scene together yields exact equality, a computable Gram/Schur certificate $`C(P) \ge b^{\ast} G^\dagger b`$, and exact Pythagorean conservation $`C(P_j) - C(P_i) = \lVert e_j - e_i\rVert_{\mathcal{H}}^2`$ across nested scopes.

---

## 4. Flagship Vignette: How the Pieces Fit on the Riemann Zeta Function

**A negative result at order seven. Has RH fallen?** The matrix made with no prime factors fails at order seven. Include the Euler factor at 2 and that same order passes. Every fixed finite selection eventually fails. RH asks whether the full matrix passes at **every** order. [See why the distinction matters, and which zeros survive restoring the omitted factors](RESULTS.md#which-zeros-survive-a-change-of-scale).

**Which information was missing?** A [chain cut at its middle](shipping_pack/stieltjes_jacobi_chain_identities.tex) leaves two zeros even when the original chain has an eigenvalue above one. The full spectrum still leaves the bond strengths uncertain. In the [heat integral](shipping_pack/theta_cell_flux_and_euler_mellin.tex), knowing every local share leaves the time uncertain. A common amplitude scale at two positions recovers it. A [meeting of zeros](shipping_pack/heat_plane_folds_and_column_tables.tex) then poses a different question. Its opening rate is fixed, but the surrounding zeros enter its curvature. [Try all eight comparisons](FOR_REVIEWERS.md#how-the-eight-vignettes-connect).

There is a separate identification problem. Which properties exclude the following named alternatives to $\zeta$?

- **(F1) Multiplicative factorization (Euler product)** excludes non-Euler combinations ($`f_{\mathrm{DH}}, F_5, \Xi_\lambda`$);
- **(F2) All-primes completeness** excludes every finite prime truncation ($M_S$);
- **(F3) Reflection symmetry & forward heat parameter ($\tau \ge 0$)** excludes backward heat deformations ($`F_{\tau < 0}`$);
- **(F4) Local Ramanujan size ceiling ($\lvert\alpha_p\rvert \le 1$)** excludes shifted copies ($`D_\delta(s) = \zeta(s-\delta)\zeta(s+\delta)`$).

Keeping **Compatibility $\ne$ Positivity**, **Detection $\ne$ Exclusion**, and **Excluding named rivals $\ne$ Excluding every obstruction** strictly apart (`§§1, 3–5, 8.1`):

| Layer | Role & Standing | Key Criteria |
| :--- | :--- | :--- |
| **Global Fibre Evaluation** (`§7 item 6`) | **Open** — deciding State `(1, 0)` ($\mathfrak{D}(\zeta) = 0$) on $\zeta$'s native fibre (each rung below is proved equivalent to RH; start-free Collatz trajectory exhaustion in `§6` is likewise isolated) | **Rung 0–1 (`D3-L`):** $A(\log x) < 4\sqrt x$, pure-rational $`\mathcal{A}_\epsilon(Y)^k \le Y`$, pure-integer $`K_\epsilon(Y)^k \le Y^{4k+1}`$ / $`S_\epsilon(m,k)`$ · **Rung 2A–2B (`D3-0+, D3-M`):** $`\mathcal{O}_{\mathrm{in}}(U) \le \mathcal{O}_{\mathrm{out}}(U)`$, $`\mathcal{E}_\mu(Y)^k \le Y`$ · **Rung 2C (`D3-T`):** $`j_{m,m^3} \to 0`$, $\tau_m \to 0$, $`\sup_N C_N < \infty`$, $`\sum \theta_j = \infty`$ |
| **Compatibility & $7$-Way Circuit** (`§8.1`) | **Unconditional** — `(F1)–(F4)` exclude all 4 rival classes; exact equivalence across all 7 faces | $`\mathrm{RH}`$ ⇔ $`\forall N, A_Z^{(N)} \succeq 0`$ ⇔ $`\beta_n^2 > 0`$ ⇔ $`\lim N_{\mathrm{jump}}(S) = \infty`$ ⇔ $`[S_f(L_i - L_j)] \succeq 0`$ ⇔ Rungs 0–2C ⇔ $`\Lambda \le 0`$ |
| **Detector & Transport** (`§§5.1–5.3`) | **Unconditional** — every off-line zero forces a finite, halting witness and quantitative blowup | $\lnot\mathrm{RH} \implies$ finite witness $P_M$ (`Thm C`), $`\sup_N n_-(A_Z^{(N)}) > 0`$ (`Thms N, N+`), $\mathfrak{D} > 0$ (`Cor. 8A.1`), $C_N$ blowup (rate $`\ge 2\beta_{\ast} - 1`$), halting tile witness (`Thm T, Cor. A.2`) |

---

## 5. Independent Verification & Quick Start

All pure-Python suites run with **zero third-party packages** on Python `3.9+` ([`requirements.txt`](requirements.txt) pins `mpmath==1.3.0` for high-precision checks). Every verifier pairs identities with failing twins, refuses `python3 -O`, and never substitutes a finite sample for an infinite proof.

```bash
python3 verify.py          # core Python suites + exact audit + consistency & boundary gates
python3 verify.py --full   # also runs Lean 4, Arb, Z3, and PARI/GP when installed
```

| Toolchain / Suite | Verified Count | What It Checks |
| :--- | :--- | :--- |
| **Lean 4** (`leanprover/lean4:v4.36.0`, zero Mathlib) | **`190` zero-`sorry` theorems** | Formal kernel for Theorems 2A–2G, Cor. 2G.1, Prop. 4.1, 6A.2, 8B, E(d)(1), 8A, E, T, 5, Props. 5A, 5C, 8 + unified cross-repo `SceneClosureCommon.lean` & `JointReciprocity.lean` (`two_scene_eversion_armature`, `precipitated_offset_differential_spine`) (`lean/`) |
| **Stdlib Python exact verifiers** | **every suite in `EXACT`, each with `-O` guard** | Exact integer / `Fraction` checks with failing twins (`136/136` OC, `28/28` PF+ND, `31/31` Collatz, `5/5` RA; `python3 verify.py --exact`) |
| **Arb ball arithmetic** (`python-flint>=0.6.0`) | **`22/22` certified enclosures** | Interval-certified tile cavitation (`92/91`), Krawczyk heat-plane folds, $\Xi_\lambda$ enclosures (`scripts/verify_arb_certified.py`) |
| **Z3 SMT adversarial referee** (`z3-solver`) | **`21/21` `unsat`/`sat` checks** | Universal algebraic identities and countermodel separation (`scripts/verify_z3_adversarial.py`) |
| **PARI/GP** (`gp` 2.19+) | **`8/8` arithmetic checks** | Independent prime, Honda valuation, and Dirichlet cross-checks (`scripts/verify_pari_arithmetic.gp`) |
| **Consistency & boundary gates** | **`16/16` (with failing twins)** | Three-boundary front-door hygiene, sign/base/scene/terminology/holistic audits, and TeX parity (`scripts/audit_consistency.py`) |

Build the unified PDF locally via `python3 bin/build_tex.py && tectonic -o build build/RH_UNIFIED_MANUSCRIPT.tex`. Extended high-precision review suite: `python3 verify.py --review` (20–40 min). Cached JSON files in `scripts/` rebuild via `python3 scripts/heat_plane.py rebuild --write` and `python3 scripts/chain.py rebuild --write`.

---

## Peer Repositories Across TheCosmicPattern

| Workshop Group | Repositories | Shared Mathematical Interfaces |
|---|---|---|
| **Base-free grammar & code traps** | [`axioms`](https://github.com/TheCosmicPattern/axioms) | 15-face symmetric $K_6$ grammar, typed absence, arbitrary-arity 1-bit source retention, and `16` runnable counterexamples. |
| **Applied engines, demonstrators & letters** | [`kernels`](https://github.com/TheCosmicPattern/kernels) · [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) · [`dossiers`](https://github.com/TheCosmicPattern/dossiers) · [`notes`](https://github.com/TheCosmicPattern/notes) · [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon) · [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens) · [`mathlint`](https://github.com/TheCosmicPattern/mathlint) | Zero-allocation C99 arithmetic/BF16 headers, domain-explicit exact residual audits, zero-smearing SLAM & fMRI SVD benchmarks, `[7,4,3]` chart interoperability, shared `BBᵀ = 4I + 11J` Fano incidence, and static notation checks. |
| **Open-frontier investigations** | [`collatz`](https://github.com/TheCosmicPattern/collatz) · [`navier-stokes`](https://github.com/TheCosmicPattern/navier-stokes) · [`p-vs-np`](https://github.com/TheCosmicPattern/p-vs-np) · [`bsd`](https://github.com/TheCosmicPattern/bsd) · [`hodge`](https://github.com/TheCosmicPattern/hodge) · [`yang-mills`](https://github.com/TheCosmicPattern/yang-mills) | Shared `CollatzOrder.lean`, `Lemma 2` Honda valuations, Weil involution $\mathcal{S}_V$, shear Gram rank & unread gauge contacts, and Law-2 cocycle comparisons across six classical open problems. |

[Explore the Scene Atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md) · [Workshop Root (`TheCosmicPattern`)](https://github.com/TheCosmicPattern/TheCosmicPattern)

*Draft working release · `v7.3.77` · Last updated: `2026-12-18` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
