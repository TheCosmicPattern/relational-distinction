# What Is Proved, and What Is Open — Relational Distinction

> **Draft Products for Whole Assessment (`v7.3.74`, `2026-12-06`):** [`README.md`](README.md) · [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) ([PDF](https://github.com/TheCosmicPattern/relational-distinction/releases/latest)) · [`shipping_pack/`](shipping_pack/) (`7` standalone `.tex` papers) · [`lean/`](lean/) (`72` zero-`sorry` Lean 4 theorems) · [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) (`python3 verify.py`) · [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · [`ERRATA.md`](ERRATA.md)

**Every result in this repository carries its mathematical standing directly in its own statement line.** You should never have to work out whether something is proved unconditionally, proved conditionally as a reduction to an explicit open statement, or measured on finite inputs. This page is the index of those standings.

This repository develops an unconditional four-law residual homotopy and operator calculus (`Theorem 2A`, `§2`) tested across eight working vignettes — with the Riemann zeta function and Collatz continuation as its flagship stress-tests (neither conjecture is claimed proved). On $\zeta(s)$, it proves an **open-arity Global Compatibility Potential on $\mathcal{A}$ whose four-predicate realization `(F1)–(F4)` excludes all four named rival classes, an unconditional $7$-way finite-witness equivalence, quantitative reflection-defect bounds (`Corollary 8A.1`), and scale-native prime, Möbius, and finite-table Báez-Duarte confinement equivalences (`Lemma D0`, `Proposition D1`, `Theorems D3-L, D3-0+, D3-M, D3-T`)**, while isolating the open global analytic coupling target cleanly in `§4`, `§5.2–§5.2B`, `§7 item 6`, and `§8.1`.

---

| | |
| :--- | :--- |
| **Where you are** | `OPEN_STATEMENTS.md` in the **Relational Distinction** repository |
| **What this repository proves & reduces** | Four-law unconditional residual homotopy and self-homologous operator calculus: set/relational packing & composition ($E_\Pi, O_\Pi, E_{gf}, Z\setminus(gf)(X)$ with linear $\ker/\mathrm{coker}/\dim$ specialization), rectangular-square transport $\delta_{GF} = \delta_G F + G'\delta_F$ & graded cochain $\delta^2 = 0$ (generating unipotent conjugation $U(h_Y)\mathcal{T}_f U(h_X)^{-1}$ & parallel-morphism torsor), $G$-invariant dynamic-base splitting & multiplicative character convolution, two-stage composed ambiguity boundaries, Hilbert displacement law `(2.7d)`, and Level-3 quantitative transport + compositional Schur elimination (`Theorem 2A(1)–(4)`), base-free minimal packing & offset rerouting (`Proposition 6A.1`), constructive finite-order spectral detectors (`Theorems C, R, N, N+, T`), fixed-tile cavitation (`Theorems 4, A, A+`), zero-`gcd` divisor-poset resolvents (`Theorem E`), scale-native prime, Möbius, & Báez-Duarte confinement (`Lemma D0, Prop. D1, Theorems D3-L, D3-0+, D3-M, D3-T`, zero `log`-chart premise), prime-side radix/Frobenius & all-order theta-cell flux (`Theorems P1–P2+`), open-arity compatibility, quantitative reflection-defect bounds (`Corollary 8A.1`), unconditional $7$-way RH equivalence (§8.1), and unconditional Collatz continuation, unipotent diagonalization, and duality (`Theorem 5, Proposition 5A`), accompanied by seven standalone `.tex` companion papers in `shipping_pack/`. |
| **Full manuscript** | [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) |
| **Verification ledger & live counts** | [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) (`python3 verify.py` / `--full`) |
| **Provenance & external standing** | [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md) |
| **Recorded defects** | [`ERRATA.md`](ERRATA.md) |
| **Reporting objections** | [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md) |

---

## Standing Labels

| label | what it means |
| :--- | :--- |
| **unconditional** | Proved in the manuscript from classical mathematics; any cited external theorem is named explicitly in the statement. Scripts check exact finite instances, not infinite analytic claims. |
| **reduction** | Proves an implication from an explicitly named open statement; the open statement is always named, never implied. |
| **measured** | A computation at stated precision reproducible by a given command. Never used as a proof. |
| **imported** | Relied on from cited classical literature rather than re-proved. |

---

## Result Index (15 Pieces)

Live pass counts, evidence classes, and exact command lines for every script below are maintained in [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) and Appendix A of the manuscript.

| piece | tier | standing | status | companion checks |
| :--- | :--- | :--- | :--- | :--- |
| Open-Arity Compatibility & Equivalence Certificate (§4, §5.2–§5.2B, §8.1) | II / III | **unconditional** open-arity compatibility `(F1)–(F4)` on $\mathcal{A}$ excluding all four named rival classes, $7$-way RH equivalence, reciprocal reflection identity & `Corollary 8A.1`, & finite-witness closure; **reduction** of RH across the scale-native confinement ladder (`Theorem D3-L` width-free $A(\log x) < 4\sqrt x$, one-sided pure-rational $\mathcal{A}_\epsilon(Y)^k \le Y$ / pure-integer $K_\epsilon(Y)^k \le Y^{4k+1}, S_\epsilon(m,k)$ & 2-interval tent $\mathcal{E}_{r,\lambda}(Y) = O(\log Y)$; `Theorem D3-0+` unsigned $\mathcal{O}_{\mathrm{in}} \le \mathcal{O}_{\mathrm{out}}$; `Theorem D3-M` smooth seked $\mathcal{E}_\mu(Y)^k \le Y$ for all $m \ge 2$, $\mathcal{C}_{\mathrm{same}} \le \mathcal{C}_{\mathrm{cross}}$ sufficient; `Theorem D3-T` period-completed $j_{m,m^3} \to 0$, $0$-vs.-$\infty$ head-cost dichotomy $\sup_N C_N < \infty$, & cumulative Schur gains $\sum\theta_j = \infty$) alongside `Theorems 1A, E(d), Prop. D1`; open global coupling theorem named in §7 item 6 & §8.1 | `READY` | `python3 verify.py` (`--full`) |
| Lemma D0, Prop. D1, & Theorems D3-L, D3-0+, D3-M, D3-T (§5.2A) | II | **unconditional, exact** — scale-native confinement ladder: shared pole-exclusion `Lemma D0`; nonsymmetric cross-split, bounded horizon angle $\theta(b)$, & two-copy $C_F^1$-admissible offset lift ($\mathcal{E}_{\mathrm{loc}}\equiv 0$, `Prop. D1`); width-free prime primitive $L(t)$, $Q_L \leftrightarrow Q_M$ bridge, one-sided pure-rational Mertens $\mathcal{A}_\epsilon(Y)$ / pure-integer $K_\epsilon(Y), S_\epsilon(m,k)$ & 2-interval tent $D_r = \Delta_r^2 L$ (`D3-L`); reference-free $7$-lobe unsigned prime-pair conservation $\mathcal{E}+\mathcal{O}_{\mathrm{out}}=\mathcal{D}+\mathcal{O}_{\mathrm{in}}$ ($\mathrm{RH} \iff \mathcal{O}_{\mathrm{in}}(U) \le \mathcal{O}_{\mathrm{out}}(U)$ i.o., `D3-0+`); smooth seked Möbius conservation $\mathcal{E}_\mu+\mathcal{C}_{\mathrm{cross}}=\mathcal{D}_\mu+\mathcal{C}_{\mathrm{same}}$ for all $m \ge 2$ ($\mathrm{RH} \iff \forall k \ge 3,\ \mathcal{E}_\mu(Y)^k \le Y$; $\mathcal{C}_{\mathrm{same}} \le \mathcal{C}_{\mathrm{cross}}$ sufficient, `D3-M`); and floor-difference cocycle $\zeta(s+1)/\zeta(s)$, $J_2$ period-completed $j_{m,m^3} \to 0$ ($\lvert d_m^2 - j_{m,K}\rvert \le \frac{2m^5}{(K+1)(K+2)}$), full-carrier completeness $V = \mathcal{H}$, exact $0$-vs.-$\infty$ head-cost dichotomy $C_N$, tail eversion & cutoff equivalence, and doubling Schur gains $\sum\theta_j = \infty$ (`D3-T(1)–(8)`) | `READY` | `scripts/verify_nonsymmetric_differential_exact.py`; `scripts/verify_prime_lattice_flux_exact.py`; `lean/ResidualObstruction/NonsymmetricPrimeFlux.lean` |
| Theorems P1, P2 & P2+ (§5.2B) | II | **unconditional, exact** — radix-cycle unitary-permutation determinant identity $\det(I-zU_{p,b})=(1-z^L)^c$ & Euler–Mellin recovery, local-positivity no-go, reciprocal mass peeling, $S_3$ Frobenius / Dedekind cubic splitting, all-$r$ multilinearity proof of $A_r(a;X)$, uniform positivity $Q_r(a;X)\ge 1-\tfrac{\pi^2}{4X}>0$, $\chi_3^2$ expectation & exact limit $Q_\infty(X)=e^{-\pi^2/(4X)}$, non-asymptotic & $O(1/r)$ bounds, & Remark P2.1 | `READY` | `scripts/verify_prime_lattice_flux_exact.py`; `lean/ResidualObstruction/NonsymmetricPrimeFlux.lean` |
| Theorems A & A+ (§5.1) | II | **unconditional** — every finite tile's Hankel tower has a strictly negative direction; nested tiles obey $N_{\mathrm{jump}}(S)\le N_{\mathrm{jump}}(T)$; `Corollary A.3` gives $0\le 1-C_S(s)\le (m_{\min}-1)^{1-s}/(s-1)$, operator bound $K_N/(m_{\min}-1)$, Weyl inertia stability, & $\text{RH} \iff \lim_{m_{\min}(S)\to\infty} N_{\mathrm{jump}}(S) = \infty$ | `READY` | `scripts/verify_matrix_inverse_continuation_exact.py`; `scripts/verify_progression_mean.py`; `scripts/verify_obstruction_calculus_exact.py` |
| §6C: Lemma A.0 and Theorem A on Dirichlet $L$-functions | II | **unconditional** — progression mean for every nonprincipal character; tile exclusion for real primitive characters with $L(\tfrac12, \chi) \ne 0$ | `READY` | `scripts/verify_progression_mean.py` (**measured**) |
| Three continuity laws, Theorem 2A(1)–(4), Cor. 2A.1, Prop. 6A.1 & Theorem E (§2, §5.2, §6A) | II | **unconditional, exact** — residual `(2.4)`, scene `(2.5)`, & base `(2.5b)` continuity, set/relational packing & composition ($E_\Pi, O_\Pi, E_{gf}, Z\setminus(gf)(X)$), rectangular-square transport `(2.5a)` & graded $\delta^2 = 0$, $G$-invariant dynamic-base splitting $\mathcal{P}_{\mathbf{d}}$ & character convolution `(2.7c)`, two-stage $B(R\circ p, H)$ `(2.7a)`, Hilbert displacement law `(2.7d)`, Level-3 quantitative transport & compositional Schur `(2.7b)`, base-free minimal packing & offset rerouting (`Prop. 6A.1`), zero-`gcd` divisor-poset resolvent, local/global Schur fold, & relational difference reading (`Theorem E(d)`) | `READY` | `scripts/verify_continuity_laws.py`; `scripts/verify_obstruction_calculus_exact.py`; `scripts/verify_relational_arithmetic.py`; `scripts/verify_z3_adversarial.py`; `scripts/verify_arb_certified.py`; `scripts/verify_pari_arithmetic.gp`; `lean/ResidualObstruction/` |
| Theorem 8A, Reciprocal Identity & Corollary 8A.1 (§8.1) | II | **unconditional, exact** — $V_4$ orthogonal idempotents $P_{\epsilon,\delta}$, quadratic syzygy, $J_{\mathrm{amb}}$ vs. $J_{\mathrm{pair}}$ & $\widehat{J}(\rho)$, reciprocal reflection identity $\mathfrak{D}=\tfrac12\sum\lvert\rho\rvert^{-2}-C_\xi=\lVert P_- u\rVert^2$, quantitative off-line count bound $N_{\mathrm{off}}(T,\delta)\le\frac{(1+T^2)^2}{\delta^2}\mathfrak{D}$, compactified $X(\rho) = 4\pi^2/t(\rho)$, & universal four-way / zeta-specific six-way equivalences | `READY` | `scripts/verify_obstruction_calculus_exact.py`; `scripts/multiway_closure.py`; `lean/ResidualObstruction/V4Projectors.lean` |
| Theorems C, R, N, N+ — the detector (§5.3) | II | **unconditional** — $\neg\text{RH}$ leaves a finite net-negative native witness via explicit real polynomial $P_M$ (`Theorem C`), direct contrapositive atom recognition (`Theorem R`), exact negative-index saturation (`Theorem N`), and explicit degree threshold (`Theorem N+`) | `READY` | `scripts/verify_obstruction_transfer_exact.py`; `scripts/verify_sharpenings_exact.py` |
| Theorem 1′ (§3) | II | **unconditional** — balanced-window criterion at arbitrarily large height | `READY` | `verify_all.py` (`B1`); `scripts/window_criterion.py` |
| Lemma 2 (§4) | II | **unconditional, exact** — height-$h$ Honda valuation $v_p(c_{1+mq}) = m(p^h - p)/(p - 1)$ and leading digit $(-1)^{m(h+1)}$ | `READY` | `scripts/honda_height_h_exact.py`; `scripts/verify_sharpenings_exact.py`; `scripts/verify_pari_arithmetic.gp` |
| Theorem 4 (§5.1) | II | **unconditional as an implication from the native positive carrier** (equated to $Z_{\mathrm{off}} = \varnothing$ in §8.1) to explicit failing degrees $\le 8, 18, 30, 38, 53, 64$ (observed $7, 16, 26, 34, 47, 56$) and $\le 128$ for $\{2,3,5,7\}$ (enclosed at `92/91`); `Corollary A.1` is an adaptive finite certificate needing neither hypothesis | `READY` | `verify_all.py` (`B10`–`B12`); `scripts/verify_theorem4_family.py`; `scripts/verify_theorem4_joined.py`; `scripts/verify_tile_orders_enclosed.py`; `scripts/verify_arb_certified.py` |
| Theorem 5 (§6) | II | **unconditional, exact** — Collatz all-scope continuation along repeated words, variable-word triangular transport, strict scope-2 descent off cycles for odd $1 \le q \le 2^k$, and autonomous residual permutation $t_{r+1} \equiv W^{-1} t_r \pmod\mu$ | `READY` | `scripts/verify_allscope_collatz.py`; `scripts/verify_obstruction_calculus_exact.py`; `lean/ResidualObstruction/CollatzDuality.lean` |
| Proposition 5A (§6) | II | **unconditional, exact** — generalized odd-$a$ involution duality (parity cancels iff $2q = a - 1$, homogeneous uniquely at $(3,1)$), universal square settling across both signs of $\mu$, elementary $B = 1$ anchor descent, and pure-order downward inversion count | `READY` | `scripts/verify_collatz_duality_and_order_exact.py`; `lean/ResidualObstruction/CollatzDuality.lean` |
| Theorems 6–8 (§6B) | II | **unconditional** — constructive detection, transfer principle, and independence of indistinguishability and incompatibility (including arbitrary base-$b$ zero-sum hyperplanes attaining $1/b$ on $(\mathbb{Z}/b\mathbb{Z})^n$) | `READY` | `scripts/verify_detection_scene.py`; `scripts/verify_exclusions_and_cycles_exact.py` |
| Theorem F (§3) | II | **unconditional; diagnostic equality** — $\sup_\rho\mathrm{Re}\,\rho$ is the reciprocal root growth of the derivative ladder; supplies no inequality by itself | `READY` | analytic proof in §3; measured in `scripts/flow_law.py` |

`READY` denotes release-readiness for public mathematical review (statement, proof or named citation, and reproducible check in place), not independent journal peer review.

---

## Tier Definitions

| tier | meaning |
| :--- | :--- |
| **II** | A self-contained mathematical result. |
| **III** | A programme result whose final step rests on an explicitly named open statement. |

Where any summary here differs from `RH_UNIFIED_MANUSCRIPT.md`, the manuscript governs.

---

*Draft working release · `v7.3.74` · Last updated: `2026-12-06` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
