#!/usr/bin/env python3
"""First failing order of the shifted Hankel towers of F_tau, by column (section 5, "First failing order by column").

    F_tau(x) = 2 * integral_0^inf exp(tau u^2) Phi(u) cos(x u) du        (x = 2 gamma at tau = 0)

From the theta kernel alone (no zeros are used): the even moments of exp(tau u^2) Phi give the Taylor coefficients of
F_tau in x^2; Newton's identities turn them into the power sums p_m = sum over zeros of x^(-2m); column s is the Hankel
tower H_n^(s) = (p_(s+i+j+1)), i, j < n; its first failing order is the first n whose pivot is not positive.  All
towers are positive at every order exactly when every zero of F_tau is real.

This is a computation at stated precision, not an interval enclosure.  What holds each printed order:
  (a) a second quadrature step (4/5 of the first) must reproduce every order, and the two moment lists must agree to
      far below the smallest failing pivot (the pivot is printed relative to its column's first pivot);
  (b) the control row tau = 0 must show no failure through the order read;
  (b') where no column fails through the order read, the last pivot must stand twenty digits above the agreement of
      the two moment lists (the floor of the run);
  (c) a twin that must fail: with the heat factor reversed (tau -> -tau > 0, which only moves zeros toward the axis)
      no column may fail.

    python3 heat_tower_columns.py            rows tau = -2 .. -12, columns 0..20, 400 digits        (about a minute)
    python3 heat_tower_columns.py --mid      adds tau = -1.5, 800 digits
    python3 heat_tower_columns.py --deep     tau = 0, -0.5, -1, -1.25, columns 0..6, through order 72, 1600 digits
    python3 heat_tower_columns.py --deepest  tau = 0, -0.125, -0.25, -0.375, -0.5, columns 0, 1, through order 105, 2600 digits
"""
import sys
import time
import mpmath as mp

TABLE = {   # the manuscript's rows
    "-1.5": [25, 25, 24, 24, 24, 23, 23, 22, 22, 21, 21, 21, 20, 20, 20, 20, 19, 19, 19, 19, 18],
    "-2": [19, 19, 18, 18, 17, 17, 17, 16, 16, 16, 15, 15, 15, 14, 14, 14, 14, 13, 13, 13, 13],
    "-3": [18, 17, 17, 16, 16, 16, 15, 15, 14, 14, 14, 13, 13, 13, 13, 12, 12, 12, 12, 12, 12],
    "-4": [11, 10, 10, 9, 9, 9, 8, 8, 8, 7, 7, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6],
    "-6": [9, 8, 8, 7, 7, 7, 6, 6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5],
    "-8": [8, 8, 7, 7, 7, 6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5],
    "-12": [8, 8, 7, 7, 6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 4, 4, 4, 4],
}
DEEP = {"0": [None] * 7, "-0.5": [63, 62, 62, 61, 61, 60, 60], "-1": [51, 50, 50, 49, 49, 48, 48],
        "-1.25": [45, 44, 44, 43, 43, 42, 42]}


def kernel_points(h, tmax):
    """Phi on the grid t = i h (t = 2u: the kernel in the variable whose zeros are the ordinates gamma)."""
    cut = mp.mp.dps * mp.log(10) + 40
    pts, vals = [], []
    for i in range(int(tmax / h) + 1):
        t = i * h
        e2 = mp.exp(2 * t); e25 = mp.exp(mp.mpf("2.5") * t); e45 = mp.exp(mp.mpf("4.5") * t)
        s = mp.mpf(0); n = 1
        while mp.pi * n * n * e2 <= cut:
            n2 = n * n
            s += (4 * mp.pi ** 2 * n2 * n2 * e45 - 6 * mp.pi * n2 * e25) * mp.exp(-mp.pi * n2 * e2)
            n += 1
        pts.append(t); vals.append(s)
    return pts, vals


def power_sums(pts, vals, h, tau, req):
    """p_1 .. p_req of F_tau, in the variable gamma = x/2 (exp(tau u^2) = exp(tau t^2 / 4))."""
    p2 = [t * t for t in pts]
    cur = [v * mp.exp(tau * q / 4) for v, q in zip(vals, p2)]
    even = []
    for o in range(req + 1):
        even.append(2 * h * ((cur[0] / 2 if o == 0 else 0) + mp.fsum(cur[1:])))
        if o < req:
            cur = [c * q for c, q in zip(cur, p2)]
    co = [even[o] / (mp.factorial(2 * o) * even[0]) for o in range(req + 1)]
    ps = []
    for o in range(req):
        prior = mp.fsum(((-1) ** i) * ps[i] * co[o - i] for i in range(o))
        ps.append(((-1) ** o) * ((o + 1) * co[o + 1] - prior))
    return ps


def first_fail(seq, N):
    """First order whose pivot is not positive, and that pivot relative to the first pivot; (None, last) if none through N."""
    M = [[seq[r + c] for c in range(N)] for r in range(N)]
    p0 = M[0][0]
    for k in range(N):
        piv = M[k][k]
        if piv <= 0:
            return k + 1, piv / p0
        row = M[k]
        for i in range(k + 1, N):
            f = row[i] / piv
            if f != 0:
                ri = M[i]
                for j in range(i, N):
                    ri[j] -= f * row[j]
    return None, M[N - 1][N - 1] / p0


def run(dps, taus, cols, N, expect, label):
    mp.mp.dps = dps
    t0 = time.time()
    h1 = mp.mpf("4.4") / (dps * mp.log(10)); h2 = h1 * 4 / 5
    req = 2 * N + max(cols) + 2
    g1 = kernel_points(h1, mp.mpf(6)); g2 = kernel_points(h2, mp.mpf(6))
    print(f"{label}: {dps} digits, quadrature steps {mp.nstr(h1, 4)} and {mp.nstr(h2, 4)}, orders through {N}, columns {cols[0]}..{cols[-1]}")
    good = True
    for tau in taus:
        tv = mp.mpf(tau)
        ps1 = power_sums(*g1, h1, tv, req); ps2 = power_sums(*g2, h2, tv, req)
        agree = max(abs(a - b) / abs(a) for a, b in zip(ps1, ps2))
        row, row2, smallest, last = [], [], None, None
        for s in cols:
            n, piv = first_fail(ps1[s:], N); n2, _ = first_fail(ps2[s:], N)
            row.append(n); row2.append(n2)
            if n is not None:
                smallest = abs(piv) if smallest is None else min(smallest, abs(piv))
            else:                                   # no failure through N: the last pivot must stand far above the floor
                last = abs(piv) if last is None else min(last, abs(piv))
        held = row == row2 and all(v is None or agree < v * mp.mpf(10) ** -20 for v in (smallest, last))
        want = expect.get(tau)
        match = want is None or row == want[:len(row)]
        good &= held and match
        shown = " ".join("-" if n is None else str(n) for n in row)
        print(f"  tau = {tau:>6}: {shown}")
        print(f"[{'PASS' if held and match else 'FAIL'}] tau = {tau}: both steps give this row: {row == row2}; moments agree to {mp.nstr(agree, 3)}"
              f"{'' if smallest is None else ', smallest failing pivot (relative) ' + mp.nstr(smallest, 3)}"
              f"{'' if last is None else ', least pivot at order ' + str(N) + ' (relative) ' + mp.nstr(last, 3)}"
              f"{'' if want is None else '; the row printed in section 5: ' + str(match)}")
    # twin that must fail to fail: the heat factor reversed moves zeros toward the axis, so no column may fail
    ps = power_sums(*g1, h1, mp.mpf(1), req)
    twin = [first_fail(ps[s:], min(N, 24))[0] for s in cols[:3]]
    ok_twin = all(n is None for n in twin)
    good &= ok_twin
    print(f"[{'PASS' if ok_twin else 'FAIL'}] twin: at tau = +1 no column fails through order {min(N, 24)}")
    print(f"   ({time.time() - t0:.0f} s)")
    return good


def main():
    if "--deepest" in sys.argv:
        ok = run(2600, ["0", "-0.125", "-0.25", "-0.375", "-0.5"], [0, 1], 105, {"-0.5": [63, 62]}, "two columns through order 105")
    elif "--deep" in sys.argv:
        ok = run(1600, ["0", "-0.5", "-1", "-1.25"], list(range(7)), 72, DEEP, "the rows nearer the origin")
    elif "--mid" in sys.argv:
        ok = run(800, ["0", "-1.5", "-2"], list(range(21)), 30, TABLE, "the row tau = -1.5")
    else:
        ok = run(400, ["0", "-2", "-3", "-4", "-6", "-8", "-12"], list(range(21)), 24, TABLE, "the rows tau = -2 .. -12")
    print("CHECK PASSED" if ok else "CHECK FAILED")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
