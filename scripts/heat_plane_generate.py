#!/usr/bin/env python3
"""Generator of the stored heat-plane data, from zeta and the theta kernel alone.

    F_tau(x) = 2 * integral_0^inf exp(tau u^2) Phi(u) cos(x u) du,      F_tau' = d/dx,      dF/dtau = -F''.

Four stored files are regenerated here and compared with what is stored (default), or written (--write):

  zeros_v_tau0.json    the 79 ordinates below 200 (located on the line by mpmath, an independent route to the kernel:
                       F_0 must vanish at each) and the velocity v_j = dx_j/dtau = F''/F' of each zero at tau = 0;
  meeting_set.json     the folds of the twos 13, 9, 4, 7, 2  (height, heat time);
  folds_60_100.json    the folds of the twos 13, 15, 19, 22, 24, 27  (lower zero, height, heat time);
  survivors.json       real zeros of F_tau counted in windows of height at the heat times section 5 quotes.

A fold is found by FOLLOWING its two zeros down in heat time from tau = 0 (each step: the velocity predicts, Newton in
x corrects, and the step is refused if either zero lands far from its prediction), then solving F = F' = 0 by Newton
in (x, tau).  So the label of a fold is the two zeros that were followed to it, not a nearest-midpoint guess.
Real zeros are counted by sign changes of F_tau on a grid of step 0.04 in x (0.02 in height), and again on a grid of
step 0.03 with another origin; the two counts must agree, and at tau = 0 they must return the located ordinates.

Computations at stated precision (150 digits for F, 420 bits for the grid), not interval enclosures; what holds each
number is named in its PASS line.     python3 heat_plane_generate.py [--write]        (a few minutes)
"""
import json
import os
import sys
import time

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
WRITE = "--write" in sys.argv
res = []


def ok(tag, c, msg):
    print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(bool(c))


def make_nodes(dps, inv_du):
    """Trapezoid nodes u = k du on [0, 1.3], the kernel folded into the weight: F = 2 sum a exp(tau u^2) cos(x u).

    Phi is even and analytic in the strip |Im u| < pi/8, and Phi(1.3) is below 1e-240.  On that strip cos(x u) grows as
    exp(pi x / 8), so the rule's error is about exp((pi/8)(x - 2 pi/du)) against F of size exp(-pi x / 8): the relative
    error is exp((pi/8)(2x - 2 pi/du)).  With du = 1/170 (2 pi/du = 1068) that is 1e-45 at x = 404 and 1e-117 at x = 200.
    (A rule whose spacing does not respect the strip loses every digit near height 200, however many nodes it has.)"""
    mp.mp.dps = dps
    du = mp.mpf(1) / inv_du; out = []
    for k in range(int(mp.mpf("1.3") * inv_du) + 1):
        u = k * du; e4 = mp.e ** (4 * u)
        a = (du / 2 if k == 0 else du) * sum((2 * mp.pi ** 2 * n ** 4 * mp.e ** (9 * u) - 3 * mp.pi * n * n * mp.e ** (5 * u)) * mp.e ** (-mp.pi * n * n * e4)
                                              for n in range(1, 12))
        out.append((u, a))
    return out


def jets(N, tau, x):
    f0 = f1 = f2 = f3 = mp.mpf(0)
    for u, a in N:
        w = a * mp.e ** (tau * u * u); c = mp.cos(x * u); s = mp.sin(x * u)
        f0 += w * c; f1 -= w * u * s; f2 -= w * u * u * c; f3 += w * u ** 3 * s
    return 2 * f0, 2 * f1, 2 * f2, 2 * f3


def newton_x(N, tau, x):
    for _ in range(40):
        f0, f1, _, _ = jets(N, tau, x)
        dx = f0 / f1; x -= dx
        if abs(dx) < mp.mpf(10) ** -25:
            return x
    return None


def follow(N, xa, xb, tau_min=None):
    """The two neighbouring zeros xa < xb of F_0, followed down in heat time until their half-gap squared is below 1e-3
    ("fold").  With tau_min the following stops there ("floor"), and a step that cannot be made is reported ("stalled":
    one of the two zeros has left the axis with another partner) instead of ending the run."""
    tau = mp.mpf(0); steps = 0; hist = []
    ja, jb = jets(N, tau, xa), jets(N, tau, xb)
    if not ja[1] * jb[1] < 0:
        raise SystemExit("follow: the two starts are not neighbouring simple zeros (F' has one sign at both)")
    while True:
        g = ((xb - xa) / 2) ** 2
        e = 1 - (xb - xa) / 4 * (jb[2] / jb[1] - ja[2] / ja[1])      # dg/dtau = 2 - 4 g R = 2 (1 - e): the rest R = e / 2g, from the kernel
        hist.append((tau, g, e / (2 * g)))
        if g < mp.mpf("1e-3"):
            return "fold", tau, xa, xb, steps, hist
        if tau_min is not None and tau <= tau_min:
            return "floor", tau, xa, xb, steps, hist
        # the step: a sixth of the time the gap has left, and never so long that either zero is predicted to move more than
        # a twentieth of the gap -- so a zero about to leave the axis with ANOTHER partner (its velocity diverging) is
        # approached, not stepped over
        vmax = max(abs(ja[2] / ja[1]), abs(jb[2] / jb[1]))
        dt = min(mp.mpf("0.25"), g / 6, (xb - xa) / (20 * vmax))
        if tau_min is not None:
            dt = min(dt, tau - tau_min)
        while True:
            pa, pb = xa - ja[2] / ja[1] * dt, xb - jb[2] / jb[1] * dt
            na, nb = newton_x(N, tau - dt, pa), newton_x(N, tau - dt, pb)
            # the corrector must be small against the predictor (near a fold x ~ sqrt(2 (tau - tau*)) and a step of a third
            # of the time left gives a corrector of a tenth of the predictor; a hop to another zero is many times it)
            tol = lambda new, pred, old: abs(new - pred) <= max(abs(pred - old) / 2, (xb - xa) * mp.mpf("1e-4"))
            if na is not None and nb is not None and na < nb and tol(na, pa, xa) and tol(nb, pb, xb):
                # a simple real zero keeps the sign of F' as it moves (the sign can change only where F' = 0, at a fold):
                # a Newton step that landed on another zero, or both on one, is refused here
                jna, jnb = jets(N, tau - dt, na), jets(N, tau - dt, nb)
                if jna[1] * ja[1] > 0 and jnb[1] * jb[1] > 0:
                    break
            dt /= 2
            if dt < mp.mpf(10) ** -8:
                if tau_min is not None:
                    return "stalled", tau, xa, xb, steps, hist
                raise SystemExit("follow: the step could not be made small enough")
        tau -= dt; xa, xb, ja, jb = na, nb, jna, jnb; steps += 1


def fold(N, x, tau):
    """Newton in (x, tau) on F = F' = 0, with dF/dtau = -F''."""
    for _ in range(60):
        f0, f1, f2, f3 = jets(N, tau, x)
        D = f2 * f2 - f1 * f3                       # determinant of [[f1, -f2], [f2, -f3]]
        dx = (f0 * f3 - f1 * f2) / D
        dt = (f0 * f2 - f1 * f1) / D
        x += dx; tau += dt
        if max(abs(dx), abs(dt)) < mp.mpf(10) ** -40:
            return x, tau
    raise SystemExit("fold: Newton did not converge")


def real_zeros(N, tau, x0, x1, dx, P=420):
    """Sign changes of F_tau on x0, x0 + dx, ...; cos(x u) stepped by its three-term recurrence in P-bit integers."""
    one = mp.mpf(2) ** P
    K = [int(2 * mp.cos(dx * u) * one) for u, a in N]
    w = [a * mp.e ** (tau * u * u) for u, a in N]
    A0 = [int(wi * mp.cos(x0 * u) * one) for wi, (u, a) in zip(w, N)]
    A1 = [int(wi * mp.cos((x0 + dx) * u) * one) for wi, (u, a) in zip(w, N)]
    vals = [sum(A0), sum(A1)]
    for _ in range(int((x1 - x0) / dx) - 1):
        A0, A1 = A1, [((k * a) >> P) - b for k, a, b in zip(K, A1, A0)]
        vals.append(sum(A1))
    f0, fd = float(x0), float(dx)
    return [f0 + fd * (i + v0 / (v0 - v1)) for i, (v0, v1) in enumerate(zip(vals, vals[1:])) if (v0 < 0) != (v1 < 0)]


WIN = [(60, 100), (100, 150), (150, 200)]
def by_window(zs):
    hts = [z / 2 for z in zs]
    return sum(1 for g in hts if g <= 60), [sum(1 for g in hts if lo < g <= hi) for lo, hi in WIN]


def main():
    t0 = time.time()
    HI = make_nodes(150, 170)
    LO = HI                                         # one rule serves the following and the solving
    H2 = make_nodes(150, 230)                       # a second, finer rule: the control on the first
    mp.mp.dps = 150
    q1, q2 = jets(HI, mp.mpf("-1.25"), mp.mpf(397)), jets(H2, mp.mpf("-1.25"), mp.mpf(397))
    qd = max(abs(a / b - 1) for a, b in zip(q1, q2))
    ok("A0", qd < mp.mpf(10) ** -35, f"quadrature control: F, F', F'', F''' at x = 397 (height 198.5), tau = -1.25 from the two rules agree to {mp.nstr(qd, 3)} (relative); F there is {mp.nstr(q1[0], 3)}")
    # ---------------------------------------------------------------- A. the ordinates and their velocities at tau = 0
    with mp.workdps(30):
        gam = [mp.im(mp.zetazero(j)) for j in range(1, 81)]
    n200 = sum(1 for g in gam if g <= 200)
    J = [jets(HI, mp.mpf(0), 2 * g) for g in gam[:n200]]
    scale = [abs(j[0] / j[2]) for j in J]
    ok("A1", n200 == 79 and gam[79] > 200 and max(scale) < mp.mpf(10) ** -25,
       f"{n200} ordinates below 200 located on the line (the 80th is {mp.nstr(gam[79], 8)}); the kernel form F_0 vanishes at each "
       f"(largest |F/F''| = {mp.nstr(max(scale), 3)})")
    v = [j[2] / j[1] for j in J]
    zeros_out = [{"gamma": mp.nstr(g, 12), "v": mp.nstr(vv, 12)} for g, vv in zip(gam[:n200], v)]
    stored = json.load(open(os.path.join(HERE, "zeros_v_tau0.json")))
    dg = max(abs(mp.mpf(s["gamma"]) - g) for s, g in zip(stored, gam))
    dv = max(abs(mp.mpf(s["v"]) - vv) for s, vv in zip(stored, v))
    ok("A2", len(stored) == 79 and dg < mp.mpf("1e-9") and dv < mp.mpf("1e-10"),
       f"zeros_v_tau0.json: 79 rows; largest difference from the regenerated ordinate {mp.nstr(dg, 2)}, velocity {mp.nstr(dv, 2)}")
    # the velocity by a second route: v_j = 2 sum over the other zeros (both signs) of 1/(x_j - x_k), tail from sum 1/x^2
    xi = lambda t: (lambda s: s * (s - 1) / 2 * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s))(mp.mpf(1) / 2 + 1j * t).real
    with mp.workdps(30):
        X = [2 * g for g in gam]
        vsum = 2 * (mp.fsum(1 / (X[0] - xk) for xk in X[1:]) + mp.fsum(1 / (X[0] + xk) for xk in X))
    ok("A3", abs(vsum / v[0] - 1) < mp.mpf("0.2") and v[0] < 0,
       f"v_1 from the kernel = {mp.nstr(v[0], 10)}; from the first 80 zeros alone, 2 sum 1/(x_1 - x_k) = {mp.nstr(vsum, 6)} "
       f"(the same sign and size; the sum over zeros converges conditionally, the kernel value is the one stored)")
    # ---------------------------------------------------------------- B. the folds, each followed from tau = 0
    gap = [gam[j + 1] - gam[j] for j in range(78)]
    horizon = [j + 1 for j in range(1, 28) if gap[j] < gap[j - 1] and gap[j] < gap[j + 1]]
    ok("B0", horizon == [2, 4, 7, 9, 13, 15, 19, 22, 24, 27],
       f"the twos that are the lesser gap of both their zeros, among the first 28: {horizon}")
    found = {}
    for a in horizon:
        mp.mp.dps = 60
        _, tau, xa, xb, steps, hist = follow(LO, 2 * gam[a - 1], 2 * gam[a])
        mp.mp.dps = 150
        g = ((xb - xa) / 2) ** 2
        xs, ts = fold(HI, (xa + xb) / 2, tau - g / 2)
        inside = xa < xs < xb and tau - g < ts < tau
        found[a] = (xs / 2, ts, inside, steps, hist)
        print(f"   zeros {a},{a + 1}: followed {steps} steps to tau = {mp.nstr(tau, 8)}, gap {mp.nstr(xb - xa, 4)} in x; "
              f"fold at height {mp.nstr(xs / 2, 15)}, tau* = {mp.nstr(ts, 15)}")
    ok("B1", all(f[2] for f in found.values()),
       "every fold lies between the two zeros followed to it, within the heat time their gap predicts (g/2 to leading order)")
    ms = json.load(open(os.path.join(HERE, "meeting_set.json")))
    f6 = json.load(open(os.path.join(HERE, "folds_60_100.json")))
    d1 = max(max(abs(mp.mpf(h) - found[a][0]), abs(mp.mpf(t) - found[a][1])) for a, (h, t) in zip((13, 9, 4, 7, 2), ms))
    d2 = max(max(abs(mp.mpf(h) - found[a][0]), abs(mp.mpf(t) - found[a][1])) for a, h, t in f6)
    ok("B2", len(ms) == 5 and d1 < mp.mpf("1e-9"), f"meeting_set.json: the five stored folds, in the order 13, 9, 4, 7, 2, are the regenerated ones (largest difference {mp.nstr(d1, 2)})")
    ok("B3", [a for a, _, _ in f6] == [13, 15, 19, 22, 24, 27] and d2 < mp.mpf("1e-9"),
       f"folds_60_100.json: the six stored folds carry the labels of the twos followed to them (largest difference {mp.nstr(d2, 2)})")
    # the closing twos the rule rejects (e < 1 at tau = 0, but not the lesser gap of both their zeros): followed down to tau = -20
    closing = [j + 1 for j in range(12, 28) if 0 < 1 - (gam[j + 1] - gam[j]) / 2 * (v[j + 1] - v[j]) < 1]
    rejected = [a for a in closing if a not in horizon]
    fate = {}; later = {}
    for a in rejected:
        status, tau, xa, xb, steps, hist = follow(LO, 2 * gam[a - 1], 2 * gam[a], tau_min=mp.mpf(-20))
        partner = min(found, key=lambda b: abs(found[b][1] - tau))
        if status == "fold":                      # a fold of its own after all: solve it, and require it between the two zeros followed
            gg = ((xb - xa) / 2) ** 2
            xs, ts = fold(HI, (xa + xb) / 2, tau - gg / 2)
            status = "fold" if xa < xs < xb and tau - gg < ts < tau else "lost"
            tau = ts; later[a] = (xs / 2, ts)
        fate[a] = (status, tau, min(h[1] for h in hist), partner)
        print(f"   zeros {a},{a + 1} (closing at tau = 0, not a horizon two): {status} at tau = {mp.nstr(tau, 8)} after {steps} steps; least half-gap squared {mp.nstr(fate[a][2], 4)}"
              + (f"; the fold of {partner},{partner + 1} is at {mp.nstr(found[partner][1], 8)}" if status == "stalled" else ""))
    # What the following shows: a rejected two has no fold while a nearer neighbour is on the axis.  Either one of its zeros
    # leaves with that neighbour (the following stalls exactly at the neighbour's fold), or it folds LATER, once the twos on
    # both sides of it have left -- the horizon rule read along the flow, not only at tau = 0.
    def b4(a, f):
        if f[0] == "stalled":
            return f[3] in (a - 1, a + 1) and abs(f[1] - found[f[3]][1]) < mp.mpf("1e-5")
        if f[0] == "fold":
            sides = [b for b in found if b in (a - 2, a + 2)]
            return len(sides) == 2 and all(found[b][1] > f[1] for b in sides)
        return f[0] == "floor"
    ok("B4", rejected == [17, 20] and all(b4(a, f) for a, f in fate.items()) and fate[17][0] == "fold" and fate[20][0] == "stalled",
       f"the closing twos the horizon rule rejects at tau = 0, {rejected}: "
       + "; ".join(f"{a},{a + 1} " + ("stays on the axis to tau = -20" if f[0] == "floor" else
                                      f"loses a zero to the fold of {f[3]},{f[3] + 1} (the following stops at {mp.nstr(f[1], 8)})" if f[0] == "stalled" else
                                      f"folds at tau* = {mp.nstr(f[1], 8)}, height {mp.nstr(later[a][0], 7)}, after the twos beside it ({a - 2},{a - 1} and {a + 2},{a + 3}) have left")
                   for a, f in fate.items()))
    order = sorted(found, key=lambda a: -found[a][1])
    print("   folds in order of heat time:", ", ".join(f"{a},{a + 1} at {mp.nstr(found[a][1], 6)}" for a in order))
    # ---------------------------------------------------------------- D. the error-propagation law on the actual histories
    # The frozen-rest prediction holds the rest at its tau = 0 value R_0: g_2(t) = (1 - (1 - e_0) exp(-4 R_0 t)) / (2 R_0).
    # The actual gap g_1 obeys g_1' + 4 R_1 g_1 = 2 with the actual rest R_1, read from the kernel at every step of the
    # following above.  Subtracting (section 5, two rest histories compared, with the model's rate held):
    #     (g_1 - g_2)' + 4 R_0 (g_1 - g_2) = -4 (R_1 - R_0) g_1,
    # and 0 <= g_1 <= g_1(0) on the way down (the gap only closes: e < 1 at every step, checked), so for t < 0
    #     |g_1(t) - g_2(t)| <= B(t) = delta g_0 (exp(-4 R_0 t) - 1) / R_0,      delta = sup |R_1 - R_0| along the history.
    # At the fold g_1 = 0, hence |g_2(tau*)| <= B(tau*): the fold lies in the interval where the model's gap is within B of 0.
    rows = []; closes = True
    for a in horizon:
        ts, hist = found[a][1], found[a][4]
        g0, R0 = hist[0][1], hist[0][2]; e0 = 2 * g0 * R0
        closes &= all(h1[1] < h0[1] for h0, h1 in zip(hist, hist[1:])) and all(2 * g * R < 1 for _, g, R in hist)
        delta = max(abs(R - R0) for _, _, R in hist)
        g2 = lambda t: (1 - (1 - e0) * mp.e ** (-4 * R0 * t)) / (2 * R0)
        B = lambda t, d: d * g0 * (mp.e ** (-4 * R0 * t) - 1) / R0
        t_model = mp.log(1 - e0) / (4 * R0)
        def ends(d):
            hi = mp.findroot(lambda t: g2(t) - B(t, d), t_model, tol=mp.mpf(10) ** -30)
            try:
                lo = mp.findroot(lambda t: g2(t) + B(t, d), t_model, tol=mp.mpf(10) ** -30)
            except (ValueError, ZeroDivisionError):
                lo = -mp.inf
            return lo, hi
        lo, hi = ends(delta); lo2, hi2 = ends(delta / 8)
        share = abs(ts - t_model) / (hi - t_model if ts > t_model else t_model - lo)
        rows.append((a, t_model, lo, hi, ts, delta, R0, lo <= ts <= hi, lo2 <= ts <= hi2, share))
        print(f"   zeros {a},{a + 1}: R_0 = {mp.nstr(R0, 6)}, sup|R - R_0| = {mp.nstr(delta, 3)} over {len(hist)} steps; frozen-rest time {mp.nstr(t_model, 7)}; "
              f"enclosure [{mp.nstr(lo, 7)}, {mp.nstr(hi, 7)}]; fold {mp.nstr(ts, 7)}, at {mp.nstr(share, 3)} of the way to the nearer end")
    ok("D1", closes and all(r[7] for r in rows),
       f"on the actual history of each of the {len(rows)} folds the gap only closes, and the fold lies in the enclosure the error-propagation law "
       f"gives from tau = 0 data and the bracket sup|R - R_0| read along that history (widest enclosure {mp.nstr(max(r[3] - r[2] for r in rows), 3)} in heat time)")
    shares = [r[9] for r in rows]
    ok("D2", sum(1 for r in rows if not r[8]) >= 8 and mp.mpf("0.1") < min(shares) and max(shares) < mp.mpf("0.3"),
       f"twin: with an eighth of the bracket the enclosure misses the fold in {sum(1 for r in rows if not r[8])} of {len(rows)} cases; the fold sits at "
       f"{mp.nstr(min(shares), 3)} to {mp.nstr(max(shares), 3)} of the way from the frozen-rest time to the enclosure's end (1/6 for a rest drifting linearly against a linearly closing gap)")
    # ---------------------------------------------------------------- C. real zeros counted on the axis
    TAUS_FULL = ["0", "-1", "-1.25", "-1.5"]
    TAUS_LOW = ["-0.5", "-2", "-3", "-4", "-6", "-8", "-12"]
    counts = {}; agree = True; located = {}
    for t in TAUS_FULL + TAUS_LOW:
        top = 402 if t in TAUS_FULL else 124
        z1 = real_zeros(HI, mp.mpf(t), mp.mpf(4), mp.mpf(top), mp.mpf("0.04"))
        z2 = real_zeros(HI, mp.mpf(t), mp.mpf("4.013"), mp.mpf(top), mp.mpf("0.03"))
        c1, c2 = by_window(z1), by_window(z2)
        if t in TAUS_LOW:
            c1, c2 = (c1[0], None), (c2[0], None)
        agree &= c1 == c2 and (len(z1) == len(z2)) and max(abs(p - q) for p, q in zip(z1, z2)) < 1e-3
        counts[t] = c1; located[t] = [z / 2 for z in z1]
    exact0 = (sum(1 for g in gam if g <= 60), [sum(1 for g in gam if lo < g <= hi) for lo, hi in WIN])
    # each grid crossing at tau = 0, refined by Newton on F_0, must be a located ordinate (the grid place is an interpolation)
    refined = [newton_x(HI, mp.mpf(0), 2 * mp.mpf(g)) / 2 for g in located["0"]]
    d0 = max(abs(a - b) for a, b in zip(refined, gam))
    ok("C1", agree, "the two grids (steps 0.04 and 0.03 in x, different origins) count the same real zeros at every heat time, at the same places to 1e-3")
    ok("C2", counts["0"] == exact0 and exact0 == (13, [16, 23, 27]) and len(refined) == 79 and d0 < mp.mpf(10) ** -20,
       f"control at tau = 0: the grid returns the located ordinates ({exact0[0]} below 60; {exact0[1]} in the three windows); refined by Newton, "
       f"each crossing is its ordinate to {mp.nstr(d0, 2)}")
    below = {t: counts[t][0] for t in counts}
    surv = {t: counts[t][1] for t in ("-1", "-1.25", "-1.5")}
    print("   real zeros with height <= 60:", ", ".join(f"{below[t]} at tau = {t}" for t in ("-0.5", "-1", "-1.5", "-2", "-3", "-4", "-6", "-8", "-12")))
    print("   real zeros in 60-100, 100-150, 150-200:", ", ".join(f"{surv[t]} at tau = {t}" for t in surv))
    near = lambda t, lo, hi: [mp.nstr(newton_x(HI, mp.mpf(t), 2 * mp.mpf(g)) / 2, 6) for g in located[t] if lo < g < hi]
    print(f"   zeros 9, 10 at tau = -1.5: {near('-1.5', 48, 51)};  zeros 7, 8 at tau = -4: {near('-4', 42.5, 44.5)};  zeros 2, 3 at tau = -12: {near('-12', 25, 29)}")
    survivors_out = {"windows": WIN, "tau0": exact0[1], "tau0_below_60": exact0[0],
                     "counts": surv, "below_60": {t: below[t] for t in ("-0.5", "-1", "-1.5", "-2", "-3", "-4", "-6", "-8", "-12")}}
    path = os.path.join(HERE, "survivors.json")
    if os.path.exists(path):
        ok("C3", json.load(open(path)) == json.loads(json.dumps(survivors_out)), "survivors.json: the stored counts are the regenerated ones")
    # the count against the folds: below height 60 a zero leaves the axis only at a fold found above (or by drifting past 60)
    lost = {t: 13 - below[t] for t in below}
    by_fold = {t: 2 * sum(1 for a in (2, 4, 7, 9) if found[a][1] > mp.mpf(t)) for t in below}
    drift = {t: lost[t] - by_fold[t] for t in below}
    ok("C4", all(0 <= d <= 3 for d in drift.values()) and drift["-0.5"] == 0,
       f"below height 60 the zeros lost at each heat time are the folded twos plus those that have drifted above 60: lost {lost}, folded {by_fold}")
    # the later fold of 17,18 seen by the grid, with no following: two real zeros beside its height just above tau*, none just below
    h17, t17 = later[17]
    def beside(t):
        return [z / 2 for z in real_zeros(HI, t, 2 * h17 - 3, 2 * h17 + 3, mp.mpf("0.01"))]
    up, down = beside(t17 + mp.mpf("0.004")), beside(t17 - mp.mpf("0.006"))
    ok("C5", len(up) == 2 and len(down) == 0 and up[0] < float(h17) < up[1],
       f"the fold of 17,18 on the grid: at tau* + 0.004 two real zeros at heights {[round(z, 3) for z in up]} about {mp.nstr(h17, 6)}; at tau* - 0.006 none within 1.5 of it")
    if WRITE:
        json.dump(zeros_out, open(os.path.join(HERE, "zeros_v_tau0.json"), "w"))
        json.dump([[mp.nstr(found[a][0], 15), mp.nstr(found[a][1], 15)] for a in (13, 9, 4, 7, 2)], open(os.path.join(HERE, "meeting_set.json"), "w"))
        json.dump([[a, mp.nstr(found[a][0], 15), mp.nstr(found[a][1], 15)] for a in (13, 15, 19, 22, 24, 27)], open(os.path.join(HERE, "folds_60_100.json"), "w"))
        json.dump(survivors_out, open(path, "w"))
        print("   written: zeros_v_tau0.json, meeting_set.json, folds_60_100.json, survivors.json")
    print(f"{sum(res)} of {len(res)} lines pass; time {time.time() - t0:.0f}s")
    raise SystemExit(0 if all(res) else 1)


if __name__ == "__main__":
    main()
