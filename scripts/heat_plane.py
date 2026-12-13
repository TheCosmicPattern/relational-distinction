#!/usr/bin/env python3
"""The heat plane of section 5.5, read from its stored points: one file, sixteen groups of checks.

Manuscript: Theorem 5.5.1 (pairwise gap law, one-way seam), Theorem 5.5.2 (stationary row law, lap ledger).

The plane is (x, tau): height x = 2 gamma and heat time tau, with F_tau = -F_xx.  The zero set of F is a family of
curves; two real zeros meet where a curve turns (a fold), and below the fold they are a conjugate pair.  Everything
here reads one stored file, heat_plane.json, regenerated from zeta and the theta kernel by group rebuild:

    zeros       the 79 zeros below height 200 at tau = 0 (located on the line by mpmath, a route independent of the
                kernel: F_0 must vanish at each), each with its velocity v_j = dx_j/dtau = F''/F'
    folds       ten folds, each kept under the label of its two (the index of the lower zero)
    survivors   real zeros counted in windows of height at the heat times section 5 quotes

    python3 heat_plane.py            every group
    python3 heat_plane.py row        one group: folds | row | horizon | universal | times | ledger | mirror | balance | point | zipper | envelope | residual | flow | level | propagation | rebuild
    python3 heat_plane.py rebuild --write        regenerate and write the stored file (a few minutes)

What the groups share is defined once, above them, so that a correction made for one holds for all:
  - the theta cell and its tanh-sinh quadrature (group folds re-checks the stored points with it; group rebuild uses
    the trapezoid rule: two rules, two searches, one set of points);
  - the folds read by label: a fold's label cannot be recovered from its height (the folds of 4,5 and 7,8 sit above
    their zeros' tau = 0 heights), so it is stored with the fold, and group rebuild is its ground: each fold is found
    by following its two zeros down from tau = 0;
  - the horizon rule (a two folds when its gap is the lesser gap of both its zeros), the closing number e of a two
    and its meeting time, and the smooth density rho(x) = ln(x / 4 pi) / (4 pi);
  - the sum over the zeros of 1 / (x - x_k)^n (stored zeros, mirrors, smooth tail): the log-derivatives of F_0 at a
    point (group point) and, with the zero's own term left out, its velocity (group flow).

Needs mpmath.  Each check prints [PASS] or [FAIL]; the exit code is nonzero if any line failed.
"""
import json
import math
import os
import sys
import time
from fractions import Fraction as Fr

import mpmath as mp

if not __debug__:
    raise SystemExit("heat_plane.py: refusing to run under python -O")

HERE = os.path.dirname(os.path.abspath(__file__))


# ----------------------------------------------------------------------------------------------- shared: stored data

def stored(name):
    return json.load(open(os.path.join(HERE, name)))


PLANE = "heat_plane.json"                # zeros at tau = 0 with their velocities; the folds, each under the label of its
#                                          two (the lower zero's index); real zeros counted in windows
FIRST = (13, 9, 4, 7, 2)                 # Theorem 5.5.2: the five folds below height 61, in the order of their heat times
LATER = (13, 15, 19, 22, 24, 27)         # and the six in heights 60 to 100
HORIZON_SPAN = 28                        # the zeros among which those ten twos are the horizon twos


def plane(part):
    """One part of the stored heat plane: "zeros", "folds" or "survivors"."""
    return stored(PLANE)[part]


def first_folds():
    """{label: (height, tau)} as strings, for the five folds below height 61."""
    kept = plane("folds")
    return {a: tuple(kept[str(a)]) for a in FIRST}


def later_folds():
    """[label, height, tau] for the six folds in heights 60 to 100."""
    kept = plane("folds")
    return [[a] + kept[str(a)] for a in LATER]


# ----------------------------------------------------------------------------------------------- shared: the rules

def density(x):
    """Smooth density of the zeros of F_0 at height x = 2 gamma."""
    return mp.log(x / (4 * mp.pi)) / (4 * mp.pi)


def horizon_twos(gap, lo=1, hi=None, strict=True, ends=False):
    """Indices j whose gap is the lesser gap of both its zeros (a strict local minimum of the gap sequence).
    With ends=True a missing neighbour counts as an infinite gap, so the first and last gaps are eligible."""
    n = len(gap)
    less = (lambda a, b: a < b) if strict else (lambda a, b: a <= b)
    if ends:
        side = lambda j: gap[j] if 0 <= j < n else mp.inf
        return [j for j in range(n) if less(gap[j], side(j - 1)) and less(gap[j], side(j + 1))]
    hi = n - 1 if hi is None else hi
    return [j for j in range(lo, hi) if less(gap[j], gap[j - 1]) and less(gap[j], gap[j + 1])]


def closing(G, V, j):
    """A two (j, j+1) at tau = 0: g = (half-gap in x)^2 and e = 1 - (Delta / 4)(v_b - v_a); it closes iff 0 < e < 1."""
    D = 2 * (G[j + 1] - G[j])
    return (D / 2) ** 2, 1 - D / 4 * (V[j + 1] - V[j])


def meeting_time(g, e, log):
    """With the rest held at its tau = 0 value, dg/dtau = 2 - 4 g R gives tau* = (g / 2e) ln(1 - e)."""
    return (g / (2 * e)) * log(1 - e)


# ----------------------------------------------------------------------------------------------- shared: the kernel

def cell_weight(n, e5, e9, pi=None):
    """The polynomial part of the n-th theta cell, 2 pi^2 n^4 e9 - 3 pi n^2 e5, for given e5 = e^(5u), e9 = e^(9u).
    It is linear in (e5, e9), so its u-derivatives are the same function of scaled arguments; `pi` may be an interval.
    This is the one place the cell is typed: the heat plane, the chain and the towers all read it."""
    pi = mp.pi if pi is None else pi
    return 2 * pi ** 2 * n ** 4 * e9 - 3 * pi * n * n * e5


def theta_cell(n, u):
    """The n-th cell of the theta kernel in the heat variable: F_tau(x) = 2 int exp(tau u^2) sum_n theta_cell(n, u) cos(xu) du."""
    return cell_weight(n, mp.e ** (5 * u), mp.e ** (9 * u)) * mp.e ** (-mp.pi * n * n * mp.e ** (4 * u))


def xi(z):
    """Riemann's xi(z) = z (z - 1) / 2 * pi^(-z/2) Gamma(z/2) zeta(z), from zeta."""
    return z * (z - 1) / 2 * mp.pi ** (-z / 2) * mp.gamma(z / 2) * mp.zeta(z)


_KERNEL = []


def kernel():
    """Tanh-sinh nodes on (0, 2.2) carrying the theta kernel; built once, at 150 digits."""
    if not _KERNEL:
        assert mp.mp.dps == 150
        L = mp.mpf("2.2"); h = mp.mpf(1) / 128
        k = -int(6.6 / h)
        while k <= int(6.6 / h):
            t = k * h; sh = mp.pi / 2 * mp.sinh(t); x = L / 2 * (1 + mp.tanh(sh))
            w = L / 2 * h * mp.pi / 2 * mp.cosh(t) / mp.cosh(sh) ** 2
            if 0 < x < L and w > mp.mpf(10) ** -165:
                _KERNEL.append((x, w * sum(theta_cell(n, x) for n in range(1, 12))))
            k += 1
    return _KERNEL


def trapezoid_nodes(inv_du):
    """A second rule for the same integral: trapezoid nodes u = k du on [0, 1.3], du = 1 / inv_du.  Phi is even and
    analytic in the strip |Im u| < pi/8, and Phi(1.3) is below 1e-240.  On that strip cos(x u) grows as exp(pi x / 8), so
    the rule's error is about exp((pi/8)(x - 2 pi/du)) against F of size exp(-pi x / 8): relative error
    exp((pi/8)(2x - 2 pi/du)).  With du = 1/170 that is 1e-45 at x = 404 and 1e-117 at x = 200.  (A rule whose spacing
    does not respect the strip loses every digit near height 200, however many nodes it has.)"""
    du = mp.mpf(1) / inv_du
    return [(k * du, (du / 2 if k == 0 else du) * sum(theta_cell(n, k * du) for n in range(1, 12)))
            for k in range(int(mp.mpf("1.3") * inv_du) + 1)]


def jets(tau, x, order=3, partner=False, nodes=None):
    """F and its first `order` x-derivatives at (x, tau); x may be complex (below a fold).
    With partner=True also the sine partner S = integral of the kernel against sin(x u) (unscaled).
    `nodes` replaces the tanh-sinh rule by another list of (u, weight) pairs."""
    f = [mp.mpf(0)] * 5; sn = mp.mpf(0)
    for u, a in (kernel() if nodes is None else nodes):
        w = a * mp.e ** (tau * u * u); c = mp.cos(x * u); s = mp.sin(x * u)
        f[0] += w * c; f[1] -= w * u * s
        if order > 1:
            f[2] -= w * u * u * c; f[3] += w * u ** 3 * s
        if order > 3:
            f[4] += w * u ** 4 * c
        if partner:
            sn += w * s
    out = tuple(2 * v for v in f[:order + 1])
    return (out, sn) if partner else out


def pair_below_fold(tau, start, digits=15):
    """The complex zero of the actual F_tau near `start`, by Newton on the theta integral with mp.quad (a third rule,
    beside the tanh-sinh and trapezoid ones).  Returns (height gamma, eps, |F| at the solution)."""
    def Ft(z, d=0):
        f = lambda u: mp.e ** (tau * u * u) * sum(theta_cell(n, u) for n in range(1, 8)) * (mp.cos(z * u) if d == 0 else -u * mp.sin(z * u))
        return 2 * mp.quad(f, mp.linspace(0, 2.2, 23))
    z = start
    for _ in range(30):
        dz = Ft(z) / Ft(z, 1); z -= dz
        if abs(dz) < mp.mpf(10) ** -digits:
            break
    return z.real / 2, abs(z.imag), abs(Ft(z))


def row_time_below(height, eps):
    """Row law below a fold: the heat time since the fold of a pair at offset eps, ln cosh(pi rho eps) / (pi rho)^2."""
    pr = mp.pi * density(2 * height)
    return mp.log(mp.cosh(pr * eps)) / pr ** 2


def lap_residuals(G):
    """theta(gamma_j) / pi = (j - 1) + r_j: the lap is the displayed count, r_j the retained residual."""
    return [mp.siegeltheta(g) / mp.pi - j for j, g in enumerate(G)]


def S_above(g):
    """S(gamma + 0) = arg zeta(1/2 + i(gamma + 1e-8)) / pi; principal value, valid while |S| < 1 (below t = 280)."""
    return mp.arg(mp.zeta(mp.mpc(mp.mpf(1) / 2, g + mp.mpf("1e-8")))) / mp.pi


def zero_sum(n, x, X, top, skip=None, mirror=True, tail=True):
    """sum over the zeros x_k of F_0 of 1 / (x - x_k)^n: the stored X = 2 gamma (leaving out index `skip`), their mirrors
    -x_k, and beyond gamma = top the smooth Riemann-von Mangoldt density.  (log F_0)' = zero_sum(1, ...); the velocity
    of zero j under the heat flow is 2 zero_sum(1, x_j, skip=j)."""
    s = mp.fsum(1 / (x - xk) ** n for k, xk in enumerate(X) if k != skip)
    if mirror:
        s += mp.fsum(1 / (x + xk) ** n for xk in X)
    if tail:
        s += mp.quad(lambda t: (1 / (x - 2 * t) ** n + 1 / (x + 2 * t) ** n) * mp.log(t / (2 * mp.pi)) / (2 * mp.pi), [top, mp.inf])
    return s


def log_derivative(n, x, X, top):
    """(log F_0)^(n) at x from the zeros (Hadamard product of F_0(x) = Xi(x/2))."""
    return (-1) ** (n - 1) * mp.factorial(n - 1) * zero_sum(n, x, X, top)


def one_point_from_zeros(a, X, top):
    """The one-point reading at the extremum between zeros a and a + 1, from the zeros themselves: the extremum by
    bisection on (log F_0)', then G = -2 F / F_xx and e_pt = -G Q / 2.  Returns (G, e_pt)."""
    lo, hi = X[a - 1] + mp.mpf("1e-6"), X[a] - mp.mpf("1e-6"); flo = log_derivative(1, lo, X, top)
    for _ in range(80):
        m = (lo + hi) / 2
        if (log_derivative(1, m, X, top) > 0) == (flo > 0):
            lo = m
        else:
            hi = m
    xe = (lo + hi) / 2
    p2, p3, p4 = (log_derivative(n, xe, X, top) for n in (2, 3, 4))
    G = -2 / p2
    return G, -G * ((p2 * (p4 + 3 * p2 ** 2) - p3 ** 2) / p2 ** 2) / 2


# section 5.5 prints these frozen one-point meeting times for the folds of 13,14; 9,10; 4,5; 7,8; 2,3
PRINTED_ONE_POINT = {13: "-1.262", 9: "-1.753", 4: "-3.556", 7: "-3.723", 2: "-9.114"}


class Lines:
    def __init__(self):
        self.res = []

    def ok(self, tag, cond, msg):
        print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}", flush=True)
        self.res.append(bool(cond))


# ----------------------------------------------------------------------------------------------- group: folds

def group_folds():
    """Each stored fold is a common zero of F and F_x.  Newton in (x, tau) on (F, F_x) has Jacobian determinant
    F_xx^2 at a solution, so the test is |F / F_xx| and |F_x / F_xx|.  Control: a point that is not a meeting fails."""
    mp.mp.dps = 150
    q = Lines(); pts = list(first_folds().values())
    worst = 0
    for g, t in pts:
        f0, f1, f2, f3 = jets(mp.mpf(t), 2 * mp.mpf(g))
        worst = max(worst, abs(f0 / f2), abs(f1 / f2))
    q.ok("C1", worst < mp.mpf(10) ** -10, f"at each of the {len(pts)} points F and F_x vanish (largest |F/F_xx|, |F_x/F_xx| = {mp.nstr(worst, 3)})")
    # heat times from an earlier one-two-at-a-time run (interpolated to 1e-5); group rebuild, B2, gives all five to 1e-13
    KNOWN = ["-1.285257", "-1.877901", "-3.954779", "-4.033813"]
    q.ok("C2", all(any(abs(mp.mpf(t) - mp.mpf(k)) < mp.mpf("5e-5") for g, t in pts) for k in KNOWN),
         f"the {len(KNOWN)} meetings followed one two at a time are in the set, heat times within 5e-5")
    q.ok("C3", all(mp.mpf(t) < 0 for g, t in pts), "every point has tau < 0")
    f0, f1, f2, f3 = jets(mp.mpf(0), mp.mpf("35.156765"))          # the midpoint of zeros 1, 2 at tau = 0
    q.ok("C4", max(abs(f0 / f2), abs(f1 / f2)) > mp.mpf("0.1"), "control - a point that is not a meeting fails C1")
    for g, t in pts:
        print(f"   tau* = {float(t):10.5f}   gamma* = {float(g):9.4f}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: row

def group_row():
    """A row of identical twos solves exactly, on both sides of the horizon.  Zeros at k D +- s (all k), density
    rho = 2 / D, and dx_j/dtau = 2 sum 1/(x_j - x_k):
        on the axis      ds/dtau = pi rho cot(pi rho s)         cos(pi rho s) = exp(-(pi rho)^2 (tau - tau*))
        below (s = i eps) d eps/d(-tau) = pi rho coth(pi rho eps)  cosh(pi rho eps) = exp((pi rho)^2 (tau* - tau))
    so tau* = ln cos(pi rho s) / (pi rho)^2, and a two wider than the mean spacing (pi rho s > pi / 2) does not meet.
    Near the horizon both sides give the local form, half-gap^2 = 2 (tau - tau*); far above it the even row, gap = 1 / rho;
    far below it two rows separating at speed pi rho.
    R1, R2 hold for the identical row (summed directly); on the actual zeros the law holds to the measured percent
    (R3, R5).  R5 reads the complex zero of the actual F_tau near zeros 9, 10, solved here by Newton from rough starts on
    the theta integral: computed in this run, not copied from an earlier one."""
    mp.mp.dps = 30
    q = Lines()
    D = mp.mpf(3); s = mp.mpf("0.4"); rho = 2 / D
    # velocity of the zero at +s: 2 [ 1/(2s) + sum_{k != 0} (1/(s - kD - s) + 1/(s - kD + s)) ]; the first inner sum cancels in pairs
    vel = 2 * (1 / (2 * s) + mp.nsum(lambda k: 1 / (2 * s - k * D) + 1 / (2 * s + k * D), [1, mp.inf]))
    q.ok("R1", abs(vel - mp.pi * rho / mp.tan(mp.pi * rho * s)) < mp.mpf("1e-12"),
         f"ds/dtau for a row of identical twos, summed over the row = {mp.nstr(vel, 12)} = pi rho cot(pi rho s) = {mp.nstr(mp.pi * rho / mp.tan(mp.pi * rho * s), 12)}")
    velc = mp.im(2 * (1 / (2j * s) + mp.nsum(lambda k: 1 / (2j * s - k * D) + 1 / (2j * s + k * D), [1, mp.inf])))
    q.ok("R2", abs(-velc - mp.pi * rho / mp.tanh(mp.pi * rho * s)) < mp.mpf("1e-12"),
         f"below the meeting: d eps/d(-tau) = {mp.nstr(-velc, 12)} = pi rho coth(pi rho eps)")
    # R3: the five folds from gap and density alone
    G0 = [mp.mpf(z["gamma"]) for z in plane("zeros")[:14]]
    FOLDS = {a: mp.mpf(p[1]) for a, p in first_folds().items()}
    print(" zeros   gap/mean spacing   tau* from gap and density   fold found   ratio    free value -g/2")
    worst = 0; rows = []
    for a in range(len(G0) - 1):
        xa, xb = 2 * G0[a], 2 * G0[a + 1]; s = (xb - xa) / 2; rho = density((xa + xb) / 2)
        y = mp.pi * rho * s
        ts = mp.log(mp.cos(y)) / (mp.pi * rho) ** 2 if y < mp.pi / 2 else None
        rows.append((a + 1, 2 * s * rho, ts))
        f = FOLDS.get(a + 1)
        if f is not None:
            worst = max(worst, abs(ts / f - 1))
        print(f"  {a + 1:2d},{a + 2:<2d}   {mp.nstr(2 * s * rho, 4):15s}   {mp.nstr(ts, 6) if ts is not None else 'none':24s}   {mp.nstr(f, 6) if f is not None else '-':10s}   {mp.nstr(ts / f, 4) if f is not None else '':6s}   {mp.nstr(-s * s / 2, 5)}")
    q.ok("R3", worst < mp.mpf("0.035"), f"all {len(FOLDS)} folds from the gap and the smooth density alone, largest miss {mp.nstr(100 * worst, 3)}%")
    free_miss = max(abs((-((2 * G0[a] - 2 * G0[a - 1]) / 2) ** 2 / 2) / FOLDS[a] - 1) for a in FOLDS)
    q.ok("R4", free_miss > mp.mpf("0.14"), f"control - the free value -g/2 misses by {mp.nstr(100 * free_miss, 3)}% on at least one fold (more than 14%)")
    wrong = [r[0] for r in rows if (r[2] is not None) != (r[0] in FOLDS)]
    print(f"   twos the row law calls closing that are not among the stored folds (the search for folds is group rebuild's): {wrong} (gap/mean spacing {[float(mp.nstr(r[1], 3)) for r in rows if r[0] in wrong]})")
    # R5: far side against the actual complex zero of zeros 9, 10 at tau = -4, -8, -15 (shared solver pair_below_fold)
    mp.mp.dps = 25
    ts9 = FOLDS[9]; out = []
    for tau, start in ((-4, mp.mpc(101, 2)), (-8, mp.mpc(104.5, 5)), (-15, mp.mpc(110.5, 9))):
        h, eps, _ = pair_below_fold(tau, start)
        pr = mp.pi * density(2 * h)
        out.append((tau, mp.acosh(mp.e ** (pr * pr * (ts9 - tau))) / pr, eps, h))
    print("   far side, zeros 9,10 (row-law eps / actual eps at height):", ", ".join(f"tau={t}: {mp.nstr(m, 4)}/{mp.nstr(e, 6)} at {mp.nstr(hh, 6)}" for t, m, e, hh in out))
    q.ok("R5", abs(out[0][1] / out[0][2] - 1) < mp.mpf("0.03") and out[2][1] < out[2][2],
         f"far side: within {mp.nstr(100 * abs(out[0][1] / out[0][2] - 1), 2)}% two units below the meeting; by tau = {out[2][0]} the actual pair is ahead of the row law ({mp.nstr(out[2][2], 4)} against {mp.nstr(out[2][1], 4)}: some neighbours are still on the axis and push twice as hard)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: horizon

def group_horizon():
    """The horizon rule against the six later folds.  A zero's horizon is the lesser of its two gaps (to the zero below,
    to the zero above); a two folds when it is the horizon of both its zeros.  From tau = 0 data only:
    when = (g / 2e) ln(1 - e); where = the two's centre carried at its own mean velocity.
    K5: the stored label of each fold (its two zeros, followed down from tau = 0 by group rebuild) must be its predicted
    two.  K6, control: labelling by the nearest tau = 0 midpoint, which ignores that the zeros drift, does not return the
    stored labels.  K3: the closing twos the rule rejects (e < 1, but not the horizon of both their zeros) had no fold of
    their own.  K4: the rule against 'closing' alone: closing twos overlap, a measured fact about these zeros."""
    mp.mp.dps = 25
    q = Lines()
    Z = plane("zeros"); G = [mp.mpf(z["gamma"]) for z in Z]; V = [mp.mpf(z["v"]) for z in Z]
    F = later_folds()
    gap = [G[j + 1] - G[j] for j in range(len(G) - 1)]
    lo, hi = 12, 28
    pred = horizon_twos(gap, lo, hi)
    expected = 6                                                    # the six later folds of Theorem 5.5.2
    q.ok("K0", len(F) == len(pred) == expected, f"{len(pred)} twos are the horizon of both their zeros between heights {mp.nstr(G[lo], 2)} and {mp.nstr(G[hi], 3)} (zeros {lo + 1} to {hi + 1}), and {len(F)} folds were found from those starts")
    print(" two      when: predicted / found      where: predicted / found")
    wt = wh = 0
    for j, (_, h, t) in zip(pred, F):
        g, e = closing(G, V, j); ts = meeting_time(g, e, mp.log)
        ph = (G[j] + G[j + 1]) / 2 + mp.mpf(t) * (V[j] + V[j + 1]) / 4
        wt = max(wt, abs(ts / mp.mpf(t) - 1)); wh = max(wh, abs(ph - mp.mpf(h)))
        print(f"  {j + 1:2d},{j + 2:<2d}   {mp.nstr(ts, 6):9s} / {mp.nstr(mp.mpf(t), 6):9s}       {mp.nstr(ph, 7):9s} / {mp.nstr(mp.mpf(h), 7)}")
    q.ok("K1", wt < mp.mpf("0.013"), f"when: all {len(pred)} within {mp.nstr(100 * wt, 3)}%")
    q.ok("K2", wh < mp.mpf("0.08"), f"where: all {len(pred)} within {mp.nstr(wh, 2)} in height")
    labels = [a for a, _, _ in F]
    q.ok("K5", labels == [j + 1 for j in pred], f"stored labels {labels} are the predicted twos {[j + 1 for j in pred]} (lower zero of each two)")
    mid = [min(range(len(gap)), key=lambda k: abs((G[k] + G[k + 1]) / 2 - mp.mpf(h))) + 1 for _, h, _ in F]
    q.ok("K6", mid != labels, f"control - nearest heat-time-0 midpoint labels {mid} differ from the stored labels {labels}: the zeros move before they meet")
    is_closing = lambda j: 0 < closing(G, V, j)[1] < 1
    rej = [j + 1 for j in range(lo, hi) if j not in pred and is_closing(j)]
    q.ok("K3", rej == [17, 20], f"closing twos rejected by the rule at tau = 0: {rej} (followed in group rebuild, B4: zero 20 leaves with 19, and 17,18 folds only later, at the heat time that group prints, after the twos on both sides of it have left -- the rule read along the flow)")
    cl = [j for j in range(len(gap)) if is_closing(j)]
    over = [(cl[i] + 1, cl[i] + 2) for i in range(len(cl) - 1) if cl[i] + 1 == cl[i + 1]]
    q.ok("K4", len(over) > 0, f"control - 'closing' alone puts a zero in two twos at once ({len(over)} adjacent closing pairs, first {over[:3]}); the horizon rule does not (K4b)")
    # K4b.  Domain: two strict local minima of a sequence without ties are never adjacent, and the measured gaps have no
    # ties.  Edge: plant a tie at a strict minimum k: the strict rule must lose both twos, the non-strict rule must
    # return two adjacent twos sharing a zero.
    h0 = horizon_twos(gap); mind = min(abs(gap[j + 1] - gap[j]) for j in range(len(gap) - 1))
    kk = h0[3]; gt = gap[:]; gt[kk + 1] = gt[kk]
    hs, hn = horizon_twos(gt), horizon_twos(gt, strict=False)
    q.ok("K4b", not any(a + 1 == b for a, b in zip(h0, h0[1:])) and mind > 0 and kk not in hs and kk + 1 not in hs and kk in hn and kk + 1 in hn,
         f"domain: the {len(h0)} horizon twos among {len(gap)} gaps never share a zero, and no two neighbouring gaps tie (least difference {mp.nstr(mind, 3)}); "
         f"edge: with a tie planted at two {kk + 1},{kk + 2} the strict rule drops both twos and the non-strict rule returns the adjacent twos {kk + 1} and {kk + 2}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: universal

def group_universal():
    """One picture for every height.  Measure position in laps (theta = vartheta / pi, mean spacing 1) and heat time in
    units of the local rate, sigma = tau (pi rho)^2.  Then the row law has no height in it: a two of normalised gap
    delta folds at sigma* = ln cos(pi delta / 2).  (1) All stored folds against that one curve.  (2) The fraction of
    zeros still real in a window, as one function S(sigma) built from the gaps of the twos that are the horizon of both
    their zeros, against the nine counted windows.  Uses stored results only."""
    mp.mp.dps = 25
    q = Lines()
    G = [mp.mpf(z["gamma"]) for z in plane("zeros")]; N = len(G)
    th = [mp.siegeltheta(g) / mp.pi for g in G]
    delta = [th[j + 1] - th[j] for j in range(N - 1)]
    kap = lambda j: (mp.pi * density(G[j] + G[j + 1])) ** 2          # (pi rho)^2 at the two's centre, x = gamma_j + gamma_{j+1}
    folds = {a: mp.mpf(p[1]) for a, p in first_folds().items()}
    folds.update({int(a): mp.mpf(t) for a, h, t in later_folds()})   # labels checked by group horizon, K5
    print(" zeros   height   tau*        delta     sigma* = tau* (pi rho)^2    ln cos(pi delta/2)    ratio")
    worst = 0; rows = []
    for a in sorted(folds, key=lambda a: delta[a - 1]):
        j = a - 1; sig = folds[a] * kap(j); law = mp.log(mp.cos(mp.pi * delta[j] / 2)); worst = max(worst, abs(sig / law - 1)); rows.append((delta[j], sig))
        print(f"  {a:2d},{a + 1:<2d}  {mp.nstr((G[j] + G[j + 1]) / 2, 4):6s}  {mp.nstr(folds[a], 6):10s}  {mp.nstr(delta[j], 4):8s}  {mp.nstr(sig, 5):24s}  {mp.nstr(law, 5):18s}  {mp.nstr(sig / law, 4)}")
    q.ok("U1", worst < mp.mpf("0.05"), f"{len(folds)} folds, heights {mp.nstr(min((G[a - 1] + G[a]) / 2 for a in folds), 2)} to {mp.nstr(max((G[a - 1] + G[a]) / 2 for a in folds), 2)}, heat times spread over a factor of {mp.nstr(max(abs(v) for v in folds.values()) / min(abs(v) for v in folds.values()), 2)}, fall on the one curve sigma* = ln cos(pi delta/2) within {mp.nstr(100 * worst, 3)}%")
    raw = [(delta[a - 1], folds[a]) for a in folds]
    inv = lambda L: sum(1 for p in range(len(L)) for r in range(p + 1, len(L)) if (L[p][0] - L[r][0]) * (L[p][1] - L[r][1]) > 0)   # a larger gap should fold later (more negative)
    n_raw, n_res = inv(raw), inv(rows)
    q.ok("U2", n_raw >= 8 and n_res <= 2, f"control - of {len(raw) * (len(raw) - 1) // 2} pairs of folds, {n_raw} are out of order in raw heat time against the gap and {n_res} in rescaled time")
    hz = horizon_twos(delta, ends=True)
    sig_star = sorted(mp.log(mp.cos(mp.pi * delta[j] / 2)) for j in hz if delta[j] < 1)
    S = lambda sig: 1 - 2 * mp.mpf(sum(1 for s in sig_star if s > sig)) / N
    print(f"   horizon twos among {N} zeros: {len(hz)}; zeros in an arch: {2 * len(hz)} ({mp.nstr(100 * mp.mpf(2 * len(hz)) / N, 3)}%), on a line: {N - 2 * len(hz)}")
    print("   S(sigma), the fraction of zeros still on the axis:", ", ".join(f"S({s}) = {mp.nstr(S(mp.mpf(s)), 3)}" for s in ("-0.2", "-0.4", "-0.6", "-0.8", "-1.0", "-1.5", "-3")))
    sv = plane("survivors")
    WIN = [((lo, hi), sum(1 for g in G if lo < g <= hi)) for lo, hi in sv["windows"]]
    q.ok("U0", [n0 for _, n0 in WIN] == sv["tau0"], f"the windows hold {[n0 for _, n0 in WIN]} zeros at tau = 0, as the stored count says")
    print(" window      tau     sigma      counted fraction    S(sigma)")
    err = []
    for t, meas in sv["counts"].items():
        for ((lo, hi), n0), mcount in zip(WIN, meas):
            sig = mp.mpf(t) * (mp.pi * density(mp.mpf(lo + hi))) ** 2
            err.append(abs(mp.mpf(mcount) / n0 - S(sig)))
            print(f"  {lo:3d}-{hi:<3d}   {t:5s}   {mp.nstr(sig, 4):8s}   {mp.nstr(mp.mpf(mcount) / n0, 3):16s}    {mp.nstr(S(sig), 3)}")
    sizes = [n0 for _, n0 in WIN]
    q.ok("U3", sum(err) / len(err) < mp.mpf("0.09"), f"{len(err)} window counts against the one function S(sigma): mean miss {mp.nstr(sum(err) / len(err), 3)} in fraction (windows hold {min(sizes)} to {max(sizes)} zeros, so one zero is {mp.nstr(mp.mpf(1) / max(sizes), 1)} to {mp.nstr(mp.mpf(1) / min(sizes), 1)})")
    return q.res


# ----------------------------------------------------------------------------------------------- group: times

def group_times():
    """Meeting time of every closing two, from tau = 0 data alone (double precision).  With the rest held at its
    tau = 0 value, dg/dtau = 2 - 4 g R integrates to g(tau) = (1 / 2R)(1 - (1 - e) exp(-4 R tau)), so a two with e < 1
    meets at tau* = ln(1 - e) / (4 R) = (g / 2e) ln(1 - e), and a two with e >= 1 does not meet.  e is read from the
    source at the two zeros (the stored velocities): e = 1 - (Delta / 4)(v_b - v_a).  M2 is the twin that fails: the
    free law tau* = -g / 2, with no rest."""
    q = Lines()
    Z = plane("zeros"); G = [float(z["gamma"]) for z in Z]; V = [float(z["v"]) for z in Z]
    n = len(G)
    tw = []
    for a in range(n - 1):
        g, e = closing(G, V, a)
        tw.append((a + 1, g, e, meeting_time(g, e, math.log) if 0 < e < 1 else None))
    expected = 79
    q.ok("M0", n == expected, f"{n} stored zeros, the highest at gamma = {G[-1]:.1f} ({expected} expected)")
    labels = sorted(int(a) for a in plane("folds"))
    gaps0 = [G[j + 1] - G[j] for j in range(n - 1)]
    rule = [j + 1 for j in horizon_twos(gaps0, 1, HORIZON_SPAN)]
    q.ok("M0b", labels == rule and set(FIRST) | set(LATER) == set(labels),
         f"each stored fold is kept under the label of its two, and the labels {labels} are exactly the horizon twos among the first {HORIZON_SPAN} zeros")
    moved = sorted(a + 1 if a == FIRST[1] else a for a in labels)
    q.ok("M0c", moved != rule, f"failing twin - with one label moved by one ({FIRST[1]} to {FIRST[1] + 1}) the labels are no longer the horizon twos")
    FOLDS = {k: float(p[1]) for k, p in first_folds().items()}
    MEAS = {k: FOLDS[k] for k in (9, 4, 7)}
    for k, m in MEAS.items():
        p = tw[k - 1][3]
        print(f"   zeros {k},{k + 1}: e = {tw[k - 1][2]:.4f}  predicted tau* = {p:.4f}  measured {m:.4f}  ratio {p / m:.4f}")
    m1 = max(abs(tw[k - 1][3] / m - 1) for k, m in MEAS.items())
    q.ok("M1", m1 < 0.0075, f"{len(MEAS)} stored meetings predicted from heat-time-0 data within {100 * m1:.2f}% (allowed 0.75%)")
    q.ok("M2", any(abs((-tw[k - 1][1] / 2) / m - 1) > 0.1 for k, m in MEAS.items()), "control - without the rest (tau* = -g/2) the prediction is off by more than 10%: " + ", ".join(f"{-tw[k - 1][1] / 2:.3f}" for k in MEAS))
    cl = [(k, e, ts) for k, g, e, ts in tw if ts is not None]
    print(f"   closing twos: {len(cl)} of {n - 1}; any zero in two closing twos: {any(cl[i][0] + 1 == cl[i + 1][0] for i in range(len(cl) - 1))}")
    print("   first closing twos (start, e, tau*):", [(k, round(e, 3), round(ts, 3)) for k, e, ts in cl[:9]])
    print(f"   zeros 13,14: e = {tw[12][2]:.4f}, predicted tau* = {tw[12][3]:.4f}")
    # survivors by window: a zero is gone once the closing two it belongs to has met (tau* > tau)
    sv = plane("survivors")
    WIN = [tuple(w) for w in sv["windows"]]
    tot = cells = 0
    for t, meas in sv["counts"].items():
        tau = float(t); gone = set()
        for k, e, ts in cl:
            if ts > tau:
                gone.update((k - 1, k))
        pred = [sum(1 for i in range(n) if lo < G[i] <= hi and i not in gone) for lo, hi in WIN]
        tot += sum(abs(p - m) for p, m in zip(pred, meas)); cells += len(meas)
        print(f"   tau = {tau}: predicted survivors {pred}  counted {meas}")
    allowed = 3
    q.ok("M3", tot <= allowed, f"survivor counts in {cells} cells predicted from heat-time-0 data with total absolute miss {tot} (allowed {allowed}; zeros drifting across window edges not modelled)")
    singles = [i + 1 for i in range(n) if not any(k in (i, i + 1) for k, e, ts in cl)]
    print("   zeros in no closing two (first twenty):", singles[:20])
    return q.res


# ----------------------------------------------------------------------------------------------- group: ledger

def group_ledger():
    """The lap ledger: no gap is a fact about one two.  theta_j = vartheta(gamma_j) / pi = (j - 1) + r_j; gap
    delta_j = 1 + r_{j+1} - r_j; drop d_j = r_j - r_{j+1}.  The drops of the folding twos are paid by the widenings of
    everything else: sum d_j = r_1 - r_N; with u_j = sin(pi d_j / 2), sigma*_j = ln u_j.  That sum telescopes for any
    sequence; what has scope is its reading as the zero count, which needs the index j to be the count N(t).  Domain: the index is checked against an independent
    count at every midpoint, and the total against arg zeta.  Edge: a skipped or doubled zero must shift the tally by
    exactly one lap, and the band (L4) must break.  The arg-zeta route is r_j = -S(gamma_j + 0), S(t) = arg zeta(1/2 + it)
    / pi in its principal value, which is valid while |S| < 1; that holds below t = 280, and every stored zero lies
    below 200.
    L0: the index is the count, by an independent route (the number of zeros below every midpoint, below the first
    zero and at the top).  L5, control: the same gaps, each unchanged, in another order: the band is a fact about the
    arrangement, not about any one gap."""
    mp.mp.dps = 25
    q = Lines()
    G = [mp.mpf(z["gamma"]) for z in plane("zeros")]; N = len(G)
    residuals = lap_residuals
    r = residuals(G)
    d = [r[j] - r[j + 1] for j in range(N - 1)]; dl = [1 - x for x in d]
    cnt = [mp.nzeros((G[j] + G[j + 1]) / 2) for j in range(N - 1)]
    bad = [j + 1 for j in range(N - 1) if cnt[j] != j + 1]
    q.ok("L0", not bad and mp.nzeros(G[0] / 2) == 0 and mp.nzeros(G[-1] + mp.mpf("0.01")) == N,
         f"the ledger index is the zero count: N(t) (mpmath nzeros, an independent route) = j at all {N - 1} midpoints, 0 below gamma_1, {N} just above gamma_{N} (mismatches {bad})")
    hor = horizon_twos(dl, ends=True); rest = [j for j in range(N - 1) if j not in hor]
    sh, sr = sum(d[j] for j in hor), sum(d[j] for j in rest)
    print(f" N = {N}; residuals r lie in [{mp.nstr(min(r), 4)}, {mp.nstr(max(r), 4)}]; r_1 = {mp.nstr(r[0], 5)}, r_N = {mp.nstr(r[-1], 5)}")
    print(f"   ledger: {len(hor)} horizon twos drop {mp.nstr(sh, 5)} laps in all, the other {len(rest)} gaps give back {mp.nstr(sr, 5)}; the sum {mp.nstr(sh + sr, 5)}")
    Sz = S_above(G[-1]) - S_above(G[0]); tally = sh + sr
    cut = 40                                                       # the zero skipped, then doubled, at the edge
    Gs = G[:cut - 1] + G[cut:]; rs = residuals(Gs); tally_skip = rs[0] - rs[-1]
    Gd = G[:cut] + [G[cut - 1]] + G[cut:]; rd = residuals(Gd); tally_dbl = rd[0] - rd[-1]
    dev = max(abs(r[j] + S_above(G[j])) for j in range(N))        # two routes to the residual, zero by zero
    q.ok("L1", dev < mp.mpf("1e-7") and abs(tally - Sz) < mp.mpf("1e-7") and abs((tally_skip - Sz) + 1) < mp.mpf("1e-7") and abs((tally_dbl - Sz) - 1) < mp.mpf("1e-7"),
         f"domain: r_j from theta and the index = -S(gamma_j + 0) from arg zeta at all {N} zeros (largest difference {mp.nstr(dev, 3)}), and the ledger total r_1 - r_N = {mp.nstr(tally, 8)} is returned by arg zeta, S(gamma_N+0) - S(gamma_1+0) = {mp.nstr(Sz, 8)}; "
         f"edge: with zero {cut} skipped the tally is off by {mp.nstr(tally_skip - Sz, 8)} lap, with zero {cut} doubled by {mp.nstr(tally_dbl - Sz, 8)} (predicted -1, +1: the last index moves by one lap)")
    q.ok("L2", min(d[j] for j in hor) > 0, f"every horizon two has a positive drop (least {mp.nstr(min(d[j] for j in hor), 4)}, greatest {mp.nstr(max(d[j] for j in hor), 4)}); mean {mp.nstr(sh / len(hor), 4)} against {mp.nstr(sr / len(rest), 4)} for the rest")
    inner = [j for j in hor if 0 < j < N - 2]
    fl = [(d[j], -(d[j - 1] + d[j + 1]) / 2) for j in inner]
    c = sum(a * b for a, b in fl) / mp.sqrt(sum(a * a for a, _ in fl) * sum(b * b for _, b in fl))
    q.ok("L3", c > 0.8, f"a two's drop against the mean widening of its two flanks, {len(inner)} twos: cosine {mp.nstr(c, 4)}; mean ratio flank/drop {mp.nstr(sum(b / a for a, b in fl) / len(fl), 4)}")
    w = max(r) - min(r); w2 = max(rs) - min(rs)
    bad2 = sum(1 for j in range(len(Gs) - 1) if mp.nzeros((Gs[j] + Gs[j + 1]) / 2) != j + 1)
    q.ok("L4", w < 1 and w2 > 1 and bad2 > 0, f"domain: all {N} residuals lie in a band of width {mp.nstr(w, 4)} < 1 (measured); "
         f"edge: with zero {cut} skipped the band is {mp.nstr(w2, 4)} laps and the count disagrees with the index at {bad2} midpoints")
    print(f"[RECORD] L4b: largest drop across one gap {mp.nstr(max(d), 4)} (zeros {d.index(max(d)) + 1},{d.index(max(d)) + 2}) -- not a check: a drop is a difference of two residuals, so it is below the band width for any sequence")

    def band(order):                    # the same gaps, each unchanged, in another order
        x = [r[0]]
        for j in order:
            x.append(x[-1] - d[j])
        return max(x) - min(x)
    ws, wa = band(sorted(range(N - 1), key=lambda j: dl[j])), band(hor + rest)
    q.ok("L5", ws > 1 and wa > 1, f"control - the same gaps sorted by size give a band of {mp.nstr(ws, 4)} laps; folding twos first, then the rest, {mp.nstr(wa, 4)} laps; in their own order {mp.nstr(w, 4)}: the band is a fact about the arrangement, not about any gap")
    return q.res


# ----------------------------------------------------------------------------------------------- group: mirror

def group_mirror():
    """Reversal of heat time about a fold.  A two is one curve in the time t with t^2 = 2 (tau - tau*): its two zeros are
    x(+t) and x(-t); below the fold t is imaginary and the same curve gives the conjugate pair.  The even readings
    (centre, g) pass through the fold analytically; the odd one (which zero, which side) is what the reversal exchanges.
    The row law on both sides gives the mirror law
        cos(pi rho s(tau* + D)) cosh(pi rho eps(tau* - D)) = 1,   that is,   pi rho s = arctan(sinh(pi rho eps)).
    The circular angle on the axis is the arctangent of the hyperbolic sine of the angle off it.  Tested on zeros 9, 10:
    the centre is smooth through the fold and g has slope 2 on both sides."""
    mp.mp.dps = 150
    q = Lines()

    def newton(tau, x):
        for _ in range(80):
            f0, f1 = jets(tau, x, order=1); dx = f0 / f1; x -= dx
            if abs(dx) < mp.mpf(10) ** -40:
                return x
        return None
    two = 9
    gs, ts = (mp.mpf(v) for v in first_folds()[two]); xs = 2 * gs
    step = mp.mpf(1) / 16; N = 29
    d0 = mp.sqrt(2 * step)
    xa, xb = mp.mpf(xs - d0), mp.mpf(xs + d0); z = mp.mpc(xs, d0)
    up, dn = [], []
    for k in range(1, N + 1):
        xa, xb = mp.re(newton(ts + k * step, xa)), mp.re(newton(ts + k * step, xb))
        z = newton(ts - k * step, z)
        if mp.im(z) < 0:
            z = mp.conj(z)
        up.append(((xb - xa) / 2, (xa + xb) / 2)); dn.append((mp.im(z), mp.re(z)))
    print(" D       s at tau*+D   eps at tau*-D   pi rho s    arctan(sinh(pi rho eps))   ratio    eps/s (local form says 1)")
    worst = 0; loc = 0
    for k in (2, 6, 10, 14, 18, 22, 26, N):
        s_, ca = up[k - 1]; e_, cb = dn[k - 1]
        lhs = mp.pi * density(ca) * s_; rhs = mp.atan(mp.sinh(mp.pi * density(cb) * e_))
        worst = max(worst, abs(lhs / rhs - 1)); loc = max(loc, abs(e_ / s_ - 1))
        print(f" {mp.nstr(k * step, 4):6s}  {mp.nstr(s_, 6):11s}  {mp.nstr(e_, 6):13s}  {mp.nstr(lhs, 6):10s}  {mp.nstr(rhs, 6):24s}  {mp.nstr(lhs / rhs, 5):7s}  {mp.nstr(e_ / s_, 5)}")
    q.ok("T1", worst < mp.mpf("0.04"), f"mirror law across the fold of zeros {two}, {two + 1}, out to D = {mp.nstr(N * step, 4)} (the whole way up to tau = 0): largest miss {mp.nstr(100 * worst, 3)}%")
    q.ok("T2", loc > mp.mpf("0.15"), f"control - the local form (eps = s, the parabola alone) is off by {mp.nstr(100 * loc, 3)}% at the far end")
    jump = abs((up[0][1] - dn[0][1]) - 2 * (up[1][1] - up[0][1]))
    q.ok("T3", jump < mp.mpf("2e-3"), f"the centre passes through the fold without a kink: step across the fold {mp.nstr(up[0][1] - dn[0][1], 6)} against twice the step beside it {mp.nstr(2 * (up[1][1] - up[0][1]), 6)}")
    q.ok("T4", abs(up[0][0] ** 2 / (2 * step) - 1) < mp.mpf("0.05") and abs(dn[0][0] ** 2 / (2 * step) - 1) < mp.mpf("0.05"), f"g = +2D just above and -2D just below: s^2/2D = {mp.nstr(up[0][0] ** 2 / (2 * step), 5)}, eps^2/2D = {mp.nstr(dn[0][0] ** 2 / (2 * step), 5)}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: balance

def group_balance():
    """One number for each neighbouring two zeros, against all the rest.  x_j = 2 gamma_j, g = ((x_b - x_a) / 2)^2,
    R = sum over every other zero k (both signs) of 1 / ((x_a - x_k)(x_b - x_k)).  From dx_j/dtau = 2 sum 1/(x_j - x_k):
    dg/dtau = 2 - 4 g R exactly; put e = 2 g R.  e = 1: the two stand in balance with the rest (an evenly spaced row has
    e = 1 at every spacing); e < 1: toward smaller heat time they close; e > 1: they open.
    The sum over all zeros of 1/x^2 is -(1/8) Xi''(0)/Xi(0) (Hadamard product, computed from xi).  The zeros at tau = -1
    and the slope of g for zeros 9, 10 near tau = -1.5 are computed here by continuation of the real zeros of F_tau
    (trapezoid rule on the theta integral).
    E2: one instant, two routes; then the two instants.  The list of thirty zeros with its leading-order tail gives
    0.04983 at tau = 0; its omitted tail, 1.4%, is by chance the size of the rest's fall between tau = 0 and tau = -1.5,
    so that list value set against the rest at tau = -1.5 would agree by chance.  E2 compares two routes at one
    instant instead.  E4, the twin that must fail: e computed from
    the gap alone, with R replaced by its mean, does not sort the twos."""
    mp.mp.dps = 30
    q = Lines()
    listed = 30
    Z = plane("zeros")[:listed]
    G = [mp.mpf(z["gamma"]) for z in Z]; V = [mp.mpf(z["v"]) for z in Z]; X = [2 * g for g in G]
    MEET = {k: float(p[1]) for k, p in first_folds().items()}
    xi_line = lambda t: xi(mp.mpf(1) / 2 + 1j * t).real
    P1 = -mp.diff(xi_line, 0, 2) / xi_line(0) / 8              # sum over all positive zeros of 1/x^2 = (1/4) sum 1/gamma^2
    tail = P1 - mp.fsum(1 / x ** 2 for x in X)       # zeros above those listed, to leading order 1/x_k^2 each side
    print(f"   sum over all zeros of 1/x^2 from Xi''(0)/Xi(0): {mp.nstr(P1, 11)}; beyond the {listed} listed: {mp.nstr(tail, 6)}")
    d = mp.mpf("0.7"); row = [d * k for k in range(-4000, 4001)]
    Rrow = mp.fsum(1 / ((0 - xk) * (d - xk)) for xk in row if xk not in (0, d))
    q.ok("E1", abs(2 * (d / 2) ** 2 * Rrow - 1) < mp.mpf("1e-3"), f"evenly spaced row ({len(row)} points; the only error is the row's truncation): e = {mp.nstr(2 * (d / 2) ** 2 * Rrow, 8)}")

    def e_list(a):                                   # exact in its listed terms; the tail enters to leading order
        xa, xb = X[a], X[a + 1]; g = ((xb - xa) / 2) ** 2
        R = mp.fsum(1 / ((xa - xk) * (xb - xk)) for k, xk in enumerate(X) if k not in (a, a + 1))
        R += mp.fsum(1 / ((xa + xk) * (xb + xk)) for xk in X) + 2 * tail
        return g, R, 2 * g * R
    # the same number from the source at the two zeros, with no list of the others: the exact value (shared rule `closing`)
    e_src = lambda a, sign=1: 1 - (X[a + 1] - X[a]) / 4 * sign * (V[a + 1] - V[a])
    assert all(e_src(a) == closing(G, V, a)[1] for a in range(listed - 1))
    shown, near = 14, 12
    print(f" zeros   gap in gamma   g        R (source)   e (source)   e (list of {listed} + tail)   dg/dtau = 2(1 - e)")
    E = {}
    for a in range(shown):
        g, R, e = e_list(a); E[a + 1] = e_src(a)
        print(f" {a + 1:2d},{a + 2:<2d}   {mp.nstr(G[a + 1] - G[a], 5):10s}   {mp.nstr(g, 5):7s}  {mp.nstr(E[a + 1] / (2 * g), 5):11s}  {mp.nstr(E[a + 1], 5):11s}  {mp.nstr(e, 5):22s}  {mp.nstr(2 - 2 * E[a + 1], 5)}")
    d_near = max(abs(e_list(a)[2] - e_src(a)) for a in range(near)); d_shown = max(abs(e_list(a)[2] - e_src(a)) for a in range(shown))
    rev = max(abs(e_list(a)[2] - e_src(a, -1)) for a in range(near))
    q.ok("E0", d_near < mp.mpf("0.03") and rev > 3, f"source form against list form: the first {near} agree to within the list's omitted tail (largest difference {mp.nstr(d_near, 2)}; "
         f"{mp.nstr(d_shown, 2)} through the first {shown}); with the sign reversed the two forms differ by up to {mp.nstr(rev, 2)}")
    # the real zeros of F_tau, followed from tau = 0 (the heat flow itself, not the zero-set ODE)
    mp.mp.dps = 50
    # Trapezoid rule in u on [0, 1.3] (the kernel is even, analytic in |Im u| < pi/8 and below 1e-240 at 1.3).  On that
    # strip cos(x u) grows as exp(pi x / 8) against F of size exp(-pi x / 8), so the rule's relative error is
    # exp((pi/8)(2x - 2 pi/du)): with du = 1/170 that is 1e-117 at x = 200.
    du = mp.mpf(1) / 170
    TR = [(k * du, (du / 2 if k == 0 else du) * sum(theta_cell(n, k * du) for n in range(1, 12))) for k in range(222)]

    def F(tau, x, dd=0):
        if dd == 0:
            return 2 * mp.fsum(a * mp.e ** (tau * u * u) * mp.cos(x * u) for u, a in TR)
        if dd == 2:
            return -2 * mp.fsum(a * mp.e ** (tau * u * u) * u * u * mp.cos(x * u) for u, a in TR)
        return -2 * mp.fsum(a * mp.e ** (tau * u * u) * u * mp.sin(x * u) for u, a in TR)

    def newton(tau, x):
        for _ in range(40):
            dx = F(tau, x) / F(tau, x, 1); x -= dx
            if abs(dx) < mp.mpf(10) ** -25:
                return x
        raise SystemExit("Newton did not converge")
    z = X[:near]
    for st in (1, 2):
        z = [newton(-mp.mpf(st) / 2, x0) for x0 in z]
    Gm1 = [v / 2 for v in z]
    if any(Gm1[i + 1] <= Gm1[i] for i in range(near - 1)):
        raise SystemExit("continuation lost the order of the zeros")
    pr = [newton(mp.mpf("-1.25"), x0) for x0 in z[8:10]]
    gs = {}; qs = {}
    for tt in ("-1.45", "-1.5", "-1.55"):
        w = [newton(mp.mpf(tt), x0) for x0 in pr]; gs[tt] = ((w[1] - w[0]) / 2) ** 2; qs[tt] = w; pr = w
    # the rest of zeros 9, 10 at tau = -1.5 by two routes at ONE instant: the slope of g, and the source at the two zeros
    va, vb = (F(mp.mpf("-1.5"), x0, 2) / F(mp.mpf("-1.5"), x0, 1) for x0 in qs["-1.5"])
    mp.mp.dps = 30
    slope = (gs["-1.55"] - gs["-1.45"]) / mp.mpf("-0.1"); g15 = gs["-1.5"]
    Rmeas = (2 - slope) / (4 * g15)
    Rsrc15 = (1 - (qs["-1.5"][1] - qs["-1.5"][0]) / 4 * (vb - va)) / (2 * g15)
    g9 = ((X[9] - X[8]) / 2) ** 2; R9 = E[9] / (2 * g9); R9_list = e_list(8)[1]
    q.ok("E2", abs(Rmeas / Rsrc15 - 1) < mp.mpf("0.002") and Rsrc15 < R9 and abs(R9_list / R9 - 1) < mp.mpf("0.02"),
         f"R for zeros 9, 10 at tau = -1.5: from the slope of g (dg/dtau = {mp.nstr(slope, 5)} at g = {mp.nstr(g15, 4)}) {mp.nstr(Rmeas, 5)}, from the source at "
         f"the two zeros there {mp.nstr(Rsrc15, 5)} ({mp.nstr(100 * abs(Rmeas / Rsrc15 - 1), 2)}% apart: one instant, two routes); at tau = 0 the source gives {mp.nstr(R9, 5)} "
         f"(the list of {listed} with its leading-order tail, {mp.nstr(R9_list, 5)}): the rest has fallen by {mp.nstr(100 * (1 - Rsrc15 / R9), 3)}% between the two instants")
    agree = []
    for a in range(near - 1):
        opened = (Gm1[a + 1] - Gm1[a]) > (G[a + 1] - G[a])
        agree.append(opened == (E[a + 1] > 1))
        print(f"   zeros {a + 1},{a + 2}: e = {mp.nstr(E[a + 1], 4):7s} gap {mp.nstr(G[a + 1] - G[a], 5)} -> {mp.nstr(Gm1[a + 1] - Gm1[a], 5)}  {'opened' if opened else 'closed'}")
    q.ok("E3", all(agree), f"sign of e - 1 against the flow: in {sum(agree)} of {len(agree)} neighbouring twos among the first {len(agree) + 1} zeros (up to gamma = {mp.nstr(G[len(agree)], 3)}) the gap opened toward tau = -1 when e > 1 and closed when e < 1")
    gq = lambda a: ((X[a + 1] - X[a]) / 2) ** 2
    Rm = mp.fsum(E[a + 1] / (2 * gq(a)) for a in range(near - 1)) / (near - 1)
    bad = [((Gm1[a + 1] - Gm1[a]) > (G[a + 1] - G[a])) == (2 * gq(a) * Rm > 1) for a in range(near - 1)]
    q.ok("E4", not all(bad), f"control - with the rest replaced by its average the rule fails in {bad.count(False)} of {len(bad)}")
    low = sorted(k for k in E if E[k] < 1)
    print(f"   e below 1 among the first {shown}:", low, " stored folds: " + ", ".join(f"{k},{k + 1} at tau* = {MEET[k]:.3f}" for k in sorted(MEET)))
    q.ok("E5", set(MEET) <= set(low), f"every stored fold among the first {shown} twos has e < 1 at tau = 0: {sorted(MEET)} within {low}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: point

def group_point():
    """One point instead of two zeros and a rest.  At an extremum x_e of F in x (F_x = 0) put G = -2F/F_xx, the squared
    half-gap of the osculating parabola (G = 0 is a meeting).  Along F_x = 0, with F_tau = -F_xx:
        dG/dtau = 2 + G Q,   Q = (F_xx F_xxxx - F_xxx^2) / F_xx^2 = (log|F_xx|)_xx.
    So e_pt = -G Q / 2 plays the part of e, read from the jet of F at one point, and the frozen law gives the same
    meeting-time formula.  Angle forms beside the ratio forms: theta = arctan(C/S) for the one-sided transform
    Z = C + iS (S > 0), and the phase psi = arg(F + iF_x), d psi = -L dx / (F^2 + F_x^2), L = F_x^2 - F F_xx; L < 0 only
    in a tongue below a fold.  P6 and P7 read the angle forms on the axis at tau = 0 and at tau = -1.5.  P6's second
    route uses the stored zeros with the smooth tail; its samples between zeros are the measurement beside the identity, and P7
    is its edge: at tau = -1.5 a pair has left the axis and the phase reverses in a tongue."""
    mp.mp.dps = 150
    q = Lines()
    ZS_all = plane("zeros")
    G0 = [mp.mpf(z["gamma"]) for z in ZS_all[:14]]
    FOLDS = {a: mp.mpf(p[1]) for a, p in first_folds().items()}
    tau = mp.mpf(0)
    print(" between   x_e/2      G          g (two zeros)   e_pt     tau* from one point   fold found    S at x_e")
    rows = []; XE = {}
    for a in range(len(G0) - 1):
        lo, hi = 2 * G0[a], 2 * G0[a + 1]              # F_x changes sign between two consecutive zeros: bisect, no free start
        flo = jets(tau, lo, 1)[1]
        for _ in range(110):
            mid = (lo + hi) / 2; fm = jets(tau, mid, 1)[1]
            if (fm > 0) == (flo > 0):
                lo, flo = mid, fm
            else:
                hi = mid
        x = (lo + hi) / 2; XE[a + 1] = x
        f, sn = jets(tau, x, 4, partner=True)
        Gv = -2 * f[0] / f[2]; Q = (f[2] * f[4] - f[3] ** 2) / f[2] ** 2; e = -Gv * Q / 2
        ts = meeting_time(Gv, e, mp.log) if 0 < e < 1 else None
        g = (G0[a + 1] - G0[a]) ** 2
        rows.append((a + 1, Gv, g, e, ts, sn))
        print(f"  {a + 1:2d},{a + 2:<2d}   {mp.nstr(x / 2, 7):9s}  {mp.nstr(Gv, 6):9s}  {mp.nstr(g, 6):13s}  {mp.nstr(e, 5):7s}  {mp.nstr(ts, 7) if ts is not None else 'none':20s}  {mp.nstr(FOLDS[a + 1], 7) if a + 1 in FOLDS else '-':12s}  {mp.nstr(sn, 4)}", flush=True)
    low = sorted(rows, key=lambda r: r[3])[:len(FOLDS)]
    q.ok("P1", {r[0] for r in low} == set(FOLDS), f"the {len(FOLDS)} smallest e_pt are the {len(FOLDS)} folds found in the plane: {[(r[0], float(mp.nstr(r[3], 4))) for r in low]}; other extrema with e_pt < 1: {[(r[0], float(mp.nstr(r[3], 4))) for r in rows if r[4] is not None and r[0] not in FOLDS]}")
    # P2 checks the manuscript's own sentence, not a tolerance fitted to this run: section 5.5 prints the frozen one-point
    # meeting times below (folds of 13,14; 9,10; 4,5; 7,8; 2,3) and says they reach the folds "to 2-27%".
    PRINTED = {a: mp.mpf(v) for a, v in PRINTED_ONE_POINT.items()}
    PRINTED_RANGE = (2, 27)
    pred = {r[0]: r[4] for r in rows if r[0] in FOLDS}
    digits_ok = all(abs(pred[a] - PRINTED[a]) <= mp.mpf("0.0005") for a in PRINTED)
    miss = {a: abs(pred[a] / FOLDS[a] - 1) for a in PRINTED}
    range_ok = (int(mp.nint(100 * min(miss.values()))), int(mp.nint(100 * max(miss.values())))) == PRINTED_RANGE
    q.ok("P2", digits_ok and range_ok, "the manuscript's printed one-point times are reproduced to their printed digits (" +
         ", ".join(f"{mp.nstr(pred[a], 6)} for {mp.nstr(PRINTED[a], 4)}" for a in PRINTED) + f") and their misses against the folds run "
         f"{mp.nstr(100 * min(miss.values()), 3)}% to {mp.nstr(100 * max(miss.values()), 3)}%, the printed '{PRINTED_RANGE[0]}-{PRINTED_RANGE[1]}%'")
    # P2b: the same jet by a second route -- the Hadamard product of F_0(x) = Xi(x/2): log-derivatives at the extremum from
    # the stored zeros (+-x_k) and the Riemann-von Mangoldt tail beyond the last of them
    with mp.workdps(25):
        ZS = [2 * mp.mpf(z["gamma"]) for z in ZS_all]
        top = mp.mpf(200)
        assert ZS[-1] / 2 < top < ZS[-1] / 2 + 3          # the tail starts just above the highest stored zero

        Pn = lambda n, xx: log_derivative(n, xx, ZS, top)
        devh = []
        for r in rows:
            if r[0] not in FOLDS:
                continue
            Gh, eh = one_point_from_zeros(r[0], ZS, top)
            devh.append(max(abs(Gh / r[1] - 1), abs(eh / r[3] - 1)))
    q.ok("P2b", max(devh) < mp.mpf("1e-3"), f"second route: G and e_pt at the {len(devh)} fold extrema from the {len(ZS)} stored zeros (Hadamard) agree with the quadrature jet to {mp.nstr(max(devh), 3)} (relative; the stored zeros carry ten digits and the tail is smoothed)")
    q.ok("P3", all(r[5] > 0 for r in rows), "the sine partner S is positive at every extremum")

    def Gat(t, x0):                  # the law dG/dtau = 2 + GQ itself, by a finite difference in tau
        x = x0
        for _ in range(60):
            f = jets(t, x, 2); dx = f[1] / f[2]; x -= dx
            if abs(dx) < mp.mpf(10) ** -40:
                break
        f = jets(t, x, 4); return -2 * f[0] / f[2], (f[2] * f[4] - f[3] ** 2) / f[2] ** 2
    two = 9; h = mp.mpf("1e-6"); x0 = XE[two]
    Gp, _ = Gat(h, x0); Gm, _ = Gat(-h, x0); Gc, Qc = Gat(mp.mpf(0), x0)
    q.ok("P4", abs((Gp - Gm) / (2 * h) - (2 + Gc * Qc)) < mp.mpf("1e-8"), f"dG/dtau = 2 + GQ at the extremum between zeros {two}, {two + 1}: {mp.nstr((Gp - Gm) / (2 * h), 12)} = {mp.nstr(2 + Gc * Qc, 12)}")
    q.ok("P5", abs((Gp - Gm) / (2 * h) - 2) > mp.mpf("0.1"), "control - the slope there is not the free value 2")
    samples = range(400, 2500, 5); per = 40             # x = k / 20, gamma = k / 40
    for t in ("0", "-1.5"):
        Lmin = None; thmax = 0
        for k in samples:
            x = mp.mpf(k) / 20; f, sn = jets(mp.mpf(t), x, 2, partner=True)
            Lv = (f[1] ** 2 - f[0] * f[2]) / (f[0] ** 2 + f[1] ** 2)
            if Lmin is None or Lv < Lmin[0]:
                Lmin = (Lv, x / 2)
            thmax = max(thmax, abs(mp.atan(f[0] / (2 * sn))))
        span = f"{samples.start / per:g} < gamma < {samples.stop / per:g}"
        print(f"   tau = {t}: least value of -d psi/dx on {span} is {mp.nstr(Lmin[0], 5)} at gamma = {mp.nstr(Lmin[1], 6)}; largest |theta| = |arctan(C/S)| = {mp.nstr(thmax, 5)}")
        if t == "0":
            # P6.  Domain: the real-zero carrier, where N = F_x^2 - F F_xx = -F^2 (log F)'' and, by the Hadamard product,
            # -(log F)'' = sum_k [(x - x_k)^-2 + (x + x_k)^-2] > 0, a sum of positive terms.  Second route: the jet value
            # N / F^2 at points between zeros against that sum.  Edge: P7 -- at tau = -1.5 a pair has left the axis.
            with mp.workdps(25):
                between = (0, 3, 6, 9, 12)
                dev6 = []
                for xx in [G0[a] + G0[a + 1] for a in between]:
                    f6 = jets(mp.mpf(0), xx, 2)
                    dev6.append(abs((f6[1] ** 2 - f6[0] * f6[2]) / f6[0] ** 2 + Pn(2, xx)) / abs(Pn(2, xx)))
            q.ok("P6", Lmin[0] > 0 and max(dev6) < mp.mpf("2e-3"),
                 f"domain (zeros real): -(log F)'' = sum_k [(x-x_k)^-2 + (x+x_k)^-2] > 0 is an identity of the Hadamard product; the jet value N/F^2 agrees with that sum at {len(dev6)} "
                 f"points between zeros to {mp.nstr(max(dev6), 3)} (relative), and the phase advances at all {len(samples)} samples of {span} (least -d psi/dx {mp.nstr(Lmin[0], 4)}); "
                 "edge: P7 -- off the real-zero carrier (tau = -1.5) the phase reverses")
        else:
            fold13 = mp.mpf(first_folds()[13][0])
            q.ok("P7", Lmin[0] < 0 and abs(Lmin[1] - fold13) < 1, f"at tau = -1.5 the phase stalls and reverses in a tongue at the fold of zeros 13, 14 (least at gamma = {mp.nstr(Lmin[1], 4)}, the fold at {mp.nstr(fold13, 4)})")
    return q.res


# ----------------------------------------------------------------------------------------------- group: zipper

def group_zipper():
    """R = D - S on the heat axis: the frozen law is the static stage S, the true flow is D, and their difference
    composes by the zipper R_(u>>v) = R_v D_u + S_v R_u (the first stage's defect is carried through the second).
    For the slow two (zeros 2, 3) the one-stage frozen law misses by a few percent.  Restarting it from a later heat
    time, with e and R read again from the source at the two zeros, leaves only the defect of the remaining stage.
    Also printed: the rest R of this two along the way (it falls: neighbours that have left the axis count for less),
    and the reciprocity 2 g_inf R = 1 for the balanced gap g_inf = 1 / (2R).  Twin: composing stages while dropping the
    first stage's carried state (restarting at the later time with the tau = 0 values of g and e) does not improve.
    The zipper is tested on the state X = (g, R): S_s(g, R) = (1/(2R) + (g - 1/(2R)) e^(-4 R s), R); D_s = the
    tracked zeros.  D_(u>>v) X comes from a separate tracking run (step 1/2, no restart) and the right side from the
    staged run (step 1/4, state re-read at the restart): two routes.
    Scope: the zipper holds when both stages compose.  Its edge is a static stage that does not compose -- the frozen
    law restarted with R re-read from the true state -- where it must fail by a predicted amount.  Written out, the
    zipper is algebra once both stages compose, so what Z5 tests is the two composition facts: the true flow tracked
    in one run equals the staged run re-read at the restart (two independent tracking routes), and the frozen law with
    R carried is a semigroup.  The edge's predicted miss is S_v S_u X - S'_(u>>v) X, nonzero and computed apart.  The
    carried term linearised is S_v R_u ~ (dS_v/dX at S_u X) R_u; the remainder, second order in R_u, is recorded."""
    mp.mp.dps = 150
    q = Lines()

    def newton(tau, x):
        for _ in range(80):
            f0, f1 = jets(tau, x, 1); dx = f0 / f1; x -= dx
            if abs(dx) < mp.mpf(10) ** -40:
                return x
        return None

    def state(tau, xa, xb):
        va = jets(tau, xa, 2); vb = jets(tau, xb, 2)
        g, e = closing([xa / 2, xb / 2], [va[2] / va[1], vb[2] / vb[1]], 0)
        return g, e, e / (2 * g)
    two = 2
    FOLD = mp.mpf(first_folds()[two][1])
    Z = plane("zeros")
    XA0, XB0 = 2 * mp.mpf(Z[two - 1]["gamma"]), 2 * mp.mpf(Z[two]["gamma"])
    xa, xb = XA0, XB0
    rows = []
    print(" restart at   g          e          R          frozen tau* from there   miss against the fold   balanced gap^2 1/(2R)")
    for kk in range(0, 49):
        tau = -mp.mpf(kk) / 4
        xa, xb = newton(tau, xa), newton(tau, xb)
        if kk % 8 == 0 or kk == 46:
            g, e, R = state(tau, xa, xb)
            ts = tau + meeting_time(g, e, mp.log)
            rows.append((tau, g, e, R, ts))
            print(f"  {mp.nstr(tau, 4):8s}  {mp.nstr(g, 6):9s}  {mp.nstr(e, 6):9s}  {mp.nstr(R, 6):9s}  {mp.nstr(ts, 8):22s}  {mp.nstr(100 * (ts / FOLD - 1), 3):>8s} %              {mp.nstr(1 / (2 * R), 5)}", flush=True)
    miss = [abs(r[4] / FOLD - 1) for r in rows]
    q.ok("Z1", all(miss[i + 1] < miss[i] for i in range(len(miss) - 1)), "each later restart leaves a smaller defect: " + ", ".join(mp.nstr(100 * m_, 3) + "%" for m_ in miss))
    q.ok("Z2", miss[-1] < mp.mpf("1e-3"), f"restarting {mp.nstr(rows[-1][0] - FOLD, 2)} before the fold gives it to {mp.nstr(100 * miss[-1], 2)}%")
    q.ok("Z3", all(rows[i + 1][3] < rows[i][3] for i in range(len(rows) - 1)), f"the rest of this two falls all the way down ({mp.nstr(rows[0][3], 4)} -> {mp.nstr(rows[-1][3], 4)}; it does not rise): neighbours that have left the axis hold it open less, so it closes sooner than the static stage says")
    bad = abs((rows[2][0] + meeting_time(rows[0][1], rows[0][2], mp.log)) / FOLD - 1)
    q.ok("Z4", bad > miss[0], f"control - restarting the clock without re-reading the state is worse than not restarting ({mp.nstr(100 * bad, 3)}% against {mp.nstr(100 * miss[0], 3)}%)")
    # ---- Z5: the zipper identity on the state X = (g, R), stages u = v = -4 (tau: 0 -> -4 -> -8)
    S = lambda s, X: (1 / (2 * X[1]) + (X[0] - 1 / (2 * X[1])) * mp.e ** (-4 * X[1] * s), X[1])
    sub = lambda P, Q: (P[0] - Q[0], P[1] - Q[1])
    X0 = (rows[0][1], rows[0][3]); DuX = (rows[2][1], rows[2][3]); DvDuX = (rows[4][1], rows[4][3])
    ya, yb = XA0, XB0                                                # second route: one run, step 1/2, no restart
    for kk in range(1, 17):
        ya, yb = newton(-mp.mpf(kk) / 2, ya), newton(-mp.mpf(kk) / 2, yb)
    g8, e8, R8 = state(mp.mpf(-8), ya, yb); Duv = (g8, R8)
    u = v = mp.mpf(-4)
    LHS = sub(Duv, S(u + v, X0))                                     # R_(u>>v) X, one tracking run
    RvDu = sub(DvDuX, S(v, DuX))                                     # R_v (D_u X), staged run
    SvRu = sub(S(v, DuX), S(v, S(u, X0)))                            # S_v acting across the first stage's defect
    zres = max(abs(LHS[i] - (RvDu[i] + SvRu[i])) for i in range(2))
    # edge: restarted with R re-read from the true state at tau = -4: S'_(u>>v) X = S_v((S_u X)_g, R(D_u X))
    SuX = S(u, X0); Sp = S(v, (SuX[0], DuX[1]))
    pred = sub(S(v, SuX), Sp)
    mis = sub(Duv, Sp)[0] - (RvDu[0] + SvRu[0])
    q.ok("Z5", zres < mp.mpf(10) ** -30 * max(abs(LHS[0]), abs(LHS[1])) and abs(mis - pred[0]) < mp.mpf(10) ** -30 and abs(mis) > mp.mpf("1e-3"),
         f"domain: the true flow composes across the restart (one tracking run vs the staged run, two routes) and the frozen law with R carried is a semigroup, "
         f"so R_(u>>v) = R_v D_u + S_v R_u holds, to {mp.nstr(zres, 3)} "
         f"(left side g {mp.nstr(LHS[0], 8)}; carried term S_v R_u = {mp.nstr(SvRu[0], 6)}, {mp.nstr(100 * abs(SvRu[0] / LHS[0]), 3)}% of it); "
         f"edge: the frozen law restarted with R re-read does not compose and the zipper misses by {mp.nstr(mis, 6)} in g, the predicted {mp.nstr(pred[0], 6)}")
    Ru = sub(DuX, S(u, X0)); base = S(u, X0); eps = mp.mpf(10) ** -40
    Jg = [(S(v, (base[0] + eps, base[1]))[0] - S(v, base)[0]) / eps, (S(v, (base[0], base[1] + eps))[0] - S(v, base)[0]) / eps]
    lin = Jg[0] * Ru[0] + Jg[1] * Ru[1]
    print(f"[RECORD] Z6: linearised carry dS_v . R_u = {mp.nstr(lin, 6)} against S_v R_u = {mp.nstr(SvRu[0], 6)} in g (remainder {mp.nstr(abs(lin - SvRu[0]) / abs(SvRu[0]), 3)} relative, "
          f"R_u = ({mp.nstr(Ru[0], 4)}, {mp.nstr(Ru[1], 4)})) -- a measurement of the second-order remainder, not a check")
    return q.res

# ----------------------------------------------------------------------------------------------- group: envelope

def group_envelope():
    """Back on the zeros of xi: what the row law says about an off-axis pair at heat time 0.  A conjugate pair
    x_m +- i eps at tau = 0 is the far side of a fold at tau* = ln cosh(pi rho eps) / (pi rho)^2 > 0.  Local limit:
    tau* = eps^2 / 2, the free value; it is the classical bound "zeros within eps of the axis at time t0 give all real by
    t0 + eps^2 / 2".  With the rest, for large pi rho eps: tau* ~ eps / (pi rho) - ln 2 / (pi rho)^2.  The strip gives
    eps < 1, so a pair first possible above height gamma_0 can fold no later than
    E(gamma_0) = ln cosh(pi rho) / (pi rho)^2.
    Scope.  The closed forms hold for the row model (identical twos); on the actual zeros they hold to a measured
    percent (V5).  The envelope is a model value beside the published bound, not a bound (V3).  The formula is even in
    rho: below gamma = 2 pi, where the smooth density is negative and the law has no meaning, it still returns a value."""
    mp.mp.dps = 25
    q = Lines()
    env = lambda gamma: row_time_below(gamma, 1)
    tau0 = -4
    height, eps, size = pair_below_fold(tau0, mp.mpc(101, 2))      # the pair of zeros 9, 10; the same solve as R5's first
    fold9 = mp.mpf(first_folds()[9][1])
    since = fold9 - tau0
    pr = mp.pi * density(2 * height)
    pred = row_time_below(height, eps)
    # V1.  Domain: the small-angle limit, ln cosh(y) / (y^2 / 2) = 1 - y^2/6 + O(y^4).  Edge: the actual pair, far from
    # small angle: the free value eps^2 / 2 must miss the measured time since the fold by more than 10%.
    small = (mp.mpf("1e-2"), mp.mpf("1e-3"))
    ser = [abs((mp.log(mp.cosh(y)) / (y * y / 2) - 1) / (-y * y / 6) - 1) for y in small]
    free_miss = abs((eps * eps / 2) / since - 1)
    q.ok("V1", max(ser) < mp.mpf("1e-3") and free_miss > mp.mpf("0.1") and abs(pred / since - 1) < mp.mpf("0.03"),
         f"domain: ln cosh(y)/(y^2/2) - 1 = -y^2/6 to relative {mp.nstr(max(ser), 2)} at y = {', '.join(mp.nstr(y, 1) for y in small)} (tau* = eps^2/2 for the two zeros alone); "
         f"edge: on the actual pair (pi rho eps = {mp.nstr(pr * eps, 3)}) eps^2/2 = {mp.nstr(eps * eps / 2, 5)} misses the time since the fold {mp.nstr(since, 5)} by "
         f"{mp.nstr(100 * free_miss, 3)}%, the full ln cosh form by {mp.nstr(100 * abs(pred / since - 1), 2)}%")
    # V2.  Domain: E = ln cosh(y) / y^2 decreases in y = pi rho > 0: (y tanh y - 2 ln cosh y)' = y sech^2 y - tanh y < 0,
    # certified by interval arithmetic (on each cell [a, b] the value is below b sech^2 a - tanh a).  Edge: E(pi) must
    # equal E(4 pi) exactly (rho(pi) = -rho(4 pi)): the reading drops the sign of rho.
    iv = mp.iv; iv.dps = 30

    def sech2(a):
        e = iv.exp(iv.mpf(a)); return 4 / (e + 1 / e) ** 2

    def tanh(a):
        e = iv.exp(2 * iv.mpf(a)); return (e - 1) / (e + 1)
    y_lo, y_hi = mp.mpf("0.05"), 40
    a_ = y_lo; cells = bad = 0
    while a_ < y_hi:
        b_ = a_ * (1 + min(a_ * a_ / 2, mp.mpf("0.01")))
        bad += not (iv.mpf(b_) * sech2(a_) - tanh(a_)).b < 0
        a_ = b_; cells += 1
    mirror = abs(env(mp.pi) - env(4 * mp.pi))
    first = mp.mpf("14.13"); free = mp.mpf(1) / 2
    q.ok("V2", bad == 0 and env(first) < free and mirror < mp.mpf(10) ** -20 and density(2 * mp.pi) < 0,
         f"domain: the fold time at fixed eps falls with height -- derivative sign certified on {cells} interval cells of y in [{mp.nstr(y_lo, 2)}, {y_hi}], and E < eps^2/2 = {mp.nstr(free, 2)} "
         f"(E({mp.nstr(first, 4)}) = {mp.nstr(env(first), 5)}); edge: at gamma = pi (rho = {mp.nstr(density(2 * mp.pi), 3)} < 0, out of scope) the formula returns "
         f"{mp.nstr(env(mp.pi), 6)} = E(4 pi): it cannot see the sign of rho")
    print(" first height at which a pair could sit     latest fold time E = ln cosh(pi rho)/(pi rho)^2     free value eps^2/2")
    for g in ("14.13", "1e3", "1e6", "1e9", "3e12", "1e15", "1e20", "1e30"):
        print(f"   gamma = {g:8s}                              {mp.nstr(env(mp.mpf(g)), 5):12s}                                   {mp.nstr(free, 2)}")
    verified = "3e12"                                               # height below which every zero is on the line (Platt & Trudgian 2021)
    PUBLISHED_BOUND, EARLIER_BOUND = mp.mpf("0.2"), mp.mpf("0.22")   # de Bruijn-Newman upper bounds: Platt & Trudgian 2021; Polymath 2019
    print(f"[RECORD] V3: with no off-axis pair below gamma = {verified} the row law of identical twos puts every fold below {mp.nstr(env(mp.mpf(verified)), 4)} -- not a check: a MODEL value "
          f"printed beside the published bound from that height ({mp.nstr(PUBLISHED_BOUND, 2)}, and {mp.nstr(EARLIER_BOUND, 2)} before it); it is not itself a bound")
    # V4.  Domain: large height, E y = 1 - ln 2 / y + ln(1 + e^(-2y)) / y with y = ln(gamma / 2 pi) / 4; the asymptotic
    # 1 - ln 2 / y must hold to e^(-2y) / y.  Edge: at gamma = 100 the asymptotic form must miss by more than 10%.
    yof = lambda g: mp.log(g / (2 * mp.pi)) / 4
    ratio = lambda g: env(g) * yof(g)
    far = ("1e30", "1e40"); near = mp.mpf(100)
    with mp.workdps(60):                                   # the remainder e^(-2y)/y is far below working precision here
        dom4 = [abs(ratio(mp.mpf(g)) - (1 - mp.log(2) / yof(mp.mpf(g)))) / (mp.e ** (-2 * yof(mp.mpf(g))) / yof(mp.mpf(g))) for g in far]
    edge4 = abs(ratio(near) - (1 - mp.log(2) / yof(near))) / ratio(near)
    q.ok("V4", max(dom4) < 1.01 and edge4 > mp.mpf("0.1"),
         f"domain: E ~ 4/ln(gamma/2 pi) with ratio {mp.nstr(ratio(mp.mpf(far[0])), 6)} at {far[0]} = 1 - ln2/y to within {mp.nstr(max(dom4), 4)} x e^(-2y)/y; "
         f"edge: at gamma = {mp.nstr(near, 3)} the asymptotic form misses by {mp.nstr(100 * edge4, 3)}%")
    q.ok("V5", abs(pred / since - 1) < mp.mpf("0.03"), f"on a pair of the actual flow (solved at tau = {tau0}: height {mp.nstr(height, 7)}, eps {mp.nstr(eps, 7)}; |F| = {mp.nstr(size, 2)}): "
         f"time since its fold from (eps, height) = {mp.nstr(pred, 5)} against {mp.nstr(since, 5)} from the stored fold {mp.nstr(fold9, 6)} (miss {mp.nstr(100 * abs(pred / since - 1), 2)}%)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: residual

def group_residual():
    """The heat-time law on the manuscript's own epimorphism (section 2: D_s, T_h, the nesting law of (2.3), smallest
    void).  Phase theta(t) of the first cell, theta'(t) = (1/2) ln(t / 2 pi) = pi times the density.  Quotient and
    residual of the zeros: theta(gamma_j) / pi = (j - 1) + r_j, where j says which lap (the displayed count) and r_j
    where in the lap (the retained residual; r = -S up to a constant).  For the neighbouring two j, j+1:
        normalised gap  delta_j = 1 + (r_(j+1) - r_j)        (a coboundary of r: a shift of the section leaves it alone)
        level           u_j = cos(pi delta_j / 2) = sin((pi / 2)(r_j - r_(j+1)))
        closing  <=>  r_j > r_(j+1);     meeting time  tau*_j = ln u_j / (pi rho)^2.
    The residual's second route (r_j = -S(gamma_j + 0)) and the skipped-zero edge are group ledger's L1.  Here: Q3, the
    gaps cannot see a shift of the section by a whole lap -- the count can.  The tally sum_j (delta_j - 1) =
    r_last - r_first telescopes for any sequence.  Q5: a purely local rule, mutual nearest neighbours, finds exactly the
    folds; the survivors by window from that rule and the residual timing, nothing else, are recorded beside it.
    Q6: smallest void first, the order of meeting by delta."""
    mp.mp.dps = 30
    q = Lines()
    G = [mp.mpf(z["gamma"]) for z in plane("zeros")]; N = len(G)
    FOLDS = {a: mp.mpf(p[1]) for a, p in first_folds().items()}
    r = lap_residuals(G)
    kap = lambda j: (mp.pi * density(G[j] + G[j + 1])) ** 2
    level = lambda j: mp.sin(mp.pi / 2 * (r[j] - r[j + 1]))
    probes = (0, 9)
    q.ok("Q0", all(abs(mp.siegelz(G[k])) < mp.mpf("1e-5") for k in probes), f"control: the stored ordinates are zeros of the real form on the line (zeros {', '.join(str(k + 1) for k in probes)})")
    shown = 14
    print(" zero   gamma       r_j (place in its lap)")
    print("  " + "  ".join(f"{j + 1}:{mp.nstr(r[j], 4)}" for j in range(shown)))
    print(f"   r over {N} zeros: min {mp.nstr(min(r), 4)}, max {mp.nstr(max(r), 4)}")
    print(" two     delta      u = sin((pi/2)(r_j - r_j+1))   tau* from residuals   fold")
    miss = {}; calls = {}
    for j in range(shown - 1):
        d = 1 + r[j + 1] - r[j]; u = level(j)
        ts = mp.log(u) / kap(j) if u > 0 else None
        calls[j + 1] = ts is not None
        f = FOLDS.get(j + 1)
        if f is not None:
            miss[j + 1] = ts / f - 1
        print(f"  {j + 1:2d},{j + 2:<2d}  {mp.nstr(d, 5):8s}  {mp.nstr(u, 5):28s}  {mp.nstr(ts, 6) if ts is not None else 'none':20s}  {mp.nstr(f, 6) if f is not None else '-'}")
    worst = max(abs(m) for m in miss.values())
    q.ok("Q1", worst < mp.mpf("0.035"), f"the {len(FOLDS)} folds from the residuals of their two zeros, largest miss {mp.nstr(100 * worst, 3)}%")
    extra = [a for a in calls if calls[a] and a not in FOLDS]
    q.ok("Q2", all(calls[a] for a in FOLDS) and len(extra) <= 1, f"closing <=> r_j > r_(j+1): the {len(FOLDS)} folds are among the {sum(calls.values())} twos with descending residual (the extra one: {extra})")
    # Q3.  Domain: a shift of the section r -> r + h changes no delta.  Edge: a shift by a whole lap (relabelling every
    # zero j -> j - 1) is equally invisible to delta, but the lap index no longer is the count: N(t) must disagree with
    # the shifted index by exactly one at every midpoint.
    h = mp.mpf("0.3731")
    same = max(abs((r[j + 1] + h) - (r[j] + h) - (r[j + 1] - r[j])) for j in range(N - 1))
    same1 = max(abs((r[j + 1] + 1) - (r[j] + 1) - (r[j + 1] - r[j])) for j in range(N - 1))
    off = [mp.nzeros((G[j] + G[j + 1]) / 2) - j for j in range(N - 1)]
    q.ok("Q3", same < mp.mpf("1e-25") and same1 < mp.mpf("1e-25") and all(o == 1 for o in off),
         f"domain: shifting the section by h = {mp.nstr(h, 4)} or by a whole lap changes no normalised gap (largest change {mp.nstr(max(same, same1), 2)}); "
         f"edge: under the whole-lap shift the index disagrees with the zero count N(t) by exactly {set(off)} at all {len(off)} midpoints -- the gaps cannot see it, the count can")
    # a purely local rule (mutual nearest neighbours = the horizon rule on the raw gaps) also finds the folds
    gaps = [G[j + 1] - G[j] for j in range(N - 1)]
    mnn = [j + 1 for j in horizon_twos(gaps, ends=True)]
    q.ok("Q5", [a for a in mnn if a < shown] == sorted(FOLDS), f"mutual nearest neighbours among the first {shown - 1} twos (below gamma = {mp.nstr(G[shown - 1], 2)}) are exactly the {len(FOLDS)} folds: {[a for a in mnn if a < shown]} (the residual sign rule also admits the marginal {extra}; this rule does not)")
    sv = plane("survivors")
    WIN = [tuple(w) for w in sv["windows"]]
    total = cells = 0
    for t, meas in sv["counts"].items():
        tau = float(t); gone = set()
        for a in mnn:
            j = a - 1; u = level(j)
            if u > 0 and mp.log(u) / kap(j) > tau:
                gone.update((j, j + 1))
        pred = [sum(1 for i in range(N) if lo < G[i] <= hi and i not in gone) for lo, hi in WIN]
        total += sum(abs(p - m) for p, m in zip(pred, meas)); cells += len(meas)
        print(f"   tau = {tau}: survivors predicted {pred}  counted {meas}")
    early = sorted(-100 * m for m in miss.values())
    print(f"   [RECORD] {cells} survivor counts from mutual nearest neighbours and residual timing alone: total miss {total} (the residual timing runs {mp.nstr(early[0], 2)}% to {mp.nstr(early[-1], 2)}% early; the two-zero reader is group times, M3)")
    print(f"   mutual nearest-neighbour twos among {N} zeros: {len(mnn)}; zeros in none: {N - 2 * len(mnn)}")
    order = sorted(FOLDS, key=lambda a: 1 + r[a] - r[a - 1])
    q.ok("Q6", [FOLDS[a] for a in order] == sorted(FOLDS.values(), reverse=True), f"the folds occur in the order of their normalised gaps, smallest first: {order}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: flow

def group_flow():
    """All from all.  In position the zeros move by dx_j/dtau = 2 sum_(k != j) 1 / (x_j - x_k): every zero is moved by
    all the others, and the whole set flows together.  W1 is a second route on the actual zeros: that sum over the
    stored zeros, their mirrors and the smooth tail, against the velocity F_xx / F_x stored with each zero (computed
    from the theta kernel by the generator).  It is the n = 1 case of the zero sum that group point uses for the jet."""
    mp.mp.dps = 30
    q = Lines()
    Z = plane("zeros")
    x = [2 * mp.mpf(z["gamma"]) for z in Z]; VS = [mp.mpf(z["v"]) for z in Z]; n = len(x)
    top = mp.mpf(200); low = 40
    assert x[-1] / 2 < top < x[-1] / 2 + 3              # the tail starts just above the highest stored zero
    miss = lambda **kw: max(abs(2 * zero_sum(1, x[j], x, top, skip=j, **kw) - VS[j]) for j in range(low))
    dv = miss(); v1 = 2 * zero_sum(1, x[0], x, top, skip=0)
    q.ok("W1", dv < mp.mpf("0.003"), f"second route: the all-from-all velocity 2 sum_k 1/(x_j - x_k) over the {n} stored zeros (both signs) + smooth tail equals the source velocity F_xx/F_x "
         f"at each of the lowest {low} zeros to {mp.nstr(dv, 3)} (v_1 = {mp.nstr(v1, 6)} against {mp.nstr(VS[0], 6)})")
    dv_m, dv_t = miss(mirror=False), miss(tail=False)
    q.ok("W1-twin", dv_m > 30 * dv and dv_t > 30 * dv, f"failing twin rejected - without the mirror zeros -x_k the sum misses by {mp.nstr(dv_m, 3)}; without the tail beyond gamma = {mp.nstr(top, 4)} by {mp.nstr(dv_t, 3)}")
    xs = x[:]; dtau = mp.mpf("-0.0005"); steps = 40; least = mp.inf
    for _ in range(steps):                               # the stored zeros alone (no mirrors, no tail), Euler steps
        vv = [2 * zero_sum(1, xs[j], xs, top, skip=j, mirror=False, tail=False) for j in range(n)]
        xs = [xs[j] + dtau * vv[j] for j in range(n)]
        least = min(least, min(xs[j + 1] - xs[j] for j in range(n - 1)))
    span = steps * dtau
    print(f"[RECORD] W2: the {n}-zero truncated flow over tau in [{mp.nstr(span, 2)}, 0] ({steps} Euler steps) keeps the set ordered, least gap {mp.nstr(least, 4)} -- "
          f"a demonstration, not a check: a gap of {mp.nstr(least, 2)} cannot close in heat time {mp.nstr(abs(span), 2)}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: level

def group_level():
    """The row law as one level against one wave, read by several views at once.
    Row of identical twos: F(x, tau) = exp(kappa tau) cos(pi rho x) - c, kappa = (pi rho)^2, solves F_tau = -F_xx; its
    zeros are cos(pi rho x) = u(tau), u = c exp(-kappa tau).  So du/dtau = -kappa u (linear), and
       u = 0        the even row (gap = mean spacing): the level sits on the wave's midline;
       |u| < 1      all zeros on the axis;      u = +1 / -1   meeting at the crests / at the troughs (the two ways of pairing the row);
       |u| > 1      no crossing: the zeros are off the axis, cosh(pi rho eps) = |u|;
       u -> -u      the other pairing of the same row (shift by half a period).
    Every reader of a two gives a pair (u, kappa) and the time to the horizon tau* = ln(u)/kappa:
       two zeros and the rest: (1 - e, 4R);   gap and density: (cos(pi rho s), (pi rho)^2);   one point: (1 - e_pt, -Q).
    The one-point reading is taken from the zeros themselves (the route of group point, P2b).  V1-V4 are exact
    identities in the row, each with its domain and checked at its edge (the direction of the heat flow, |u| = 1, a shift
    other than the half period, a point that is not an extremum); they need only the standard library (a small ring of
    Laurent polynomials with the two derivations)."""
    q = Lines()
    # ---------------------------------------------------------------------------------------------------------------------
    # V1-V4 are identities in the row F = exp(kappa tau) cos(pi rho x) - c.  They are checked exactly, standard library only,
    # in the ring of Laurent polynomials over Q in the atoms
    #     E = exp(kappa tau),  C = cos(w x),  S = sin(w x),  H = cosh(w eps),  w = pi rho,  c      (kappa = w^2),
    # with the derivations the functions obey:  d/dtau E = w^2 E;  d/dx C = -w S,  d/dx S = w C  (the other atoms are constant).
    # exp(-kappa tau) is E^-1.  A polynomial that is zero in this ring is zero as a function, so "== 0" is proved.  A claim
    # "!= 0" is proved by a nonzero exact value at a point the functions attain (E = 1 at tau = 0, (C, S) = (1, 0) at x = 0,
    # w = c = 1), or, at x = 1/(8 rho), through the algebraic number cos(pi/8) (V4).
    # ---------------------------------------------------------------------------------------------------------------------
    _V = ("E", "C", "S", "H", "w", "c")


    class P:
        """Laurent polynomial over Q in the atoms _V: {exponent tuple: Fraction}, zero terms dropped."""
        def __init__(self, terms=None):
            self.t = {k: Fr(v) for k, v in (terms or {}).items() if v != 0}

        @staticmethod
        def of(v):
            return v if isinstance(v, P) else P({(0,)*len(_V): v})

        def __add__(self, o):
            o, t = P.of(o), dict(self.t)
            for k, v in o.t.items():
                t[k] = t.get(k, 0) + v
            return P(t)
        __radd__ = __add__

        def __neg__(self):
            return P({k: -v for k, v in self.t.items()})

        def __sub__(self, o):
            return self + (-P.of(o))

        def __mul__(self, o):
            o, t = P.of(o), {}
            for k1, v1 in self.t.items():
                for k2, v2 in o.t.items():
                    k = tuple(a + b for a, b in zip(k1, k2))
                    t[k] = t.get(k, 0) + v1*v2
            return P(t)
        __rmul__ = __mul__

        def __pow__(self, n):
            out = P.of(1)
            for _ in range(n):
                out = out*self
            return out

        def is_zero(self):
            return not self.t

        def partial(self, name):
            i, t = _V.index(name), {}
            for k, v in self.t.items():
                if k[i]:
                    k2 = list(k); k2[i] -= 1
                    t[tuple(k2)] = t.get(tuple(k2), 0) + v*k[i]
            return P(t)

        def subs(self, new):
            """Replace atoms simultaneously, {name: polynomial or number} (nonnegative powers of those atoms only)."""
            out = P()
            for k, v in self.t.items():
                k2, term = list(k), P.of(v)
                for name, q in new.items():
                    i = _V.index(name)
                    assert k[i] >= 0, "substitution into a negative power"
                    k2[i] = 0
                    term = term*P.of(q)**k[i]
                out = out + term*P({tuple(k2): 1})
            return out

        def at(self, point):
            """Exact value at a point {atom: number} giving every atom present."""
            tot = Fr(0)
            for k, v in self.t.items():
                for name, e in zip(_V, k):
                    if e:
                        v *= Fr(point[name])**e
                tot += v
            return tot


    E, C, S, H, w, c = (P({tuple(int(j == i) for j in range(len(_V))): 1}) for i in range(len(_V)))
    Einv = P({(-1, 0, 0, 0, 0, 0): 1})                                     # exp(-kappa tau)
    k = w**2                                                               # kappa = (pi rho)^2
    Dt = lambda p: p.partial("E")*(k*E)                                    # d/dtau
    Dx = lambda p: p.partial("C")*(-w*S) + p.partial("S")*(w*C)            # d/dx
    AT = {"E": 1, "C": 1, "S": 0, "H": 1, "w": 1, "c": 1}                  # tau = 0, x = 0, rho = 1/pi, c = 1: an attained point

    F = E*C - c
    Ffwd = Einv*C - c
    fwd = Dt(Ffwd) + Dx(Dx(Ffwd))                                          # = -2 kappa exp(-kappa tau) cos(pi rho x)
    q.ok("V1", (Dt(F) + Dx(Dx(F))).is_zero() and fwd.at(AT) != 0,
       "domain: exp(kappa tau) cos(pi rho x) - c solves the backward equation F_tau = -F_xx for all x, tau (symbolic); "
       "edge/direction: the forward-decaying row exp(-kappa tau) cos(pi rho x) - c does not -- the law runs one way in heat time")
    u = c*Einv
    # zeros on the axis: at x = acos(u)/(pi rho) the atom C = cos(acos u) is u.
    on_axis = (Dt(u) + k*u).is_zero() and F.subs({"C": u}).is_zero()
    # edge |u| > 1: no real crossing; at x = i eps the atom C is cos(pi rho i eps) = cosh(pi rho eps) = H, and c = H exp(kappa tau)
    off_axis = F.subs({"C": H}).subs({"c": H*E}).is_zero()
    mp.mp.dps = 25
    q.ok("V2", on_axis and off_axis and all(abs(mp.cos(mp.pi*xx) - mp.mpf("1.2")) > mp.mpf("0.19") for xx in mp.linspace(0, 2, 401)),
       f"domain |u| <= 1: the zeros are cos(pi rho x) = u with du/dtau = -kappa u (symbolic); edge |u| > 1: no real x solves it (u = 1.2: cos stays >= {mp.nstr(min(abs(mp.cos(mp.pi*xx) - mp.mpf('1.2')) for xx in mp.linspace(0, 2, 401)), 2)} "
       "away on a fine grid of a full period) and the zero moves to x = i eps with cosh(pi rho eps) = |u| (symbolic)")
    # x -> x + 1/rho turns the angle pi rho x by pi: (C, S) -> (-C, -S);  x -> x + 1/(2 rho) by pi/2: (C, S) -> (-S, C).
    qdiff = F.subs({"C": -S, "S": C}) + F.subs({"c": -c})                  # = exp(kappa tau) (cos - sin)(pi rho x), 1 at AT
    quarter = qdiff.at(AT) == 0
    q.ok("V3", (F.subs({"C": -C, "S": -S}) + F.subs({"c": -c})).is_zero() and not quarter,
       "domain: u -> -u is the same row shifted by half a period, F(x + 1/rho; c) = -F(x; -c) (symbolic); edge: a quarter-period shift x + 1/(2 rho) does not give it")
    # V4: G = -2F/F_xx, Q = F_xxxx/F_xx.  Clearing the denominator F_xx^2 (nonzero wherever it is used, shown below):
    #   1 + G Q/2 - u = 0   <=>   F_xx^2 - F F_xxxx - u F_xx^2 = 0;      Q + kappa = 0   <=>   F_xxxx + kappa F_xx = 0.
    F2, F4 = Dx(Dx(F)), Dx(Dx(Dx(Dx(F))))
    r_eq, r_q = F2*F2 - F*F4 - u*F2*F2, F4 + k*F2
    crest = {"C": 1, "S": 0}                                               # the crest x = 0
    crest_ok = F2.at(AT) != 0 and r_eq.subs(crest).is_zero() and r_q.subs(crest).is_zero()
    # Edge x0 = 1/(8 rho): C = cos(pi/8).  r_eq and F_xx involve only E, C, w, c; at the attained E = w = c = 1 each is a polynomial in
    # C.  cos(pi/8) is a root of 8C^4 - 8C^2 + 1 (cos 4t = 8 cos^4 t - 8 cos^2 t + 1, and cos(pi/2) = 0); a polynomial is nonzero at
    # cos(pi/8) when it shares no root with that one, i.e. when their gcd over Q is a constant (Euclid's algorithm, exact).


    def _in_C(p):
        """p at E = w = c = 1, as a coefficient list in C (lowest degree first)."""
        out = {}
        for kk, v in p.t.items():
            assert kk[2] == 0 and kk[3] == 0, "S or H present"
            out[kk[1]] = out.get(kk[1], 0) + v
        return [Fr(out.get(i, 0)) for i in range(max(out) + 1)] if out else [Fr(0)]


    def _trim(a):
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return a


    def _rem(a, b):
        """Remainder of a by b (exact long division)."""
        a = list(a)
        while len(a) >= len(b) and any(a):
            f, sh = a[-1]/b[-1], len(a) - len(b)
            for i, x in enumerate(b):
                a[i + sh] -= f*x
            a = _trim(a)
        return a


    def _coprime(a, b):
        """gcd(a, b) over Q is a nonzero constant."""
        a, b = _trim(list(a)), _trim(list(b))
        while any(b):
            a, b = b, _rem(a, b)
        return len(a) == 1 and a[0] != 0


    COS_PI_8 = [Fr(1), Fr(0), Fr(-8), Fr(0), Fr(8)]                        # 8C^4 - 8C^2 + 1, lowest degree first
    off_ok = _coprime(_in_C(r_eq), COS_PI_8) and _coprime(_in_C(F2), COS_PI_8)
    q.ok("V4", crest_ok and off_ok,
       "domain: at a crest of the row (F_x = 0): 1 - e_pt = 1 + GQ/2 = u and -Q = kappa exactly (symbolic); edge: at x = 1/(8 rho), not an extremum, "
       "1 + GQ/2 is not u -- the one-point reading needs the extremum")
    # three readers at the five folds
    # three readers at the five folds
    mp.mp.dps = 25
    Z = plane("zeros"); Gm = [mp.mpf(z["gamma"]) for z in Z]; V = [mp.mpf(z["v"]) for z in Z]
    FOLDS = {a: mp.mpf(p[1]) for a, p in first_folds().items()}
    XK = [2 * g for g in Gm]; top = mp.mpf(200)
    one_point = lambda a: one_point_from_zeros(a, XK, top)
    print(" zeros   reader             u         kappa      ln(u)/kappa   fold")
    worst2 = 0; worst1 = 0; mixed = 0; TS = {}
    for a in FIRST:
        xa, xb = 2*Gm[a-1], 2*Gm[a]; s = (xb-xa)/2; g = s*s
        e = 1 - (xb-xa)/4*(V[a]-V[a-1]); R = e/(2*g)
        r = density((xa+xb)/2)
        Gp, ep = one_point(a)
        readers = [("two zeros + rest", 1-e, 4*R), ("gap + density", mp.cos(mp.pi*r*s), (mp.pi*r)**2), ("one point", 1-ep, 2*ep/Gp)]
        for i, (name, uu_, kk) in enumerate(readers):
            ts = mp.log(uu_)/kk; TS[(a, i)] = ts
            if i < 2: worst2 = max(worst2, abs(ts/FOLDS[a]-1))
            else: worst1 = max(worst1, abs(ts/FOLDS[a]-1))
            print(f"  {a:2d},{a+1:<2d}  {name:17s}  {mp.nstr(uu_, 5):8s}  {mp.nstr(kk, 5):9s}  {mp.nstr(ts, 6):12s}  {mp.nstr(FOLDS[a], 6)}")
        mixed = max(mixed, abs(mp.log(readers[2][1])/readers[1][2]/FOLDS[a]-1))
    # V5 checks the manuscript's own table (section 5, "Three views of one two"), not a tolerance fitted to this run: the printed times to
    # the horizon, to their printed digits (the one-point column by this file's Hadamard route, a second route to heat_plane.py group point, to 0.005),
    # and the sentence "the one-point view worst, 27% on the slow two".
    PT = {0: ("-1.286", "-1.880", "-3.978", "-4.051", "-13.04"), 1: ("-1.262", "-1.842", "-3.911", "-3.914", "-12.34"), 2: tuple(PRINTED_ONE_POINT[a] for a in FIRST)}
    rep = all(abs(TS[(a, i)] - mp.mpf(PT[i][n])) <= (mp.mpf("0.005") if (i == 2 or "." in PT[i][n] and len(PT[i][n].split(".")[1]) == 2) else mp.mpf("0.0005"))
              for i in PT for n, a in enumerate(FIRST))
    worst_reader = max(range(3), key=lambda i: max(abs(TS[(a, i)]/FOLDS[a]-1) for a in FIRST))
    slow27 = int(mp.nint(100*abs(TS[(2, 2)]/FOLDS[2]-1))) == 27
    q.ok("V5", rep and worst_reader == 2 and slow27,
       f"the manuscript's three-views table is reproduced to its printed digits (two zeros + rest and gap + density within {mp.nstr(100*worst2, 3)}% of the folds), "
       f"and the one-point view is the worst, {mp.nstr(100*worst1, 3)}% at the slow two 2,3 (printed: 27%)")
    q.ok("V6", mixed > mp.mpf("0.5"), f"control - u from one reader with kappa from another misses by up to {mp.nstr(100*mixed, 3)}%")
    neg = sum(1 for a in range(1, 79) if (2*Gm[a]-2*Gm[a-1])/4*(V[a]-V[a-1]) < 0)          # u = 1 - e = (Delta/4)(v_b - v_a)
    print(f"   of 78 twos below gamma = 200: u > 0 (closing) {78-neg}, u < 0 (the other pairing) {neg}")
    def Ns(xx): return xx/(4*mp.pi)*mp.log(xx/(4*mp.pi)) - xx/(4*mp.pi) + mp.mpf(7)/8
    for lo, hi in ((0, 13), (13, 40), (40, 78)):
        tot = mp.fsum((2*Gm[a+1]-2*Gm[a])*mp.log((Gm[a]+Gm[a+1])/(4*mp.pi))/(4*mp.pi) for a in range(lo, hi))
        print(f"   zeros {lo+1}..{hi+1}: sum of (gap / mean spacing) = {mp.nstr(tot, 7)} over {hi-lo} twos; surplus {mp.nstr(tot-(hi-lo), 4)}; smooth count difference minus actual = {mp.nstr(Ns(2*Gm[hi])-Ns(2*Gm[lo])-(hi-lo), 4)}")
    tot = mp.fsum((2*Gm[a+1]-2*Gm[a])*mp.log((Gm[a]+Gm[a+1])/(4*mp.pi))/(4*mp.pi) for a in range(0, 78))
    print(f"[RECORD] V7q: sum of gap x density = {mp.nstr(tot, 7)} against the smooth count difference {mp.nstr(Ns(2*Gm[78])-Ns(2*Gm[0]), 7)} (difference "
          f"{mp.nstr(tot-(Ns(2*Gm[78])-Ns(2*Gm[0])), 3)}) -- not a check: a midpoint rule for the integral of the smooth density; the count statement is V7")
    count = mp.nzeros(Gm[78]+mp.mpf("0.01")) - mp.nzeros(Gm[0]+mp.mpf("0.01"))      # the actual count, independent of the list
    q.ok("V7", count == 78 and abs(tot-count) < 1, f"tally against the actual count (mpmath nzeros: {count} zeros above gamma_1 up to gamma_79): the normalised gaps sum to {mp.nstr(tot, 7)}, "
       f"surplus {mp.nstr(tot-count, 4)} = smooth minus actual count, under one lap, while single gaps run from "
       f"{mp.nstr(min((2*Gm[a+1]-2*Gm[a])*mp.log((Gm[a]+Gm[a+1])/(4*mp.pi))/(4*mp.pi) for a in range(0, 78)), 2)} to "
       f"{mp.nstr(max((2*Gm[a+1]-2*Gm[a])*mp.log((Gm[a]+Gm[a+1])/(4*mp.pi))/(4*mp.pi) for a in range(0, 78)), 2)}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: propagation

def group_propagation():
    """Theorem 5.5.1(3), the error-propagation law between two rest histories, with the solution formula of 5.5.1(2).
    For g_i' + 4 R_i g_i = 2 (i = 1, 2) the difference e = g_1 - g_2 satisfies e' + 4 R_1 e = -4 (R_1 - R_2) g_2, hence,
    with A_1(t) = 4 int_0^t R_1 and I(t) = int_0^t exp(A_1)(R_1 - R_2) g_2,
        e(t) = exp(-A_1(t)) [ e(0) - 4 I(t) ].
    g_1, g_2, A_1, I and J = int_0^t exp(A_1)|g_2| are integrated together as one system by mpmath's Taylor-series
    solver, in both heat-time directions, on a pair of rests chosen here (not the zeta rests: group rebuild, D1 and D2,
    applies the same law to the actual history of each fold).  Then the bound is used as intended: a computed g_2 and a
    bound delta on |R_1 - R_2| certify the sign of g_1 wherever the bound is below |g_2|.  The identity is compared at
    30 digits, and a failing twin (2 in place of 4) must miss.  A computation at stated precision, not an interval
    enclosure."""
    mp.mp.dps = 30
    q = Lines()
    R1 = lambda s: mp.mpf("0.05") + mp.mpf("0.01") * mp.cos(s)
    R2 = lambda s: mp.mpf("0.052") + mp.mpf("0.008") * mp.cos(s) + mp.mpf("0.001") * mp.sin(3 * s)
    G10, G20 = mp.mpf(1), mp.mpf("0.97")


    def solver(direction):
        """y = (g1, g2, A1, I, J) as functions of u >= 0, heat time t = direction * u."""
        def F(u, y):
            t = direction * u
            g1, g2, A1, I, J = y
            vals = (2 - 4 * R1(t) * g1, 2 - 4 * R2(t) * g2, 4 * R1(t),
                    mp.e ** A1 * (R1(t) - R2(t)) * g2, mp.e ** A1 * abs(g2))
            return [direction * v for v in vals]
        return mp.odefun(F, 0, [G10, G20, mp.mpf(0), mp.mpf(0), mp.mpf(0)])


    fwd, bwd = solver(1), solver(-1)
    worst, twin = mp.mpf(0), mp.mpf(10)
    times = (mp.mpf("0.5"), mp.mpf(1), mp.mpf(2), mp.mpf(-1), mp.mpf(-2))
    for t in times:
        g1, g2, A1, I, _ = (fwd if t > 0 else bwd)(abs(t))
        e = g1 - g2
        worst = max(worst, abs(e - mp.e ** (-A1) * ((G10 - G20) - 4 * I)))
        twin = min(twin, abs(e - mp.e ** (-A1) * ((G10 - G20) - 2 * I)))
    q.ok("H1", worst < mp.mpf(10) ** (-20), f"e(t) = exp(-A_1)[e(0) - 4 int exp(A_1)(R_1 - R_2) g_2] at t = {', '.join(mp.nstr(t, 2) for t in times)}: largest difference {mp.nstr(worst, 3)}")
    q.ok("H1-twin", twin > mp.mpf(10) ** (-6), f"with 2 in place of 4 the identity misses at every t: least miss {mp.nstr(twin, 3)}")

    # Backward heat time: with delta >= sup |R_1 - R_2| on [t, 0],
    # |g_1(t) - g_2(t)| <= exp(-A_1(t)) (|e(0)| + 4 delta |J(t)|).
    sup = max(abs(R1(s) - R2(s)) for s in [mp.mpf(-k) / 200 for k in range(0, 601)])
    delta = mp.mpf("0.0036")
    ok_bound, rows = True, []
    for t in (mp.mpf(-1), mp.mpf(-2), mp.mpf(-3)):
        g1, g2, A1, I, J = bwd(abs(t))
        bound = mp.e ** (-A1) * (abs(G10 - G20) + 4 * delta * abs(J))
        ok_bound = ok_bound and abs(g1 - g2) <= bound
        rows.append((t, g1, g2, bound))
    q.ok("H2", sup <= delta and ok_bound, f"the bound holds at t = {', '.join(mp.nstr(r[0], 2) for r in rows)} with delta = {delta} >= sup|R_1 - R_2| = {mp.nstr(sup, 4)}")
    t, g1, g2, bound = rows[0]
    q.ok("H2-sign", bound < abs(g2) and (g1 > 0) == (g2 > 0),
         f"where the bound is below |g_2|, g_1 has the sign of g_2 (a certified sign from a computed one): t = {mp.nstr(t, 2)}: |g_2| = {mp.nstr(abs(g2), 5)}, bound = {mp.nstr(bound, 5)}")
    # Failing twin for H2: matching initial value e(0) = 0 with delta_bad = 0 omits the rest-difference term 4 delta |J|
    # and violates the bound at t = -1, -2, -3 since e_same(t) = -4 exp(-A1(t)) I(t) != 0.
    at, small = mp.mpf(2), mp.mpf("0.0002")
    g1_s, g2_s, A1_s, I_s, J_s = bwd(at)
    e_same = abs(-4 * mp.e ** (-A1_s) * I_s)
    bound_bad = mp.e ** (-A1_s) * (4 * small * abs(J_s))
    q.ok("H2-twin", e_same > bound_bad and small < sup,
         f"underestimating delta (< sup|R_1 - R_2|) breaks the error bound at e(0) = 0: t = -{mp.nstr(at, 2)}: |e_same| = {mp.nstr(e_same, 4)} > bound(delta = {mp.nstr(small, 2)}) = {mp.nstr(bound_bad, 4)}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: rebuild

def newton_x(N, tau, x):
    for _ in range(40):
        f0, f1, _, _ = jets(tau, x, nodes=N)
        dx = f0 / f1; x -= dx
        if abs(dx) < mp.mpf(10) ** -25:
            return x
    return None


def follow(N, xa, xb, tau_min=None):
    """The two neighbouring zeros xa < xb of F_0, followed down in heat time until their half-gap squared is below 1e-3
    ("fold").  With tau_min the following stops there ("floor"), and a step that cannot be made is reported ("stalled":
    one of the two zeros has left the axis with another partner) instead of ending the run."""
    tau = mp.mpf(0); steps = 0; hist = []
    ja, jb = jets(tau, xa, nodes=N), jets(tau, xb, nodes=N)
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
                jna, jnb = jets(tau - dt, na, nodes=N), jets(tau - dt, nb, nodes=N)
                if jna[1] * ja[1] > 0 and jnb[1] * jb[1] > 0:
                    break
            dt /= 2
            if dt < mp.mpf(10) ** -8:
                if tau_min is not None:
                    return "stalled", tau, xa, xb, steps, hist
                raise SystemExit("follow: the step could not be made small enough")
        tau -= dt; xa, xb, ja, jb = na, nb, jna, jnb; steps += 1


def solve_fold(N, x, tau, tol=None):
    """Newton in (x, tau) on F = F' = 0, with dF/dtau = -F''; stops when both steps are below tol (default 1e-40,
    for 150-digit work)."""
    tol = mp.mpf(10) ** -40 if tol is None else tol
    for _ in range(60):
        f0, f1, f2, f3 = jets(tau, x, nodes=N)
        D = f2 * f2 - f1 * f3                       # determinant of [[f1, -f2], [f2, -f3]]
        dx = (f0 * f3 - f1 * f2) / D
        dt = (f0 * f2 - f1 * f1) / D
        x += dx; tau += dt
        if max(abs(dx), abs(dt)) < tol:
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


def group_rebuild(write=False):
    """The stored heat plane regenerated from zeta and the theta kernel alone, and compared with what is stored (with
    write=True, written).  Theorem 5.5.1(2)-(3) is applied to the actual history of each fold: every fold must fall
    inside its interval.

    A fold is found by FOLLOWING its two zeros down in heat time from tau = 0 (each step: the velocity predicts, Newton in
    x corrects, and the step is refused if either zero lands far from its prediction), then solving F = F' = 0 by Newton
    in (x, tau).  So the label of a fold is the two zeros that were followed to it, not a nearest-midpoint guess.  Real
    zeros are counted by sign changes of F_tau on a grid of step 0.04 in x (0.02 in height), and again on a grid of step
    0.03 with another origin; the two counts must agree, and at tau = 0 they must return the located ordinates.
    Computations at stated precision (150 digits for F by the trapezoid rule, 420 bits for the grid), not interval
    enclosures; what holds each number is named in its PASS line.  A few minutes."""
    q = Lines()
    t0 = time.time()
    mp.mp.dps = 150
    HI = trapezoid_nodes(170)
    LO = HI                                         # one rule serves the following and the solving
    H2 = trapezoid_nodes(230)                       # a second, finer rule: the control on the first
    q1, q2 = jets(mp.mpf("-1.25"), mp.mpf(397), nodes=HI), jets(mp.mpf("-1.25"), mp.mpf(397), nodes=H2)
    qd = max(abs(a / b - 1) for a, b in zip(q1, q2))
    q.ok("A0", qd < mp.mpf(10) ** -35, f"quadrature control: F, F', F'', F''' at x = 397 (height 198.5), tau = -1.25 from the two rules agree to {mp.nstr(qd, 3)} (relative); F there is {mp.nstr(q1[0], 3)}")
    # ---------------------------------------------------------------- A. the ordinates and their velocities at tau = 0
    with mp.workdps(30):
        gam = [mp.im(mp.zetazero(j)) for j in range(1, 81)]
    n200 = sum(1 for g in gam if g <= 200)
    J = [jets(mp.mpf(0), 2 * g, nodes=HI) for g in gam[:n200]]
    scale = [abs(j[0] / j[2]) for j in J]
    q.ok("A1", n200 == 79 and gam[79] > 200 and max(scale) < mp.mpf(10) ** -25,
       f"{n200} ordinates below 200 located on the line (the 80th is {mp.nstr(gam[79], 8)}); the kernel form F_0 vanishes at each "
       f"(largest |F/F''| = {mp.nstr(max(scale), 3)})")
    v = [j[2] / j[1] for j in J]
    zeros_out = [{"gamma": mp.nstr(g, 12), "v": mp.nstr(vv, 12)} for g, vv in zip(gam[:n200], v)]
    kept = plane("zeros")
    dg = max(abs(mp.mpf(s["gamma"]) - g) for s, g in zip(kept, gam))
    dv = max(abs(mp.mpf(s["v"]) - vv) for s, vv in zip(kept, v))
    q.ok("A2", len(kept) == n200 and dg < mp.mpf("1e-9") and dv < mp.mpf("1e-10"),
         f"stored zeros: {len(kept)} rows; largest difference from the regenerated ordinate {mp.nstr(dg, 2)}, velocity {mp.nstr(dv, 2)}")
    # the velocity by a second route: v_j = 2 sum over the other zeros (both signs) of 1/(x_j - x_k), tail from sum 1/x^2
    with mp.workdps(30):
        X = [2 * g for g in gam]
        vsum = 2 * zero_sum(1, X[0], X, None, skip=0, tail=False)
    q.ok("A3", abs(vsum / v[0] - 1) < mp.mpf("0.2") and v[0] < 0,
       f"v_1 from the kernel = {mp.nstr(v[0], 10)}; from the first 80 zeros alone, 2 sum 1/(x_1 - x_k) = {mp.nstr(vsum, 6)} "
       f"(the same sign and size; the sum over zeros converges conditionally, the kernel value is the one stored)")
    # ---------------------------------------------------------------- B. the folds, each followed from tau = 0
    gap = [gam[j + 1] - gam[j] for j in range(78)]
    horizon = [j + 1 for j in horizon_twos(gap, 1, HORIZON_SPAN)]
    q.ok("B0", horizon == sorted(set(FIRST) | set(LATER)),
         f"the twos that are the lesser gap of both their zeros, among the first {HORIZON_SPAN}: {horizon} -- the two sets of folds of Theorem 5.5.2")
    found = {}
    for a in horizon:
        mp.mp.dps = 60
        _, tau, xa, xb, steps, hist = follow(LO, 2 * gam[a - 1], 2 * gam[a])
        mp.mp.dps = 150
        g = ((xb - xa) / 2) ** 2
        xs, ts = solve_fold(HI, (xa + xb) / 2, tau - g / 2)
        inside = xa < xs < xb and tau - g < ts < tau
        found[a] = (xs / 2, ts, inside, steps, hist)
        print(f"   zeros {a},{a + 1}: followed {steps} steps to tau = {mp.nstr(tau, 8)}, gap {mp.nstr(xb - xa, 4)} in x; "
              f"fold at height {mp.nstr(xs / 2, 15)}, tau* = {mp.nstr(ts, 15)}")
    q.ok("B1", all(f[2] for f in found.values()),
       "every fold lies between the two zeros followed to it, within the heat time their gap predicts (g/2 to leading order)")
    kept_folds = {int(a): p for a, p in plane("folds").items()}
    apart = lambda labels: max(max(abs(mp.mpf(kept_folds[a][0]) - found[a][0]), abs(mp.mpf(kept_folds[a][1]) - found[a][1])) for a in labels)
    d1, d2 = apart(FIRST), apart(LATER)
    q.ok("B2", set(FIRST) <= set(kept_folds) and d1 < mp.mpf("1e-9"), f"the {len(FIRST)} stored folds below height 61 (twos {', '.join(str(a) for a in FIRST)}) are the regenerated ones (largest difference {mp.nstr(d1, 2)})")
    q.ok("B3", sorted(kept_folds) == horizon and d2 < mp.mpf("1e-9"),
         f"every stored fold carries the label of the two followed to it; the {len(LATER)} in heights 60 to 100 (twos {', '.join(str(a) for a in LATER)}) are the regenerated ones (largest difference {mp.nstr(d2, 2)})")
    # the closing twos the rule rejects (e < 1 at tau = 0, but not the lesser gap of both their zeros): followed down to tau = -20
    closing = [j + 1 for j in range(12, 28) if 0 < 1 - (gam[j + 1] - gam[j]) / 2 * (v[j + 1] - v[j]) < 1]
    rejected = [a for a in closing if a not in horizon]
    fate = {}; later = {}
    for a in rejected:
        status, tau, xa, xb, steps, hist = follow(LO, 2 * gam[a - 1], 2 * gam[a], tau_min=mp.mpf(-20))
        partner = min(found, key=lambda b: abs(found[b][1] - tau))
        if status == "fold":                      # a fold of its own after all: solve it, and require it between the two zeros followed
            gg = ((xb - xa) / 2) ** 2
            xs, ts = solve_fold(HI, (xa + xb) / 2, tau - gg / 2)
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
    q.ok("B4", rejected == [17, 20] and all(b4(a, f) for a, f in fate.items()) and fate[17][0] == "fold" and fate[20][0] == "stalled",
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
    q.ok("D1", closes and all(r[7] for r in rows),
       f"on the actual history of each of the {len(rows)} folds the gap only closes, and the fold lies in the enclosure the error-propagation law "
       f"gives from tau = 0 data and the bracket sup|R - R_0| read along that history (widest enclosure {mp.nstr(max(r[3] - r[2] for r in rows), 3)} in heat time)")
    shares = [r[9] for r in rows]
    q.ok("D2", sum(1 for r in rows if not r[8]) >= 8 and mp.mpf("0.1") < min(shares) and max(shares) < mp.mpf("0.3"),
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
    q.ok("C1", agree, "the two grids (steps 0.04 and 0.03 in x, different origins) count the same real zeros at every heat time, at the same places to 1e-3")
    q.ok("C2", counts["0"] == exact0 and exact0 == (13, [16, 23, 27]) and len(refined) == 79 and d0 < mp.mpf(10) ** -20,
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
    q.ok("C3", plane("survivors") == json.loads(json.dumps(survivors_out)), "the stored window counts are the regenerated ones")
    # the count against the folds: below height 60 a zero leaves the axis only at a fold found above (or by drifting past 60)
    lost = {t: 13 - below[t] for t in below}
    by_fold = {t: 2 * sum(1 for a in (2, 4, 7, 9) if found[a][1] > mp.mpf(t)) for t in below}
    drift = {t: lost[t] - by_fold[t] for t in below}
    q.ok("C4", all(0 <= d <= 3 for d in drift.values()) and drift["-0.5"] == 0,
       f"below height 60 the zeros lost at each heat time are the folded twos plus those that have drifted above 60: lost {lost}, folded {by_fold}")
    # the later fold of 17,18 seen by the grid, with no following: two real zeros beside its height just above tau*, none just below
    h17, t17 = later[17]
    def beside(t):
        return [z / 2 for z in real_zeros(HI, t, 2 * h17 - 3, 2 * h17 + 3, mp.mpf("0.01"))]
    up, down = beside(t17 + mp.mpf("0.004")), beside(t17 - mp.mpf("0.006"))
    q.ok("C5", len(up) == 2 and len(down) == 0 and up[0] < float(h17) < up[1],
       f"the fold of 17,18 on the grid: at tau* + 0.004 two real zeros at heights {[round(z, 3) for z in up]} about {mp.nstr(h17, 6)}; at tau* - 0.006 none within 1.5 of it")
    if write:
        new = {"zeros": zeros_out, "folds": {str(a): [mp.nstr(found[a][0], 15), mp.nstr(found[a][1], 15)] for a in horizon}, "survivors": survivors_out}
        json.dump(new, open(os.path.join(HERE, PLANE), "w"))
        print(f"   written: {PLANE}")
    print(f"time {time.time() - t0:.0f}s")
    return q.res


GROUPS = {"folds": group_folds, "row": group_row, "horizon": group_horizon, "universal": group_universal,
          "times": group_times, "ledger": group_ledger, "mirror": group_mirror,
          "balance": group_balance, "point": group_point, "zipper": group_zipper,
          "envelope": group_envelope, "residual": group_residual, "flow": group_flow, "level": group_level, "propagation": group_propagation, "rebuild": group_rebuild}


def main(argv):
    write = "--write" in argv
    names = [a for a in argv if a != "--write"] or list(GROUPS)
    unknown = [a for a in names if a not in GROUPS]
    if unknown or (write and names != ["rebuild"]):
        print(f"usage: heat_plane.py [{' | '.join(GROUPS)}]   or   heat_plane.py rebuild --write   (got: {' '.join(argv)!r})")
        return 2
    res = []
    for name in names:
        print(f"--- {name}", flush=True)
        res += GROUPS[name](True) if write else GROUPS[name]()
    print(f"{sum(res)} of {len(res)} lines pass")
    return 0 if write or (res and all(res)) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
