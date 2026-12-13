# AI use in this repository

There is one author, who is solely responsible for all content, including any errors. AI tools were used as assistive technology — for retrieval, drafting, and implementing and running the verification code. No model is an author.

No claim in this repository rests on a model's assertion.

- Every **computational** result ships with a program a reader can run (`python3 verify.py` / `python3 verify.py --full`, `verify_all.py`, the exact rational/integer suites listed in `verify.py`, and independent verification layers in Lean 4 (`lean/`, 146 zero-sorry headline theorems), Arb ball arithmetic (`scripts/verify_arb_certified.py`), Z3 SMT (`scripts/verify_z3_adversarial.py`), and PARI/GP (`scripts/verify_pari_arithmetic.gp`)). Every check in `verify_all.py` (except `B6` worked example and `B7` proof by evaluation, noted in `RESULTS.md`) has a failing twin: a deliberately wrong companion that the check must reject, so that a check which cannot fail is not counted as evidence. Each exact verifier in the `EXACT` table of `verify.py` carries failing twins as well; there it is by group of checks, and not every check has one of its own.
- The **analytical** arguments are proved in the text and are checked by reading; `RESULTS.md` lists
  them and says plainly what no program here can check.
- **Cited** results are checked against their own sources (`REFERENCES.md`), with what was read and when.
- Where a claim could not be established it is typed as open or as a measurement, not asserted.

Errors found in this work, including ones introduced by the tooling, are recorded in `ERRATA.md` with what was
wrong and what was done, and are kept there after they are fixed. Pre-`v7.3.54` draft-tag translations and pre-`v7`
revision lineage are archived in [`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md).

---

*Draft working release · `v7.3.76` · Last updated: `2026-12-12` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
