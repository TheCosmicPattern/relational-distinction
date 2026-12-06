# Residual Continuation, Residual Homotopy, and Constructive Obstruction

> **Scope & Non-Claims:** This repository does **not** claim a proof of the Riemann Hypothesis or the Collatz conjecture. It develops an unconditional four-law residual homotopy and self-homologous operator calculus (**Theorem 2A**) together with constructive finite-order spectral detectors, equivalence circuits, and explicit scale-native reductions — keeping every proved theorem, equivalence, and open analytic coupling target (`OPEN_STATEMENTS.md`, `§7`) strictly separated.

**Four sharpest unconditional headline results:**
1. **Universal fixed-tile Hankel cavitation & monotone tile order** (`Theorems 4, A, A+`, `Cor. A.3`, `§5.1`): every finite Euler, square-free, or mixed prime tile fails positivity at a finite order $N_{\mathrm{jump}}(S) < \infty$ (`8..128` proved on positive carrier, `92/91` Arb-enclosed), with monotone tile order $N_{\mathrm{jump}}(S) \le N_{\mathrm{jump}}(T)$ and $\mathrm{RH} \iff \lim_{m_{\min}(S)\to\infty} N_{\mathrm{jump}}(S) = \infty$.
2. **Period-completed Báez-Duarte $m^3$ confinement & exact $0$-vs.-$\infty$ head-cost dichotomy** (`Theorem D3-T`, `§5.2A`): Jordan-totient period completion cuts finite-table scope to $m^3$ ($\lvert d_m^2 - j_{m,K}\rvert \le \frac{2m^5}{(K+1)(K+2)} \implies \mathrm{RH} \iff j_{m,m^3} \to 0$), Theorem 2A(4)'s Hilbert displacement law forces $\mathrm{RH} \iff C_N = 0\ \forall N \iff \sup_N C_N < \infty$ (with blowup rate $\ge 2\beta_{\ast} - 1$ under $\lnot\mathrm{RH}$), and doubling Schur gains obey $\mathrm{RH} \iff \sum_{j\ge 0}\theta_j = \infty$.
3. **Scale-native prime-pair, pure-rational/pure-integer Mertens, & smooth seked Möbius confinement** (`Lemma D0`, `Theorems D3-L, D3-0+, D3-M`, `§5.2A`): zero-`log` multiplicative-scale RH equivalences via unsigned prime-pair channels ($\mathcal{O}_{\mathrm{in}}(U) \le \mathcal{O}_{\mathrm{out}}(U)$), pure-rational $\mathcal{A}_\epsilon(Y)^k \le Y$ and pure-integer $K_\epsilon(Y)^k \le Y^{4k+1}$ / $(1 + S_\epsilon(m,k))^{2k} \le m^{k(3k+4)}$, and smooth seked Möbius energy $\mathcal{E}_\mu(Y)^k \le Y$ for all $m \ge 2$.
4. **Quantitative reflection-defect bound & open-arity rival exclusion** (`Theorem 8A`, `Corollary 8A.1`, `§8.1`): $N_{\mathrm{off}}(T, \delta) \le \frac{(1+T^2)^2}{\delta^2}\mathfrak{D}$, independent exclusion of all four non-gauge rival classes ($f_{\mathrm{DH}}/F_5/\Xi_\lambda$, $M_S$, $F_{\tau<0}$, $D_\delta$), and the unconditional $7$-way RH equivalence.

**Verified `python3 verify.py --full` counts & toolchains:** `72` zero-`sorry` Lean 4 theorems (`leanprover/lean4:v4.36.0`), `19` stdlib Python suites (`21` `-O` refusal guards; `46/46` OC, `21/21` PF, `5/5` RA), `21/21` Arb ball enclosures (`python-flint>=0.6.0`), `21/21` Z3 SMT checks (`z3-solver`), `8/8` PARI/GP checks (`gp` 2.19+), and `14/14` adversarial consistency gates (Python `3.9+`, `mpmath==1.3.0`).

**10-Second Quick Start:**
```bash
python3 verify.py          # core Python suites + exact audit + consistency & boundary gate
python3 verify.py --full   # also runs Lean 4, Arb, Z3, and PARI/GP when installed
```

**Where to Start Reading (Direct Domain Entry Points):**
- **Seven standalone LaTeX companion papers (`shipping_pack/`):** [`obstruction_calculus_and_finite_witnesses.tex`](shipping_pack/obstruction_calculus_and_finite_witnesses.tex), [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex), [`theta_cell_flux_and_euler_mellin.tex`](shipping_pack/theta_cell_flux_and_euler_mellin.tex), [`stieltjes_jacobi_chain_identities.tex`](shipping_pack/stieltjes_jacobi_chain_identities.tex), [`heat_plane_folds_and_column_tables.tex`](shipping_pack/heat_plane_folds_and_column_tables.tex), [`obstruction_persistence_and_gram_phase.tex`](shipping_pack/obstruction_persistence_and_gram_phase.tex), and [`collatz_continuation_duality_and_order.tex`](shipping_pack/collatz_continuation_duality_and_order.tex).
- **Unified flagship overview ([`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md)):** sections `§§1–8.1` + Appendix A + inline References. Build the PDF locally via `python3 bin/build_tex.py && tectonic -o build build/RH_UNIFIED_MANUSCRIPT.tex`.
- **Single-source companion registers:** per-theorem verification inventory and exact suite counts live in [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) (and Appendix A of the manuscript); provenance, external standing, and historical comparators live in [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md); open analytic frontier items live in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md); recorded defects live in [`ERRATA.md`](ERRATA.md).

---

## Architecture Overview (`v7.3.74`)

### 1. Four-Law Residual Homotopy & Self-Homologous Operator Calculus (`§2`, `Theorem 2A(1)–(4)`)
When two co-present actions on one object are paired (summed, reflected, commuted, conjugated, or taken in quotient), their shared bulk cancels identically and their residual difference precipitates out as the exact invariant that neither action isolates alone. Across transitions $X \xrightarrow{(\pi, r)} Y$, **the three continuity laws** — residual `(2.4)`, scene `(2.5)`, and base `(2.5b)` (`§2`) — organize **Theorem 2A(1)–(4)**: **(1)** set/relational fiber-pair packing $E_\Pi = \bigcap_i E_{\pi_i}$ and disjoint omitted-target composition $Z \setminus (gf)(X) = (Z\setminus g(Y)) \sqcup (g(Y)\setminus g(f(X)))$ (with linear $\ker/\operatorname{coker}/\dim$ and the 6-term sequence as a vector-space corollary), congruence descent, block contraction, and invertible modulation conjugation $E'_a = U_X E_a^X U_X^{-1}$; **(2)** rectangular-square transport $\delta_{GF} = \delta_G F + G'\delta_F$ and graded differential $\delta^2 = 0$ (specializing to unipotent section-change conjugation $\mathcal{T}'_f = U(h_Y)\mathcal{T}_f U(h_X)^{-1}$, parallel-morphism torsors, and operator intertwiner Leibniz); **(3)** $G$-invariant dynamic-base splitting $\mathcal{P}_{\mathbf{d}}$ and multiplicative character convolution $P_\eta(xy) = \sum_{\chi\psi=\eta} x_\chi y_\psi$; and **(4)** two-stage ambiguity boundaries $B(R\circ p, H)$, the Hilbert displacement law `(2.7d)`, quantitative obstruction transport, and compositional Schur elimination $S_y(S_x(M)) = S_{x,y}(M)$.

| domain | paired actions | what cancels identically | surviving precipitate |
|---|---|---|---|
| **Zeta / idele norm** (`§1`, `(1.2)`) | $\Phi(s) + s(s-1)F(s)$ | $\zeta'/\zeta$ (prime bulk) | $G_\infty(s) = \tfrac1s - 1 + (1+\gamma)s + \tfrac12\psi(\tfrac s2) - \tfrac12\log\pi$ |
| **Critical strip ($V_4$)** (`§1`, `§8.1`, Thm 8A) | $C(\rho)=\bar\rho$, $V(\rho)=1-\bar\rho$ ($R=CV$) | ambient coordinates of $\rho = a+ib$ | projectors $P_{\epsilon,\delta} = \tfrac14(I+\epsilon C)(I+\delta V)$: $\tfrac12$, $a-\tfrac12$, $ib$, $-2b(a-\tfrac12)$; $J_{\mathrm{pair}} = 16y_1^2y_2^2$ |
| **Euler tiles vs. full product** (`§5.1`, Thms A, A+, Cor. A.3) | native $A_Z$ vs. tile $A_{M_S}$ | shared native positive spectrum | missing-prime progression $\{1+nQ\}$ forcing finite cavitation $N_{\mathrm{jump}}(S) < \infty$; restoring all primes removes dial aliases via $p^a\ne q^b$, with $N_{\mathrm{jump}}(S)\to\infty$ RH-equivalent |
| **Heat flow / fold horizon** (`§5.5`) | $\tau_{\ast}+D$ vs. $\tau_{\ast}-D$ (and $g\to 0$) | external zero rest $-4gR$; offset $D$ | one-way seam $dg/d\tau = 2$; $\cos(\pi\rho s)\cosh(\pi\rho\varepsilon) = 1$ |
| **Collatz duality & scene law** (`§6`, Thm 5, Prop. 5A) | $T_{a,q}+\overline{T}_{a,q}$; $B_{uv}-B_{vu}$; $\Delta+\overline{\Delta}$ | parity branching (iff $2q=a-1$); prefix/suffix bulk; start $u$ | $(q-\tfrac{a-1}{2})((x\bmod 2)-\tfrac12)$ (homogeneous uniquely at $(3,1)$); $\mu_u\mu_v(\alpha_v-\alpha_u)$; $\mu = 2^L - 3^k$ |
| **Minimal packing & rerouting** (`§6A`, Prop. 6A.1) | offset-pinned syndromes $s_a - s_b$ (arbitrary ring/base $R$) | message moment $m$ | base-free balance $(b - a)p$; barycentric $\sum c_i s_{a_i} = m$; $\mathrm{Ham}(r,q)$ & $[n,n-r,r+1]_q$ |
| **Holonomy / $n$-reader loop** (`§6B`) | $n$ local unitary gauges around a cycle | all $(n-1)$-path phases | loop holonomy $\theta$ in $\det G = 2r^n[T_n(\tfrac1{2r}) - (-1)^n\cos\theta]$, threshold $r=\tfrac12$ |
| **Honda formal group** (`§4`, Lemma 2) | Frobenius shift $F(X^{p^h})/p$ vs. series | lower-height $p$-adic carries | exact valuation $m\frac{p^h-p}{p-1}$ and leading digit $(-1)^{m(h+1)}$ |

### 2. Five-Stage Open-Arity Compatibility, Scale-Native Confinement Ladder, and Equivalence Architecture (`§5.2A`, `§8.1`)
On the ambient class $\mathcal{A}$ over the idele-class norm $C_F \twoheadrightarrow \mathbb{R}_{>0}$, the manuscript organizes its results across five stages (**Compatibility $\to$ Detection $\to$ Transfer $\to$ Closure $\to$ Reconstruction**) governed by $\text{Compatibility} \ne \text{Positivity}$, $\text{Detection} \ne \text{Exclusion}$, and $\text{Exclusion of named rivals} \ne \text{Exclusion of every obstruction}$. The four-predicate realization `(F1)–(F4)` of the open-arity Global Compatibility Potential $\mathcal{C}$ independently excludes all four named rival classes ($f_{\mathrm{DH}}/F_5/\Xi_\lambda$, $M_S$, $F_{\tau<0}$, $D_\delta$), establishes unconditionally the $7$-way RH equivalence, quantitative reflection-defect bound (**Corollary 8A.1**), and finite-witness characterization, and compresses prime, Möbius, and Báez-Duarte confinement into **one shared pole-exclusion lemma (`Lemma D0`)** and **four scale-native theorems** (`§5.2A`, zero `log`-chart premise): width-free $L(t)$, pure-rational $\mathcal{A}_\epsilon(Y)$ & pure-integer $K_\epsilon(Y), S_\epsilon(m,k)$ (Rung 0) and 2-interval tent $D_r$ / 1-cell $\mathcal{A}_{1,\epsilon}(Y)$ (Rung 1, **Theorem D3-L**), reference-free prime-pair balance $\mathcal{O}_{\mathrm{in}}(U) \le \mathcal{O}_{\mathrm{out}}(U)$ (Rung 2A, **Theorem D3-0+**), smooth seked Möbius $\mathcal{E}_\mu(Y)^k \le Y$ for all $m \ge 2$ (Rung 2B, **Theorem D3-M**), and tessellating floor-difference cocycle, $J_2$ period-completed $j_{m,m^3} \to 0$, $0$-vs.-$\infty$ head-cost dichotomy $C_N$, and cumulative Schur gains $\sum\theta_j = \infty$ (Rung 2C, **Theorem D3-T**) (full dependency graph in [`ORIGINAL_RESULTS.md`](ORIGINAL_RESULTS.md)).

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

## Quick Start & Verification

Environment specification: [`requirements.txt`](requirements.txt) (Python 3.9+ standard library suffices for all pure-Python verification suites; `mpmath==1.3.0` is pinned for high-precision checks). Authoritative per-suite counts, evidence classes, and standalone commands are maintained in [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) and Appendix A of [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md).

| command | covers |
|---|---|
| `python3 verify.py` | unified core runner (`verify_all.py`, `scripts/run_exact_audit.py`, `scripts/audit_consistency.py`) |
| `python3 verify.py --full` | unified core plus all installed independent toolchains (Lean 4 `lean/`, Arb `verify_arb_certified.py`, Z3 `verify_z3_adversarial.py`, PARI/GP `verify_pari_arithmetic.gp`) |
| `python3 verify_all.py --strict` | §1–§6 core checks (B1–B15, failing if `mpmath` checks are skipped) |
| `python3 scripts/run_exact_audit.py` | theorem-indexed audit of all stdlib verification suites and `-O` refusal guards (`witnesses/exact_verifiers_report.json`) |
| `python3 scripts/audit_consistency.py` | consistency, three-boundary & provenance-sink gate, plus manual-read checklist |
| `python3 -B verify_review.py` | extended high-precision review suite (§2(3), §5.4–§5.5 staircase and flux law, §6A; ~20 min) |

Each standalone verifier exits nonzero on failure, pairs identities with failing twins, and refuses to run under `python3 -O`. Reports written to `witnesses/` are untracked; cached heat-plane and chain JSONs in `scripts/` are reproducible from scratch via `scripts/heat_plane_generate.py` and `scripts/chain_cache_generate.py`.

---

## Repository Layout

- **Mathematics:** [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md), [`NOTATION.md`](NOTATION.md), and seven self-contained LaTeX companion papers in `shipping_pack/`:
  - [`obstruction_calculus_and_finite_witnesses.tex`](shipping_pack/obstruction_calculus_and_finite_witnesses.tex) (4-law Theorem 2A, Theorem 8A, $V_4$ syzygies, five-stage spectral obstruction architecture)
  - [`honda_valuation_and_fixed_tile_exclusion.tex`](shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex) (Lemma 2, CM arithmetic core, Theorems A & A+, Theorems T/R/C/N)
  - [`theta_cell_flux_and_euler_mellin.tex`](shipping_pack/theta_cell_flux_and_euler_mellin.tex) (Theorems P1, P2, P2+ & Remark P2.1: radix Euler–Mellin, $S_3$ Frobenius, all-$r$ $\chi_3^2$ theta-cell flux)
  - [`stieltjes_jacobi_chain_identities.tex`](shipping_pack/stieltjes_jacobi_chain_identities.tex) (bond-flux identities, Sturm count, parity-tower step, site-cut self-energy)
  - [`heat_plane_folds_and_column_tables.tex`](shipping_pack/heat_plane_folds_and_column_tables.tex) (heat-plane pairwise ODE, $m$-fold Hermite unfolding, error-propagation bounds, certified Arb fold/column tables)
  - [`obstruction_persistence_and_gram_phase.tex`](shipping_pack/obstruction_persistence_and_gram_phase.tex) (persistence trichotomy, $n$-reader Gram threshold $r \le \tfrac12$, Theorem 8)
  - [`collatz_continuation_duality_and_order.tex`](shipping_pack/collatz_continuation_duality_and_order.tex) (Theorem 5, Proposition 5A, scene law, affine exchange triangle, necklace cycle reduction)
- **Verification inventory:** [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md), `verify.py`, `scripts/`, `lean/`.
- **Provenance & standing sink:** [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md), [`AI_USE.md`](AI_USE.md), [`ERRATA.md`](ERRATA.md), [`CHANGELOG.md`](CHANGELOG.md), [`REFERENCES.md`](REFERENCES.md).
- **Reader & contribution guides:** [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md), [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md), [`ORIGINAL_RESULTS.md`](ORIGINAL_RESULTS.md), [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md), [`CONTRIBUTING.md`](CONTRIBUTING.md).
