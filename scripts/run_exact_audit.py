#!/usr/bin/env python3
"""Theorem-indexed standard-library verification audit runner (stdlib only).

Runs all 20 standard-library verification suites from `.github/workflows/verify.yml`
with per-suite evidence-class tags (`EXACT_RATIONAL`, `MIXED_EXACT_NUMERIC`,
`LIVE_NUMERIC_DIRICHLET`) plus strict `-O` (disabled assertions) refusal guards
on all 20 suites, `verify_all.py`, and this runner, writing a machine-readable
JSON report to `witnesses/exact_verifiers_report.json`.
"""
import json
import os
import platform
import subprocess
import sys
import time

if not __debug__:
    sys.exit("Refusing to run with -O (assertions disabled)")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WITNESSES_DIR = os.path.join(ROOT, "witnesses")
REPORT_PATH = os.path.join(WITNESSES_DIR, "exact_verifiers_report.json")

EXACT_VERIFIERS = [
    ("scripts/verify_matrix_inverse_continuation_exact.py", "Theorem A(i) inverse continuation", "EXACT_RATIONAL"),
    ("scripts/honda_height_h_exact.py", "Lemma 2 height-h Honda valuation", "EXACT_RATIONAL"),
    ("scripts/adversarial_regression.py", "Adversarial regression suite", "EXACT_RATIONAL"),
    ("scripts/verify_obstruction_transfer_exact.py", "Theorems T, C, R, N", "EXACT_RATIONAL"),
    ("scripts/verify_notes_exact.py", "Standalone notes exact identities", "EXACT_RATIONAL"),
    ("scripts/verify_transfer_direction_exact.py", "Theorem T directional transfer & twins", "EXACT_RATIONAL"),
    ("scripts/verify_chain_identities_exact.py", "Stieltjes-Jacobi chain identities", "EXACT_RATIONAL"),
    ("scripts/verify_exclusions_and_cycles_exact.py", "Theorem 8 & Collatz cycle residue", "EXACT_RATIONAL"),
    ("scripts/verify_scene_relations_exact.py", "Section 6 scene law & 4-way R_4", "EXACT_RATIONAL"),
    ("scripts/verify_sharpenings_exact.py", "Leading digit, kappa, n-reader loop", "EXACT_RATIONAL"),
    ("scripts/verify_continuity_laws.py", "Section 2 continuity laws", "EXACT_RATIONAL"),
    ("scripts/multiway_closure.py", "Section 1 & 8.1 V_4 / multiway closure", "EXACT_RATIONAL"),
    ("scripts/verify_multiplicity_seat_exact.py", "Section 5 multiplicity seat & sum rule", "EXACT_RATIONAL"),
    ("scripts/verify_index_differentials_exact.py", "Section 6B three index differentials", "EXACT_RATIONAL"),
    ("scripts/verify_collatz_duality_and_order_exact.py", "Proposition 5A duality & order", "EXACT_RATIONAL"),
    ("scripts/verify_obstruction_calculus_exact.py", "Theorems 2A, 8A, E & universal affine commutator", "EXACT_RATIONAL"),
    ("scripts/verify_sharp_displacement_exact.py", "Theorem 2A(4) (2.7d) & D3-T(6) sharp joint Hilbert displacement", "EXACT_RATIONAL"),
    ("scripts/verify_relational_arithmetic.py", "Theorem E(d) fused prime-side relational arithmetic", "LIVE_NUMERIC_DIRICHLET"),
    ("scripts/verify_nonsymmetric_differential_exact.py", "Proposition D1 nonsymmetric 4-sample, 2-copy C_F^1 lift & 4+ fidelity", "MIXED_EXACT_NUMERIC"),
    ("scripts/verify_prime_lattice_flux_exact.py", "Theorems P1-P2+, D3-L, D3-0+, D3-M, D3-T & 2A(4)", "MIXED_EXACT_NUMERIC"),
]

MINUS_O_GUARDS = (
    ["verify_all.py"]
    + [script for script, _, _ in EXACT_VERIFIERS]
    + ["scripts/run_exact_audit.py"]
)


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
    has_refusal = any(tok in low for tok in ("-o", "refus", "assertions disabled", "debug"))
    is_crash = any(tok in low for tok in ("traceback", "syntaxerror", "importerror", "no such file", "filenotfounderror"))
    return (returncode != 0 and has_refusal and not is_crash), combined.splitlines()[-1] if combined else ""


def main() -> int:
    t0 = time.monotonic()
    results = []
    passed = 0

    for script, theorem_scope, evidence_type in EXACT_VERIFIERS:
        s0 = time.monotonic()
        proc = subprocess.run(
            [sys.executable, "-u", "-B", script],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        dt = round(time.monotonic() - s0, 3)
        ok = proc.returncode == 0
        if ok:
            passed += 1
        summary = _summary_line(proc.stdout + "\n" + proc.stderr)
        results.append({
            "script": script,
            "theorem_scope": theorem_scope,
            "evidence_type": evidence_type,
            "returncode": proc.returncode,
            "status": "PASS" if ok else "FAIL",
            "elapsed_s": dt,
            "summary_line": summary,
        })
        print(f"[{'PASS' if ok else 'FAIL'}] {script} [{evidence_type}] ({dt:.2f}s) — {summary}", flush=True)

    guard_results = []
    guards_passed = 0
    for script in MINUS_O_GUARDS:
        proc = subprocess.run(
            [sys.executable, "-u", "-B", "-O", script],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        ok, msg = _is_valid_guard_refusal(proc.returncode, proc.stdout, proc.stderr)
        if ok:
            guards_passed += 1
        guard_results.append({
            "script": script,
            "status": "PASS" if ok else "FAIL",
            "returncode": proc.returncode,
            "refusal_message": msg,
        })
        print(f"[{'PASS' if ok else 'FAIL'}] -O guard {script} (rc={proc.returncode}: {msg})", flush=True)

    total_elapsed = round(time.monotonic() - t0, 3)
    all_ok = (passed == len(EXACT_VERIFIERS)) and (guards_passed == len(MINUS_O_GUARDS))

    os.makedirs(WITNESSES_DIR, exist_ok=True)
    report = {
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "total_scripts": len(EXACT_VERIFIERS),
        "passed_scripts": passed,
        "minus_O_guards_total": len(MINUS_O_GUARDS),
        "minus_O_guards_passed": guards_passed,
        "all_passed": all_ok,
        "total_elapsed_s": total_elapsed,
        "results": results,
        "minus_O_guards": guard_results,
    }
    with open(REPORT_PATH, "w") as f:
        json.dump(report, f, indent=2)
        f.write("\n")

    print(
        f"Exact audit: {passed}/{len(EXACT_VERIFIERS)} stdlib verification suites passed, "
        f"{guards_passed}/{len(MINUS_O_GUARDS)} -O guards passed in {total_elapsed:.2f}s.",
        flush=True,
    )
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
