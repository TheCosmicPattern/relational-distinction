#!/usr/bin/env python3
"""Run every review-level verifier behind the manuscript's measured and derived rows beyond verify.py / verify_all.py.

verify.py (calling verify_all.py B1-B15, run_exact_audit.py, and audit_consistency.py) is the default entry point.
This runner covers the long-running high-precision checks in sections 2, 3, 5 (staircase and flux/heat-plane laws),
and 6A.  Each script prints [PASS]/[FAIL] lines; the runner counts them, keeps the last line of each run, and
writes witnesses/review_report.json.  It changes nothing else.

Run:  python3 -B verify_review.py             (needs mpmath >= 1.3; about 20 minutes, longer on a loaded machine)
      python3 -B verify_review.py joins       (the section 2 / 6A join script only)
      python3 -B verify_review.py staircase   (the section 5 staircase & interval-enclosure scripts only)
      python3 -B verify_review.py flux        (the section 3 / 5 flux & heat-plane scripts only)
"""
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent
SUITE = [
    # name, arguments, manuscript rows, group
    ("verify_rh_joins.py", [], "sections 2 and 6A (J1-J17)", "joins"),
    ("staircase_reading_profile.py", [], "section 5.1, the steps read from the reading", "staircase"),
    ("verify_tile_orders_enclosed.py", [], "section 5.1, the tile table: every failure order enclosed by interval arithmetic", "staircase"),
    ("prct_flux_sexton.py", ["1300", "70"], "section 5.4, Stieltjes-Jacobi bond-flux chain", "flux"),
    ("prct_flux_whole.py", [], "section 5.4, site-cut self-energy and resolvent balance", "flux"),
    ("prct_flux_timing.py", [], "section 5.4, bond-flux propagation timing", "flux"),
    ("prct_flux_trace.py", [], "sections 5.4 and 6A, trace balance and packing", "flux"),
    ("flux_average.py", [], "section 5.4, flux average table and closing check", "flux"),
    ("odd_even_chain.py", [], "section 5.4, bond positivity on either half-chain", "flux"),
    ("m_star_law.py", [], "section 5.5, law of the first failing order", "flux"),
    ("heat_plane_generate.py", [], "section 5.5, stored heat-plane data regenerated from zeta and the kernel; folds enclosed from tau = 0", "flux"),
    ("heat_tower_columns.py", [], "section 5.5, first failing order by column (rows tau = -2 .. -12)", "flux"),
    ("meeting_set_check.py", [], "section 5.5, whole-plane fold check (re-checks stored folds)", "flux"),
    ("discriminant_tower.py", [], "section 5.5, towers as sections of the discriminant", "flux"),
    ("row_law.py", [], "section 5.5, one law on both sides of the horizon (reads meeting_set.json)", "flux"),
    ("level_form.py", [], "section 5.5, the law in balance form (reads zeros_v_tau0.json, meeting_set.json)", "flux"),
    ("residual_form.py", [], "section 5.5, the heat-time law on the epimorphism of section 2", "flux"),
    ("rh_envelope.py", [], "section 5.5, back on the zeros of xi: closure read in the heat plane", "flux"),
    ("horizon_rule_check.py", [], "section 5.5, six folds predicted then found (reads folds_60_100.json)", "flux"),
    ("universal_plane.py", [], "section 5.5, one picture for every height (stored results)", "flux"),
    ("window_criterion.py", [], "section 3, Theorem 1 prime: any window, balanced placement", "flux"),
    ("order_reading.py", [], "sections 3 and 5.5, order is the carrier-free invariant; the fold reads the line", "flux"),
    ("balance_sign.py", [], "section 5.5, beta_* = max Re rho: the fold reads the abscissa; the unfolded reading is blind", "flux"),
    ("flow_law.py", [], "section 5.5, the ladder is one flowing function F(s-z); beta_* = singularity nearest the line", "flux"),
    ("flow_continuous.py", [], "section 5.5, beta_* as the continuous conserved intercept across z/tau/x", "flux"),
    ("not_closure.py", [], "section 5.5, closure as emptiness of the off-line complement", "flux"),
    ("lap_ledger.py", [], "section 5.5, the lap ledger: drops paid by the rest; one-lap band", "flux"),
    ("mirror_law.py", [], "section 5.5, time-reversal symmetry about a heat-plane fold", "flux"),
    ("zipper_stages.py", [], "section 5.5, staged frozen fold law along the heat axis", "flux"),
    ("one_point.py", [], "section 5.5, one point: the jet at an extremum; ratio and angle forms", "flux"),
    ("balance_two.py", [], "section 5.5, one number for each neighbouring two", "flux"),
    ("meeting_times.py", [], "section 5.5, every meeting time from heat time 0 (reads zeros_v_tau0.json)", "flux"),
]


def main():
    import os
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        # Several suite scripts decide pass/fail by assert; with assertions disabled they would check nothing.
        print("verify_review.py: refusing to run with assertions disabled (python -O or PYTHONOPTIMIZE).")
        sys.exit(1)
    only = sys.argv[1] if len(sys.argv) > 1 else None
    groups = sorted({g for _, _, _, g in SUITE})
    if len(sys.argv) > 2 or (only is not None and only not in groups):
        # An unknown group would select zero scripts and exit 0: a pass with nothing run.
        print(f"usage: verify_review.py [{'|'.join(groups)}]   (got: {' '.join(sys.argv[1:])!r})")
        sys.exit(2)
    report = {"python": sys.executable, "group": only or "all", "runs": []}
    bad = 0
    for name, args, rows, group in SUITE:
        if only and group != only:
            continue
        t0 = time.time()
        r = subprocess.run([sys.executable, "-B", name] + args, cwd=ROOT / "scripts", capture_output=True, text=True)
        lines = r.stdout.splitlines()
        npass = sum(1 for ln in lines if ln.startswith(("[PASS]", "PASS ")))
        nfail = sum(1 for ln in lines if ln.startswith(("[FAIL]", "FAIL ")))
        ok = r.returncode == 0 and nfail == 0 and npass > 0
        bad += 0 if ok else 1
        stderr_lines = r.stderr.strip().splitlines()
        last = lines[-1] if lines else (stderr_lines[-1] if stderr_lines else "")
        report["runs"].append({"script": "scripts/" + name, "args": args, "rows": rows, "pass": npass, "fail": nfail,
                               "returncode": r.returncode, "seconds": round(time.time() - t0, 1), "last_line": last})
        print(f"[{'PASS' if ok else 'FAIL'}] {name:32s} {npass:3d} pass {nfail:2d} fail  {time.time() - t0:6.1f}s   {rows}", flush=True)
        if not ok and r.returncode != 0:
            err = (r.stderr.strip().splitlines() or ["(no message)"])[-1]
            print(f"       {name} exited {r.returncode}: {err}", flush=True)
    report["total_pass"] = sum(x["pass"] for x in report["runs"])
    report["total_fail"] = sum(x["fail"] for x in report["runs"])
    out = ROOT / "witnesses" / "review_report.json"
    out.parent.mkdir(exist_ok=True)               # a fresh clone of the published set has no witnesses/
    out.write_text(json.dumps(report, indent=2))
    print(f"{report['total_pass']} lines pass, {report['total_fail']} fail, {bad} script(s) not clean; report: witnesses/{out.name}")
    if not report["runs"] or report["total_pass"] == 0:
        print("no check ran: refusing to report success")
        sys.exit(1)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
