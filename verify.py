#!/usr/bin/env python3
"""Single unified verification entry point for the repository.

Modes:
  python3 verify.py           Run core checks (verify_all.py [--strict if mpmath present],
                              scripts/run_exact_audit.py, scripts/audit_consistency.py).
  python3 verify.py --full    Run core checks with verify_all.py --strict plus every
                              available independent toolchain (Lean 4, Arb, Z3, PARI/GP).
  python3 verify.py --review  Run core checks plus verify_review.py (~20 min).

Refuses to run under python -O / PYTHONOPTIMIZE (assertions disabled).
Standard library only.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("verify.py: refusing to run under python -O or PYTHONOPTIMIZE (assertions disabled).")

ROOT = os.path.dirname(os.path.abspath(__file__))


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
    valid = {"--full", "--review"}
    if len(args) > 1 or any(a not in valid for a in args):
        print("usage: verify.py [--full | --review]", file=sys.stderr)
        return 2

    full = args == ["--full"]
    review = args == ["--review"]

    results: list[tuple[str, bool, float]] = []

    has_mpmath = _has_module("mpmath")
    va_cmd = [sys.executable, "-B", "verify_all.py"]
    if full or has_mpmath:
        va_cmd.append("--strict")
    ok, dt = _run("verify_all.py" + (" --strict" if (full or has_mpmath) else ""), va_cmd)
    results.append(("verify_all.py", ok, dt))

    ok, dt = _run("scripts/run_exact_audit.py (20 exact + 22 -O)", [sys.executable, "-B", "scripts/run_exact_audit.py"])
    results.append(("run_exact_audit.py", ok, dt))

    ok, dt = _run("scripts/audit_consistency.py (14/14 + manual checklist)", [sys.executable, "-B", "scripts/audit_consistency.py"])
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
            print("[SKIP] Lean 4 (lake not found on PATH)")

        if _has_module("flint"):
            ok, dt = _run(
                "Arb certified enclosures (verify_arb_certified.py --strict)",
                [sys.executable, "-B", "scripts/verify_arb_certified.py", "--strict"],
            )
            results.append(("arb", ok, dt))
        else:
            print("[SKIP] Arb (python-flint not installed)")

        if _has_module("z3"):
            ok, dt = _run(
                "Z3 SMT adversarial referee (verify_z3_adversarial.py --strict)",
                [sys.executable, "-B", "scripts/verify_z3_adversarial.py", "--strict"],
            )
            results.append(("z3", ok, dt))
        else:
            print("[SKIP] Z3 (z3-solver not installed)")

        if shutil.which("gp"):
            ok, dt = _run(
                "PARI/GP cross-check (verify_pari_arithmetic.gp)",
                ["gp", "-q", "scripts/verify_pari_arithmetic.gp"],
                stdin_devnull=True,
            )
            results.append(("pari", ok, dt))
        else:
            print("[SKIP] PARI/GP (gp not found on PATH)")

    if review:
        ok, dt = _run("verify_review.py", [sys.executable, "-B", "verify_review.py"])
        results.append(("verify_review.py", ok, dt))

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    total_dt = sum(dt for _, _, dt in results)
    print(f"\nverify.py summary: {passed}/{total} suites passed in {total_dt:.2f}s.")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
