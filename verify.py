#!/usr/bin/env python3
"""The one entry point: every check in the repository is reached from here.

  python3 verify.py                  the core: verify_all.py (with --strict when mpmath is present), the exact
                                     suites below with their -O guards, and the consistency gates.  About two minutes.
  python3 verify.py --full           the core, then each independent toolchain that is installed
                                     (Lean 4, Arb in its full mode, Z3, PARI/GP); the last line names any that
                                     is not installed and so did not run.
  python3 verify.py --exact          the exact suites alone (standard library only), each tagged by evidence class,
                                     then the refusal of every one of them under python -O.
                                     Writes witnesses/exact_verifiers_report.json.
  python3 verify.py --review         the high-precision review table below (needs mpmath >= 1.3; twenty to forty
                                     minutes).  Writes witnesses/review_report.json.
  python3 verify.py --review GROUP   one group of it:
                                         joins        the section 2 / 6A cross-readings
                                         staircase    the section 5 staircase and its interval enclosures
                                         flux         the section 3 / 5 flux, chain and heat-plane groups
                                         measured     the reproduction of every archived measured line
                                         companions   the groups no other runner calls, and the worked example
                                     Each program prints [PASS] / [FAIL] lines; the runner counts them and keeps the
                                     last line of each run.  It changes nothing but its report.

EXACT and REVIEW are the only lists of programs in the repository; the CI workflow and the gates read them here.
Refuses to run under python -O / PYTHONOPTIMIZE (assertions disabled).  Standard library only.
"""
from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
import time
from collections import Counter

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("verify.py: refusing to run under python -O or PYTHONOPTIMIZE (assertions disabled).")

ROOT = os.path.dirname(os.path.abspath(__file__))
WITNESSES_DIR = os.path.join(ROOT, "witnesses")

# program, what it checks, evidence class
EXACT = [
    ("scripts/honda_height_h_exact.py", "Lemma 2 height-h Honda valuation & leading digit; Corollary 2.1; Proposition 3", "EXACT_RATIONAL"),
    ("scripts/verify_obstruction_transfer_exact.py", "Theorems T, C, R, N, N+; the direction of the transfer; the detectors on hard inputs; the lift of Theorem A (i)", "EXACT_RATIONAL"),
    ("scripts/verify_notes_exact.py", "Section 6B: the two exclusions (Theorem 8), Gram-phase threshold, equicorrelation, signed update, Pauli witness (Prop. 6B.1, Thms 6B.2-6B.4), the three index differentials", "EXACT_RATIONAL"),
    ("scripts/verify_chain_identities_exact.py", "Stieltjes-Jacobi chain identities; where a multiplicity sits", "EXACT_RATIONAL"),
    ("scripts/verify_collatz_duality_and_order_exact.py", "Theorem 5 all-scope continuation; Proposition 5A duality & order; Theorem 5B scene law & cycle reduction", "EXACT_RATIONAL"),
    ("scripts/verify_obstruction_calculus_exact.py", "Theorems 2A-2G, 8, 8A, 8B, E, 6A.2; section 2 continuity laws (R1-R5, S1-S4, B1-B3); sharp joint Hilbert displacement (2.7d), D3-T(6); V_4 / multiway closure (W1-W24); axiom bridges (AB1-AB5); universal affine commutator", "EXACT_RATIONAL"),
    ("scripts/verify_relational_arithmetic.py", "Theorem E(d) fused prime-side relational arithmetic", "LIVE_NUMERIC_DIRICHLET"),
    ("scripts/verify_prime_lattice_flux_exact.py", "Lemma D0, Proposition D1, Remark P2.1, Theorems P1-P2+, D3-L, D3-0+, D3-M, D3-T & 2A(4)", "MIXED_EXACT_NUMERIC"),
]

MINUS_O_GUARDS = ["verify_all.py"] + [script for script, _, _ in EXACT] + ["verify.py"]

# program in scripts/, arguments, manuscript rows, group
REVIEW = [
    # name, arguments, manuscript rows, group
    ("verify_rh_joins.py", [], "sections 2 and 6A (J1-J17)", "joins"),
    ("chain.py", ["hankel"], "sections 5.1 and 5.4, the staircase by the Hankel route at 308 places; its steps equal the chain's", "staircase"),
    ("tiles.py", ["orders"], "section 5.1, the tile table from the theta kernel at 1000 digits, each row against the table", "staircase"),
    ("tiles.py", ["steps"], "section 5.1, the tile orders at 320 digits with two trapezoid steps", "staircase"),
    ("tiles.py", ["enclosed"], "section 5.1, the tile table: every failure order enclosed by interval arithmetic", "staircase"),
    ("chain.py", ["chain"], "section 5.4, the chain's coefficients; the footing moment from zeta; the chain as a Stieltjes fraction", "flux"),
    ("chain.py", ["controls"], "section 5.4, the chain returns the ordinates; the flux sum returns the Hankel value", "flux"),
    ("chain.py", ["probes"], "section 5.4, the integer probes: the step against the Hankel-tower route; reversals = ordinates below", "flux"),
    ("chain.py", ["sturm"], "section 5.4, reversals counted against ordinates over a grid of places", "flux"),
    ("chain.py", ["exceptions"], "section 5.4, where the two towers do not fail at consecutive orders", "flux"),
    ("chain.py", ["reciprocal"], "section 5.4, the reciprocal fluxes sum to -(T/2) Xi'/Xi; Casoratian; determinant form", "flux"),
    ("chain.py", ["cutoff"], "section 5.4, Xi = prefix + tail of the theta sum; the first cell negative at every ordinate", "flux"),
    ("chain.py", ["stretches"], "section 5.4, stretches, exceptional intervals, and the census of Gauss nodes", "flux"),
    ("chain.py", ["toeplitz"], "section 5.4, the size-one Toeplitz reading of the same removed atom", "flux"),
    ("chain.py", ["timing"], "section 5.4, each transition of the waveform in its slot between two paces of the potential", "flux"),
    ("chain.py", ["weights"], "section 5.4, one truncation under Gauss weights and under unit weights", "flux"),
    ("chain.py", ["digits"], "section 6A, a digit of 1/p as a lift defect; the square-class displacement and h(-p)", "flux"),
    ("chain.py", ["average"], "section 5.4, the prefix/tail ratio as a positive average in heat time; tail positivity certified", "flux"),
    ("chain.py", ["halves"], "section 5.4, the sign on the object chain and on the relation chain, exact", "flux"),
    ("abscissa.py", ["pair"], "section 5.5, law of the first failing order when one pair has left the axis", "flux"),
    ("heat_plane.py", ["rebuild"], "section 5.5, the stored heat plane regenerated from zeta and the kernel; folds enclosed from tau = 0", "flux"),
    ("tiles.py", ["columns"], "section 5.5, first failing order by column (rows tau = -2 .. -12)", "flux"),
    ("heat_plane.py", ["folds"], "section 5.5, each stored fold re-checked as a common zero of F and F_x (second quadrature rule)", "flux"),
    ("abscissa.py", ["discriminant"], "section 5.5, the tower at full order is the discriminant: sign and inertia, exact", "flux"),
    ("heat_plane.py", ["row"], "section 5.5, one law on both sides of the horizon", "flux"),
    ("heat_plane.py", ["level"], "section 5.5, the row law as one level against one wave; three readers of a two", "flux"),
    ("heat_plane.py", ["residual"], "section 5.5, the heat-time law on the epimorphism of section 2: lap and residual", "flux"),
    ("heat_plane.py", ["envelope"], "section 5.5, the row law on an off-axis pair at heat time 0; the envelope beside the published bound", "flux"),
    ("heat_plane.py", ["horizon"], "section 5.5, six folds predicted from heat time 0, then found", "flux"),
    ("heat_plane.py", ["universal"], "section 5.5, one curve for every height; survivor fraction against the counted windows", "flux"),
    ("abscissa.py", ["window"], "section 3, Theorem 1 prime: any window, balanced placement", "flux"),
    ("abscissa.py", ["order"], "sections 3 and 5.5, order is what is read; the same rung at a point and on the line", "flux"),
    ("abscissa.py", ["balance"], "section 5.5, beta_* = max Re rho: the line reading follows a planted quadruple; the point reading is blind", "flux"),
    ("abscissa.py", ["ladder"], "sections 3 and 5.5, the ladder is one function F(s-z); beta_* = singularity nearest the line", "flux"),
    ("abscissa.py", ["intercept"], "section 5.5, beta_* as the intercept of the radius along sigma; the planted twin moves it", "flux"),
    ("heat_plane.py", ["flow"], "section 5.5, all from all: the velocity of each zero summed over the others, against the source", "flux"),
    ("abscissa.py", ["carrier"], "section 5.5, the off-line complement of the carrier read from zeros found by root-finding; Davenport-Heilbronn twin", "flux"),
    ("heat_plane.py", ["ledger"], "section 5.5, the lap ledger: drops paid by the rest; one-lap band", "flux"),
    ("heat_plane.py", ["mirror"], "section 5.5, reversal of heat time about a fold", "flux"),
    ("heat_plane.py", ["zipper"], "section 5.5, staged frozen fold law along the heat axis; the zipper on two routes", "flux"),
    ("heat_plane.py", ["point"], "section 5.5, one point: the jet at an extremum; ratio and angle forms", "flux"),
    ("heat_plane.py", ["balance"], "section 5.5, one number for each neighbouring two", "flux"),
    ("heat_plane.py", ["times"], "section 5.5, every meeting time from heat time 0; the fold labels pinned", "flux"),
    ("verify_measured_record_reproduction.py", [], "sections 2-7, 18 checks: reproduction of all 21 archived v7.3.28 measured lines with failing twins, the base point of section 5.4, and the pointwise form of section 5.5", "measured"),
    # The entries below were reached only from the CI workflow or from a command typed out of the ledger.
    ("tiles.py", ["bound"], "section 5.1, Theorem 4 sharpened: the shifted-interval degrees 8..128", "companions"),
    ("tiles.py", ["witness"], "section 5.1, Theorem 4 situational form: the observed orders 7 and 16 enclosed", "companions"),
    ("tiles.py", ["ratio"], "section 5.1, Theorem 4 joined form: the order as the first sign change of one ratio", "companions"),
    ("tiles.py", ["progression"], "sections 5.1 and 6C, Lemma A.0 measured at N = 400 for zeta and Dirichlet L-functions", "companions"),
    ("heat_plane.py", ["propagation"], "section 5.5, the error-propagation law and its certified sign", "companions"),
    ("abscissa.py", ["field"], "sections 5.3 and 8.1, four small measures: the Hankel signature counts one per off-axis pair", "companions"),
    ("developments.py", [], "sections 4 to 6B, companion examples by subject: parity words, the index of a measure, loop phase, Laguerre and heat, tile inverses, a pole structure", "companions"),
    ("chain.py", ["rebuild"], "section 5.4, the stored chain rebuilt from the theta kernel and compared digit for digit", "companions"),
    ("worked_example.py", [], "section 2, the worked example: a reading, its residual, the carry, two readings together", "companions"),
]


def _summary_line(output: str) -> str:
    lines = [l.strip() for l in output.splitlines() if l.strip()]
    for line in reversed(lines):
        if any(k in line.lower() for k in ("passed", "all", "pass", "summary", "checks")):
            return line
    return lines[-1] if lines else ""


def _is_valid_guard_refusal(returncode: int, stdout: str, stderr: str) -> tuple:
    """Require nonzero exit AND an explicit -O / disabled-assertions refusal message (never a crash/import error)."""
    combined = (stdout + "\n" + stderr).strip()
    low = combined.lower()
    has_refusal = "refus" in low          # every guard says "refusing to run under python -O" in its own name
    is_crash = any(tok in low for tok in ("traceback", "syntaxerror", "importerror", "no such file", "filenotfounderror"))
    return (returncode != 0 and has_refusal and not is_crash), combined.splitlines()[-1] if combined else ""


def run_exact() -> bool:
    """Each exact suite once, then each under -O, where it must refuse.  One line per run; a JSON report."""
    t0 = time.monotonic()
    results, passed = [], 0
    for script, theorem_scope, evidence_type in EXACT:
        s0 = time.monotonic()
        proc = subprocess.run([sys.executable, "-u", "-B", script], cwd=ROOT, capture_output=True, text=True)
        dt = round(time.monotonic() - s0, 3)
        ok = proc.returncode == 0
        passed += ok
        summary = _summary_line(proc.stdout + "\n" + proc.stderr)
        results.append({"script": script, "theorem_scope": theorem_scope, "evidence_type": evidence_type,
                        "returncode": proc.returncode, "status": "PASS" if ok else "FAIL", "elapsed_s": dt,
                        "summary_line": summary})
        print(f"[{'PASS' if ok else 'FAIL'}] {script} [{evidence_type}] ({dt:.2f}s) — {summary}", flush=True)
    guard_results, guards_passed = [], 0
    for script in MINUS_O_GUARDS:
        proc = subprocess.run([sys.executable, "-u", "-B", "-O", script], cwd=ROOT, capture_output=True, text=True)
        ok, msg = _is_valid_guard_refusal(proc.returncode, proc.stdout, proc.stderr)
        guards_passed += ok
        guard_results.append({"script": script, "status": "PASS" if ok else "FAIL", "returncode": proc.returncode,
                              "refusal_message": msg})
        print(f"[{'PASS' if ok else 'FAIL'}] -O guard {script} (rc={proc.returncode}: {msg})", flush=True)
    total_elapsed = round(time.monotonic() - t0, 3)
    all_ok = passed == len(EXACT) and guards_passed == len(MINUS_O_GUARDS)
    os.makedirs(WITNESSES_DIR, exist_ok=True)
    with open(os.path.join(WITNESSES_DIR, "exact_verifiers_report.json"), "w") as f:
        json.dump({"python_version": platform.python_version(), "platform": platform.platform(),
                   "total_scripts": len(EXACT), "passed_scripts": passed,
                   "minus_O_guards_total": len(MINUS_O_GUARDS), "minus_O_guards_passed": guards_passed,
                   "all_passed": all_ok, "total_elapsed_s": total_elapsed,
                   "results": results, "minus_O_guards": guard_results}, f, indent=2)
        f.write("\n")
    print(f"Exact audit: {passed}/{len(EXACT)} stdlib verification suites passed, "
          f"{guards_passed}/{len(MINUS_O_GUARDS)} -O guards passed in {total_elapsed:.2f}s.", flush=True)
    return all_ok


def measured_row_errors(lines: list[str]) -> list[str]:
    """Every measurement has one labelled verdict, in any order.

    >>> rows = [f"[PASS] M{i:02}: measurement" for i in range(1, 19)]
    >>> measured_row_errors(rows[::-1])
    []
    >>> measured_row_errors(rows[:-1] + [rows[4]])
    ['missing M18', 'repeated M05']
    """
    expected = {f"M{i:02}" for i in range(1, 19)}
    labels = Counter()
    for line in lines:
        if line.startswith(("[PASS]", "[FAIL]", "PASS ", "FAIL ")):
            label, separator, _ = line.split(maxsplit=1)[-1].partition(":")
            labels[label if separator else "(unlabelled)"] += 1
    return ([f"missing {tag}" for tag in sorted(expected - labels.keys())]
            + [f"repeated {tag}" for tag in sorted(labels) if labels[tag] > 1]
            + [f"unexpected {tag}" for tag in sorted(labels.keys() - expected)])


def run_review(only: str | None) -> int:
    """The review table, or one group of it.  Counts the PASS/FAIL lines each program prints; a JSON report."""
    groups = sorted({g for _, _, _, g in REVIEW})
    if only is not None and only not in groups:
        # An unknown group would select no program and exit 0: a pass with nothing run.
        print(f"usage: verify.py --review [{'|'.join(groups)}]   (got: {only!r})")
        return 2
    report = {"python": sys.executable, "group": only or "all", "runs": []}
    bad = 0
    for name, args, rows, group in REVIEW:
        if only and group != only:
            continue
        t0 = time.time()
        r = subprocess.run([sys.executable, "-B", name] + args, cwd=os.path.join(ROOT, "scripts"), capture_output=True, text=True)
        lines = r.stdout.splitlines()
        npass = sum(1 for ln in lines if ln.startswith(("[PASS]", "PASS ")))
        failed_lines = [ln for ln in lines if ln.startswith(("[FAIL]", "FAIL "))]
        nfail = len(failed_lines)
        row_errors = measured_row_errors(lines) if group == "measured" else []
        ok = r.returncode == 0 and nfail == 0 and npass > 0 and not row_errors
        bad += 0 if ok else 1
        stderr_lines = r.stderr.strip().splitlines()
        last = lines[-1] if lines else (stderr_lines[-1] if stderr_lines else "")
        report["runs"].append({"script": "scripts/" + name, "args": args, "rows": rows, "pass": npass, "fail": nfail,
                               "returncode": r.returncode, "seconds": round(time.time() - t0, 1), "last_line": last,
                               "clean": ok, "failed_lines": failed_lines, "row_errors": row_errors,
                               "stderr_last_line": stderr_lines[-1] if stderr_lines else ""})
        label = " ".join([name] + [x for x in args if not x.startswith("-") and not x.isdigit()])
        print(f"[{'PASS' if ok else 'FAIL'}] {label:32s} {npass:3d} pass {nfail:2d} fail  {time.time() - t0:6.1f}s   {rows}", flush=True)
        if row_errors:
            print("       " + ", ".join(row_errors), flush=True)
        for line in failed_lines:
            print(f"       {line}", flush=True)
        if not ok and r.returncode != 0:
            detail = f": {stderr_lines[-1]}" if stderr_lines else ""
            print(f"       {name} exited {r.returncode}{detail}", flush=True)
    report["total_pass"] = sum(x["pass"] for x in report["runs"])
    report["total_fail"] = sum(x["fail"] for x in report["runs"])
    report["unclean_scripts"] = bad
    os.makedirs(WITNESSES_DIR, exist_ok=True)               # a fresh clone of the published set has no witnesses/
    with open(os.path.join(WITNESSES_DIR, "review_report.json"), "w") as f:
        json.dump(report, f, indent=2)
    print(f"{report['total_pass']} lines pass, {report['total_fail']} fail, {bad} script(s) not clean; report: witnesses/review_report.json")
    if not report["runs"] or report["total_pass"] == 0:
        print("no check ran: refusing to report success")
        return 1
    return 1 if bad else 0


def _run(label: str, cmd: list[str], cwd: str = ROOT, stdin_devnull: bool = False) -> tuple[bool, float]:
    t0 = time.monotonic()
    kwargs: dict = {"cwd": cwd}
    if stdin_devnull:
        kwargs["stdin"] = subprocess.DEVNULL
    proc = subprocess.run(cmd, **kwargs)
    dt = time.monotonic() - t0
    ok = proc.returncode == 0
    print(f"[{'PASS' if ok else 'FAIL'}] {label} ({dt:.2f}s)", flush=True)
    return ok, dt


def _has_module(name: str) -> bool:
    proc = subprocess.run(
        [sys.executable, "-c", f"import {name}"],
        cwd=ROOT,
        capture_output=True,
    )
    return proc.returncode == 0


def main() -> int:
    args = sys.argv[1:]
    if args[:1] == ["--review"] and len(args) <= 2:
        return run_review(args[1] if len(args) == 2 else None)
    if args == ["--exact"]:
        return 0 if run_exact() else 1
    if args not in ([], ["--full"]):
        print("usage: verify.py [--full | --exact | --review [GROUP]]", file=sys.stderr)
        return 2

    full = args == ["--full"]

    results: list[tuple[str, bool, float]] = []
    skipped: list[str] = []          # toolchains asked for by --full and not installed: named in the last line

    has_mpmath = _has_module("mpmath")
    va_cmd = [sys.executable, "-B", "verify_all.py"]
    if full or has_mpmath:
        va_cmd.append("--strict")
    ok, dt = _run("verify_all.py" + (" --strict" if (full or has_mpmath) else ""), va_cmd)
    results.append(("verify_all.py", ok, dt))

    t0 = time.monotonic()
    ok = run_exact()
    dt = time.monotonic() - t0
    print(f"[{'PASS' if ok else 'FAIL'}] the exact suites and their -O guards ({dt:.2f}s)", flush=True)
    results.append(("exact", ok, dt))

    ok, dt = _run("scripts/audit_consistency.py (all gates + manual checklist)", [sys.executable, "-B", "scripts/audit_consistency.py"])
    results.append(("audit_consistency.py", ok, dt))

    if full:
        if shutil.which("lake"):
            ok, dt = _run(
                "Lean 4 formal core (lake build && lake exe check)",
                ["bash", "-lc", "lake build && lake exe check"],
                cwd=os.path.join(ROOT, "lean"),
            )
            results.append(("lean", ok, dt))
        else:
            print("[SKIP] Lean 4 (lake not found on PATH)"); skipped.append("Lean 4")

        if _has_module("flint"):
            ok, dt = _run(
                "Arb certified enclosures (verify_arb_certified.py --full --strict)",
                [sys.executable, "-B", "scripts/verify_arb_certified.py", "--full", "--strict"],
            )
            results.append(("arb", ok, dt))
        else:
            print("[SKIP] Arb (python-flint not installed)"); skipped.append("Arb")

        if _has_module("z3"):
            ok, dt = _run(
                "Z3 SMT adversarial referee (verify_z3_adversarial.py --strict)",
                [sys.executable, "-B", "scripts/verify_z3_adversarial.py", "--strict"],
            )
            results.append(("z3", ok, dt))
        else:
            print("[SKIP] Z3 (z3-solver not installed)"); skipped.append("Z3")

        if shutil.which("gp"):
            ok, dt = _run(
                "PARI/GP cross-check (verify_pari_arithmetic.gp)",
                ["gp", "-q", "scripts/verify_pari_arithmetic.gp"],
                stdin_devnull=True,
            )
            results.append(("pari", ok, dt))
        else:
            print("[SKIP] PARI/GP (gp not found on PATH)"); skipped.append("PARI/GP")

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    total_dt = sum(dt for _, _, dt in results)
    print(f"\nverify.py summary: {passed}/{total} suites passed in {total_dt:.2f}s."
          + (f"  NOT RUN (not installed): {', '.join(skipped)}." if skipped else ""))
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
