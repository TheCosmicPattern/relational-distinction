# Found a Problem? — Relational Distinction

> **Draft Products for Whole Assessment (`v7.3.77`, updated `2026-12-14`):** [`README.md`](README.md) · [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) ([PDF](https://github.com/TheCosmicPattern/relational-distinction/releases/tag/v7.3.77)) · [`shipping_pack/`](shipping_pack/) (`7` standalone `.tex` papers) · [`lean/`](lean/README.md) (`147` zero-`sorry` Lean 4 theorems) · [`RESULTS.md`](RESULTS.md) (`python3 verify.py`) · [`ERRATA.md`](ERRATA.md)

[Report a problem on GitHub](https://github.com/TheCosmicPattern/relational-distinction/issues/new) or [find an existing report](https://github.com/TheCosmicPattern/relational-distinction/issues). A file, the passage you questioned and the reason are enough. If you found a counterexample, send the inputs.

| | |
| :--- | :--- |
| **Where you are** | `OUTSIDE_REPORTS.md` in the **Relational Distinction** repository |
| **Full monograph** | [`RH_UNIFIED_MANUSCRIPT.md`](RH_UNIFIED_MANUSCRIPT.md) (self-standing monograph; 7 standalone extracts in [`shipping_pack/`](shipping_pack/)) |
| **What is proved, what is open, and the command that tests each part** | [`RESULTS.md`](RESULTS.md) (every result with its standing; the open frontier; `python3 verify.py` / `--full`) |
| **Cited classical literature** | [`REFERENCES.md`](REFERENCES.md) |
| **Recorded defects** | [`ERRATA.md`](ERRATA.md) |

---

## How to Report

1. **Identify the edition.** A link to the passage, a commit, or the page of a tagged PDF lets someone check the same claim you saw.
2. **A counterexample needs no prose.** If you have inputs that break a stated claim, the inputs *are* the whole report.
3. **You do not have to be sure.** A suspicion with a reason attached is useful. Say which it is and it will be filed accordingly rather than overstated.
4. **The most valuable report attacks a standing label.** Each piece in [`RESULTS.md`](RESULTS.md) carries a word saying what kind of warrant it claims. If something labelled **unconditional** turns out to lean on an unproved assumption, that is the single most useful thing you can send.
5. **Reporting that a check itself is wrong is a report.** The checks are the executable evidence here, so a vacuous or broken check is a more serious defect than a broken claim.

---

## What Will Happen to It

It goes into [`ERRATA.md`](ERRATA.md) together with the evidence for it, whether or not it gets fixed, and whether or not it is comfortable. Entries there are kept permanently after they are fixed rather than deleted.

## Before You Write

Two things will save you time:

- **[`ERRATA.md`](ERRATA.md)** — previous defects and self-caught objections are recorded there with their grounds.
- **[`RESULTS.md`](RESULTS.md)** — every computationally testable claim ships with a reproducible command; running `python3 verify.py` is the fastest way to separate a real defect from a misreading.

---

## Scope of the Claim

**In plain terms.** Every theorem in `RH_UNIFIED_MANUSCRIPT.md` carries its exact classical warrant (`unconditional`, `conditional` on an explicitly named hypothesis, or `measured`) directly on its statement line: a general calculus of readings, scene empowerment, and packing distance (`Theorems 2A–2G`, `Corollary 2G.1`); unconditional fixed-tile cavitation, divisor-poset resolvents, spectral detectors, Honda valuations, theta-cell alternants, Stieltjes–Jacobi chains, heat-plane laws, carry-accounted Collatz mirror dissolution & all-map pure-order uniqueness (`§§4–6B`); open-arity four-nature rival exclusion (`(F1)`–`(F4)`) and the unconditional $7$-way RH equivalence circuit (`§8.1`); and the exact remaining universal quantifiers isolated in `§7` and [`RESULTS.md`](RESULTS.md) (global prime-side fibre evaluation $\mathfrak{D}(\zeta) = 0$ across Rungs `0–2C` for the Riemann Hypothesis, and start-free variable-word trajectory exhaustion for Collatz). If you are new to it, `python3 scripts/worked_example.py` and the opening section of [`README.md`](README.md) show the calculus at work in under a second.

**Exact warrant standard:** every theorem stated in `RH_UNIFIED_MANUSCRIPT.md` stands at the standing its own statement line gives, with external classical inputs indexed in [`REFERENCES.md`](REFERENCES.md) and executable checks indexed in [`RESULTS.md`](RESULTS.md).

If you find any statement asserted more strongly than its proof supports — in a theorem line, an abstract, a table, or a verifier — that is a primary defect, and reporting it is as valuable as reporting a broken lemma. The converse is equally worth reporting: a proved theorem typed more weakly than its proof establishes wastes a reader's time in the opposite direction.

---

*Draft working release · `v7.3.77` · Last updated: `2026-12-14` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
