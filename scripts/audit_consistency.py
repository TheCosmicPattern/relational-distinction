#!/usr/bin/env python3
"""Stdlib-only programmatic manuscript-to-verifier consistency & boundary auditor.

Checks automatically:
  C1. CITATION.cff version matches top release heading in CHANGELOG.md and lean/lakefile.toml.
  C2. bin/build_tex.py -v --check exits 0 with 0 warning(s).
  C3. shipping_pack/*.tex has 7 notes and all 7 filenames appear in README.md and FOR_REVIEWERS.md.
  C4. lean/**/*.lean contains zero `sorry` or `admit` tokens outside comments/docstrings.
  C5. Single-source verification inventory sync: live OC, Lean 4, Z3, and RA counts match
      RH_UNIFIED_MANUSCRIPT.md (Appendix A) and RESULTS.md.
  C6. All independent verification layers exist on disk and are documented in RESULTS.md
      (with README.md pointing to RESULTS.md and verify.py).
  C7. Counts and tallies are the runner's, wherever they are written.  CI calls `verify.py --exact`; the number of
      exact suites and of -O guards is read from verify.py's table and must be the number stated in RESULTS.md, in the
      manuscript's front matter and Appendix A, and in every companion file that states one; a tally written beside a
      program's name must be the tally that program printed in the last exact run; the number of gates stated must be
      the number in this file.  MAP.md is current and no program prints a number it did not compute.
  C8. Unified verify.py runner present & referenced, zero residual internal jargon or stale
      script/Lean leaks (Alpoge, PT1/TMP4, AF16, hardcoded paths), zero load-bearing (M)/(J) claims.
  C9. Three-Boundary & Provenance-Sink Hygiene Gate:
      - Boundary 1 (Mathematics only): RH_UNIFIED_MANUSCRIPT.md body (before Appendix A), NOTATION.md,
        and all 7 shipping_pack/*.tex are free of retired tags, external historical comparators,
        provenance chatter ("proved here", "Hamburger-free", "zero unproved external imports"), and
        inline verifier callouts in the manuscript body.
      - Boundary 2 (Single provenance sink): PROVENANCE_AND_STANDING.md exists, is free of stale
        §4A comparator claims, and is linked from all companion docs + NOTATION.md.
      - Boundary 3 (Pointer docs & verification ledger): free of retired tags, external historical
        comparator leaks, defensive boilerplate, and stale §4A links.
  C10. Gate 1 — Contextual Sign & =-Bound Audit (Adversarial Violation Scanner):
      - Verifies Sign != Complement, = as relational bound (*modus*), both unsigned
        channel conservation laws (D3-0+ E+O_out=D+O_in and D3-M E_mu+C_cross=D_mu+C_same), and
        unsigned channel formulations across RH_UNIFIED_MANUSCRIPT.md and shipping_pack/*.tex;
      - Actively scans all math files for sign-equals-complement conflations, reified negative
        objects, and uncontextualized bare signed collapses outside the Sign-Free Continuum table.
  C11. Gate 2 — Base Relativity Audit (Manuscript + shipping_pack + Verifiers):
      - Verifies all generalized theorem families (Theorem 2A(2), §2, §2 Timing mod m,
        Theorem 1', Theorem D3-0+, Theorem D3-M, Proposition 5A(a), Theorem 8(a)-(b)) with active
        violation scanning for hardcoded F_2^2 / mod 2 regressions AND multi-base verifier loops
        in scripts/verify_prime_lattice_flux_exact.py, verify_notes_exact.py, and
        verify_collatz_duality_and_order_exact.py.
  C12. Gate 3 — Scene Relativity Continuum & 3-State Codifferential Permutation Audit:
      - Verifies all 7 three-state codifferential permutations across the manuscript, the seked /
        fraction iterated forward-difference identity Delta_j^{m-1} in Theorem D3-M, and the
        =/mod/cone comparison continuum across the manuscript and shipping_pack/*.tex.
  C13. Gate 4 — Contextual Terminology Precision Audit (Active Cross-Cluster Collision Scanner):
      - Verifies all 5 disambiguated clusters in NOTATION.md (including all 9 modus words) AND
        actively scans RH_UNIFIED_MANUSCRIPT.md, NOTATION.md, and shipping_pack/*.tex for
        cross-cluster collisions ("spectral scope", "Collatz order", "modulo division",
        "remainder in \\ker", and raw internal shorthand tokens).
  C14. Gate 5 — Limit-Cleave Ban & Non-Vacuous Gate-Sensitivity Failing-Twin Self-Test:
      - Bans artificial balanced-window \\liminf cleaves in theorem statements, Abstract, §7, §8.1,
        pointer docs, and shipping_pack/*.tex where the full limit exists unconditionally
        (preserving genuine Cauchy-Hadamard / pointwise \\limsup and internal Proof steps);
      - Runs EVERY gate C10-C14 against a targeted synthetic corrupted twin and requires ALL FIVE
        detectors to fire non-vacuously on their corrupted twins.

  C15. Gate 6 — Curation (find and subsume in one act):
      - The tracked-file count and the count of function bodies repeated across files are recorded in this
        file and must match the tree, so a split or a copy cannot enter, and a merge cannot land, unnoticed.
      - Every erratum from E-73 on, and every Open row, must carry a home mark, Now in `file`: "words", and
        the words must be in that file: a finding is not recorded until the work itself holds it.
      - Two failing twins (a planted copy; a row with no home and a row with a false one) must be caught.
      - The causes of the sprawl, each made a clause with its own failing twin.  A named formula is typed in one
        file (TYPED_ONCE records how many files type each today; a join lowers the record): identical syntax
        trees miss a copy that spells n*n as n**2, and most copies were of that kind.  Every group of a grouped
        file is reached by the review runner: a check that no runner runs is not a check.  Every stored data
        file is a labelled object: a bare list is read by position, and a position is not a label.  No tracked
        text names a program or data file that is not in the tree: a join that removes a file leaves nothing
        reading it or pointing to it.
  C16. Gate 7 — Holistic Foundations (unoverloaded pi, discrete flatness, implicit lens, Theorem 2F):
      - Verifies positive anchors for Theorem 2F (implicit locality lens P_s + Q_s = I, flat delta-cancellation
        Gamma_m with zero full-cycle sum, non-erasure Dalzell pi-dissolution eta = 22/7 - pi, flat additivity
        defect, Law 3 coefficient-invertibility guard, and first-extract label thm:holistic);
      - Actively scans math files (RH_UNIFIED_MANUSCRIPT.md body, NOTATION.md, 7 shipping_pack/*.tex) and
        pointer docs (README.md, RESULTS.md) to block overloaded projection pi / joint Pi, discrete curvature
        misnomers, container-carrier wording, and erasure conflations (preserving classical orthogonal
        polynomials pi_m in §5.4);
      - Proves non-vacuity via 5 synthetic corrupted failing twins covering all 5 violation classes.

Always prints a [MANUAL READ REQUIRED] checklist reminding reviewers/authors of the ten manual
inspections (boundaries, provenance, single-source inventory, visual PDF check, per-change
contextual sign, base relativity, scene continuum, terminology precision, the plain-language
Wiki return loop, and the whole-work standard) that regex/automated checks cannot replace.

Zero third-party dependencies. Refuses to run under python -O.
"""
import json
import os
import re
import subprocess
import sys

if not __debug__:
    raise SystemExit("audit_consistency.py: refusing to run under python -O")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = []


def ok(tag, cond, msg):
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")
    res.append(bool(cond))


def read_text(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        return f.read()


_LEAN_NONCODE = re.compile(
    r'--[^\n]*|/-|(?<!\w)r(?P<hashes>\#*)".*?"(?P=hashes)|'
    r'"(?:\\.|[^"\\])*"|«[^»]*»|'
    r"""'(?:\\.|[^'\\\n])'""",
    re.DOTALL,
)
_LEAN_BLOCK = re.compile(r"/-|-/")


def lean_source_inventory(source):
    r"""Return code at its original offsets and the supporting catalogue boundary.

    >>> listing = '/- outer /- inner -/ sorry -/\n#print axioms Real'
    >>> lean_source_inventory(listing)[0].split()
    ['#print', 'axioms', 'Real']
    >>> listing = 'def s := r#"\n#print axioms Example\n"#\ntheorem live : True := by sorry'
    >>> lean_source_inventory(listing)[0].split()
    ['def', 's', ':=', 'theorem', 'live', ':', 'True', ':=', 'by', 'sorry']
    """
    pieces = []
    heading = None
    start = 0
    while match := _LEAN_NONCODE.search(source, start):
        pieces.append(source[start:match.start()])
        end = match.end()
        if match.group() == "/-":
            depth = 1
            end = len(source)
            for delimiter in _LEAN_BLOCK.finditer(source, match.end()):
                depth += 1 if delimiter.group() == "/-" else -1
                if depth == 0:
                    end = delimiter.end()
                    break
            if source.startswith("/-!\n## SUPPORTING THEOREMS ", match.start()):
                if heading is not None:
                    raise ValueError("duplicate supporting-theorems heading")
                heading = match.start()
        pieces.append(re.sub(r"[^\n]", " ", source[match.start():end]))
        start = end
    pieces.append(source[start:])
    return "".join(pieces), heading


def print_manual_read_checklist():
    print("\n" + "=" * 78)
    print("[MANUAL READ REQUIRED — DO NOT ASSUME FROM AUTOMATED GATE PASSES]")
    print("Regex checks catch known leak patterns only. Manually read changed passages for:")
    print("  1. Mathematics-only purity (RH_UNIFIED_MANUSCRIPT.md, shipping_pack/*.tex, NOTATION.md):")
    print("     - No subtle provenance chatter, revision-style self-references ('now relaxes...'),")
    print("       pre-emptive self-defense (defining itself by what it isn't), or inline verifier")
    print("       callouts outside Appendix A / Verification sections.")
    print("  2. Provenance sink freshness (PROVENANCE_AND_STANDING.md, AI_USE.md, ERRATA.md, CHANGELOG.md):")
    print("     - Confirm external standing, historical comparators, and errata match current")
    print("       manuscript structure with zero stale section links.")
    print("  3. Single-source inventory (RESULTS.md + Appendix A) vs. pointer docs:")
    print("     - Confirm README.md, FOR_REVIEWERS.md, RESULTS.md,")
    print("       OUTSIDE_REPORTS.md, and CONTRIBUTING.md remain concise pointers without count drift.")
    print("  4. Camera-ready visual PDF check (at release milestones):")
    print("     - Inspect rendered pages of changed equations/tables and run the right-margin pixel")
    print("       scan (0 Overfull \\hbox does not guarantee zero clipped ink).")
    print("  5. Gate 1 — Contextual Sign & =-Bound manual audit (per change):")
    print("     - Verify generalized laws eschew signs wherever co-present channels are resolved")
    print("       (keeping signs naturally in concrete in-motion examples); distinguish left of =")
    print("       (relational shift), right of = (displayed distinction), = (hidden bound/modus),")
    print("       and structural complement (complement != Sign).")
    print("  6. Gate 2 — Base Relativity manual audit (per new or modified variable):")
    print("     - Check every new or modified variable for hidden static bases (hardcoded 2, 3, 10,")
    print("       fixed binary d=2, fixed window exponent lambda, fixed radix/divisor).")
    print("  7. Gate 3 — Scene Relativity Continuum manual audit (per change):")
    print("     - Verify every result stays anchored on its scene/presentation continuum (no reified")
    print("       negative objects or detached charts; omitted channels, inverted time, exterior")
    print("       incidentals, and =/mod/cone interoperability kept connected to the whole).")
    print("  8. Gate 4 — Contextual Terminology Precision manual audit (per change):")
    print("     - Verify exact cluster roles (Sign != complement != alias != typed status;")
    print("       object/reading/trace/reconstruction/decoder; relation/distinction/correlation;")
    print("       modulus/modulo/mode/model/modular/module/moduli/modify/modal;")
    print("       scope/order/base/window; residual/remainder/obstruction/defect; time/timing/phase/angle).")
    print("  9. Plain-Language Gut-Check (Wiki return loop):")
    print("     - Try stating each new theorem, bridge, or invariant in everyday real-world words")
    print("       for the companion Wiki (keeping canonical proofs and standing in main). Treat any")
    print("       resistance to simple explanation as a structural lead — a missing bridge, hidden")
    print("       carrier bias, or unstated connection — and feed what surfaces back into both.")
    print(" 10. Whole-work standard (every sitting, every file touched; judged by reading, not by search):")
    print("     - Nothing stale: each count, link, label and claim matches the tree as it stands.")
    print("     - Nothing sprawled: one home per statement; every other file points to it.")
    print("     - Nothing superfluous: each sentence does work a reader needs.")
    print("     - Nothing tacked on: an addition is joined into the passage it explains, not appended to it.")
    print("     - Nothing arbitrary: each example, order and number has its reason on the page; a base is")
    print("       named only where a base differential changes the statement (Gate 2).")
    print("     - Nothing rushed, nothing culled: a misunderstanding is filled in and the text improved;")
    print("       nothing is deleted to tidy.")
    print("     - Bespoke: each file is worked for what it is, not by a template run across files.")
    print("=" * 78)


def audit_c10_contextual_sign(ms_body, not_text, tex_map):
    """Gate 1: Contextual Sign & =-Bound adversarial scanner (positive anchors + negative leaks)."""
    issues = []
    anchors = {
        "sign_ne_complement": ("lacks the character of a complement" in ms_body),
        "eq_bound_modus": ("relational **bound** (*modus*)" in ms_body),
        "d30p_unsigned_cons": (r"\mathcal{E}(U) + \mathcal{O}_{\mathrm{out}}(U)" in ms_body and r"\mathcal{D}(U) + \mathcal{O}_{\mathrm{in}}(U)" in ms_body),
        "d3m_unsigned_cons": (r"\mathcal{E}_\mu(Y) + \mathcal{C}_{\mathrm{cross}}(Y)" in ms_body and r"\mathcal{D}_\mu(Y) + \mathcal{C}_{\mathrm{same}}(Y)" in ms_body),
        "thmA_unsigned_channels": (r"v^\top A_{\mathrm{even}} v < v^\top A_{\mathrm{odd}} v" in ms_body),
        "thm6_unsigned_channels": (r"\int P^2\,d\nu_- \le \int P^2\,d\nu_+" in ms_body and r"VV^\top \preceq H_+" in ms_body),
        "tex_honda_unsigned": (r"B_{S,\mathrm{even}}^{(N)}" in tex_map["honda_valuation_and_fixed_tile_exclusion.tex"]),
        "tex_persist_unsigned": (r"VV^{\top}\preceq H" in tex_map["obstruction_persistence_and_gram_phase.tex"]),
        "tex_collatz_unsigned": (r"T_w^r(u_r)\le u_r" in tex_map["collatz_continuation_duality_and_order.tex"]),
        "tex_calc_unsigned": (r"x=s_X(q_X(x))+r_X(x)" in tex_map["obstruction_calculus_and_finite_witnesses.tex"]),
    }
    for k, ok_flag in anchors.items():
        if not ok_flag:
            issues.append(f"missing:{k}")

    # Active violation patterns across all math files
    reify_pat = re.compile(
        r"\bsign\s+is\s+(?:a\s+|the\s+)?(?:complement|object|NOT)\b|\bnegative\s+(?:object|thing)s?\b",
        re.IGNORECASE,
    )
    bare_collapse_pat = re.compile(r"\\mathcal\{O\}\(U\)\s*\\le\s*0|\\mathcal\{O\}_\\mu\(Y\)\s*\\le\s*0")
    # The one line that names the collapsed signed form in order to resolve it (the "Without signs" line of the
    # §5.2A reading in §8.1; formerly a row of the Sign-Free Continuum table) is exempt when checking bare collapses
    ms_no_table = "\n".join(
        line for line in ms_body.splitlines()
        if not line.lstrip().startswith(("| **§5.2A Thms D3-0+, D3-M**", "- **Paired** · *Without signs* — **§5.2A Thms D3-0+, D3-M**"))
    )
    for fname, txt in [("RH_UNIFIED_MANUSCRIPT.md", ms_no_table), ("NOTATION.md", not_text)] + list(tex_map.items()):
        m = reify_pat.search(txt)
        if m:
            issues.append(f"reified_sign:{fname}:{m.group(0)}")
        m2 = bare_collapse_pat.search(txt)
        if m2:
            issues.append(f"bare_signed_collapse:{fname}:{m2.group(0)}")
    return issues


def audit_c11_base_relativity(ms_body, tex_map, scripts_map):
    """Gate 2: Base Relativity scanner across manuscript, shipping_pack/*.tex, and verifiers."""
    issues = []
    collatz_tex = tex_map["collatz_continuation_duality_and_order.tex"]
    persist_tex = tex_map["obstruction_persistence_and_gram_phase.tex"]
    checks = {
        "thm2a_dynamic_bases": (r"\mathbf{d} = (d_1, \dots, d_k)" in ms_body and r"R_{dm}" in ms_body),
        "sec2_adjacent_n_minus_1_n": ("adjacent pair $(p, n) = (n - 1, n)$" in ms_body),
        "sec2_timing_mod_m": (r"s_{\mathrm{open}} = s_{\mathrm{full}} \bmod m" in ms_body),
        "thm1p_arbitrary_lambda": (r"Let $0 < \theta < 1$ and $\lambda > 0$" in ms_body),
        "thmd30_arbitrary_r": ("Fix any width $r > 0$" in ms_body),
        "thmd3m_arbitrary_alpha_m": (r"Fix any rational $\alpha > 1$ and integer $m \ge 2$" in ms_body),
        "prop5a_arbitrary_odd_a": ("odd $a \\ge 3$" in ms_body and "2q = a - 1" in ms_body and "2q=a-1" in collatz_tex),
        "thm8a_arbitrary_base_b": (r"K = (\mathbb{Z}/b\mathbb{Z})^2" in ms_body and bool(re.search(r"\(\\mathbb\s*Z/b\\mathbb\s*Z\)\^2", persist_tex))),
        "thm8b_arbitrary_base_b": ("every base $b \\ge 2$" in ms_body and bool(re.search(r"b\\ge\s*2", persist_tex))),
        "prop6a1_base_free_packing": (
            r"\frac{q^r - 1}{q - 1}" in ms_body
            and r"s_a - s_b \;=\; (b - a)\,p" in ms_body
            and r"AGL(1, p)" in ms_body
        ),
        "script_pf16_multibase": ("(F(2), F(3, 2), F(5, 3))" in scripts_map["scripts/verify_prime_lattice_flux_exact.py"]),
        "script_excl_multibase": ("for b in (2, 3, 4, 5):" in scripts_map["scripts/verify_notes_exact.py"]),
        "script_collatz_multibase": ("for a in (3, 5, 7, 9)" in scripts_map["scripts/verify_collatz_duality_and_order_exact.py"]),
        "script_oc13e_multibase": ("for base in (2, 3, 5, 7, 10):" in scripts_map["scripts/verify_obstruction_calculus_exact.py"]),
    }
    for k, ok_flag in checks.items():
        if not ok_flag:
            issues.append(f"missing:{k}")

    # Active violation scan: flag hardcoded F_2^2 or binary timing mod 2 regressions
    static_f2_pat = re.compile(r"\\mathbb\s*\{?F\}?_2\^2")
    static_timing_pat = re.compile(r"s_\{\\mathrm\{open\}\}\s*=\s*s_\{\\mathrm\{full\}\}\s*\\bmod\s*2\b")
    for fname, txt in [("RH_UNIFIED_MANUSCRIPT.md", ms_body)] + list(tex_map.items()):
        if static_f2_pat.search(txt):
            issues.append(f"hardcoded_F2_sq:{fname}")
        if static_timing_pat.search(txt):
            issues.append(f"hardcoded_timing_mod2:{fname}")
    return issues


def audit_c12_scene_continuum(ms_body, tex_map):
    """Gate 3: Scene Relativity Continuum, 3-state codifferential permutations, & C_F^1 norm-shift guard."""
    issues = []
    calc_tex = tex_map["obstruction_calculus_and_finite_witnesses.tex"]
    checks = {
        "adelic_split_continuum": (r"C_F \twoheadrightarrow \mathbb{R}_{>0}" in ms_body and r"[\kappa_{s_\infty}] = 0" in ms_body),
        "three_state_continuum_spine": ("three-state codifferential continuum" in ms_body),
        "strip_equipoise_3state": (r"a < 1-a" in ms_body and r"a > 1-a" in ms_body and r"a = 1-a" in ms_body),
        "quadratic_splitting_3state": ("split / inert / ramified" in ms_body),
        "mobius_seked_iterated_diff": (r"\Delta_j^{m-1}" in ms_body and "seked" in ms_body),
        "tile_even_odd_channels": (r"A_{\mathrm{even}}" in ms_body and r"A_{\mathrm{odd}}" in ms_body),
        "adjoint_fiber_3state": (r"\forall_f H" in ms_body and r"B(f, H)" in ms_body),
        "heat_inverted_time_exterior": (r"s = -\tau > 0" in ms_body and r"4gR" in ms_body),
        "collatz_positive_comparison": (r"T_w^r(u_r) \le u_r" in ms_body and r"\overline{T}_1" in ms_body),
        "comparison_continuum_eq": (r"\equiv \pmod m" in ms_body and r"\preceq" in ms_body and r"\simeq" in ms_body),
        "tex_comparison_continuum": (r"\equiv\pmod m,\preceq,\simeq" in calc_tex),
        "sec2_self_homologous_spine": (
            r"\delta_{GF}" in ms_body
            and r"\delta(GF)" in ms_body
            and r"P_\eta(xy)" in ms_body
            and r"\inf_y \inf_x" in ms_body
        ),
        "sec52a_four_rung_ladder": (
            "Theorem D3-L" in ms_body
            and r"Q_L(z)" in ms_body
            and r"\mathcal{A}_+(Y)" in ms_body
            and r"H_r(z)" in ms_body
        ),
        "relational_root_no_dim_cleave": (
            r"E_{gf}" in ms_body
            and r"Z \setminus (gf)(X)" in ms_body
            and r"E_{gf}" in calc_tex
        ),
    }
    for k, ok_flag in checks.items():
        if not ok_flag:
            issues.append(f"missing:{k}")
    # Active regression guard: s -> s + i*theta is an unramified norm character on R_{>0}, NEVER acting on C_F^1
    bad_cf1_pat = re.compile(r"vertical\s+\$?C_F\^1\$?\s+shifts|s\s*\\mapsto\s*s\s*\+\s*i\\theta\s*\(acting\s+on\s+\$?C_F\^1\$?\)")
    for fname, txt in [("RH_UNIFIED_MANUSCRIPT.md", ms_body)] + list(tex_map.items()):
        m = bad_cf1_pat.search(txt)
        if m:
            issues.append(f"cf1_vertical_shift_bug:{fname}:{m.group(0)}")
    return issues


def audit_c13_terminology_precision(ms_body, not_text, tex_map):
    """Gate 4: Contextual Terminology Precision (5 clusters + active cross-cluster collision scan)."""
    issues = []
    clusters = {
        "absence_comparison": ("**Absence & comparison**" in not_text and "**sign**" in not_text and "**complement**" in not_text),
        "description": ("**Description**" in not_text and "**reading**" in not_text and "**trace**" in not_text and "**decoder**" in not_text),
        "relational_eq_bound": ("**Relational & `=`-bound**" in not_text and "**relation**" in not_text and "**distinction**" in not_text),
        "bound_modus_family": (
            "**Bound (*modus*) family**" in not_text
            and all(w in not_text for w in ("**modulus**", "**modulo**", "**mode**", "**model**", "**modular**", "**module**", "**moduli**", "**modify**", "**modal**"))
        ),
        "scale_defect_evolution": ("**Scale, defect & evolution**" in not_text and "**scope**" in not_text and "**order**" in not_text and "**residual**" in not_text and "**obstruction**" in not_text),
    }
    for k, ok_flag in clusters.items():
        if not ok_flag:
            issues.append(f"missing_cluster:{k}")

    collision_pat = re.compile(
        r"\bspectral\s+scope\b|\bCollatz\s+order\b|\bmodulo\s+division\b|\bremainder\s+in\s+\\ker\b|\b(?:FOR/AFT|nKot|skm)\b",
        re.IGNORECASE,
    )
    for fname, txt in [("RH_UNIFIED_MANUSCRIPT.md", ms_body), ("NOTATION.md", not_text)] + list(tex_map.items()):
        m = collision_pat.search(txt)
        if m:
            issues.append(f"collision:{fname}:{m.group(0)}")
    return issues


def audit_c14_limit_cleave(ms_body, pointer_map, tex_map):
    """Gate 5(a): Ban artificial balanced-window \\liminf cleaves where the full limit holds."""
    issues = []
    # Strip **Proof.** paragraphs from ms_body so legitimate intermediate lower-bound steps
    # proving a full limit are distinguished from theorem-statement / summary cleaves.
    ms_stmts = re.sub(r"\*\*Proof\.\*\*.*?(?=\n(?:#{2,3}\s|\*\*Theorem|\*\*Corollary|\*\*Proposition|\*\*Lemma|---|$))", "", ms_body, flags=re.DOTALL)
    cleave_pat = re.compile(r"\\liminf(?:_\{[^}]*\})?\s*[^\n]{0,90}(?:I_\{\\epsilon|I_\+|I_\\pm|\\mathcal\{E\}|\\mathscr\{E\}|E_\\mu)")
    for fname, txt in [("RH_UNIFIED_MANUSCRIPT.md(statements)", ms_stmts)] + list(pointer_map.items()) + list(tex_map.items()):
        m = cleave_pat.search(txt)
        if m:
            issues.append(f"liminf_cleave:{fname}:{m.group(0)[:60]}")
    return issues


def run_gate_sensitivity_self_test(ms_body, not_text, tex_map, scripts_map, pointer_map):
    """Gate 5(b): Failing-twin self-test proving every gate C10-C14 rejects synthetic regressions."""
    missed = []
    # Twin C10: inject sign=complement conflation
    if not audit_c10_contextual_sign(ms_body + "\nA sign is a complement of the carrier.\n", not_text, tex_map):
        missed.append("C10_twin_reified_sign")
    # Twin C11: inject hardcoded F_2^2 regression
    if not audit_c11_base_relativity(ms_body + "\nTake $K = \\mathbb{F}_2^2$.\n", tex_map, scripts_map):
        missed.append("C11_twin_hardcoded_F2")
    # Twin C12: strip iterated forward-difference anchor, strip relational root E_{gf}, AND inject C_F^1 vertical shift regression
    if not audit_c12_scene_continuum(ms_body.replace(r"\Delta_j^{m-1}", "REMOVED"), tex_map):
        missed.append("C12_twin_dropped_seked_diff")
    if not audit_c12_scene_continuum(ms_body.replace(r"E_{gf}", "REMOVED"), tex_map):
        missed.append("C12_twin_dropped_rel_root")
    if not audit_c12_scene_continuum(ms_body + "\nvertical $C_F^1$ shifts act as gauge homotopies.\n", tex_map):
        missed.append("C12_twin_cf1_vertical_shift")
    # Twin C13: inject cross-cluster collision ("spectral scope")
    if not audit_c13_terminology_precision(ms_body + "\nThe spectral scope diverges.\n", not_text, tex_map):
        missed.append("C13_twin_cluster_collision")
    # Twin C14: inject artificial balanced-window \liminf cleave in a theorem statement
    if not audit_c14_limit_cleave(ms_body + "\n$\\mathrm{RH} \\iff \\liminf_{U\\to\\infty}\\frac{1}{U}\\log(1+I_{\\epsilon,g}(U;\\lambda))=0$.\n", pointer_map, tex_map):
        missed.append("C14_twin_liminf_cleave")
    return missed


# ---- Gate 6: curation.  One subject, one file; a finding is not recorded until it names where the work now holds it.
FILE_COUNT = 74        # includes the repository's AGENTS.md alongside the mathematical files.
FILE_TARGET = 55        # not a quota: the count the shape in CONTRIBUTING.md rule 9 comes to (one file per question a reader asks)
DUPLICATE_DEFS = 2     # function bodies typed in more than one file; each merge by subject lowers it
HOME_MARK = re.compile(r'Now in `([^`]+)`: "([^"]+)"')
# A named formula and the number of files that type it today.  The aim for each is one.
TYPED_ONCE = {
    "the theta cell": (r"pi \*\* 2 \* (n \*\* 4|n2 \* n2)", 2),
    "xi from zeta": (r"pi \*\* \(-\w+ / 2\) \* \w+\.gamma\(\w+ / 2\)", 1),
    "an ordinate typed as a decimal": (r"14\.1347\d", 4),
    "a PASS-line printer": (r"(?m)^def (ok|check)\(", 12),
    "a Gaussian-rational class": (r"(?m)^class G\b", 1),
    "the Faddeev-LeVerrier characteristic polynomial": (r"(?m)^def char_?poly\(", 1),
}


# ---- Printed-value AST scanner (invoked in C7 and via --printed-values [paths...])
_PV_REPORTERS = {"print", "check", "ok", "report", "log"}
_PV_NUM = re.compile(r"(?<![\w.^/*+\-])[-+]?\d[\d,]*(?:\.\d+)?(?:[eE][-+]?\d+)?(?![\w.]*\w)")
_PV_NAMING_BEFORE = re.compile(
    r"(?:§+|[Ss]ections?|[Ss]ecs?\.?|[Tt]heorems?|[Tt]hms?\.?|[Ll]emmas?|[Pp]rop(?:osition)?s?\.?|[Cc]or(?:ollary)?\.?|"
    r"[Rr]emarks?|[Ee]q\.?|[Ll]aws?|[Ii]tems?|[Pp]arts?|[Cc]ases?|[Ss]teps?|[Rr]ungs?|[Ll]evels?|[Cc]laims?|v|"
    r"[Pp]ython|order|orders|base|bases|mod|modulo|\.\.|\(|,|–|-|~|x|\^|\*\*|/)\s*$")
_PV_NAMING_AFTER = re.compile(r"^\s*(?:\.\.|–\s*\d|-\s*\d|x\d|\)|digits?\b|dps\b|-dps\b|-digit|-bit|-way|-fold|x\b|D\b|st\b|nd\b|rd\b|th\b|%)")


def _pv_numbers_in_code(tree):
    import ast
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            found.add(float(node.value))
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if re.fullmatch(r"\s*[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?\s*", node.value):
                found.add(float(node.value))
    return found


def _pv_literal_parts(node):
    import ast
    for sub in ast.walk(node):
        if isinstance(sub, ast.FormattedValue):
            continue
        if isinstance(sub, ast.Constant) and isinstance(sub.value, str):
            yield sub


def scan_printed_values(path):
    """Fail when a program prints a number it did not compute.

    A check that prints "26 vs 10" from a typed string, while its assertions test only an inequality, lets the
    sentence drift away from the computation: the run stays green and the printed value is false.  This scanner
    reads each Python file's syntax tree and looks at every string literal passed to print() or to a check()/ok()
    style reporter.  A number written inside such a string must be backed by the program: the same number must
    occur as a numeric constant in the file's code (a bound, a comparison, a range), or the string must be an
    f-string that formats the value from a variable.  Words and named variables are always preferred to digits.

    What is not treated as a printed value: numbers that name something (a section, an equation tag, a theorem,
    a check label such as OC16a or M02, a version, an exponent written with ^ or **, an index range in a name),
    A number after "name =" is NOT exempt: "det = 26" is a value and must be backed like any other;
    and the small integers 0-12, which are used as words.  A line may carry the comment  # printed-value: named
    when a number in it is a name the patterns here do not know.

    Usage: audit_consistency.py --printed-values [paths...]   (default: this repository's Python files).  Standard library only.
    """
    import ast
    try:
        src = open(path, encoding="utf-8").read()
        tree = ast.parse(src)
    except (OSError, SyntaxError):
        return []
    lines = src.splitlines()
    code_numbers = _pv_numbers_in_code(tree)
    hits = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        name = node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", "")
        if name not in _PV_REPORTERS:
            continue
        holes = {id(c) for fv in ast.walk(node) if isinstance(fv, ast.FormattedValue) for c in ast.walk(fv)}
        for const in _pv_literal_parts(node):
            if id(const) in holes:
                continue
            text = const.value
            line_no = getattr(const, "lineno", node.lineno)
            if any("printed-value: named" in lines[k] for k in range(node.lineno - 1, min(len(lines), getattr(node, "end_lineno", node.lineno)))):
                continue
            for m in _PV_NUM.finditer(text):
                whole = m.group(0)
                in_brackets = text[:m.start()].rstrip().endswith(("[", "{", "("))
                pieces = [whole] if (re.fullmatch(r"[-+]?\d{1,3}(?:,\d{3})+(?:\.\d+)?", whole) and not in_brackets) else whole.split(",")
                if len(pieces) > 1:
                    continue
                tok = pieces[0]
                try:
                    val = float(tok.replace(",", ""))
                except ValueError:
                    continue
                if abs(val) <= 12 and float(val).is_integer():
                    continue
                if re.fullmatch(r"[01]{3,}", tok):
                    continue
                if _PV_NAMING_BEFORE.search(text[:m.start()]) or _PV_NAMING_AFTER.search(text[m.end():]):
                    continue
                backed = {val, -val}
                if float(val).is_integer():
                    backed |= {val + 1, val - 1}
                sci = re.fullmatch(r"[-+]?1[eE]([-+]?\d+)", tok)
                if sci:
                    backed |= {float(sci.group(1)), -float(sci.group(1))}
                if backed & code_numbers:
                    continue
                hits.append((line_no, tok, text.strip()[:90]))
    return hits


def run_printed_values(targets=None, quiet=False):
    targets = targets or [ROOT]
    files = []
    for t in targets:
        if os.path.isdir(t):
            for d, dirs, fs in os.walk(t):
                dirs[:] = [x for x in dirs if x not in (".git", "build", "witnesses", ".lake", "__pycache__", "node_modules", "lineage", "archive", "masullo_thread")]
                files += [os.path.join(d, f) for f in fs if f.endswith(".py")]
        else:
            files.append(t)
    all_hits = []
    for f in sorted(files):
        for line_no, tok, text in scan_printed_values(f):
            rel = os.path.relpath(f, ROOT) if f.startswith(ROOT) else f
            msg = f"{rel}:{line_no}: prints {tok} without computing it: {text!r}"
            all_hits.append(msg)
            if not quiet:
                print(msg)
    if not quiet:
        print(f"{len(all_hits)} printed value(s) not backed by the program, in {len(files)} file(s)")
    return all_hits


def typed_in(sources):
    """{formula: sorted files whose text matches its pattern}."""
    return {name: sorted(f for f, text in sources.items() if text and re.search(pat, text)) for name, (pat, _) in TYPED_ONCE.items()}


WRITTEN_REPORTS = {"exact_verifiers_report.json", "review_report.json", "verify_all_report.json"}   # outputs, never tracked


def names_of_missing_files(sources, tracked):
    """(file, name) where a tracked text names a program or data file that is not in the tree.  A join that removes a
    file must leave nothing reading it or pointing to it: the Arb checker opened two removed data files for a day
    and crashed where no default run looks."""
    present = {os.path.basename(f) for f in tracked} | WRITTEN_REPORTS
    out = []
    for path, text in sources.items():
        if not text:
            continue
        if path.endswith(".tex"):       # TeX writes verify\_x.py, and may break a name with \allowbreak
            text = text.replace("\\allowbreak", "").replace("\\_", "_")
        bare = re.findall(r"(?<![\w/*.\\-])([A-Za-z][A-Za-z0-9_]*\.(?:py|json|gp|lean))\b", text)
        # a name written with its place in this tree (the bare pattern skips anything after a slash, so that paths
        # into other repositories are not read as names here)
        placed = re.findall(r"(?<![\w.~/-])(?:scripts|bin|lean|lean/ResidualObstruction|witnesses)/([A-Za-z][A-Za-z0-9_]*\.(?:py|json|gp|lean))\b", text)
        for name in sorted(set(bare) | set(placed)):
            if name not in present:
                out.append((os.path.basename(path), name))
    return out


def unreached_groups(sources, runner_text):
    """(file, group) pairs of grouped files (a GROUPS table of group_ functions) that the review runner does not list."""
    out = []
    for path, text in sources.items():
        if not text or "\nGROUPS = {" not in text:
            continue
        table = text.split("\nGROUPS = {", 1)[1].split("}", 1)[0]
        for name in re.findall(r'"(\w+)": group_\w+', table):
            if f'("{os.path.basename(path)}", ["{name}"' not in runner_text:
                out.append((os.path.basename(path), name))
    return sorted(out)


def unlabelled_data(loaded):
    """Stored data files whose top level is not a labelled object: {path: parsed json} -> paths."""
    return sorted(path for path, data in loaded.items() if not isinstance(data, dict))


def branch_silo_issues(branch, head_sha, main_sha, in_ci=False):
    """Fail local runs on a non-main side branch so concurrent contributors/AIs collaborate on main, not in silos."""
    if in_ci or not branch or not main_sha:
        return []
    if branch != "main":
        return [f"working on side branch '{branch}' ({head_sha[:7]}) instead of main ({main_sha[:7]}): collaborate directly on main (CONTRIBUTING.md rule 10)"]
    return []


def duplicate_definitions(sources):
    """Function bodies that are the same syntax tree in two or more files: {name: [files]}."""
    import ast
    seen = {}
    for path, text in sources.items():
        try:
            tree = ast.parse(text)
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                key = "".join(ast.dump(st) for st in node.body)
                if len(key) >= 400:
                    seen.setdefault(key, {}).setdefault(path, node.name)
    return {next(iter(files.values())): sorted(files) for files in seen.values() if len(files) > 1}


def unhomed_findings(errata_text, read):
    """Rows of the errata page that do not say where the work now holds the finding.
    An Open row must carry a home mark for the file that will hold it; from E-73 on, so must every fixed row;
    and every home mark anywhere must name a file that exists and contains the quoted words."""
    bad = []
    section = None
    for line in errata_text.split("\n"):
        if line.startswith("## "):
            section = line[3:].strip()
        m = re.match(r"\| (E-(\d+)) \|", line)
        marks = HOME_MARK.findall(line)
        for path, words in marks:
            text = read(path)
            if text is None:
                bad.append(f"{m.group(1) if m else 'line'}: no file {path}")
            elif words not in text:
                bad.append(f"{m.group(1) if m else 'line'}: {path} does not contain the quoted words")
        if m and not marks and (section == "Open" or int(m.group(2)) >= 73):
            bad.append(f"{m.group(1)}: no home mark")
    return bad


def audit_c15_curation():
    import runpy
    source_map = runpy.run_path(os.path.join(ROOT, "scripts", "build_map.py"))
    tracked = [f for f in source_map["tracked"]() if os.path.isfile(os.path.join(ROOT, f))]

    def read(path):
        full = os.path.join(ROOT, path)
        return open(full, encoding="utf-8").read() if os.path.isfile(full) else None
    sources = {f: read(f) for f in tracked if f.endswith(".py")}
    dups = duplicate_definitions(sources)
    unhomed = unhomed_findings(read("ERRATA.md") or "", read)
    # failing twins: a planted copy must be found, and a planted row without a home, or with a false one, must be flagged
    twin_src = dict(sources); twin_src["scripts/_twin.py"] = sources.get("scripts/heat_plane.py", "")
    twin_dup = len(duplicate_definitions(twin_src)) > len(dups)
    twin_rows = "## Open\n| E-900 | x | y | found, not placed |\n| E-901 | x | y | Now in `README.md`: \"words that are not there, zq\". |\n"
    twin_home = len(unhomed_findings(twin_rows, read)) == 2
    typed = typed_in(sources)
    runner = read("verify.py") or ""
    unreached = unreached_groups(sources, runner)
    stored_data = {f: json.loads(read(f)) for f in tracked if f.startswith("scripts/") and f.endswith(".json")}
    unlabelled = unlabelled_data(stored_data)
    # failing twins of the three cause clauses: a planted second copy of a formula, a planted group, a planted bare list
    twin_typed = {k: len(v) for k, v in typed_in({**sources, "scripts/_twin.py": "x = 2 * mp.pi ** 2 * n " + "** 4\n"}).items()}["the theta cell"] == len(typed["the theta cell"]) + 1
    twin_group = ("_twin.py", "zz") in unreached_groups({"scripts/_twin.py": 'a = 1\nGROUPS = {"zz": group_zz}\n'}, runner)
    twin_data = unlabelled_data({"scripts/_twin.json": [1, 2]}) == ["scripts/_twin.json"]
    texts = {f: read(f) for f in tracked if f.endswith((".py", ".gp", ".yml", ".lean", ".tex", ".md", ".cff", ".txt"))
             and f not in ("CHANGELOG.md", "ERRATA.md")}                      # the two records name what was removed
    missing_names = names_of_missing_files(texts, tracked)
    twin_missing = names_of_missing_files({"scripts/_twin.py": 'open("no_such_stored_file.' + 'json")\n'}, tracked) == [("_twin.py", "no_such_stored_file." + "json")]
    twin_missing = twin_missing and names_of_missing_files(          # the same name as TeX writes it, and with its place in the tree
        {"shipping_pack/_twin.tex": "\\texttt{scripts/\\allowbreak no\\_such\\_program." + "py}", "_twin.md": "`scripts/no_such_placed." + "py`"},
        tracked) == [("_twin.tex", "no_such_program." + "py"), ("_twin.md", "no_such_placed." + "py")]
    unreached = unreached + [(a, "names " + b + ", which is not in the tree") for a, b in missing_names]
    in_ci = bool(os.environ.get("CI") or os.environ.get("GITHUB_ACTIONS"))
    silo_issues = []
    if os.path.exists(os.path.join(ROOT, ".git")):
        branch = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        head_sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        main_ref = subprocess.run(["git", "rev-parse", "--verify", "main"], cwd=ROOT, capture_output=True, text=True)
        main_sha = main_ref.stdout.strip() if main_ref.returncode == 0 else ""
        silo_issues = branch_silo_issues(branch, head_sha, main_sha, in_ci=in_ci)
    if silo_issues:
        unreached = unreached + [("git", msg) for msg in silo_issues]
    twin_branch = (
        bool(branch_silo_issues("realign/silo", "aaaaaaa", "bbbbbbb", in_ci=False))
        and not branch_silo_issues("main", "aaaaaaa", "aaaaaaa", in_ci=False)
        and not branch_silo_issues("pr-branch", "aaaaaaa", "bbbbbbb", in_ci=True)
    )
    causes = (typed, unreached, unlabelled, twin_typed and twin_group and twin_data and twin_missing and twin_branch)
    return len(tracked), dups, unhomed, twin_dup and twin_home, causes


def projector_expansion(tex):
    """Bind OC4 to the displayed calculation in the standalone proof."""
    body = tex.partition(r"\label{thm:v4}")[2].partition(r"\begin{proof}")[2]
    proof = body.partition(r"\end{proof}")[0]
    display = proof.partition(r"\[")[2].partition(r"\]")[0]
    lhs, expansion, rhs = (
        r"(I+\epsilon U)(I+\epsilon' U)",
        r"(1+\epsilon\epsilon')I+(\epsilon+\epsilon')U",
        r"(1+\epsilon\epsilon')(I+\epsilon U)",
    )
    observed = "".join(display.split()).removesuffix(".")
    return observed == "".join("=".join((lhs, expansion, rhs)).split())


def audit_c16_holistic_foundations(ms_body, not_text, tex_map, pointer_map):
    """Gate 7: Holistic foundations scanner (unoverloaded pi, discrete flatness, implicit lens, Theorem 2F)."""
    issues = []
    calc_tex = tex_map["obstruction_calculus_and_finite_witnesses.tex"]
    if not projector_expansion(calc_tex):
        issues.append("Check the unnormalized projector expansion against OC4")
    # Changing only the paper must fail even when all numerical projections pass.
    factor = r"(1+\epsilon\epsilon')(I+\epsilon U)"
    for replacement in ("2" + factor, ""):
        altered = calc_tex.replace(factor, replacement)
        if altered == calc_tex or projector_expansion(altered):
            issues.append("Unchallenged projector coefficient in the standalone proof")
    anchors = {
        "thm2f_heading": ("### Theorem 2F" in ms_body),
        "implicit_lens_eq": (r"P_s + Q_s \;=\; I" in ms_body and "implicit locality lens" in not_text),
        "flat_delta_gamma": (
            r"\Gamma_m(u, v, h)" in ms_body
            and r"\sum_{h=1}^{m} \Gamma_m(u, v, h) \;=\; 0" in ms_body
        ),
        "dalzell_pi_residual": (r"\frac{22}{7} - \pi" in ms_body and r"\frac{1}{1260}" in ms_body),
        "flat_additivity_defect": ("flat additivity defect" in ms_body and "flat additivity defect" in not_text),
        "law3_invertibility_guard": (
            "invertible in $R$" in ms_body
            and "invertible in the active coefficient ring" in calc_tex
        ),
        "tex_thm2f_anchor": (r"\label{thm:holistic}" in calc_tex),
    }
    for k, ok_flag in anchors.items():
        if not ok_flag:
            issues.append(f"missing:{k}")

    # Active violation patterns (preserving classical orthogonal polynomials \pi_n, \pi_m, \pi_0, \pi_1 in §5.4)
    proj_pi_pat = re.compile(
        r"\\pi_(?:X|Y|i|\{\\mathrm\{eq\}\})\b"
        r"|\\pi\s*:\s*[^$\n]{0,40}\\twoheadrightarrow"
        r"|\\pi_[12]\s*:\s*[^$\n]{0,25}\\to"
        r"|E_\\Pi\b|O_\\Pi\b|\\Pi\s*=\s*\(\\pi|\\ker\s*\\Pi\b|\\ker\s*\\pi\b|B\(\\Pi,"
    )
    curv_misnomer_pat = re.compile(
        r"\bnonlinear\s+(?:rectangular\s+)?curvature\b"
        r"|\brectangular\s+curvature\b"
        r"|\bFano\s+curvatures?\b"
        r"|\bBianchi\s+(?:\\?\$?2\\?\$?-)?cocycle\b",
        re.IGNORECASE,
    )
    container_pat = re.compile(
        r"\bthe\s+set\s+the\s+readings\s+act\s+on\b"
        r"|\bthe\s+carrier\s+is\s+the\s+scene\b"
        r"|\bcontainer\s+box\s+underneath\b",
        re.IGNORECASE,
    )
    erasure_pat = re.compile(
        r"\bdissolved\s+means\s+erased\b"
        r"|\bcoerces\s+the\s+residual\s+to\s+0\b"
        r"|\bsets?\s+the\s+residual\s+to\s+zero\s+by\s+erasure\b",
        re.IGNORECASE,
    )
    targets = (
        [("RH_UNIFIED_MANUSCRIPT.md", ms_body), ("NOTATION.md", not_text)]
        + list(tex_map.items())
        + list(pointer_map.items())
    )
    for fname, txt in targets:
        for label, pat in (
            ("overloaded_proj_pi", proj_pi_pat),
            ("discrete_curvature_misnomer", curv_misnomer_pat),
            ("container_carrier", container_pat),
            ("erasure_conflation", erasure_pat),
        ):
            m = pat.search(txt)
            if m:
                issues.append(f"{label}:{fname}:{m.group(0)}")
    return issues


def run_c16_twins(ms_body, not_text, tex_map, pointer_map):
    """Non-vacuous failing-twin self-tests for Gate 7 (C16)."""
    twins = [
        ("C16_twin_proj_pi", ms_body + "\nLet $\\pi_X: X \\twoheadrightarrow S_X$ be a reading.\n"),
        ("C16_twin_curvature", ms_body + "\nThe nonlinear rectangular curvature $\\mathcal{K}_{G'}$ holds.\n"),
        ("C16_twin_container", ms_body + "\nA carrier is the set the readings act on.\n"),
        ("C16_twin_erasure", ms_body + "\nHere dissolved means erased.\n"),
        ("C16_twin_dropped_2f", ms_body.replace("### Theorem 2F", "### Removed")),
    ]
    missed = [name for name, corrupted in twins if not audit_c16_holistic_foundations(corrupted, not_text, tex_map, pointer_map)]
    return len(twins), missed


def main():
    # 1. CITATION.cff vs CHANGELOG.md vs lean/lakefile.toml version
    cit = read_text("CITATION.cff")
    chg = read_text("CHANGELOG.md")
    lake = read_text("lean/lakefile.toml")
    m_cit = re.search(r'^version:\s*"([^"]+)"', cit, re.MULTILINE)
    m_chg = re.search(r'^##\s+\[?v([0-9]+\.[0-9]+\.[0-9]+)\]?', chg, re.MULTILINE)
    m_lake = re.search(r'^version\s*=\s*"([^"]+)"', lake, re.MULTILINE)
    ver_cit = m_cit.group(1) if m_cit else None
    ver_chg = m_chg.group(1) if m_chg else None
    ver_lake = m_lake.group(1) if m_lake else None
    ok("C1", ver_cit is not None and ver_cit == ver_chg == ver_lake,
       f"CITATION.cff ({ver_cit}) == CHANGELOG.md (v{ver_chg}) == lean/lakefile.toml ({ver_lake})")

    # 2. bin/build_tex.py -v --check -> 0 warning(s)
    proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "bin", "build_tex.py"), "-v", "--check"],
        cwd=ROOT, capture_output=True, text=True,
    )
    out = proc.stdout + proc.stderr
    ok("C2", proc.returncode == 0 and "CHECK PASSED" in out and "warning" not in out.lower(),
       f"build_tex.py -v --check exited {proc.returncode} with 0 warnings")

    # 3. shipping_pack/*.tex == 7 and referenced in README.md and FOR_REVIEWERS.md
    ship_dir = os.path.join(ROOT, "shipping_pack")
    tex_files = sorted(f for f in os.listdir(ship_dir) if f.endswith(".tex"))
    readme = read_text("README.md")
    for_rev = read_text("FOR_REVIEWERS.md")
    missing_ref = [f for f in tex_files if f not in readme or f not in for_rev]
    ok("C3", len(tex_files) == 7 and not missing_ref,
       f"7 shipping_pack/*.tex notes present and referenced in README.md & FOR_REVIEWERS.md (missing={missing_ref})")

    # 4. Zero sorry / admit in lean/**/*.lean
    lean_root = os.path.join(ROOT, "lean")
    lean_files = []
    for dirpath, dirnames, filenames in os.walk(lean_root):
        dirnames[:] = [d for d in dirnames if d != ".lake"]
        for fn in filenames:
            if fn.endswith(".lean"):
                lean_files.append(os.path.join(dirpath, fn))
    bad_lean = []
    code_files = {}
    main_heading = None
    for lf in lean_files:
        with open(lf, encoding="utf-8") as source:
            cleaned, heading = lean_source_inventory(source.read())
        code_files[lf] = cleaned
        if lf == os.path.join(lean_root, "Main.lean"):
            main_heading = heading
        if re.search(r"\b(sorry|admit)\b", cleaned):
            bad_lean.append(os.path.relpath(lf, ROOT))
    ok("C4", len(lean_files) >= 5 and not bad_lean,
       f"{len(lean_files)} Lean files scanned with zero sorry/admit (bad={bad_lean})")

    # 5. Single-source verification inventory sync (RH_UNIFIED_MANUSCRIPT.md Appendix A + RESULTS.md)
    oc_proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "scripts", "verify_obstruction_calculus_exact.py")],
        cwd=ROOT, capture_output=True, text=True,
    )
    m_oc = re.search(r"(\d+)/(\d+)\s+checks passed", oc_proc.stdout)
    oc_n = m_oc.group(1) if m_oc else None
    oc_count = f"{m_oc.group(1)}/{m_oc.group(2)}" if m_oc else None
    inventory_docs = ["RH_UNIFIED_MANUSCRIPT.md", "RESULTS.md"]
    pat_oc = re.compile(rf"\b{oc_n}(?:/{oc_n}|\s+exact)\b") if oc_n else None
    stale_oc = [d for d in inventory_docs if not pat_oc or not pat_oc.search(read_text(d))]
    # Finding the right count somewhere is not enough: a second, stale statement of it in the same file passed
    # for four joins.  Every statement of the count, in each file that makes one, must be the suite's own.
    for d in inventory_docs + ["README.md"]:
        for a, _b in re.findall(r"`?(\d+)/(\d+)`?\s+(?:obstruction-calculus|OC\b)", read_text(d)):
            if a != oc_n:
                stale_oc.append(f"{d}(states OC {a})")

    m_lean = re.search(r"all\s+(\d+)\s+headline\s+theorems", read_text("lean/Main.lean"))
    lean_n = m_lean.group(1) if m_lean else None
    stale_lean = [d for d in inventory_docs if not lean_n or not re.search(rf"\b{lean_n}\b", read_text(d))]
    # The number in Main.lean's sentence is typed by hand: require it to equal the number of audited theorems,
    # and require every file that states a Lean theorem count to state that number.
    # Main.lean has two parts: the headline theorems (counted) and, after the SUPPORTING THEOREMS heading,
    # every other public theorem (audited, not counted).
    main_lean = code_files[os.path.join(lean_root, "Main.lean")]
    if main_heading is None:
        stale_lean.append("lean/Main.lean(missing supporting-theorems heading)")
    headline_part = main_lean[:main_heading]
    lean_printed = len(re.findall(r"^#print axioms ", headline_part, re.MULTILINE))
    if lean_n is None or str(lean_printed) != lean_n:
        stale_lean.append(f"lean/Main.lean(sentence={lean_n}, audited={lean_printed})")
    # No public theorem in lean/ may escape the axiom audit, and no audited name may be undefined or listed twice.
    audited_all = re.findall(r"^#print axioms ResidualObstruction\.([A-Za-z0-9_']+)", main_lean, re.MULTILINE)
    headline_names = set(re.findall(r"^#print axioms ResidualObstruction\.([A-Za-z0-9_']+)", headline_part, re.MULTILINE))
    public_by_file = {
        path: set(re.findall(r"^[ \t]*theorem\s+([A-Za-z0-9_']+)", code, re.MULTILINE))
        for path, code in code_files.items()
    }
    # Moving reports between modules can preserve the total and every audited name.
    guide_rows = re.findall(
        r"^\| \*\*\[`[^`]+`\]\((ResidualObstruction/[^)]+\.lean)\)\*\* \| \*\*(\d+)\*\* \|",
        read_text("lean/README.md"), re.MULTILINE,
    )
    remaining_modules = {os.path.relpath(path, lean_root) for path in code_files
                         if os.path.dirname(path) == os.path.join(lean_root, "ResidualObstruction")}
    for module, count in guide_rows:
        if module not in remaining_modules:
            stale_lean.append(f"lean/README.md(duplicate or unknown module {module})")
            continue
        remaining_modules.remove(module)
        definitions = public_by_file[os.path.join(lean_root, module)]
        actual_count = len(definitions & headline_names)
        if actual_count != int(count):
            stale_lean.append(f"lean/README.md({module}: {count} headline claims listed, {actual_count} audited)")
    for module in sorted(remaining_modules):
        stale_lean.append(f"lean/README.md(missing module {module})")
    public_thms = set().union(*public_by_file.values())
    for name in sorted(public_thms - set(audited_all)):
        stale_lean.append(f"lean/Main.lean(public theorem not axiom-audited: {name})")
    for name in sorted(set(audited_all) - public_thms):
        stale_lean.append(f"lean/Main.lean(audits undefined theorem {name})")
    if len(audited_all) != len(set(audited_all)):
        stale_lean.append("lean/Main.lean(a theorem is audited twice)")
    lean_count_pat = re.compile(
        r"`?(\d+)`?\s+(?:zero-`?sorry`?,?\s+(?:zero-Mathlib\s+)?(?:Lean 4\s+)?(?:headline\s+)?theorems"r"|headline theorems|theorems,\s+zero\s+`?sorry`?|algebraic/integer\s+core\s+theorems)"
    )
    lean_count_docs = [
        "README.md", "FOR_REVIEWERS.md", "RESULTS.md", "OUTSIDE_REPORTS.md",
        "PROVENANCE_AND_STANDING.md", "AI_USE.md", "CITATION.cff",
        "RH_UNIFIED_MANUSCRIPT.md", ".github/workflows/verify.yml",
    ]
    for d in lean_count_docs:
        for n in lean_count_pat.findall(read_text(d)):
            if n != lean_n:
                stale_lean.append(f"{d}(states {n})")
    # Every Lean theorem the ledger names in its Lean row must be a theorem defined in lean/.
    lean_defined = set()
    for code in code_files.values():
        lean_defined.update(re.findall(r"^[ \t]*(?:private\s+)?theorem\s+([A-Za-z0-9_']+)", code, re.MULTILINE))
    for line in read_text("RESULTS.md").splitlines():
        if "Lean 4 formal core" in line:
            for name in re.findall(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`", line):
                if name not in lean_defined:
                    stale_lean.append(f"RESULTS.md(names undefined Lean theorem {name})")

    z3_static_n = str(len(re.findall(r'(?:prove_unsat|synth_sat|ok)\(\s*"(Z3-[^"]+)"', read_text("scripts/verify_z3_adversarial.py"))))
    z3_live_ok = int(z3_static_n) > 0
    try:
        import z3  # noqa: F401
        z3_proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, "scripts/verify_z3_adversarial.py"), "--strict"],
            capture_output=True, text=True,
        )
        m_z3 = re.search(r"(\d+)\s+of\s+\1\s+Z3\s+SMT\s+checks\s+pass", z3_proc.stdout)
        z3_live_ok = (z3_proc.returncode == 0 and m_z3 is not None and m_z3.group(1) == z3_static_n)
    except ImportError:
        pass
    stale_z3 = [d for d in inventory_docs if not re.search(rf"\b{z3_static_n}\b", read_text(d))]
    # and every tally written beside "Z3" must be that number (finding the number somewhere is not enough)
    for d in inventory_docs + ["README.md"]:
        for a, b in re.findall(r"`?(\d+)/\d+`?\s+Z3\b|\bZ3\s*\(?`?(\d+)/\d+", read_text(d)):
            if (a or b) != z3_static_n:
                stale_z3.append(f"{d}(states Z3 {a or b})")

    ra_proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "scripts/verify_relational_arithmetic.py")],
        cwd=ROOT, capture_output=True, text=True,
    )
    m_ra = re.search(r"(\d+)\s+of\s+\1\s+relational\s+arithmetic\s+checks\s+pass", ra_proc.stdout)
    ra_n = m_ra.group(1) if m_ra else None
    stale_ra = [
        d for d in inventory_docs
        if not ra_n or not re.search(rf"\b{ra_n}/{ra_n}\b", read_text(d))
    ]
    ok("C5", oc_proc.returncode == 0 and oc_count is not None and z3_live_ok and ra_proc.returncode == 0 and ra_n is not None and not stale_oc and not stale_lean and not stale_z3 and not stale_ra,
       f"single-source inventory synced (OC {oc_count}, Lean {lean_n}, Z3 {z3_static_n}, RA {ra_n}/{ra_n}; stale={stale_oc + stale_lean + stale_z3 + stale_ra})")

    # 6. Independent verification artifacts exist & are documented in RESULTS.md (and linked from README.md)
    ledger = read_text("RESULTS.md")
    layers = [
        "lean/Main.lean",
        "scripts/verify_arb_certified.py",
        "scripts/verify_z3_adversarial.py",
        "scripts/verify_pari_arithmetic.gp",
        "scripts/verify_relational_arithmetic.py",
        "scripts/verify_prime_lattice_flux_exact.py",
        "scripts/audit_consistency.py",
    ]
    missing_files = [p for p in layers if not os.path.exists(os.path.join(ROOT, p))]
    undoc_ledger = [p for p in layers if os.path.basename(p) not in ledger]
    readme_links_ledger = "RESULTS.md" in readme
    ok("C6", not missing_files and not undoc_ledger and readme_links_ledger,
       f"all {len(layers)} verification layers exist & documented in RESULTS.md, linked from README.md (missing={missing_files}, undoc={undoc_ledger})")

    # 7. Exact audit runner, CI workflow & single-source inventory counts stay in sync
    exact_audit_src = read_text("verify.py")
    ci_src = read_text(".github/workflows/verify.yml")
    ea_scripts = re.findall(r'\("(scripts/[^"]+\.py)",', exact_audit_src)
    # CI reaches the exact suites through the one table: it must call the runner that reads it.
    missing_ci = [] if "python3 verify.py --exact" in ci_src else ["verify.py --exact"]
    ea_n = str(len(ea_scripts))
    # The suite count is whatever the runner lists.  A file that types a count in words of this form must type that
    # one; the ledger row must carry the runner's two tallies.  (The earlier clause searched three files for the bare
    # number and listed 16-19 as "old": it passed on any stray "20" and failed the day a join lowered the count.)
    count_form = re.compile(r"\b(\d+)(?:/\d+)?\s+(?:stdlib|standard-library)\s+(?:exact|verification)\s+suites|`(\d+)` suites")
    all_companion_docs = [
        "README.md", "CONTRIBUTING.md", "requirements.txt", "SECURITY.md", "AI_USE.md", "CITATION.cff",
        "RESULTS.md", "FOR_REVIEWERS.md", "RH_UNIFIED_MANUSCRIPT.md",
    ]

    def wrong_counts(text):
        return sorted({n for pair in count_form.findall(text) for n in pair if n and n != ea_n})

    old_count_hits = [d for d in all_companion_docs if wrong_counts(read_text(d))]
    guards_n = str(len(ea_scripts) + 2)
    ledger_row = f"{ea_n}/{ea_n} stdlib verification suites + {guards_n}/{guards_n} strict"
    stale_ea = [] if ledger_row in read_text("RESULTS.md") else [f"RESULTS.md lacks '{ledger_row}'"]
    stale_ea += [s for s in ea_scripts if not os.path.exists(os.path.join(ROOT, s))]
    # A tally written beside a program's name must be the tally that program printed in the last exact run.  (The
    # README gave one suite's count of four joins ago; nothing compared a stated tally with a run.)
    report_path = os.path.join(ROOT, "witnesses", "exact_verifiers_report.json")
    if os.path.exists(report_path):
        printed = {}
        for r in json.load(open(report_path)).get("results", []):
            m_t = re.search(r"(\d+)\s*(?:/|of)\s*(\d+)", r.get("summary_line", ""))
            if m_t:
                printed[os.path.basename(r["script"])] = m_t.group(1)
        stated_in = ["README.md", "RESULTS.md", "RH_UNIFIED_MANUSCRIPT.md"] + tex_files
        for d in stated_in:
            text = read_text(d if d.endswith(".md") else os.path.join("shipping_pack", d))
            for name, n in re.findall(r"scripts/(\w+\.py)[`}]*\s*\((?:`|\\texttt\{)?(\d+)/\d+", text):
                if name in printed and printed[name] != n:
                    stale_ea.append(f"{d} states {n} for {name}, which printed {printed[name]}")
            if "verify_collatz_duality_and_order_exact.py" in printed:
                col_n = printed["verify_collatz_duality_and_order_exact.py"]
                for n in re.findall(r"`?(\d+)/\1`?\s+Collatz", text):
                    if n != col_n:
                        stale_ea.append(f"{d} states {n}/{n} Collatz, which printed {col_n}")
    # Appendix A of the manuscript states the same three counts in backticks; they are the runner's and this file's.
    appendix = read_text("RH_UNIFIED_MANUSCRIPT.md")
    gates_n = str(len(re.findall(r'(?m)^    ok\("C\d+"', read_text("scripts/audit_consistency.py"))))
    for want in (f"`{ea_n}` standard-library verification suites (`{guards_n}` `-O` assertion guards",
                 f"`{ea_n}` stdlib suites (`{guards_n}` `-O` guards",
                 f"`{gates_n}/{gates_n}` adversarial consistency"):
        if want not in appendix:
            stale_ea.append(f"RH_UNIFIED_MANUSCRIPT.md Appendix A lacks '{want}'")
    for n in re.findall(r"audit_consistency\.py` \(`?(\d+)/\d+`?\)", appendix + read_text("RESULTS.md")):
        if n != gates_n:
            stale_ea.append(f"a stated gate tally is {n}, the gate has {gates_n}")
    other = str(len(ea_scripts) + 1)
    if wrong_counts(f"{other}/{other} stdlib verification suites") != [other] or wrong_counts(f"all {ea_n} standard-library verification suites") or wrong_counts(f"`{other}` suites") != [other]:
        stale_ea += ["the suite-count clause did not tell a wrong count from the right one"]
    # The map checks references from the entry points. The runners establish which checks execute.
    map_run = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_map.py"), "--check"], capture_output=True, text=True)
    map_stale = [] if map_run.returncode == 0 else ["MAP.md: " + (map_run.stdout.strip().splitlines() or ["check failed"])[-1]]
    stale_ea = stale_ea + map_stale
    # No program may print a number it did not compute (a typed value drifts from the computation while the run
    # stays green).  The scanner is run on the whole tree, and on a planted bad line to prove it can fail.
    pv_hits = run_printed_values([ROOT], quiet=True)
    if pv_hits:
        stale_ea = stale_ea + ["printed values: " + "; ".join(pv_hits[:3])]
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as planted:
        planted.write('print("the two fibers read 20 and 16")\n')
    pv_twin_hits = scan_printed_values(planted.name)
    os.unlink(planted.name)
    if not pv_twin_hits:
        stale_ea = stale_ea + ["printed-value scanner did not reject a planted typed value"]
    ok("C7", bool(ea_scripts) and not missing_ci and not stale_ea and not old_count_hits,
       f"all {len(ea_scripts)} verify.py --exact scripts in CI verify.yml & synced in inventory (missing={missing_ci}, stale={stale_ea}, old_counts={old_count_hits})")

    # 8. Unified verify.py runner, zero residual internal jargon, and zero load-bearing (M)/(J) closure claims
    has_verify_py = os.path.exists(os.path.join(ROOT, "verify.py"))
    verify_py_refs = ("verify.py" in readme) and ("verify.py" in ledger)
    jargon_pat = re.compile(
        r"LAT-T|VINCULUM|ten interrogatives|Pillar 10b|sealed bridge|WHICH WAY|\+\+\+\+|role `ORDER`"
    )
    jargon_files = ["RH_UNIFIED_MANUSCRIPT.md", "README.md", "NOTATION.md", "verify_all.py"]
    jargon_hits = [f for f in jargon_files if jargon_pat.search(read_text(f))]
    script_leak_pat = re.compile(
        r"\b(?:Alpoge|TMP4|AF16)\b|sources/zeta_paper\.txt|/opt/homebrew/bin/gp|/usr/bin/python3"
    )
    script_files = [
        os.path.join("scripts", f)
        for f in sorted(os.listdir(os.path.join(ROOT, "scripts")))
        if f.endswith((".py", ".gp")) and f != "audit_consistency.py"
    ] + ["verify.py", "verify_all.py"] + [os.path.relpath(lf, ROOT) for lf in lean_files]
    script_leaks = [f for f in script_files if script_leak_pat.search(read_text(f))]
    closure_pat = re.compile(
        r"Main Theorem \(RH, settled|settled by combination|by `\(J\)`|==> MAIN THEOREM"
    )
    closure_files = [
        "RH_UNIFIED_MANUSCRIPT.md",
        "README.md",
        "RESULTS.md",
    ]
    closure_hits = [f for f in closure_files if closure_pat.search(read_text(f))]
    ok("C8", has_verify_py and verify_py_refs and not jargon_hits and not script_leaks and not closure_hits,
       f"verify.py present & documented, zero residual jargon ({jargon_hits}), zero script/Lean leaks ({script_leaks}), zero load-bearing (M)/(J) closure ({closure_hits})")

    # 9. Three-Boundary & Provenance-Sink Hygiene Gate
    ms_text = read_text("RH_UNIFIED_MANUSCRIPT.md")
    app_idx = ms_text.find("## Appendix A.")
    ms_body = ms_text[:app_idx] if app_idx != -1 else ms_text

    # Boundary 1: Mathematics-only files (manuscript body before Appendix A, NOTATION.md, 7 shipping_pack/*.tex)
    retired_tags = re.compile(r"\b(?:DERIVED|MEASUREMENT|SOURCE-P|SOURCE-L|LEAD)\b|`\(M\)`")
    math_prose_forbidden = re.compile(
        r"Alpöge|Masullo|Hamburger-free|proved here|zero unproved external imports|not peer-reviewed",
        re.IGNORECASE,
    )
    body_inline_verifier = re.compile(r"verified in Lean|scripts/verify_")
    b1_hits = []
    for pat in (retired_tags, math_prose_forbidden, body_inline_verifier):
        m = pat.search(ms_body)
        if m:
            b1_hits.append("RH_UNIFIED_MANUSCRIPT.md(body):" + m.group(0))
    for rel in ["NOTATION.md", "CITATION.cff"] + [os.path.join("shipping_pack", f) for f in tex_files]:
        txt = read_text(rel)
        for pat in (retired_tags, math_prose_forbidden):
            m = pat.search(txt)
            if m:
                b1_hits.append(f"{rel}:{m.group(0)}")

    # Boundary 2: Historical archive sink (PROVENANCE_AND_STANDING.md) — decoupled from mathematical front doors
    prov_exists = os.path.exists(os.path.join(ROOT, "PROVENANCE_AND_STANDING.md"))
    prov_text = read_text("PROVENANCE_AND_STANDING.md") if prov_exists else ""
    prov_stale = "Digested for historical comparison in §4A" in prov_text
    sink_linkers = [
        "CONTRIBUTING.md", "AI_USE.md",
    ]
    missing_sink_links = [d for d in sink_linkers if "PROVENANCE_AND_STANDING.md" not in read_text(d)]
    front_door_sinks = [
        d for d in ("README.md", "NOTATION.md", "FOR_REVIEWERS.md", "RESULTS.md", "OUTSIDE_REPORTS.md")
        if "PROVENANCE_AND_STANDING.md" in read_text(d)
    ]
    if "## What this is, and what it is not" in readme:
        front_door_sinks.append("README.md:negative_self_definition_opener")

    # Boundary 3: Pointer docs, governance docs, & verification ledger free of retired tags, stale refs, & leaks
    pointer_prose_forbidden = re.compile(
        r"Alpöge|Masullo|Hamburger-free|proved here|zero unproved external imports|§4A|Theorem 2A\(a\)|§4\.1\b|§2 item [456]\b",
        re.IGNORECASE,
    )
    pointer_docs = [
        "README.md", "FOR_REVIEWERS.md", "RESULTS.md",
        "OUTSIDE_REPORTS.md", "CONTRIBUTING.md",
    ]
    b3_hits = []
    for d in pointer_docs:
        txt = read_text(d)
        for pat in (retired_tags, pointer_prose_forbidden):
            m = pat.search(txt)
            if m:
                b3_hits.append(f"{d}:{m.group(0)}")
    for gov in ("SECURITY.md", "NOTICE", "sources/README.md"):
        if os.path.exists(os.path.join(ROOT, gov)):
            m = retired_tags.search(read_text(gov))
            if m:
                b3_hits.append(f"{gov}:{m.group(0)}")
    # Also ensure OUTSIDE_REPORTS.md stays free of bare signed collapses
    out_rep = read_text("OUTSIDE_REPORTS.md")
    if re.search(r"\\mathcal\{O\}\(U\)\s*\\le\s*0|\\mathcal\{O\}_\\mu\(Y\)\s*\\le\s*0", out_rep):
        b3_hits.append("OUTSIDE_REPORTS.md:bare_signed_collapse")
    # Ban GitHub-disallowed \operatorname macro across all root Markdown files
    for md_name in sorted(f for f in os.listdir(ROOT) if f.endswith(".md")):
        if "\\operatorname" in read_text(md_name):
            b3_hits.append(f"{md_name}:disallowed_operatorname")

    ok("C9", not b1_hits and prov_exists and not prov_stale and not missing_sink_links and not front_door_sinks and not b3_hits,
       f"Three-Boundary & Front-Door Purity gate clean (math_leaks={b1_hits}, prov_stale={prov_stale}, missing_archive_links={missing_sink_links}, front_door_sinks={front_door_sinks}, pointer_leaks={b3_hits})")

    # 10-14. Adversarial Contextual Audit Gates (C10-C14) + Non-Vacuous Failing-Twin Self-Tests
    not_text = read_text("NOTATION.md")
    tex_map = {f: read_text(os.path.join("shipping_pack", f)) for f in tex_files}
    scripts_map = {
        p: read_text(p)
        for p in (
            "scripts/verify_prime_lattice_flux_exact.py",
            "scripts/verify_notes_exact.py",
            "scripts/verify_collatz_duality_and_order_exact.py",
            "scripts/verify_obstruction_calculus_exact.py",
        )
    }
    pointer_map = {d: read_text(d) for d in ("README.md", "RESULTS.md")}

    c10_issues = audit_c10_contextual_sign(ms_body, not_text, tex_map)
    ok("C10", not c10_issues,
       f"Gate 1 Contextual Sign & =-Bound adversarial scan clean across manuscript + 7 shipping_pack notes (issues={c10_issues})")

    c11_issues = audit_c11_base_relativity(ms_body, tex_map, scripts_map)
    ok("C11", not c11_issues,
       f"Gate 2 Base Relativity scan clean across manuscript + shipping_pack + multi-base verifiers (issues={c11_issues})")

    c12_issues = audit_c12_scene_continuum(ms_body, tex_map)
    ok("C12", not c12_issues,
       f"Gate 3 Scene Relativity Continuum & 3-state codifferential permutation scan clean (issues={c12_issues})")

    c13_issues = audit_c13_terminology_precision(ms_body, not_text, tex_map)
    ok("C13", not c13_issues,
       f"Gate 4 Contextual Terminology Precision & cross-cluster collision scan clean (issues={c13_issues})")

    c14_cleaves = audit_c14_limit_cleave(ms_body, pointer_map, tex_map)
    c14_missed_twins = run_gate_sensitivity_self_test(ms_body, not_text, tex_map, scripts_map, pointer_map)
    ok("C14", not c14_cleaves and not c14_missed_twins,
       f"Gate 5 Limit-Cleave ban (cleaves={c14_cleaves}) & 7/7 non-vacuous failing-twin self-tests (missed={c14_missed_twins})")

    n_files, dups, unhomed, twins_ok, (typed, unreached, unlabelled, cause_twins) = audit_c15_curation()
    typed_ok = all(len(typed[name]) == rec for name, (_, rec) in TYPED_ONCE.items())
    ok("C15", n_files == FILE_COUNT and len(dups) == DUPLICATE_DEFS and not unhomed and twins_ok
       and typed_ok and not unreached and not unlabelled and cause_twins,
       f"Gate 6 Curation: {n_files} tracked files (recorded {FILE_COUNT}, curating toward {FILE_TARGET}); "
       f"{len(dups)} function bodies repeated across files (recorded {DUPLICATE_DEFS}): {sorted(dups)}; "
       f"findings without a home in the work: {unhomed}; failing twins caught: {twins_ok}; "
       "files typing a named formula (found, recorded): "
       + "; ".join(f"{name} {len(typed[name])}, {rec}" for name, (_, rec) in TYPED_ONCE.items())
       + f"; groups no runner reaches: {unreached}; stored data without labels: {unlabelled}; cause twins caught: {cause_twins}")
    for name in TYPED_ONCE:
        print(f"      {name}: {', '.join(os.path.basename(f) for f in typed[name])}")

    c16_issues = audit_c16_holistic_foundations(ms_body, not_text, tex_map, pointer_map)
    c16_total, c16_missed = run_c16_twins(ms_body, not_text, tex_map, pointer_map)
    c16_caught = c16_total - len(c16_missed)
    ok("C16", not c16_issues and not c16_missed,
       f"Gate 7 Holistic Foundations clean (issues={c16_issues}) & {c16_caught}/{c16_total} failing twins caught (missed={c16_missed})")

    print(f"{sum(res)} of {len(res)} consistency audit checks pass")
    print_manual_read_checklist()
    raise SystemExit(0 if all(res) else 1)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--printed-values":
        raise SystemExit(1 if run_printed_values(sys.argv[2:]) else 0)
    main()
