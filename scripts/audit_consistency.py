#!/usr/bin/env python3
"""Stdlib-only programmatic manuscript-to-verifier consistency & boundary auditor.

Checks automatically:
  C1. CITATION.cff version matches top release heading in CHANGELOG.md and lean/lakefile.toml.
  C2. bin/build_tex.py -v --check exits 0 with 0 warning(s).
  C3. shipping_pack/*.tex has 7 notes and all 7 filenames appear in README.md and FOR_REVIEWERS.md.
  C4. lean/**/*.lean contains zero `sorry` or `admit` tokens outside comments/docstrings.
  C5. Single-source verification inventory sync: live OC, Lean 4, Z3, and RA counts match
      RH_UNIFIED_MANUSCRIPT.md (Appendix A) and VERIFICATION_LEDGER.md.
  C6. All independent verification layers exist on disk and are documented in VERIFICATION_LEDGER.md
      (with README.md pointing to VERIFICATION_LEDGER.md and verify.py).
  C7. Exact audit runner scripts are present in CI (.github/workflows/verify.yml) and synced in the
      authoritative inventory (RH_UNIFIED_MANUSCRIPT.md, VERIFICATION_LEDGER.md, requirements.txt),
      with zero stale 16/17/18/19 exact-verifier counts in any companion doc.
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
        Theorem 1', Theorem D3-0, Theorem D3-M, Proposition 5A(a), Theorem 8(a)-(b)) with active
        violation scanning for hardcoded F_2^2 / mod 2 regressions AND multi-base verifier loops
        in scripts/verify_prime_lattice_flux_exact.py, verify_exclusions_and_cycles_exact.py, and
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

Always prints a [MANUAL READ REQUIRED] checklist reminding reviewers/authors of the nine manual
inspections (boundaries, provenance, single-source inventory, visual PDF check, per-change
contextual sign, base relativity, scene continuum, terminology precision, and the plain-language
Wiki return loop) that regex/automated checks cannot replace.

Zero third-party dependencies. Refuses to run under python -O.
"""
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


def strip_lean_comments(src):
    # Remove /- ... -/ block comments (non-nested) and -- line comments
    no_block = re.sub(r"/-.*?-/", "", src, flags=re.DOTALL)
    no_line = re.sub(r"--[^\n]*", "", no_block)
    return no_line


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
    print("  3. Single-source inventory (VERIFICATION_LEDGER.md + Appendix A) vs. pointer docs:")
    print("     - Confirm README.md, FOR_REVIEWERS.md, OPEN_STATEMENTS.md, ORIGINAL_RESULTS.md,")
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
        "tex_calc_unsigned": (r"x=s_X(\pi_X(x))+r_X(x)" in tex_map["obstruction_calculus_and_finite_witnesses.tex"]),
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
    # Strip the Sign-Free Continuum comparison table's collapsed-form column when checking bare collapses
    ms_no_table = "\n".join(
        line for line in ms_body.splitlines()
        if not line.lstrip().startswith("| **§5.2A Thms D3-0+, D3-M**")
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
        "script_excl_multibase": ("for b in (2, 3, 4, 5):" in scripts_map["scripts/verify_exclusions_and_cycles_exact.py"]),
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
    for lf in lean_files:
        cleaned = strip_lean_comments(open(lf, "r", encoding="utf-8").read())
        cleaned = re.sub(r'"[^"]*"', '""', cleaned)
        if re.search(r"\b(sorry|admit)\b", cleaned):
            bad_lean.append(os.path.relpath(lf, ROOT))
    ok("C4", len(lean_files) >= 5 and not bad_lean,
       f"{len(lean_files)} Lean files scanned with zero sorry/admit (bad={bad_lean})")

    # 5. Single-source verification inventory sync (RH_UNIFIED_MANUSCRIPT.md Appendix A + VERIFICATION_LEDGER.md)
    oc_proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "scripts", "verify_obstruction_calculus_exact.py")],
        cwd=ROOT, capture_output=True, text=True,
    )
    m_oc = re.search(r"(\d+)/(\d+)\s+checks passed", oc_proc.stdout)
    oc_n = m_oc.group(1) if m_oc else None
    oc_count = f"{m_oc.group(1)}/{m_oc.group(2)}" if m_oc else None
    inventory_docs = ["RH_UNIFIED_MANUSCRIPT.md", "VERIFICATION_LEDGER.md"]
    pat_oc = re.compile(rf"\b{oc_n}(?:/{oc_n}|\s+exact)\b") if oc_n else None
    stale_oc = [d for d in inventory_docs if not pat_oc or not pat_oc.search(read_text(d))]

    m_lean = re.search(r"all\s+(\d+)\s+headline\s+theorems", read_text("lean/Main.lean"))
    lean_n = m_lean.group(1) if m_lean else None
    stale_lean = [d for d in inventory_docs if not lean_n or not re.search(rf"\b{lean_n}\b", read_text(d))]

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

    # 6. Independent verification artifacts exist & are documented in VERIFICATION_LEDGER.md (and linked from README.md)
    ledger = read_text("VERIFICATION_LEDGER.md")
    layers = [
        "lean/Main.lean",
        "scripts/verify_arb_certified.py",
        "scripts/verify_z3_adversarial.py",
        "scripts/verify_pari_arithmetic.gp",
        "scripts/verify_relational_arithmetic.py",
        "scripts/verify_nonsymmetric_differential_exact.py",
        "scripts/verify_prime_lattice_flux_exact.py",
        "scripts/audit_consistency.py",
    ]
    missing_files = [p for p in layers if not os.path.exists(os.path.join(ROOT, p))]
    undoc_ledger = [p for p in layers if os.path.basename(p) not in ledger]
    readme_links_ledger = "VERIFICATION_LEDGER.md" in readme
    ok("C6", not missing_files and not undoc_ledger and readme_links_ledger,
       f"all {len(layers)} verification layers exist & documented in VERIFICATION_LEDGER.md, linked from README.md (missing={missing_files}, undoc={undoc_ledger})")

    # 7. Exact audit runner, CI workflow & single-source inventory counts stay in sync
    exact_audit_src = read_text("scripts/run_exact_audit.py")
    ci_src = read_text(".github/workflows/verify.yml")
    ea_scripts = re.findall(r'\("(scripts/[^"]+\.py)",', exact_audit_src)
    missing_ci = [s for s in ea_scripts if s not in ci_src]
    ea_n = str(len(ea_scripts))
    ea_inventory_docs = ["RH_UNIFIED_MANUSCRIPT.md", "VERIFICATION_LEDGER.md", "requirements.txt"]
    stale_ea = [d for d in ea_inventory_docs if not re.search(rf"\b{ea_n}\b", read_text(d))]
    all_companion_docs = [
        "README.md", "CONTRIBUTING.md", "requirements.txt", "SECURITY.md",
        "OPEN_STATEMENTS.md", "ORIGINAL_RESULTS.md", "VERIFICATION_LEDGER.md", "FOR_REVIEWERS.md",
    ]
    old_count_hits = [
        d for d in all_companion_docs
        if re.search(r"\b(?:16|17|18|19)(?:\s+of\s+(?:16|17|18|19)|\s+stdlib|\s+standard-library)?\s+(?:exact|verification\s+suites)", read_text(d))
    ]
    ok("C7", len(ea_scripts) >= 20 and not missing_ci and not stale_ea and not old_count_hits,
       f"all {len(ea_scripts)} run_exact_audit.py scripts in CI verify.yml & synced in inventory (missing={missing_ci}, stale={stale_ea}, old_counts={old_count_hits})")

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
    ] + ["verify.py", "verify_all.py", "verify_review.py"] + [os.path.relpath(lf, ROOT) for lf in lean_files]
    script_leaks = [f for f in script_files if script_leak_pat.search(read_text(f))]
    closure_pat = re.compile(
        r"Main Theorem \(RH, settled|settled by combination|by `\(J\)`|==> MAIN THEOREM"
    )
    closure_files = [
        "RH_UNIFIED_MANUSCRIPT.md",
        "README.md",
        "OPEN_STATEMENTS.md",
        "ORIGINAL_RESULTS.md",
        "VERIFICATION_LEDGER.md",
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

    # Boundary 2: Single provenance sink (PROVENANCE_AND_STANDING.md)
    prov_exists = os.path.exists(os.path.join(ROOT, "PROVENANCE_AND_STANDING.md"))
    prov_text = read_text("PROVENANCE_AND_STANDING.md") if prov_exists else ""
    prov_stale = "Digested for historical comparison in §4A" in prov_text
    sink_linkers = [
        "README.md", "FOR_REVIEWERS.md", "OPEN_STATEMENTS.md", "ORIGINAL_RESULTS.md",
        "OUTSIDE_REPORTS.md", "CONTRIBUTING.md", "VERIFICATION_LEDGER.md", "NOTATION.md",
    ]
    missing_sink_links = [d for d in sink_linkers if "PROVENANCE_AND_STANDING.md" not in read_text(d)]

    # Boundary 3: Pointer docs, governance docs, & verification ledger free of retired tags, stale refs, & leaks
    pointer_prose_forbidden = re.compile(
        r"Alpöge|Masullo|Hamburger-free|proved here|zero unproved external imports|§4A|Theorem 2A\(a\)|§4\.1\b|§2 item [456]\b",
        re.IGNORECASE,
    )
    pointer_docs = [
        "README.md", "FOR_REVIEWERS.md", "OPEN_STATEMENTS.md", "ORIGINAL_RESULTS.md",
        "OUTSIDE_REPORTS.md", "CONTRIBUTING.md", "VERIFICATION_LEDGER.md",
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

    ok("C9", not b1_hits and prov_exists and not prov_stale and not missing_sink_links and not b3_hits,
       f"Three-Boundary & Provenance-Sink gate clean (math_leaks={b1_hits}, prov_stale={prov_stale}, missing_sink_links={missing_sink_links}, pointer_leaks={b3_hits})")

    # 10-14. Adversarial Contextual Audit Gates (C10-C14) + Non-Vacuous Failing-Twin Self-Tests
    not_text = read_text("NOTATION.md")
    tex_map = {f: read_text(os.path.join("shipping_pack", f)) for f in tex_files}
    scripts_map = {
        p: read_text(p)
        for p in (
            "scripts/verify_prime_lattice_flux_exact.py",
            "scripts/verify_exclusions_and_cycles_exact.py",
            "scripts/verify_collatz_duality_and_order_exact.py",
            "scripts/verify_obstruction_calculus_exact.py",
        )
    }
    pointer_map = {d: read_text(d) for d in ("README.md", "OPEN_STATEMENTS.md", "ORIGINAL_RESULTS.md")}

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

    print(f"{sum(res)} of {len(res)} consistency audit checks pass")
    print_manual_read_checklist()
    raise SystemExit(0 if all(res) else 1)


if __name__ == "__main__":
    main()
