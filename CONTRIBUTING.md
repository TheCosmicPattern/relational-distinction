# Contributing

The most useful contribution to this repository is a **challenge to a stated
footing**. Read on for what that means and what else is welcome.

## What this repository claims, so you know what to attack

Every result carries its footing in its statement line, and the weakest footing
a result uses is its standing:

- **unconditional** — proved from established mathematics, independent of any
  RH announcement.
- **reduction** — the claim is that one thing follows from a named statement
  that is itself still open. The open statement is named, never implied.
- **measured** — a measurement on a stated input, reproducible by a command
  given here. Not a theorem.
- **imported** — a published result cited rather than re-proved.

[`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) is the index of these standings across
the whole repository. Current statement-line labels are defined in [`NOTATION.md`](NOTATION.md);
retired pre-`v7.3.54` tags and historical external comparators are archived in
[`PROVENANCE_AND_STANDING.md`](PROVENANCE_AND_STANDING.md).

The manuscript states its theorems unconditionally from classical mathematics alone, with the open analytic reduction targets named explicitly in §4, §5.2–§5.2A, §7 item 6, and §8.1. Each result carries its own footing word in its own statement line, which is where to look first: a result typed more strongly than its proof supports is the defect this repository most wants found.

## The highest-value contributions, in order

1. **A footing that is stated too strongly.** If a result is typed
   *unconditional* but its proof uses RH or an
   unproved lemma, say so with the line number. This is the defect the
   repository most wants found, and it will be recorded with your attribution.
2. **A verifier that cannot fail.** Every check should have a control that does
   fail. If you find an assertion that passes vacuously, that is a real bug.
3. **A numerical claim that does not reproduce** at the stated precision.
4. **A counterexample** to any stated identity, bound or exclusion.
5. **Clarity.** A proof step that is correct but unreadable is worth fixing.

## Verifying locally

```bash
python3 verify.py          # unified core runner (--full adds Lean 4, Arb, Z3, PARI/GP)
```

```bash
python3 verify_all.py --strict
```

```bash
python3 scripts/run_exact_audit.py
```

```bash
python3 -B verify_review.py
```

`verify.py` is the unified entry point (`--full` auto-detects Lean 4, Arb, Z3, and PARI/GP). `verify_all.py --strict` runs the core suite (`B1`–`B15`, failing if `mpmath >= 1.3` checks are skipped; omit `--strict` for pure Python only). `scripts/run_exact_audit.py` runs all standard-library verification suites and `-O` refusal guards and writes `witnesses/exact_verifiers_report.json` (authoritative per-suite counts live in [`VERIFICATION_LEDGER.md`](VERIFICATION_LEDGER.md)). `verify_review.py` runs the review-level checks (§2(3), §5 staircase and flux law, §6A) and takes about 15–20 minutes.
`verify_all.py` writes `witnesses/verify_all_report.json`; `verify_review.py`
writes `witnesses/review_report.json`.

## Rules for a change

1. **Exact where exactness is available.** Use `int` and `fractions.Fraction`
   for anything that can be exact. Where floating point or `mpmath` is
   necessary, state the precision and check against a higher one.
2. **Every check gets a control.** A test suite in which nothing can fail
   verifies nothing.
3. **Footing word in the statement line.** Not in a remark, not in a footnote.
4. **No internal shorthand in anything outward-facing.** Consensus vocabulary
   first — orthogonal polynomials, Christoffel function, Sherman-Morrison,
   group cohomology, `H^2` extension class, Sylvester inertia, Honda formal
   group, `p`-adic valuation — with any domain term introduced by explicit equation at
   first use. The repository's primary words (**reading**, **residual**, **scene**,
   **remainder**, **carrier**, **complement**, **seked**) are defined in [`README.md`](README.md)
   and [`NOTATION.md`](NOTATION.md); new text uses standard phrasing and does not add to that list.
5. **Preserve the record.** `ERRATA.md` keeps every defect after it is fixed.
   Correct an entry; do not delete one.

## Licensing

By submitting a contribution you agree that it is licensed under the
[Apache License, Version 2.0](LICENSE), including its Section 3 patent grant.
The mathematics is published as public prior art; see [`NOTICE`](NOTICE).

---

*Draft working release · `v7.3.74` · Last updated: `2026-12-06` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
