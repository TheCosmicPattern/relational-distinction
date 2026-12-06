# Found a Problem? — Relational Distinction

> **Draft Products for Whole Assessment (`v7.3.74`, `2026-12-06`):** [`README.md`](README.md) · [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) ([PDF](https://github.com/TheCosmicPattern/relational-distinction/releases/latest)) · [`shipping_pack/`](shipping_pack/) (`7` standalone `.tex` papers) · [`lean/`](lean/) (`78` zero-`sorry` Lean 4 theorems) · [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) (`python3 verify.py`) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · [`ERRATA.md`](ERRATA.md)

**This is the channel.** It exists because opening a pull request is a high bar for a mathematical objection, and the objection is worth far more than its formatting.

This repository develops an unconditional four-law residual homotopy and operator calculus (`Theorem 2A`, `§2`) across eight working vignettes — with the Riemann zeta function and Collatz continuation as flagship stress-tests (neither conjecture is claimed proved). On $\zeta(s)$, it proves an open-arity four-predicate exclusion of all four named rival classes (`(F1)–(F4)`), unconditional $7$-way equivalence, quantitative reflection-defect bounds (**Corollary 8A.1**), finite-witness closure, and scale-native prime, Möbius, and finite-table Báez-Duarte reductions (**Lemma D0**, **Proposition D1**, **Theorems D3-L, D3-0+, D3-M, D3-T**) on classical mathematics alone (`§2, §4, §5.2–§5.2B, §7 item 6, §8.1`).

---

| | |
| :--- | :--- |
| **Where you are** | `OUTSIDE_REPORTS.md` in the **Relational Distinction** repository |
| **What this repository proves & reduces** | Four-law unconditional residual homotopy and self-homologous operator calculus: set/relational packing & composition ($E_\Pi, O_\Pi, E_{gf}, Z\setminus(gf)(X)$ with linear $\ker/\mathrm{coker}/\dim$ specialization), rectangular-square transport $\delta_{GF} = \delta_G F + G'\delta_F$ & graded cochain $\delta^2 = 0$ (generating unipotent conjugation $U(h_Y)\mathcal{T}_f U(h_X)^{-1}$ & parallel-morphism torsor), $G$-invariant dynamic-base splitting & multiplicative character convolution, two-stage composed ambiguity boundaries, sharp joint Hilbert displacement equality `(2.7d)` (finite Gram/Schur certificates & nested Pythagorean conservation), and quantitative transport + compositional Schur elimination (`Theorem 2A(1)–(4)`), base-free minimal packing & offset rerouting (`Proposition 6A.1`), constructive finite-order spectral detectors (`Theorems C, R, N, N+, T`), fixed-tile cavitation (`Theorems 4, A, A+`), zero-`gcd` divisor-poset resolvents (`Theorem E`), scale-native confinement (`Lemma D0, Prop. D1`, pure-rational $\mathcal{A}_\epsilon$ / pure-integer $K_\epsilon, S_\epsilon$ `Theorem D3-L`, unsigned prime-pair balance $\mathcal{O}_{\mathrm{in}}(U) \le \mathcal{O}_{\mathrm{out}}(U)$ `Theorem D3-0+`, smooth seked Möbius $\mathcal{E}_\mu(Y)^k \le Y$ for all $m \ge 2$ `Theorem D3-M`, and period-completed $j_{m,m^3} \to 0$, $0$-vs.-$\infty$ head-cost dichotomy $C_N$, & cumulative Schur gains $\sum\theta_j = \infty$ `Theorem D3-T`), prime-side radix/Frobenius & all-order theta-cell flux (`Theorems P1, P2, P2+`), open-arity compatibility, quantitative reflection-defect bounds (`Corollary 8A.1`), unconditional $7$-way RH equivalence (§8.1), and unconditional Collatz continuation, unipotent diagonalization, and general odd-$a$ duality (`Theorem 5, Proposition 5A`). |
| **Full manuscript** | [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) |
| **What is proved and what is open** | [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) |
| **Verification ledger & commands** | [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md) (`python3 verify.py` / `--full`) |
| **Provenance & external standing** | [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md) |
| **Recorded defects** | [`ERRATA.md`](ERRATA.md) |

---

## How to Report

1. **Open an issue.** Say what is wrong and where. A file and a line number is ideal; a paragraph in your own words is fine.
2. **A counterexample needs no prose.** If you have inputs that break a stated claim, the inputs *are* the whole report.
3. **You do not have to be sure.** A suspicion with a reason attached is useful. Say which it is and it will be filed accordingly rather than overstated.
4. **The most valuable report attacks a standing label.** Each piece in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) carries a word saying what kind of warrant it claims. If something labelled **unconditional** turns out to lean on an unproved assumption, that is the single most useful thing you can send.
5. **Reporting that a check itself is wrong is a report.** The checks are the executable evidence here, so a vacuous or broken check is a more serious defect than a broken claim.

---

## What Will Happen to It

It goes into [`ERRATA.md`](ERRATA.md) together with the evidence for it, whether or not it gets fixed, and whether or not it is comfortable. Entries there are kept permanently after they are fixed rather than deleted.

## Before You Write

Two things will save you time:

- **[`ERRATA.md`](ERRATA.md)** — previous defects and self-caught objections are recorded there with their grounds.
- **[`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md)** — every computationally testable claim ships with a reproducible command; running `python3 verify.py` is the fastest way to separate a real defect from a misreading.

---

## Scope of the Claim

**This, and nothing beyond it:** unconditional proofs of every stated theorem in `RH_UNIFIED_MANUSCRIPT.md`, open-arity four-predicate named-rival exclusion (`(F1)`–`(F4)`), unconditional $7$-way RH equivalence, quantitative reflection-defect bounds (`Corollary 8A.1`), finite-witness closure (§8.1, retaining $d\nu_1$), and self-contained global prime-side coupling reductions (**Lemma D0, Prop. D1, Theorems D3-L, D3-0+, D3-M, D3-T, 1A, E(d), P1–P2+**). External standing and historical comparator context live in [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md).

If you find a stronger claim asserted anywhere in these files — in a title, an abstract, a commit message, a comment — that is itself a defect, and reporting it is as useful as reporting a broken proof. The reverse is also worth reporting: a claim typed weaker than its own proof supports wastes a reader's time in the other direction.

---

*Draft working release · `v7.3.74` · Last updated: `2026-12-06` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
