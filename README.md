# Relational Distinction — Mathematics of Admissible Relations

**Every pair of measurements can be consistent (`7/16 > 0`) while their joint system is impossible (`det = −49/32`), and even [strict positivity along the whole real axis](RH_UNIFIED_MANUSCRIPT.md#L1349-L1352) can conceal infinitely many nonreal zeros.** This monograph formalizes the exact laws governing what projections, coordinate choices, and local tests leave unresolved — turning dropped remainders into **147 zero-`sorry` Lean 4 theorems (bare `Init`, zero Mathlib)**, **7 standalone LaTeX papers**, **22 Arb ball-arithmetic enclosures**, **21 Z3 SMT proofs**, **8 PARI/GP checks**, and zero-dependency exact verifiers across eight mathematical areas.

> **Draft Research Release `v7.3.77` · Apache-2.0:** [**Interactive Reader**](https://thecosmicpattern.github.io/relational-distinction/) · [**Compiled Monograph PDF (`v7.3.77`)**](https://github.com/TheCosmicPattern/relational-distinction/releases/tag/v7.3.77) · [**Result Ledger (`RESULTS.md`)**](RESULTS.md) · [**Reviewer Guide (`FOR_REVIEWERS.md`)**](FOR_REVIEWERS.md) · [**Lean 4 Kernel (`lean/`)**](lean/README.md) · [**7 Standalone Papers (`shipping_pack/`)**](shipping_pack/) · `python3 verify.py` (`--full` adds Lean 4, Arb `22/22`, Z3 `21/21`, PARI/GP `8/8`)

Every theorem carries its standing (`unconditional`, `conditional`, or `measured`) directly on its statement line. The global Riemann native-fibre decision and universal Collatz termination remain explicit open obligations in [`RESULTS.md`](RESULTS.md#what-is-open).

---

## Headline Findings

Each row states one concrete, independently checkable theorem from the monograph and links directly to its paper, Lean 4 proof, or exact verifier.

| Area | Bottom-Line Result | Standing & Verification | Source |
|---|---|---|---|
| **Residual Homotopy & Hilbert Duality** | **Sharp joint displacement duality** (`Theorem 2A`, `(2.7d)`): constraining a residual $r$ across a whole annihilator scene yields exact equality $C(P) = \sup_{h \in W^\perp} \lvert\langle f, h\rangle\rvert^2 / \lVert(I-P)h\rVert^2$ and exact Pythagorean conservation across nested scopes; two partial solvers that each leave at most a tenth of their input leave at most a hundredth together when their residual operators compose. | Unconditional · Lean 4 + `136/136` exact OC | [`obstruction_calculus_and_finite_witnesses.tex`](shipping_pack/obstruction_calculus_and_finite_witnesses.tex) · [`ObstructionCalculus.lean`](lean/ResidualObstruction/ObstructionCalculus.lean) |
| **Fixed Prime-Tile Breakdown (`ζ`)** | **Every finite prime truncation eventually fails Hankel positivity** (`Theorems 4, A, A+`, `Cor. A.3`): the zero-prime matrix fails at order `7`, adding `p = 2` passes order `7` and fails later, and every finite prime tile loses positivity at finite order (interval-certified `92/91` cavitation and Weyl inertia bounds). | Unconditional · Lean 4 + `22/22` Arb + `28/28` exact | [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) · [`RESULTS.md`](RESULTS.md#which-zeros-survive-a-change-of-scale) |
| **Unconditional 7-Way RH Equivalence Circuit** | **Four independent structural faces `(F1)–(F4)`** exclude every named rival class (non-Euler sums, finite prime tiles, backward heat flows, shifted copies), and **seven distinct analytic/algebraic formulations** — Hankel positivity, Jacobi weights, tile cavitation divergence, Toeplitz positivity, zero-`log` / pure-integer Mertens & Báez-Duarte head-cost bounds (`D3-L`–`D3-T`), and $\Lambda \le 0$ — are proved equivalent (deciding State `(1,0)` on $\zeta$'s native fibre remains open). | Unconditional equivalence (global native-fibre RH open) · Lean 4 + `21/21` Z3 | [`RESULTS.md`](RESULTS.md) · [`EulerCocycle.lean`](lean/ResidualObstruction/EulerCocycle.lean) |
| **$p$-Adic Honda Formal Groups** | **Exact $p$-adic valuation at arbitrary height $h \ge 1$** (`Lemma 2`): $v_p(c_{1+mq}) = m\frac{p^h - p}{p - 1}$ with leading digit $(-1)^{m(h+1)}$, explaining in one closed formula why height $h = 1$ stalls while every height $h \ge 2$ unlocks linear derivative gain, alongside the CM top-slope bound (`Prop. 4.1`). | Unconditional · Exact rational + `8/8` PARI/GP | [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) · `scripts/honda_height_h_exact.py` |
| **Loop Holonomy & Joint Obstruction** | **Sharp $n$-reader loop phase threshold** (`Theorems 6–8`): every pairwise check remains positive up to $r < 1$, yet joint positivity on an $n$-reader loop fails sharply above $r = \frac{1}{2}$ (witnessed at $r = \frac{3}{4}$: every $2\times 2$ minor is `7/16 > 0`, while $\det G = -49/32 < 0$), with nonsymmetric $\mathbb{Z}/7$ cross-incidence $BB^\top = 4I + 11J$. | Unconditional · Lean 4 + `62/62` exact | [`obstruction_persistence_and_gram_phase.tex`](shipping_pack/obstruction_persistence_and_gram_phase.tex) · `scripts/verify_notes_exact.py` |
| **Collatz Order Uniqueness & Base-2 Lock** | **Unrestricted pure-order uniqueness** (`Prop. 5A`): downward inversion counts uniquely identify $T_b$ among all maps $F(bk) = k$ with zero affine assumptions; prismatic exclusivity isolates $(b,a,q) = (2,3,1)$; two's-complement deposits a uniform `-2` carry defect (`Thm 6A.2`); and cone-free virtual-lens collapse (`Prop. 5C`) reduces non-termination to $b_{6k+4} \le 0$ (universal termination remains open). | Unconditional (universal termination open) · Lean 4 + `31/31` exact | [`collatz_continuation_duality_and_order.tex`](shipping_pack/collatz_continuation_duality_and_order.tex) · [`CollatzOrder.lean`](lean/ResidualObstruction/CollatzOrder.lean) |
| **Theta-Cell Flux & Stieltjes–Jacobi Chains** | **All-order theta-cell alternant** converges to exact limit $Q_\infty(X) = e^{-\pi^2/(4X)}$ (`Theorems P1, P2, P2+`), while cycle Laplacians satisfy $\det'(H_L) = L^2$; Stieltjes–Jacobi bond-flux identities and Wronskian criteria convert any off-line zero into a finite, halting negative-inertia witness (`Theorems T, C, R, N, N+`). | Unconditional · Lean 4 + exact verifiers | [`theta_cell_flux_and_euler_mellin.tex`](shipping_pack/theta_cell_flux_and_euler_mellin.tex) · [`stieltjes_jacobi_chain_identities.tex`](shipping_pack/stieltjes_jacobi_chain_identities.tex) |
| **Heat-Plane Zero Folds & Moving Carriers** | **Backward heat collisions** open with universal contact rate `2`, $m$-fold Hermite unfolding raises negative inertia by $\lfloor m/2\rfloor$, and Krawczyk interval-Newton boxes rigorously enclose all ten primary folds below height `101` (`Theorems 5.5.1, 5.5.2`); cross-repository carrier returns extend the same laws to [exact fluid shear Gram rank](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md#let-the-energy-readings-discern-how-many-shells-are-occupied) and [unread gauge contacts](https://github.com/TheCosmicPattern/yang-mills/blob/main/SCENE.md#when-the-omitted-contacts-are-unread-rather-than-zero). | Unconditional + Arb-enclosed (`22/22`) | [`heat_plane_folds_and_column_tables.tex`](shipping_pack/heat_plane_folds_and_column_tables.tex) · [`RESULTS.md`](RESULTS.md#cross-repository-return-when-the-carrier-itself-moves) |

Start directly with [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) for a 10-minute guided audit, open [`RESULTS.md`](RESULTS.md) for the theorem-by-theorem standing ledger, or jump to the [four small calculations](#5-three-guiding-rules-four-small-calculations--theorem-2a) below. For the cross-repository workshop overview, see [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) and the [Scene Atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md).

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
For zeta's reciprocal zero reading the specific reflection cost is zero exactly on the RH condition (Corollary 8A.1); that does not establish that the cost vanishes. In Collatz, exact parity-word and carry comparisons distinguish ordinary negation from bitwise NOT, while universal termination is a different obligation. Codes, formal groups and loop thresholds have their own proofs; the projection norm is not a compulsory model for them. The [eight-area map](#4-the-eight-areas-paper-lean-kernel--isolated-check) locates those results, and [RESULTS.md](RESULTS.md) gives their statements and evidence.

Comparing the full scene with early masking can expose coalescence defects (Theorem 2E). Exclusion of the named alternative dynamics or zeta models is not evaluation of the remaining native scene. Those two open questions are stated directly in the [results and standing](RESULTS.md#what-is-open).

---

## What does it cost to go back?

The [shared auxiliary reading after Theorem 2C(4)](RH_UNIFIED_MANUSCRIPT.md) gives the exact alphabet size for recovering either of two readings from the other with one common message. Count distinct neighbors for label recovery and parallel occurrences for source recovery. In the [Boolean gate example](https://github.com/TheCosmicPattern/p-vs-np), the costs are one and three bits respectively. In [Rubicon](https://github.com/TheCosmicPattern/Rubicon), moving the bit positions before comparing syndromes changes the support graph itself.

## 3. Proper Hubs Inside This Repository

| If you are… | Open this hub directly |
| :--- | :--- |
| **Checking every proved theorem, standing label, & what stays open** | **[`RESULTS.md`](RESULTS.md)** *(single-source ledger + per-claim commands)* |
| **Reviewing proofs in ten minutes** (two wards, 3 common review questions) | **[`FOR_REVIEWERS.md`](FOR_REVIEWERS.md)** |
| **Reading the full monograph or a focused 5–12 page paper** | **[Compiled PDF (`v7.3.77`)](https://github.com/TheCosmicPattern/relational-distinction/releases/tag/v7.3.77)** · **[`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md)** · **[`shipping_pack/`](shipping_pack/)** (`7` `.tex` extracts) |
| **Checking machine-verified Lean 4 proofs** (`147` theorems, zero `sorry`, zero Mathlib) | **[`lean/README.md`](lean/README.md)** *(Proposition Ledger)* · **[`lean/Main.lean`](lean/Main.lean)** · **[`lean/ResidualObstruction/`](lean/ResidualObstruction/)** |
| **Looking up symbols, files, literature, or defect records** | **[`NOTATION.md`](NOTATION.md)** · **[`MAP.md`](MAP.md)** · **[`REFERENCES.md`](REFERENCES.md)** · **[`ERRATA.md`](ERRATA.md)** |
| **Filing a counterexample or objection** | **[`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md)** · **[`CONTRIBUTING.md`](CONTRIBUTING.md)** · **[`AI_USE.md`](AI_USE.md)** |

---

## 4. The Eight Areas: Paper, Lean Kernel, & Isolated Check

Pick the area closest to your field — each pairs a self-contained LaTeX paper with an exact, isolated verifier (full theorem-by-theorem index in [`RESULTS.md`](RESULTS.md)):

| Area / Field | Core Unconditional Results | Standalone Paper, Lean & Verifier |
| :--- | :--- | :--- |
| **1. Residual Homotopy, Three-NOTs & Packing Distance** *(Algebra, Topology, Formal Methods)* | Four-law calculus (`Theorems 2A–2G`, `Cor. 2G.1`): set/relational fiber packing, flat additivity defect & Mac Lane $2$-cocycle, strict $2$-category $\mathbf{Ho}(\mathsf{Ret})$ + sharp Hilbert displacement `(2.7d)`, cumulative target-relative relational observability (`Thm 2C(4)`), Dalzell $\pi$-dissolution ($\eta = \frac{22}{7} - \pi$), transitive operator transport ($G, B, \det, \mathrm{adj}, \mathrm{tr}$), three-NOT separation, $`\mathcal{S}_V(r) = \lVert P_- r\rVert^2`$, Koszul torsion–inertia (`Thm 8B`), and $`V_4`$ syzygies (`Thm 8A`, `Cor. 8A.1`). | [`obstruction_calculus_and_finite_witnesses.tex`](shipping_pack/obstruction_calculus_and_finite_witnesses.tex) · `§2, §8.1` · [`ObstructionCalculus.lean`](lean/ResidualObstruction/ObstructionCalculus.lean) · `scripts/verify_obstruction_calculus_exact.py` (`136/136`) |
| **2. Riemann Zeta, Prime Tiles & Báez-Duarte Confinement** *(Analytic Number Theory)* | Every fixed finite prime tile loses Hankel positivity at finite order (`Thms 4, A, A+`, `Cor. A.3`, `92/91` Arb-enclosed); zero-`gcd` divisor-poset resolvent & hyperbolic floor (`Thm E`); zero-`log` prime-pair, pure-integer Mertens, smooth Möbius, and $m^3$ / $0$ vs. $\infty$ head-cost Báez-Duarte equivalences (`Lemma D0`, `Thms D3-L–D3-T`). Fibre decision isolated in [`RESULTS.md`](RESULTS.md). | [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) · `§§1, 3, 5.1–5.3` · [`EulerCocycle.lean`](lean/ResidualObstruction/EulerCocycle.lean) · `scripts/verify_prime_lattice_flux_exact.py` (`28/28`) · `scripts/verify_arb_certified.py` (`22/22`) |
| **3. $p$-Adic Honda Formal Groups & CM Lattices** *(Arithmetic Geometry)* | Exact $p$-adic valuation $`v_p(c_{1+mq}) = m\frac{p^h - p}{p - 1}`$ and leading digit $(-1)^{m(h+1)}$ at every height $h \ge 1$ (`Lemma 2`), explaining why $h = 1$ stalls and $h \ge 2$ unlocks linear derivative gain, plus CM top-slope bound (`Prop. 4.1`). | [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) · `§4` · `scripts/honda_height_h_exact.py` · `scripts/verify_pari_arithmetic.gp` (`8/8`) |
| **4. Theta-Cell Flux & Radix Euler–Mellin** *(Special Functions & Modular Forms)* | Local Euler factors from radix-cycle permutations, oriented phase-index $`\Gamma_{\mathbb{R}}(s)`$ lift, cycle Laplacian $`\det'(H_L) = L^2`$, all $r$ theta-cell alternant with exact limit $`Q_\infty(X) = e^{-\pi^2/(4X)}`$, and single-cell positivity scope guard (`Thms P1, P2, P2+`, `Remark P2.1`). | [`theta_cell_flux_and_euler_mellin.tex`](shipping_pack/theta_cell_flux_and_euler_mellin.tex) · `§5.2B` · [`NonsymmetricPrimeFlux.lean`](lean/ResidualObstruction/NonsymmetricPrimeFlux.lean) · `scripts/verify_prime_lattice_flux_exact.py` |
| **5. Stieltjes–Jacobi Chains & Spectral Detectors** *(Orthogonal Polynomials)* | Bond-flux identities, Sturm count, parity-tower step, site-cut self-energy, prefix/tail Wronskian continued-fraction criteria (`Prop. 5.4.6`), and constructive polynomial witnesses / negative-inertia saturation (`Thms T, C, R, N, N+`, `5.4.5`). | [`stieltjes_jacobi_chain_identities.tex`](shipping_pack/stieltjes_jacobi_chain_identities.tex) · `§5.3–§5.4` · [`PositiveTransfer.lean`](lean/ResidualObstruction/PositiveTransfer.lean) · `scripts/verify_chain_identities_exact.py` · `scripts/verify_obstruction_transfer_exact.py` |
| **6. Heat-Plane Zero Folds & Interval Enclosures** *(Complex Dynamics & Rigorous Numerics)* | Pairwise zero-collision contact rate `2` under backward heat flow, $m$-fold Hermite unfolding raising negative inertia by $\lfloor m/2\rfloor$, and Krawczyk interval-Newton boxes enclosing all ten primary folds below height `101` (`Thms 5.5.1, 5.5.2`). | [`heat_plane_folds_and_column_tables.tex`](shipping_pack/heat_plane_folds_and_column_tables.tex) · `§5.5` · `scripts/heat_plane.py` · `scripts/verify_arb_certified.py` |
| **7. Collatz Continuation, All-Base Exclusivity & Virtual-Lens Collapse** *(Discrete Dynamics)* | All-scope continuation with strict scope-2 descent off cycles (`Thms 5, 5B`), unrestricted all-base ($b \ge 2$) pure-order uniqueness (`Prop. 5A`), multi-base prismatic exclusivity selecting $(b, a, q) = (2, 3, 1)$, post-duality $m$-branch inward coalescence ($4$-branch $(a,q,z)=(3,1,9i+2)$ self-reconstruction & all-scale dyadic adjacent-coalescence tower, `Thm 2E`, `Prop. 5C(4)`), uniform `-2` complement-carry defect (`Thm 6A.2`), and cone-free virtual-lens seam collapse (`Prop. 5C`, equating $`\mathcal{M}^\circ(T_{3,1}) = \varnothing`$ to $`[y] \sqsubseteq [R(y)]`$ on $`\mathcal{Q}_0(T_{3,1})`$ with $b = 2$ shadow $`b_{6k+4} \le 0`$). Zero-seam odd/even $(u, 3u+1)$ collapse (`Prop. 5C(5)`); universal termination isolated in `§6`. | [`collatz_continuation_duality_and_order.tex`](shipping_pack/collatz_continuation_duality_and_order.tex) · `§6` · [`CollatzOrder.lean`](lean/ResidualObstruction/CollatzOrder.lean) · `scripts/verify_collatz_duality_and_order_exact.py` (`31/31`) |
| **8. Loop holonomy and joint constraints** *(Operator Theory & Coding Theory)* | Sharp phase threshold $r \le \frac{1}{2}$ for all loop lengths, persistence trichotomy (Thms 6–8), base-free offset-pinned syndromes (Prop. 6A.1), rank-free horizon chart $`H_\infty`$, nonlinear $`E_{\min}`$ (42 Fano defects), nonsymmetric $\mathbb{Z}/7$ cross-incidence $`BB^\top = 4I + 11J`$, and Mod-24 intertwiner (Thm 6A.2). | [Which distinctions survive identification?](RH_UNIFIED_MANUSCRIPT.md#which-distinctions-survive-identification) · [Gram phase proof](shipping_pack/obstruction_persistence_and_gram_phase.tex) · §6A–§6B · `scripts/verify_notes_exact.py` (62/62) · `verify_all.py` (B14) |

---

## 5. Three Guiding Rules, Four Small Calculations, & Theorem 2A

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

## 6. Flagship Vignette: How the Pieces Fit on the Riemann Zeta Function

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

## 7. Independent Verification & Quick Start

All pure-Python suites run with **zero third-party packages** on Python `3.9+` ([`requirements.txt`](requirements.txt) pins `mpmath==1.3.0` for high-precision checks). Every verifier pairs identities with failing twins, refuses `python3 -O`, and never substitutes a finite sample for an infinite proof.

```bash
python3 verify.py          # core Python suites + exact audit + consistency & boundary gates
python3 verify.py --full   # also runs Lean 4, Arb, Z3, and PARI/GP when installed
```

| Toolchain / Suite | Verified Count | What It Checks |
| :--- | :--- | :--- |
| **Lean 4** (`leanprover/lean4:v4.36.0`, zero Mathlib) | **`147` zero-`sorry` theorems** | Formal kernel for Theorems 2A–2G, Cor. 2G.1, Prop. 4.1, 6A.2, 8B, E(d)(1), 8A, E, T, 5, Props. 5A, 5C, 8 (`lean/`) |
| **Stdlib Python exact verifiers** | **every suite in `EXACT`, each with `-O` guard** | Exact integer / `Fraction` checks with failing twins (`136/136` OC, `28/28` PF+ND, `31/31` Collatz, `5/5` RA; `python3 verify.py --exact`) |
| **Arb ball arithmetic** (`python-flint>=0.6.0`) | **`22/22` certified enclosures** | Interval-certified tile cavitation (`92/91`), Krawczyk heat-plane folds, $\Xi_\lambda$ enclosures (`scripts/verify_arb_certified.py`) |
| **Z3 SMT adversarial referee** (`z3-solver`) | **`21/21` `unsat`/`sat` checks** | Universal algebraic identities and countermodel separation (`scripts/verify_z3_adversarial.py`) |
| **PARI/GP** (`gp` 2.19+) | **`8/8` arithmetic checks** | Independent prime, Honda valuation, and Dirichlet cross-checks (`scripts/verify_pari_arithmetic.gp`) |
| **Consistency & boundary gates** | **`16/16` (with failing twins)** | Three-boundary front-door hygiene, sign/base/scene/terminology/holistic audits, and TeX parity (`scripts/audit_consistency.py`) |

Build the unified PDF locally via `python3 bin/build_tex.py && tectonic -o build build/RH_UNIFIED_MANUSCRIPT.tex`. Extended high-precision review suite: `python3 verify.py --review` (20–40 min). Cached JSON files in `scripts/` rebuild via `python3 scripts/heat_plane.py rebuild --write` and `python3 scripts/chain.py rebuild --write`.

---

**Part of [`TheCosmicPattern`](https://github.com/TheCosmicPattern):** research center of the workshop alongside [`axioms`](https://github.com/TheCosmicPattern/axioms), [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals), [`dossiers`](https://github.com/TheCosmicPattern/dossiers), [`collatz`](https://github.com/TheCosmicPattern/collatz), [`kernels`](https://github.com/TheCosmicPattern/kernels), [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon), [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens), [`notes`](https://github.com/TheCosmicPattern/notes), and [`mathlint`](https://github.com/TheCosmicPattern/mathlint).

*Draft working release · `v7.3.77` · Last updated: `2026-12-18` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
