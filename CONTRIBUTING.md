# Contributing

If a proof uses an assumption its statement leaves out, quote the step and the
claim it affects. If a check passes after you change an input that should break
it, give the command, the change and the result. Both reports can go straight
to the [issue forms](https://github.com/TheCosmicPattern/relational-distinction/issues/new/choose).

## What this repository claims, so you know what to attack

Every result carries its footing in its statement line, and the weakest footing
a result uses is its standing:

- **unconditional** (`unconditional` or `unconditional, exact`) — proved from established mathematics, independent of any external RH announcement.
- **conditional** — a proved implication or reduction ($P \implies Q$ or $P \iff Q$) whose hypothesis $P$ is named explicitly on the statement line and never left implicit.
- **measured** — a measurement on a stated input, reproducible by a command given here. Not a theorem.
- **imported** — a published classical result cited rather than re-proved (indexed in [`REFERENCES.md`](REFERENCES.md)).

[`RESULTS.md`](RESULTS.md) is the index of these standings across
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
python3 scripts/worked_example.py
```

That one runs in under a second and prints the whole idea on one example (carrying in addition, six computed steps). It is the quickest way to see what the vocabulary means before reading any proof.

```bash
python3 verify.py          # unified core runner (--full adds Lean 4, Arb, Z3, PARI/GP)
```

```bash
python3 verify_all.py --strict
```

```bash
python3 verify.py --exact
```

```bash
python3 verify.py --review
```

`verify.py` is the unified entry point (`--full` auto-detects Lean 4, Arb, Z3, and PARI/GP). `verify_all.py --strict` runs the core suite (`B1`–`B15`, failing if `mpmath >= 1.3` checks are skipped; omit `--strict` for pure Python only). `verify.py --exact` runs all standard-library verification suites and `-O` refusal guards and writes `witnesses/exact_verifiers_report.json` (authoritative per-suite counts live in [`RESULTS.md`](RESULTS.md)). `verify.py --review` runs the review-level checks (§2(3), §5 staircase and flux law, §6A) and takes about 15–20 minutes.
`verify_all.py` writes `witnesses/verify_all_report.json`; `verify.py --review`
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
6. **No program prints a number it did not compute.** A number in a printed or
   reported line is formatted from a variable or is also asserted; a count comes
   from `len(...)`, a range from the loop bounds, an archived value from a named
   constant that is compared. A typed number in a `PASS` line drifts from the
   computation while the run stays green. `python3 scripts/audit_consistency.py --printed-values .`
   checks this over the whole tree and is part of the gate.
7. **Say it in words.** A new theorem is followed, after its proof, by a paragraph
   beginning *In words* that says what it states and why it holds, names any
   hypothesis as a hypothesis, and gives the smallest case with numbers where one
   exists. A new table is preceded by a sentence saying how to read a row.
8. **Keep the map current.** After adding, renaming or removing a file run
   `python3 scripts/build_map.py`; it rewrites [`MAP.md`](MAP.md) (what each file is,
   what it reads, what reads it, which programs check which result). The gate
   fails if the map is out of date or if a program is reached by no entry point.
9. **One subject, one file; find and place in one act.** Before adding a script,
   read the ones on the same subject whole and add to the one that owns it: what
   they share (a kernel, a rule, a stored file's layout, a guard) is defined once,
   so a correction made for one check holds for all. A finding is recorded in
   `ERRATA.md` together with its home mark, ``Now in `file`: "words"``, quoting
   words that are in that file: it is not recorded until the work itself holds
   it. Gate `C15` enforces both. It records the number of tracked files and the
   number of function bodies typed in more than one file, fails when the tree
   differs from the record, and lists the repeated bodies by name; a merge lowers
   the record in the same commit. Files are joined by reading, never moved aside.
   *The shape being worked toward.* A reader who arrives cold asks a small number
   of questions, and each should have one file that answers it and no second
   file that answers it differently: what is this and how do I check it
   (`README.md`, `python3 verify.py`); the text, with its notation and its
   references inside it; one table of every result with its standing and its
   command (`RESULTS.md`; through `v7.3.76` three files held those rows three
   ways, and the manuscript's Appendix A indexed the programs a fourth; it now gives the commands and points to that table); what was corrected (`ERRATA.md`) and what changed
   (`CHANGELOG.md`); how to review and where the work stands (today five short
   files); the licence, citation and community files a hosting site expects by
   name. For the programs: one program per subject of the manuscript, named for
   the subject and never for when it was written, with named groups, the shared
   definitions at its head, and its exact part importable without `mpmath`; one
   file per independent toolchain; one runner. That comes to about 55 files from
   128. The number follows from the shape and is not a quota: a join that makes
   a file harder to read alone is not made.
10. **Where the sprawl came from, and what now stops each cause.** The tree grew to
    128 files with the same kernel typed in file after file. That was not carelessness
    in any one file; it followed from how the files were made, and each cause now has
    a clause of gate `C15` with a twin that must fail.
    - *Each finding was written from an empty page.* A working session starts with
      no memory of what the tree holds, and the quickest way to prove a point is a
      new standalone script. Standalone scripts share nothing, so each retyped the
      kernel, the zeros, its own loader and its own PASS printer. Clause: a named
      formula is typed in one file; the gate records how many files type each one
      and prints them, and a join lowers the record. Before typing a formula, a
      table or a loader, search for it and call it.
    - *Copies were compared as text, and most copies are not the same text.* A
      detector of identical function bodies missed most of them, because one copy
      wrote `n*n` and the next `n**2`. The named-formula
      clause looks for the formula, not the spelling. When a join keeps "one last
      copy for identical digits", it is still a copy.
    - *Runner lists are typed by hand.* A script could be imported by another and
      never run, or run in CI and not in the review. Clause: every group of a
      grouped file is listed by the review runner.
    - *Data was stored as bare rows and read by position.* Clause: every stored
      data file is a labelled object, and readers ask by label.
    - *Counts and constants in prose were typed from a run and never refreshed.*
      A count in a ledger row, an extract or a message is produced by the program
      that owns it (rule 6), or rewritten from the runner's report after a full run;
      it is not typed from memory.
    - *Each check was judged by its own PASS line.* A PASS says a program agrees
      with itself. The wrong model in a control, the rescaling that skipped the
      running sum, and the same check under two names were all found only when
      two files on one subject were read side by side. Read a check beside its
      neighbours before trusting it, and where two routes to one number exist,
      put them in one line.
    - *A tolerance throws a remainder away.* A check of the form "within 0.005"
      passes and discards what was left over, and a rewrite that "fixes the model"
      replaces a scene instead of setting it beside the new one. Empower the
      remainder: give it its scene. At one order the leftover of a reading is a
      bare number; given its neighbouring orders it has a law, and turned back
      onto the test it returns a member of the scene (`abscissa.py`, `S7` and
      `S8`: the leftover of the line reading follows the power of one ratio, and
      from three orders it returns the second pole, which the leading reading
      does not see and which tells the two scenes apart). In counts the same holds
      for every map of finite sets: points merged minus targets missed equals
      the difference of the carriers (`OC16g`), so what a reading merges is
      read from what it misses.
    - *Two writers, two trees.* A rule that lives on one branch does not reach
      work done on another. A gate protects only the tree it runs in. **Policy
      (single live branch `main`):** editors sharing the primary working tree
      reread the passage on `main` and reconcile concurrent edits there.
      To propose a patch from outside the project, use `main` in your own fork.
      Open a pull request from your fork’s `main` to this repository’s `main`
      and include the check someone else can run to see the difference.
      Do not silo ongoing work on parallel side branches (`realign/*`, etc.) or
      leave commits unmerged off `main`. Gate `C15` enforces this locally
      (`branch_silo_issues`, skipped in CI so PR checks and tag builds stay
      unaffected), failing with a clear message whenever a local run sits on a
      non-`main` branch.

## Licensing

By submitting a contribution you agree that it is licensed under the
[Apache License, Version 2.0](LICENSE), including its Section 3 patent grant.
The mathematics is published as public prior art; see [`NOTICE`](NOTICE).

---

*Draft working release · `v7.3.76` · Last updated: `2026-12-13` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
