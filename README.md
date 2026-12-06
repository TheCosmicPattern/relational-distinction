# Relational Distinction

*A measurement's remainder (normally left out) is not noise — it is the usable encoding of the relative scene, situation, and scope.*

> **Draft Working Release (`v7.3.74`, `2026-12-06`) · Apache-2.0:** Active mathematical research repository. Theorems include standing (`unconditional`, `conditional`, or `measured`) directly in their statement lines.
> **Non-claim:** this repository does **not** claim a proof of the Riemann Hypothesis or the Collatz conjecture; it uses both — alongside six companion domains — as concrete working vignettes for one unconditional four-law calculus (**Theorem 2A**).

## Draft Products Available for Whole Assessment

Everything needed to assess, verify, or cite any part of this repository is available directly below:

| Draft Product | Scope | Direct Access |
|---|---|---|
| **Unified Overview Manuscript** | 37-page complete overview (`§§1–8.1` + Appendix A + References) | [Compiled PDF (`v7.3.74`)](https://github.com/TheCosmicPattern/relational-distinction/releases/latest) · [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) |
| **Seven Standalone LaTeX Papers** | Focused 5–10 page self-contained papers ready for `tectonic` | [`shipping_pack/`](shipping_pack/) (indexed by vignette right below) |
| **Formal Lean 4 Kernel** | `78` zero-`sorry`, zero-Mathlib headline theorems (`v4.36.0`) | [`lean/Main.lean`](lean/Main.lean) · [`lean/ResidualObstruction/`](lean/ResidualObstruction/) |
| **Five-Toolchain Verification** | `python3 verify.py` (`--full` adds Lean 4, Arb `21/21`, Z3 `21/21`, PARI/GP `8/8`) | [`verify.py`](verify.py) · [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) |
| **Standing, Open Frontier, & Audit** | Proved vs. open register, dependency graph, reviewer map, errata, provenance | [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · [`ORIGINAL_RESULTS.md`](ORIGINAL_RESULTS.md) · [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · [`ERRATA.md`](ERRATA.md) · [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md) |

---

This work follows from an everyday observation: **whenever people describe something by one of its features, we (by necessity) exclude information in order to give more "clear" definition — the "remainder" we leave out is not noise.**

Read an integer by its size and you lose its residual **divisors**; read it by its divisors and you lose its residual **size**. What gets dropped does not vanish; it is the distinction edge between object and scene; it moves along exact rules when you change perspectives; it becomes measurable as soon as you empower it with its scene.

Three academic examples; each corrects a common misunderstanding:

- **A drum** *(Kac, 1966; Gordon, Webb, & Wolpert, 1992).* Two differently shaped drumheads can produce the exact same set of tones. A single reading can agree on two genuinely different objects; what it misses is a real fact about the **object**, not measurement error (`Theorem 8`, `§6B`).
- **A map** *(Gauss, 1827).* No flat map of the Earth preserves every distance, and the distortion is not the map-maker's fault: the curvature of the sphere is *exactly* what every flat chart must drop, and you can measure it from inside the surface. What is left out obeys its own exact law (`Theorem 2A`, `§2`).
- **A scan** *(Radon, 1917).* One X-ray shadow of a body reveals almost nothing about its interior, yet shadows from all directions determine the interior completely. Readings that are each insufficient on their own can become decisive together, with none of them privileged (`Theorem 8A`, `§8.1`).

Throughout this repository, three primary words carry these meanings:

- A **reading** is a non-distinct remainder space, or "**shadow**" (a projection, coordinate view, or test/observation).
- A **residual** is what is revealed within that shadow (the scene's "experienced" reading within it).
- A **scene** is the whole together with all its shadows — the surrounding context in which any single reading lives, including even its descriptive form.

We focus these words because their same interplay recurs across every vignette below — even when each field gives it a different technical name (mapped 1-to-1 to standard mathematical notation in [`NOTATION.md`](NOTATION.md)).

---

## Explore the Eight Working Vignettes

Pick the vignette closest to your field — each pairs a self-contained paper or section with an exact, isolated verification command:

| Vignette / Field | What You Can Pursue (Proved Unconditionally) | Standalone Paper & Direct Verification |
|---|---|---|
| **1. Residual Homotopy & Obstruction Calculus** *(Algebra, Topology, Formal Methods)* | Four-law calculus (`Theorem 2A`): set/relational fiber packing ($E_\Pi, O_\Pi$), rectangular-square Leibniz $\delta_{GF} = \delta_G F + G'\delta_F$, dynamic-base character convolution, **sharp joint Hilbert displacement equality `(2.7d)`** + nested Pythagorean conservation, $V_4$ syzygies (`Theorem 8A`), and quantitative defect bound (`Cor. 8A.1`). | [`obstruction_calculus_and_finite_witnesses.tex`](shipping_pack/obstruction_calculus_and_finite_witnesses.tex) · `§2, §8.1` · [`ObstructionCalculus.lean`](lean/ResidualObstruction/ObstructionCalculus.lean) · `scripts/verify_obstruction_calculus_exact.py` (`46/46`) · `scripts/verify_sharp_displacement_exact.py` (`11/11`) |
| **2. Riemann Zeta, Prime Tiles, & Báez-Duarte Confinement** *(Analytic Number Theory)* | Every fixed finite prime tile fails Hankel positivity at finite order (`Theorems 4, A, A+`, `Cor. A.3`, `92/91` Arb-enclosed); zero-`gcd` divisor-poset resolvent (`Theorem E`); scale-native prime-pair, pure-integer Mertens, smooth Möbius, and period-completed $m^3$ / $0$-vs.-$\infty$ head-cost Báez-Duarte equivalences with multi-zero Gram certificates (`Lemma D0`, `Theorems D3-L–D3-T`); open global coupling isolated cleanly in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md). | [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) · `§§1, 3, 5.1–5.3` · [`EulerCocycle.lean`](lean/ResidualObstruction/EulerCocycle.lean) · `scripts/verify_prime_lattice_flux_exact.py` (`21/21`) · `scripts/verify_sharp_displacement_exact.py` (`11/11`) · `scripts/verify_arb_certified.py` (`21/21`) |
| **3. $p$-Adic Honda Formal Groups** *(Arithmetic Geometry)* | Exact $p$-adic valuation $v_p(c_{1+mq}) = m\frac{p^h - p}{p - 1}$ and exact leading digit $(-1)^{m(h+1)}$ at every height $h \ge 1$ (`Lemma 2`), explaining why $h = 1$ stalls and $h \ge 2$ unlocks inert gain. | [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) · `§4` · `scripts/honda_height_h_exact.py` · `scripts/verify_pari_arithmetic.gp` (`8/8`) |
| **4. Theta-Cell Flux & Radix Euler–Mellin** *(Special Functions & Modular Forms)* | Radix-cycle unitary-permutation recovery of Euler factors, $S_3$ Dedekind cubic splitting, all-$r$ theta-cell alternant with exact $\chi_3^2$ limit $Q_\infty(X) = e^{-\pi^2/(4X)}$, and proof that single-cell positivity holds for all $\tau \in \mathbb{R}$ (`Theorems P1, P2, P2+`, `Remark P2.1`). | [`theta_cell_flux_and_euler_mellin.tex`](shipping_pack/theta_cell_flux_and_euler_mellin.tex) · `§5.2B` · [`NonsymmetricPrimeFlux.lean`](lean/ResidualObstruction/NonsymmetricPrimeFlux.lean) · `scripts/verify_prime_lattice_flux_exact.py` |
| **5. Stieltjes–Jacobi Chains & Spectral Detectors** *(Orthogonal Polynomials)* | Bond-flux identities, Sturm count, parity-tower step, site-cut self-energy, and constructive polynomial witnesses / negative-index saturation (`Theorems T, C, R, N, N+`). | [`stieltjes_jacobi_chain_identities.tex`](shipping_pack/stieltjes_jacobi_chain_identities.tex) · `§5.3–§5.4` · [`PositiveTransfer.lean`](lean/ResidualObstruction/PositiveTransfer.lean) · `scripts/verify_chain_identities_exact.py` · `scripts/verify_obstruction_transfer_exact.py` |
| **6. Heat-Plane Zero Folds & Interval Enclosures** *(Complex Dynamics & Rigorous Numerics)* | Pairwise zero-collision ODE under backward heat flow, $m$-fold Hermite unfolding, error-propagation bounds, and Krawczyk interval-Newton existence & uniqueness boxes for all stored folds. | [`heat_plane_folds_and_column_tables.tex`](shipping_pack/heat_plane_folds_and_column_tables.tex) · `§5.5` · `scripts/verify_heat_propagation.py` · `scripts/verify_arb_certified.py` |
| **7. Collatz Continuation & Mirror Duality** *(Discrete Dynamics)* | All-scope continuation along repeated words, strict scope-2 descent off cycles, generalized odd-$a$ mirror duality ($T_{a,q} + \overline{T}_{a,q}$ cancels parity iff $2q = a - 1$, homogeneous uniquely at $(3,1)$), downward inversion count, and one-residue-per-necklace cycle reduction (`Theorem 5`, `Prop. 5A`). Global termination remains open. | [`collatz_continuation_duality_and_order.tex`](shipping_pack/collatz_continuation_duality_and_order.tex) · `§6` · [`CollatzDuality.lean`](lean/ResidualObstruction/CollatzDuality.lean) · `scripts/verify_collatz_duality_and_order_exact.py` (`12/12`) · `scripts/verify_allscope_collatz.py` |
| **8. $n$-Reader Loop Holonomy & Base-Free Packing** *(Operator Theory & Coding Theory)* | Sharp universal $n$-reader phase threshold $r \le \frac{1}{2}$, persistence trichotomy, independence of indistinguishability vs. incompatibility on $(\mathbb{Z}/b\mathbb{Z})^n$ (`Theorems 6–8`), and base-free offset-pinned syndromes $s_a - s_b = (b - a)p$ (`Prop. 6A.1`). | [`obstruction_persistence_and_gram_phase.tex`](shipping_pack/obstruction_persistence_and_gram_phase.tex) · `§6A–§6B` · `scripts/verify_exclusions_and_cycles_exact.py` (`9/9`) · `scripts/verify_detection_scene.py` |

---

## Three Guiding Rules & Four Small Calculations

Three rules hold across every transition (`§2`):

1. **Never throw the "dropped" part away (*residual continuity*, `(2.4)`).** Changing coordinate choice or scale does *not* erase that which a reading's distinction excluded; it shifts the residual by an exact amount so the whole is preserved, and the remainder of one step becomes the input to the next.
2. **Keep the whole context together (*scene continuity*, `(2.5)`).** Hold the object and all its readings together as one scene **through the transitional planes**. Adding a reading only sharpens what is ruled out — never resetting earlier constraints — and crossing into another setting requires an explicit bridge that carries incompatibilities faithfully.
3. **Never mistake a chosen ruler for the object (*base continuity*, `(2.5b)`).** Changing bases or scales separates what belongs only to the descriptive form from what belongs to the object itself. Pair two co-present actions on one object (reflect, commute, sum, or compare) and their shared background cancels identically, isolating their **relational distinction**.

Four two-line calculations force the four-law shape of `Theorem 2A`:

1. **Cancellation without disappearance (Genesis):**

   $$
   (b - a) + (c - b) \;=\; c - a, \qquad \Delta_u \Delta_v F(x) \;=\; F(x + u + v) - F(x + u) - F(x + v) + F(x).
   $$

   Three points carry two independent steps: $b$ cancels from the sum without leaving the geometry, while two commuting shifts produce the four-corner contrast.

2. **Pairwise valid, globally impossible (Collective conflict):**

   $$
   G \;=\; \begin{pmatrix} 1 & -3/4 & -3/4 \\ -3/4 & 1 & -3/4 \\ -3/4 & -3/4 & 1 \end{pmatrix}
   $$

   Every $1 \times 1$ minor ($1$) and $2 \times 2$ minor ($\frac{7}{16}$) is positive, yet $\det G = -\frac{49}{32} < 0$ (eigenvalues $\frac{7}{4}, \frac{7}{4}, -\frac{1}{2}$). Nothing fails between any two coordinates; the conflict lives strictly in their joint scene (`§6B`).

3. **Exactness is not enough (The stability wall):**

   $$
   M_\varepsilon \;=\; \begin{pmatrix} 1 & 1 + \varepsilon \\ 1 + \varepsilon & 1 \end{pmatrix}
   $$

   has eigenvalues $2 + \varepsilon$ and $-\varepsilon$. Any $\varepsilon > 0$ crosses positivity, so exact identities must carry explicit stability margins (`Corollary A.3`) and tail bounds (`Theorem D3-T`).

4. **Turning the action back onto the test (Eversion):**

   $$
   (GF)^{\ast} Q (GF) \;=\; F^{\ast}(G^{\ast} Q G)F.
   $$

   Fold the action backward onto the measurement form $Q$ itself, converting hidden spectral locations into finite-order matrix witnesses and direct arithmetic bounds (`Theorem T`, `Theorem D3-T(7)`).

---

## The Four Laws (`Theorem 2A`) & Paired-Action Cancellation

In `§2`, those four anchors become **Theorem 2A**:

- **Law 1 (Packing & Composition):** On arbitrary sets — with no linearity or dimension assumed — joint readings $\Pi: X \to \prod_i S_i$ track both which inputs share a shadow ($E_\Pi = \bigcap_i E_{\pi_i}$) and which target combinations never occur ($O_\Pi = \prod_i S_i \setminus \Pi(X)$). Under composition $X \xrightarrow{f} Y \xrightarrow{g} Z$, omitted targets split disjointly:

  $$
  Z \setminus (gf)(X) \;=\; \bigl(Z \setminus g(Y)\bigr) \;\sqcup\; \bigl(g(Y) \setminus g(f(X))\bigr),
  $$

  recovering linear $\ker$, $\mathrm{coker}$, dimension counts, and the 6-term exact sequence as a special case.
- **Law 2 (Rectangular Comparison):** Mismatches around composed squares obey an exact product rule ($\delta_{GF} = \delta_G F + G'\delta_F$, graded $\delta^2 = 0$), giving section-change conjugation $\mathcal{T}'_f = U(h_Y)\mathcal{T}_f U(h_X)^{-1}$ and operator intertwiner bounds in one line.
- **Law 3 (Dynamic-Base Splitting):** Commuting finite-order symmetries of any bases $\mathbf{d} = (d_1, \dots, d_k)$ split an object into mutually orthogonal channels under the averaged inner product, and multiplication convolves channels identically: $P_\eta(xy) = \sum_{\chi\psi=\eta} x_\chi y_\psi$.
- **Law 4 (Eversion, Sharp Joint Displacement, & Elimination):** Compositional Schur elimination $S_y(S_x(M)) = S_{x,y}(M)$, quantitative obstruction transport, and the **sharp joint Hilbert displacement equality** `(2.7d)`:

  $$
  C(P) \;:=\; \inf\bigl\{\lVert f - v\rVert_{\mathcal{H}}^2 : v \in W,\ P(f - v) = 0\bigr\} \;=\; \sup_{h \in W^\perp} \frac{\lvert\langle f, h\rangle\rvert^2}{\lVert(I - P)h\rVert_{\mathcal{H}}^2}.
  $$

  Holding the entire annihilator scene together — never collapsing it to one witness — yields exact equality (finiteness $\iff$ exact-head feasibility even at infinite rank), a computable finite Gram/Schur certificate $C(P) \ge b^{\ast} G^\dagger b$ retaining off-diagonal mutual relations, and **exact Pythagorean conservation** $C(P_j) - C(P_i) = \lVert e_j - e_i\rVert_{\mathcal{H}}^2$ across nested scopes $P_i \mathcal{H} \subseteq P_j \mathcal{H}$.

| Vignette | Paired actions | What cancels identically | Surviving relational distinction |
|---|---|---|---|
| **Riemann zeta / idele norm** (`§1`, `(1.2)`) | $\Phi(s) + s(s-1)F(s)$ | prime bulk $\zeta'/\zeta$ | archimedean core $G_\infty(s) = \tfrac1s - 1 + (1+\gamma)s + \tfrac12\psi(\tfrac s2) - \tfrac12\log\pi$ |
| **Critical strip ($V_4$)** (`§1`, `§8.1`, Thm 8A) | conjugation $C(\rho)=\bar\rho$ & reflection $V(\rho)=1-\bar\rho$ | raw coordinates of $\rho = a+ib$ | four orthogonal parts: centre $\tfrac12$, drift $a-\tfrac12$, height $ib$, product $-2b(a-\tfrac12)$ |
| **Finite prime tiles vs. full product** (`§5.1`, Thms A, A+, Cor. A.3) | full zeta $A_Z$ vs. truncated prime tile $A_{M_S}$ | shared positive spectrum | missing-prime progression $\{1+nQ\}$ forcing finite cavitation $N_{\mathrm{jump}}(S) < \infty$; all primes remove dial aliases via $p^a \ne q^b$ |
| **Heat flow / fold horizon** (`§5.5`) | $\tau_{\ast}+D$ vs. $\tau_{\ast}-D$ (and $g\to 0$) | exterior zero rest $-4gR$; offset $D$ | one-way collision seam $dg/d\tau = 2$; $\cos(\pi\rho s)\cosh(\pi\rho\varepsilon) = 1$ |
| **Collatz duality & scene law** (`§6`, Thm 5, Prop. 5A) | $T_{a,q}+\overline{T}_{a,q}$; $B_{uv}-B_{vu}$; $\Delta+\overline{\Delta}$ | parity branching (iff $2q=a-1$); shared prefix/suffix; start $u$ | $(q-\tfrac{a-1}{2})((x\bmod 2)-\tfrac12)$ (homogeneous uniquely at $(3,1)$); $\mu_u\mu_v(\alpha_v-\alpha_u)$; $\mu = 2^L - 3^k$ |
| **Minimal packing & rerouting** (`§6A`, Prop. 6A.1) | offset-pinned syndromes $s_a - s_b$ (any ring/base $R$) | message moment $m$ | base-free balance $(b - a)p$; barycentric $\sum c_i s_{a_i} = m$; $\mathrm{Ham}(r,q)$ & $[n,n-r,r+1]_q$ |
| **$n$-reader loop holonomy** (`§6B`) | $n$ local phase choices around a closed cycle | all $(n-1)$-step path phases | loop holonomy $\theta$ in $\det G = 2r^n[T_n(\tfrac1{2r}) - (-1)^n\cos\theta]$, threshold $r=\tfrac12$ |
| **$p$-adic Honda formal groups** (`§4`, Lemma 2) | Frobenius shift $F(X^{p^h})/p$ vs. series | lower-height $p$-adic carries | exact valuation $m\frac{p^h-p}{p-1}$ and leading digit $(-1)^{m(h+1)}$ |

---

## Flagship Vignette: How the Pieces Fit on the Riemann Zeta Function

Like the X-ray scan above, no single partial view of $\zeta(s)$ tells the whole story — and every known family of impostor functions breaks a specific structural constraint:

- **(F1) Multiplicative factorization (Euler product)** rules out non-Euler combinations ($f_{\mathrm{DH}}, F_5, \Xi_\lambda$);
- **(F2) All-primes completeness** rules out every finite prime truncation ($M_S$);
- **(F3) Reflection symmetry & nonnegative heat parameter ($\tau \ge 0$)** rules out backward heat-evolved deformations ($F_{\tau < 0}$);
- **(F4) Local size ceiling ($\lvert\alpha_p\rvert \le 1$)** rules out shifted copies ($D_\delta(s) = \zeta(s-\delta)\zeta(s+\delta)$).

On that scene (`§§1, 3–5, 8.1`), the repository keeps three distinctions strictly apart — **Compatibility $\ne$ Positivity**, **Detection $\ne$ Exclusion**, and **Excluding named impostors $\ne$ Excluding every obstruction** — and proves four sharp unconditional theorem families:

1. **Every finite prime truncation eventually fails positivity** (`Theorems 4, A, A+`, `Cor. A.3`, `§5.1`): every fixed finite Euler, square-free, or mixed prime tile $S$ hits an indefinite Hankel matrix at a finite order $N_{\mathrm{jump}}(S) < \infty$ (`8..128` bounded explicitly on the positive carrier; `92/91` interval-certified in Arb), with monotone tile order $N_{\mathrm{jump}}(S) \le N_{\mathrm{jump}}(T)$ and $\mathrm{RH} \iff \lim_{m_{\min}(S)\to\infty} N_{\mathrm{jump}}(S) = \infty$.
2. **Finite-table Báez-Duarte confinement & the $0$-vs.-$\infty$ head-cost dichotomy** (`Theorem D3-T`, `§5.2A`): exact period completion via the Jordan totient $J_2$ cuts finite-table scope from $m^4$ down to $m^3$ ($\lvert d_m^2 - j_{m,K}\rvert \le \frac{2m^5}{(K+1)(K+2)} \implies \mathrm{RH} \iff j_{m,m^3} \to 0$). By the sharp joint Hilbert displacement equality `(2.7d)`, matching the target on a finite head either costs $0$ everywhere or blows up to $\infty$ ($\mathrm{RH} \iff C_N = 0\ \forall N \iff \sup_N C_N < \infty$, obeying nested Pythagorean conservation $C_{N_2} - C_{N_1} = \lVert e_{N_2} - e_{N_1}\rVert_{\mathcal{H}}^2$, multi-zero joint Gram certificates $C_N \ge b^{\ast}(G^{(N)})^\dagger b$, and growth rate $\ge 2\beta_{\ast} - 1$ if RH fails), and doubling Schur gains obey $\mathrm{RH} \iff \sum_{j\ge 0}\theta_j = \infty$.
3. **Zero-`log`, scale-native prime and Möbius confinement** (`Lemma D0`, `Theorems D3-L, D3-0+, D3-M`, `§5.2A`): one shared pole-exclusion lemma gives scale-native RH equivalences with no logarithmic chart premise — unsigned in-phase vs. counter-phase prime pairs ($\mathcal{O}_{\mathrm{in}}(U) \le \mathcal{O}_{\mathrm{out}}(U)$), pure-rational $\mathcal{A}_\epsilon(Y)^k \le Y$ and denominator-free pure-integer $K_\epsilon(Y)^k \le Y^{4k+1}$ / $(1 + S_\epsilon(m,k))^{2k} \le m^{k(3k+4)}$, and smooth Möbius energy $\mathcal{E}_\mu(Y)^k \le Y$ for every $m \ge 2$.
4. **Quantitative off-line defect bound & unconditional $7$-way equivalence** (`Theorem 8A`, `Corollary 8A.1`, `§8.1`): $N_{\mathrm{off}}(T, \delta) \le \frac{(1+T^2)^2}{\delta^2}\mathfrak{D}$, mutually independent exclusion of all four impostor classes, and an unconditional $7$-way equivalence linking matrix positivity, tile cavitation, Toeplitz forms, heat flow, and the scale-native confinement ladder.

```
  [Open] Scale-native confinement ladder (§5.2A, shared Lemma D0):
    Rung 0–1 (Thm D3-L): A(log x) < 4√x ev. / pure-rational A_ε(Y)^k ≤ Y / pure-integer K_ε(Y)^k ≤ Y^{4k+1}, S_ε(m,k) / E_{r,λ}(Y) = O(log Y) ──⟹── Z_off = ∅ (RH)
    Rung 2A–2B (Thms D3-0+, D3-M): O_in(U) ≤ O_out(U) i.o. / ∀k≥3, E_μ(Y)^k ≤ Y (all m≥2; C_same ≤ C_cross sufficient) ─────────────────────────⟹── Z_off = ∅ (RH)
    Rung 2C (Thm D3-T): period-completed j_{m,m^3} → 0 / h_{m,m^4} → 0 / τ_m → 0 / sup_N C_N < ∞ / ∑ θ_j = ∞ / cutoff ∑|h_m(n)|/(n+1) bounded ──⟹── Z_off = ∅ (RH)
                                                                                                                                                  ▲
  Open-arity compatibility & unconditional 7-way RH equivalence (§8.1):                                                                           │
    (F1)–(F4) exclude all 4 rival classes; Theorems 2A(1)–(4), R, N, N+, 6(i), 8A, Cor. 8A.1, E(d), D0–D3-T, P1–P2+, Cor. A.3
    ── RH ⟺ no finite native witness ⟺ all-orders PSD ⟺ β_n²>0 ⟺ lim N_jump(S)=∞ ⟺ [S_f(L_i-L_j)]⪰0 ⟺ Rungs 0–2C ⟺ Λ≤0
  Unconditional detector & transport:
    Theorems C, R, N, N+, T, A, A+, Cor. A.2, Cor. 8A.1, D3-L–D3-T ── ¬RH ⟹ finite net-negative witness + charge N(Ω)>0 + C_N blowup (rate ≥ 2β*−1)
```

---

## Independent Verification & Quick Start

All pure-Python suites run with **zero third-party packages** on Python `3.9+` ([`requirements.txt`](requirements.txt) pins `mpmath==1.3.0` for high-precision checks). Every verifier exits nonzero on failure, pairs identities with failing twins (checks that must reject broken statements), and refuses to run under `python3 -O`.

```bash
python3 verify.py          # core Python suites + exact audit + consistency & boundary gates
python3 verify.py --full   # also runs Lean 4, Arb, Z3, and PARI/GP when installed
```

| Toolchain / Suite | Verified count | What it checks |
|---|---|---|
| **Lean 4** (`leanprover/lean4:v4.36.0`, zero Mathlib) | **`78` zero-`sorry` theorems** | Formal kernel for Theorem 2A, Theorem 8A, Theorem E, Theorem T, Theorem 5, Prop. 5A, Theorem 8 (`lean/`) |
| **Stdlib Python exact verifiers** | **`20` suites (`22` `-O` guards)** | Exact integer / `Fraction` checks with failing twins (`46/46` OC, `11/11` sharp displacement, `21/21` PF, `5/5` RA; `scripts/run_exact_audit.py`) |
| **Arb ball arithmetic** (`python-flint>=0.6.0`) | **`21/21` certified enclosures** | Interval-certified tile cavitation (`92/91`), Krawczyk heat-plane folds, $\Xi_\lambda$ enclosures (`scripts/verify_arb_certified.py`) |
| **Z3 SMT adversarial referee** (`z3-solver`) | **`21/21` `unsat`/`sat` checks** | Universal algebraic identities and countermodel separation (`scripts/verify_z3_adversarial.py`) |
| **PARI/GP** (`gp` 2.19+) | **`8/8` arithmetic checks** | Independent prime, Honda valuation, and Dirichlet cross-checks (`scripts/verify_pari_arithmetic.gp`) |
| **Consistency & boundary gates** | **`14/14` (`7/7` failing twins)** | Three-boundary hygiene, sign/base/scene/terminology audits, and TeX parity (`scripts/audit_consistency.py`) |

| Command | Covers |
|---|---|
| `python3 verify.py` | unified core runner (`verify_all.py`, `scripts/run_exact_audit.py`, `scripts/audit_consistency.py`) |
| `python3 verify.py --full` | unified core plus all installed independent toolchains (Lean 4, Arb, Z3, PARI/GP) |
| `python3 verify_all.py --strict` | `§1–§6` core checks (`B1–B15`, failing if `mpmath` checks are skipped) |
| `python3 scripts/run_exact_audit.py` | theorem-indexed audit of all stdlib verification suites and `-O` refusal guards |
| `python3 scripts/audit_consistency.py` | consistency, three-boundary & provenance-sink gate, plus manual-read checklist |
| `python3 -B verify_review.py` | extended high-precision review suite (`§2(3)`, `§5.4–§5.5` staircase and flux law, `§6A`; ~20 min) |

Build the unified PDF locally via `python3 bin/build_tex.py && tectonic -o build build/RH_UNIFIED_MANUSCRIPT.tex`. Reports written to `witnesses/` are untracked; cached heat-plane and chain JSON files in `scripts/` are reproducible from scratch via `scripts/heat_plane_generate.py` and `scripts/chain_cache_generate.py`.

---

## Companion Registers & The `TheCosmicPattern` Ecosystem

| If you are... | Start here |
|---|---|
| **Checking what is proved vs. open** | [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) & [`ORIGINAL_RESULTS.md`](ORIGINAL_RESULTS.md) |
| **Reviewing proofs or running checks** | [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md), [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md), & [`NOTATION.md`](NOTATION.md) |
| **Checking provenance, citations, or errata** | [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md), [`REFERENCES.md`](REFERENCES.md), [`ERRATA.md`](ERRATA.md), [`CHANGELOG.md`](CHANGELOG.md), [`AI_USE.md`](AI_USE.md) |
| **Reporting a defect or contributing** | [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md) & [`CONTRIBUTING.md`](CONTRIBUTING.md) |

**Part of [`TheCosmicPattern`](https://github.com/TheCosmicPattern):** this repository holds the formal proofs, seven standalone papers, and multi-toolchain verification kernel alongside sister repositories for exact-arithmetic neural-weight kernels (`kernels`), first-principles zero-float relational axioms (`axioms`, staged), and standalone applied demonstrators (`dossiers`, staged).

---

*Draft working release · `v7.3.74` · Last updated: `2026-12-06` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
