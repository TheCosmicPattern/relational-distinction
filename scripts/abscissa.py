#!/usr/bin/env python3
"""Where the zeros sit, read nine ways: one file, nine groups of checks (sections 3, 5.3, 5.5 and 8.1).

Manuscript: Theorem F (the abscissa beta_* = sup Re rho is the reciprocal root growth of the order ladder),
Theorem 1' (the window and the height only fix which order is read), Theorem N (the Hankel signature counts
off-axis pairs).

The subject is one question, "is any zero off the line Re s = 1/2?", and the readings that would answer yes:

    ladder      the rungs A_j(s) = sum_p res_p / (s - p)^(j+1) are the Taylor coefficients of one function F(s - z);
                its radius in z is the distance from s to the nearest singularity
    intercept   along Re s = sigma that radius is sigma - beta_*: slope one in sigma, intercept beta_*
    order       the same rung read at a real point (nearest: the pole at 0) and on the line (nearest: a zero)
    balance     the line reading follows a planted off-line quadruple; the point reading does not see it
    carrier     t = ((rho - 1/2) / i)^2 sorts zeros found by root-finding into four cells; off the line is K \\ H
    field       the Hankel form of a conjugation-closed measure has one negative direction per off-axis pair
    discriminant  the tower at full order is the discriminant: sign and inertia of the Hankel form, exactly
    pair        the first failing order of a tower when one conjugate pair has left the axis: an exact law
    window      Theorem 1': any window [Y, Y^(1+lam)] carries the criterion, with the rate c(lam) > 0

    python3 abscissa.py            every group
    python3 abscissa.py ladder     one group: ladder | intercept | order | balance | carrier | field | discriminant | pair | window

What the groups share is defined once, above them:
  - the ten lowest ordinates, read from the stored heat plane (heat_plane.json, the zeros);
  - the pole model: zeros placed at 1/2 +- i gamma_k, an off-line quadruple (1/2 +- eps) +- i gamma_k planted at every
    height or at one, and a unit pole at 0.  Groups ladder and intercept take that pole simple, as the actual F has it
    (residue log 2 pi; manuscript, section 3); groups order and balance take it double, which puts the factor
    (j+1)/(j+2) into the point reading.  The line readings do not depend on which;
  - the two line readings.  `read_each` takes the ratio of rungs at each zero height and keeps the largest read-off;
    `read_sup` takes the largest rung over the heights first and then one ratio.  They agree in the limit of the
    order; at a finite order the first converges slowly where two zeros are nearly equidistant from the reading
    point (G3b) and the second oscillates when the largest rung changes height between orders (O2);
  - "order j" always means the ratio of rungs j and j + 1;
  - the negative index of a Hankel form (groups carrier and field), and beside it the exact route: Gaussian rationals,
    an exact determinant, and the inertia of a rational symmetric matrix from its characteristic polynomial (groups
    field and discriminant).

Groups ladder (after its first lines), intercept, order and balance are MODEL checks: the zeros are placed by hand.
Groups field, discriminant and pair are exact or high-precision checks of a law on small measures.  Group carrier
reads zeros of zeta and of the Davenport-Heilbronn function found by root-finding.

Needs mpmath.  Each check prints [PASS] or [FAIL]; the exit code is nonzero if any line failed.
"""
import math
import sys
from decimal import Decimal
from fractions import Fraction as Fr

import mpmath as mp

from heat_plane import Lines, plane, row_time_below
from verify_obstruction_transfer_exact import G, inertia, lcg   # the one exact algebra: Gaussian rationals, exact inertia, the fixed generator

if not __debug__:
    raise SystemExit("abscissa.py: refusing to run under python -O")


# ----------------------------------------------------------------------------------------------- shared: the model

def ordinates(count=10):
    """The lowest `count` ordinates gamma_k, from the stored zeros."""
    return [mp.mpf(z["gamma"]) for z in plane("zeros")[:count]]


def half():
    return mp.mpf(1) / 2


def model_poles(gam, eps=0, only=None):
    """Zeros of the model.  eps = 0: the pair 1/2 +- i gamma at every height.  eps > 0: the quadruple
    (1/2 +- eps) +- i gamma, at every height or, if `only` is given, at that one height (index from 0)."""
    out = []
    for k, g in enumerate(gam):
        if eps and (only is None or k == only):
            out += [half() + eps + 1j * g, half() + eps - 1j * g, half() - eps + 1j * g, half() - eps - 1j * g]
        else:
            out += [half() + 1j * g, half() - 1j * g]
    return out


def rung(s, j, poles, pole_order):
    """A_j(s) = (-1)^j F^(j)(s) / j! for F with unit simple poles at `poles` and a unit pole of the given order at 0."""
    at_zero = 1 / s ** (j + 1) if pole_order == 1 else (j + 1) / s ** (j + 2)
    return sum(1 / (s - p) ** (j + 1) for p in poles) + at_zero


def radius(s, j, poles, pole_order):
    """|A_j / A_(j+1)| at s: tends to the distance from s to the nearest pole."""
    return abs(rung(s, j, poles, pole_order) / rung(s, j + 1, poles, pole_order))


def read_each(sig, j, poles, pole_order, gam):
    """Line reading, ratio first: sigma - radius at each zero height, the largest kept."""
    return max(sig - radius(sig + 1j * g, j, poles, pole_order) for g in gam)


def sup_rung(sig, j, poles, pole_order, gam):
    return max(abs(rung(sig + 1j * g, j, poles, pole_order)) for g in gam)


def read_sup(sig, j, poles, pole_order, gam):
    """Line reading, largest rung first: sigma - sup|A_j| / sup|A_(j+1)| over the zero heights."""
    return sig - sup_rung(sig, j, poles, pole_order, gam) / sup_rung(sig, j + 1, poles, pole_order, gam)


def negative_index(atoms, weights, size):
    """Number of negative eigenvalues of the size x size Hankel matrix of the measure sum_k w_k delta_(t_k).
    The measure is closed under conjugation, so its moments are real; their imaginary parts (rounding only) are
    checked to vanish before they are dropped."""
    moments = [mp.fsum(w * t ** k for t, w in zip(atoms, weights)) for k in range(2 * size - 1)]
    assert all(abs(mp.im(m)) < mp.mpf(10) ** (8 - mp.mp.dps) for m in moments), "moments must be real"
    H = mp.matrix(size, size)
    for a in range(size):
        for b in range(size):
            H[a, b] = mp.re(moments[a + b])
    return sum(1 for e in mp.eigsy(H, eigvals_only=True) if e < -mp.mpf(10) ** -20)


# ----------------------------------------------------------------------------------------------- shared: exact route

def det_exact(M):
    """Exact determinant of a rational matrix by Bareiss fraction-free elimination (every division is exact)."""
    A = [row[:] for row in M]
    n, sign, prev = len(A), 1, Fr(1)
    for k in range(n - 1):
        if A[k][k] == 0:
            r = next((r for r in range(k + 1, n) if A[r][k] != 0), None)
            if r is None:
                return Fr(0)                        # column k is zero on and below the diagonal: singular
            A[k], A[r] = A[r], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) / prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]


def shown(v, dps=5):
    """An exact rational to dps significant digits, rounded exactly (for display only)."""
    if v == 0:
        return "0"
    sign, a = ("-" if v < 0 else ""), abs(Fr(v))
    e = len(str(a.numerator)) - len(str(a.denominator))         # made exact below: 10^e <= a < 10^(e+1)
    if a < Fr(10) ** e:
        e -= 1
    if a >= Fr(10) ** (e + 1):
        e += 1
    m = round(a / Fr(10) ** (e - dps + 1))                      # exact rounding of the rational (half to even)
    if m == 10 ** dps:
        m //= 10; e += 1
    d = str(m)
    if min(-(dps // 3), -5) < e < dps:
        d = ("0" * (-e) + d) if e < 0 else d
        split = 1 if e < 0 else e + 1
        return sign + d[:split] + "." + d[split:]
    return sign + d[0] + "." + d[1:] + f"e{e:+}"


def exact_scene(real, pairs):
    """real: (t, w) rational; pairs: (t, w) Gaussian rational, each also taken with its conjugate.  Returns the full-order
    Hankel matrix of the moments, its determinant by elimination, and the Cauchy-Binet product prod w * prod (t_i - t_j)^2
    computed in Q(i) (None if that product is not real)."""
    atoms, wts = [], []
    for t, w in real:
        atoms.append(G(t)); wts.append(G(w))
    for t, w in pairs:
        atoms += [t, t.conj()]; wts += [w, w.conj()]
    n = len(atoms)
    cz = [sum((wj * tj ** k for wj, tj in zip(wts, atoms)), G(0)) for k in range(2 * n)]
    if any(v.b != 0 for v in cz):
        raise SystemExit("a moment is not real: the conjugate weights were not paired")
    c = [v.a for v in cz]
    H = [[c[i + j] for j in range(n)] for i in range(n)]
    rz = G(1)
    for w in wts:
        rz = rz * w
    for i in range(n):
        for j in range(i + 1, n):
            rz = rz * (atoms[i] - atoms[j]) ** 2
    return H, det_exact(H), (rz.a if rz.b == 0 else None)


# ----------------------------------------------------------------------------------------------- group: ladder

def group_ladder():
    """Theorem F's generating identity: A_j(s) = (-1)^j F^(j)(s) / j!, so sum_j A_j(s) z^j = F(s - z) inside the disc
    |z| < (distance from s to the nearest singularity of F; for the F of section 1, the pole at 0 and the zeros), and
    the series diverges outside it.  G1 checks the ladder on an actual function: for xi'/xi, whose poles are exactly the
    zeros of zeta, the Taylor coefficients computed from zeta, zeta' and digamma
    equal the pole sum over the zeros plus the Riemann-von Mangoldt tail; a planted off-line zero is the failing twin.
    (The F of section 1 has the same poles with other residues; the law is the same.)  The rest is on the model, pole
    at 0 simple: at a real point s = sigma the radius is the distance to the pole at 0 (the point reading); along the
    line Re s = sigma it is the distance to the nearest zero, sigma - max Re rho (the line reading), read at every zero
    height, because a single height can miss an off-line zero at another height (G4b).  Conclusive form: RH holds
    exactly when the singularity of the one flow nearest the critical line lies on it, beta_* = max Re rho = 1/2.
    Coordinates: z (order), tau (heat), x (position) are three coordinates of the one F; beta_* is a property of its
    singularities and is read the same in each."""
    q = Lines()
    mp.mp.dps = 30

    def Lxi(s):
        return 1 / s + 1 / (s - 1) - mp.log(mp.pi) / 2 + mp.digamma(s / 2) / 2 + mp.zeta(s, derivative=1) / mp.zeta(s)
    s1 = mp.mpc(2, 20); count = 50; orders = range(2, 7); moved = 3; moved_to = mp.mpf("0.51")
    tc = mp.taylor(Lxi, s1, orders[-1])
    zs = [mp.zetazero(n).imag for n in range(1, count + 1)]
    cut = (zs[-1] + mp.zetazero(count + 1).imag) / 2
    on = [half() + 1j * g for g in zs] + [half() - 1j * g for g in zs]
    off = [p for p in on if abs(p.imag) != zs[moved - 1]] + [mp.mpc(moved_to, zs[moved - 1]), mp.mpc(moved_to, -zs[moved - 1])]
    rel = []; twin = []
    for j in orders:
        A = (-1) ** j * tc[j]
        tail = mp.quad(lambda t: (1 / (s1 - half() - 1j * t) ** (j + 1) + 1 / (s1 - half() + 1j * t) ** (j + 1)) * mp.log(t / (2 * mp.pi)) / (2 * mp.pi), [cut, mp.inf])
        rem = abs(A - sum(1 / (s1 - p) ** (j + 1) for p in on) - tail)
        rel.append(rem / abs(tail)); twin.append(abs(A - sum(1 / (s1 - p) ** (j + 1) for p in off) - tail) / rem)
    q.ok("G1", max(rel) < mp.mpf("0.005"),
         f"ladder of xi'/xi at s = {int(s1.real)}+{int(s1.imag)}i, j = {orders[0]}..{orders[-1]}: Taylor coefficients (from zeta, zeta', digamma) = pole sum over {count} zeros + von Mangoldt tail; "
         f"what remains is at most {mp.nstr(max(rel), 2)} of the tail (the tail's own smoothing error)")
    q.ok("G1-twin", min(twin) > 10 ** 5, f"failing twin rejected - with zero {moved} planted at Re {mp.nstr(moved_to, 3)} the mismatch grows by a factor of at least {mp.nstr(min(twin), 3)}")

    mp.mp.dps = 40
    gam = ordinates(); P = model_poles(gam); simple = 1
    F = lambda s: sum(1 / (s - p) for p in P) + 1 / s
    # G1m.  Domain: |z| below the radius (the pole at 0 seen from the real point s0): the partial sums converge to F(s0 - z).
    # Edge: z just outside the disc: the partial sums diverge, growing by (z / s0)^(n2 - n1) between n1 and n2 terms, while
    # F(s0 - z) itself is finite.
    s0 = mp.mpf(4); inside = (mp.mpf("0.7"), mp.mpf("3.2"), mp.mpf("-3.2")); terms = 400
    dom = max(abs(sum(rung(s0, j, P, simple) * z ** j for j in range(terms)) - F(s0 - z)) for z in inside)
    zo = mp.mpf("4.4"); n1, n2 = 80, 120
    part = lambda n: sum(rung(s0, j, P, simple) * zo ** j for j in range(n))
    grow = abs(part(n2) - F(s0 - zo)) / abs(part(n1) - F(s0 - zo)); predicted = (zo / s0) ** (n2 - n1)
    q.ok("G1m", dom < mp.mpf(10) ** -30 and abs(grow / predicted - 1) < mp.mpf("0.05"),
         f"domain: inside the disc |z| < {mp.nstr(s0, 3)} (z = {', '.join(mp.nstr(z, 3) for z in inside)}; {terms} terms) sum_j A_j({mp.nstr(s0, 3)}) z^j = F({mp.nstr(s0, 3)} - z) to {mp.nstr(dom, 2)}; "
         f"edge: at z = {mp.nstr(zo, 3)}, outside, the partial-sum error grows by {mp.nstr(grow, 5)} from {n1} to {n2} terms (predicted ({mp.nstr(zo / s0, 3)})^{n2 - n1} = {mp.nstr(predicted, 5)}): "
         "the ladder is F(s - z) only inside the disc")

    j_point = 89
    rad_pt = radius(s0, j_point, P, simple)
    q.ok("G2", abs(rad_pt - s0) < mp.mpf("1e-6"),
         f"model: at the real point s = {mp.nstr(s0, 3)} the z-radius is the distance to the nearest singularity, the pole at 0; measured {mp.nstr(rad_pt, 12)} at order {j_point} (the point reading)")

    j_line = 159; devs = []
    for sig in (mp.mpf(4), mp.mpf(6)):
        rd = read_each(sig, j_line, P, simple, gam); devs.append(abs(rd - half()))
        print(f"   line Re s = {int(sig)}: largest sigma - radius over the {len(gam)} zero heights (order {j_line}) = {mp.nstr(rd, 12)}")
    q.ok("G3", max(devs) < mp.mpf("1e-3"), f"model: along Re s = 4 and 6 the read-off max Re rho is 1/2 at order {j_line} (deviations {', '.join(mp.nstr(d, 3) for d in devs)}): the fold")
    far = mp.mpf(10); j_high = 1199; a = len(gam) - 2
    r_far = read_each(far, j_line, P, simple, gam); r_far_high = read_each(far, j_high, P, simple, gam)
    print(f"[RECORD] G3b: at Re s = {int(far)} the same order-{j_line} reading over all {len(gam)} heights gives {mp.nstr(r_far, 8)}, not 1/2; at order {j_high} it gives {mp.nstr(r_far_high, 8)} "
          f"-- a convergence measurement, not a check: where two zeros are nearly equidistant from the reading point (gamma_{a + 1}, gamma_{a + 2}: "
          f"{mp.nstr(far - half(), 3)} against {mp.nstr(abs(far + 1j * gam[a] - (half() + 1j * gam[a + 1])), 3)}) "
          "the ratio converges slowly; the order needed grows with sigma; a reading at gamma_1 alone does not show this")

    eps = mp.mpf("0.2"); sig = mp.mpf(4)
    rd0 = read_each(sig, j_line, model_poles(gam, eps, only=0), simple, gam)
    q.ok("G4", abs(rd0 - (half() + eps)) < mp.mpf("1e-6"), f"control: plant an off-axis quadruple at Re 1/2 +- {mp.nstr(eps, 2)}, height gamma_1; the read-off becomes {mp.nstr(rd0, 10)} = 1/2 + eps")
    k = 6; Pk = model_poles(gam, eps, only=k)
    one = sig - radius(sig + 1j * gam[0], j_line, Pk, simple); allh = read_each(sig, j_line, Pk, simple, gam)
    q.ok("G4b", abs(one - half()) < mp.mpf("1e-3") and abs(allh - (half() + eps)) < mp.mpf("1e-6"),
         f"failing twin rejected - with the quadruple planted at gamma_{k + 1}, reading at t = gamma_1 alone returns {mp.nstr(one, 8)} (misses it); reading at every zero height returns {mp.nstr(allh, 10)}")
    return q.res


# ----------------------------------------------------------------------------------------------- group: intercept

def group_intercept():
    """beta_* as a continuous conserved intercept.  Along Re s = sigma the radius of F(s - z) is sigma - beta_*: affine in
    sigma with slope one.  The heat coordinate reads the same condition: an off-axis pair at offset eps is the far side
    of a fold at tau* = ln cosh(pi rho eps) / (pi rho)^2, continuous in eps with tau*(0) = 0, so on the axis means no
    fold at tau >= 0 (row law below a fold, heat_plane.py); the position coordinate moves the whole zero set together
    (heat_plane.py, group flow).  Model, pole at 0 simple, one height (gamma_1), a grid of sigma."""
    mp.mp.dps = 40
    q = Lines()
    gam = ordinates(); P = model_poles(gam); simple = 1; j = 148
    lo, hi, per = 2, 12, 4
    grid = [mp.mpf(lo) + mp.mpf(k) / per for k in range((hi - lo) * per + 1)]
    line_radius = lambda sig, poles: radius(sig + 1j * gam[0], j, poles, simple)
    rvals = [line_radius(s, P) for s in grid]
    slopes = [(rvals[i + 1] - rvals[i]) / (grid[i + 1] - grid[i]) for i in range(len(grid) - 1)]
    dev_s = max(abs(s - 1) for s in slopes); dev_c = max(abs(s - r - half()) for s, r in zip(grid, rvals))
    q.ok("A1", dev_s < mp.mpf("1e-6"),
         f"model: dr/dsigma = 1 at the {len(slopes)} grid steps of sigma in [{lo}, {hi}] at order {j} (max dev {mp.nstr(dev_s, 2)}) -- the radius to the line moves affinely with sigma")
    q.ok("A2", dev_c < mp.mpf("1e-6"),
         f"model: the intercept sigma - r(sigma) = 1/2 at all {len(grid)} grid points (max dev {mp.nstr(dev_c, 2)}); "
         "the 1/2 is where the model's zeros were placed -- D1 is the twin that moves it")
    off = mp.mpf("0.3")
    print(f"[RECORD] B1: tau*({mp.nstr(off, 2)}) = {mp.nstr(row_time_below(gam[0], off), 4)} at the height of gamma_1 from the row-law closed form (even in eps, 0 with slope 0 at eps = 0) -- not checked here: "
          "its scope test against the actual zeros is heat_plane.py envelope, V1 and V5, and row, R5")
    print("[RECORD] B2: the z-intercept 1/2 (A2) and tau*(0) = 0 (B1) are the same on-axis condition read in two coordinates -- a statement joining A2 and B1, not a computation")
    eps = mp.mpf("0.2"); P2 = model_poles(gam, eps, only=0); stride = 2 * per
    at = range(0, len(grid) - stride, stride)
    ic2 = [grid[i] - line_radius(grid[i], P2) for i in at]
    sl2 = [(line_radius(grid[i + stride], P2) - line_radius(grid[i], P2)) / (grid[i + stride] - grid[i]) for i in list(at)[:3]]
    dD = max(abs(c - (half() + eps)) for c in ic2); dS = max(abs(s - 1) for s in sl2)
    q.ok("D1", dD < mp.mpf("2e-3") and dS < mp.mpf("2e-3"),
         f"control: an off-axis quadruple at 1/2 +- {mp.nstr(eps, 2)}, height gamma_1, moves the intercept to {mp.nstr(ic2[0], 8)} = 1/2 + eps (max dev {mp.nstr(dD, 2)} at {len(ic2)} grid points; slope 1 to {mp.nstr(dS, 2)}: "
         f"its mirror at 1/2 - eps interferes at order {j}) -- the intercept reads where the zeros are")
    return q.res


# ----------------------------------------------------------------------------------------------- group: order

def group_order():
    """Order is what is read; the window [Y, Y^(1+lam)] and the height sigma only fix which order j ~ sigma U / a
    (Theorem 1').  Two readings of the same rung at the same order:
        average first   A_j(sigma)                      nearest pole to the point sigma (the pole at 0)
        fold first      sup_k |A_j(sigma + i gamma_k)|  nearest pole to the line Re s = sigma (a zero)
    and 1/2 = sigma - (fold rate), with no window ratio and no special sigma in it.  The fold is the whole content: it
    turns the reading of the real point into a reading of the line.  The line is read at the ten zero heights
    t = gamma_k, where the line value peaks, not as a supremum over all t.  Model, pole at 0 double: the factor
    (j+1)/(j+2) that O1 reads is the model's; on the actual F, whose pole at 0 is simple, the point ratio tends to sigma
    without it (the actual F is also holomorphic at s = 1; manuscript, section 3).  The order read at each sigma is
    declared before the reading: j(sigma) = 22 sigma.  A planted off-line pair is the failing twin."""
    mp.mp.dps = 30
    q = Lines()
    gam = ordinates(); P = model_poles(gam); double = 2
    sig = mp.mpf(6); js = list(range(30, 91, 10))
    point = lambda s, j, poles=P: mp.re(rung(s, j, poles, double))
    rp = [point(sig, j) / point(sig, j + 1) for j in js]
    rl = [sig - read_sup(sig, j, P, double, gam) for j in js]
    print("   j      point-ratio (-> sigma)   line-ratio (-> sigma - 1/2)")
    for a, j in enumerate(js):
        print(f"   {j:3d}    {mp.nstr(rp[a], 8):16s}       {mp.nstr(rl[a], 8)}")
    d1 = max(abs(rp[a] - sig * (js[a] + 1) / (js[a] + 2)) for a in range(len(js)))
    q.ok("O1", d1 < mp.mpf("1e-6"), f"model: average first reads the model's double pole at 0 (the actual F's pole there is simple): point-ratio = sigma (j+1)/(j+2) to {mp.nstr(d1, 3)}, -> sigma = {int(sig)}; last three {', '.join(mp.nstr(v, 6) for v in rp[-3:])}")
    target = sig - half(); swing = max(abs(v - target) for v in rl[-3:])
    q.ok("O2", swing < mp.mpf("0.02"), f"fold first reads the line: line-ratio -> sigma - 1/2 = {mp.nstr(target, 3)} (last three {', '.join(mp.nstr(v, 6) for v in rl[-3:])}; they oscillate by up to {mp.nstr(swing, 3)} because the largest rung can change height between orders)")
    per_sigma = 22
    jof = lambda s: int(per_sigma * s)
    got = read_sup(sig, jof(sig), P, double, gam)
    q.ok("O3", abs(got - half()) < mp.mpf("0.005"), f"1/2 read off as sigma - (fold rate) at the declared order {jof(sig)}: {mp.nstr(got, 8)}, with no window and no special sigma in it")
    carriers = (mp.mpf(4), mp.mpf(6), mp.mpf(10))
    reads = [(s, jof(s), read_sup(s, jof(s), P, double, gam)) for s in carriers]
    spread = max(h for _, _, h in reads) - min(h for _, _, h in reads)
    q.ok("O4", all(abs(h - half()) < mp.mpf("0.005") for _, _, h in reads), f"sigma = {', '.join(str(int(s)) for s in carriers)} at orders {per_sigma} sigma read the line back: " + ", ".join(f"{mp.nstr(h, 7)} (sigma {int(s)}, order {j})" for s, j, h in reads) + f"; spread {mp.nstr(spread, 3)}")
    low_order = jof(carriers[0]); low = read_sup(carriers[-1], low_order, P, double, gam)
    print(f"[RECORD] O4b: at sigma = {int(carriers[-1])} the order {low_order} that serves sigma = {int(carriers[0])} reads {mp.nstr(low, 7)} -- a measurement, not a check: sigma sets the order")
    # O5.  The fold max(r, 0) = (r + |r|) / 2.  Domain: r != 0, where it has slope 0 (r < 0) or 1 (r > 0), by central
    # differences against the definition.  Edge: the seam r = 0, where the central difference is 1/2, neither one-sided
    # slope: the fold has a corner there and no slope continues across it (the heat-side seam dg/dtau = 2 at g = 0 is
    # the same corner in t, t^2 = 2 (tau - tau*)).
    fold = lambda r: (r + abs(r)) / 2
    hh = mp.mpf(10) ** -12; away = mp.mpf("0.1")
    cd = lambda r: (fold(r + hh) - fold(r - hh)) / (2 * hh)
    agree = all(fold(r) == max(r, 0) for r in (-away, away, mp.mpf(0)))
    q.ok("O5", agree and abs(cd(-away)) < 1e-9 and abs(cd(away) - 1) < 1e-9 and abs(cd(mp.mpf(0)) - half()) < 1e-9,
         f"domain: off the seam (r = {mp.nstr(-away, 2)}, {mp.nstr(away, 2)}) the fold (r+|r|)/2 equals max(r,0) with slopes {mp.nstr(cd(-away), 3)} and {mp.nstr(cd(away), 3)}; "
         f"edge: at r = 0 the central difference is {mp.nstr(cd(mp.mpf(0)), 3)}, neither one-sided slope -- the kernel-side reflection has a corner, nothing continues across it")
    eps = mp.mpf("0.15"); k = 4; P2 = model_poles(gam, eps, only=k)
    tw = [read_sup(s, jof(s), P2, double, gam) for s in carriers]
    q.ok("O6", all(abs(h - (half() + eps)) < mp.mpf("0.005") for h in tw), f"failing twin read back - an off-line quadruple at Re 1/2 +- {mp.nstr(eps, 3)} (height gamma_{k + 1}) moves every read-off, at the same orders, to " + ", ".join(mp.nstr(h, 6) for h in tw) + " (1/2 is not returned)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: balance

def group_balance():
    """The line reading reports beta_* = max Re rho; the point reading is blind to it.  RH is beta_* = 1/2;
    equivalently every normalised gap is real and positive (zeros real in t = x^2 and on the line).  Plant the quadruple
    (1/2 +- eps) +- i gamma: the line read-off returns 1/2 + eps, the point read-off stays at the pole at 0.  The
    direction is one way: the line reading accounts for the point reading's blindness, not conversely (S4).  Model, pole
    at 0 double, the ten lowest ordinates with the zeros placed by hand (on the line, or moved off it), sigma = 6, one
    declared order; tolerance 0.02 with the measured deviations printed.  Failing twin: one off-line pair planted at a
    single height among on-line zeros must be read back (S6).  What the reading leaves out at a finite order is read
    in its turn (S7, S8): it holds the second pole on the same horizontal, which is the mirror zero when the scene
    has one."""
    mp.mp.dps = 30
    q = Lines()
    gam = ordinates(); double = 2; sig = mp.mpf(6); j = 110; tol = mp.mpf("0.02")
    beta = lambda poles: max(mp.re(p) for p in poles)
    line = lambda poles: read_sup(sig, j, poles, double, gam)
    point = lambda poles: sig - abs(mp.re(rung(sig, j, poles, double))) / abs(mp.re(rung(sig, j + 1, poles, double)))
    steps = [mp.mpf(e) for e in ("0", "0.05", "0.1", "0.15", "0.2")]
    rows = [(e, beta(model_poles(gam, e)), line(model_poles(gam, e))) for e in steps]
    for tag, (e, mx, f) in zip(("S1", "S2", "S3"), rows[::2]):
        q.ok(tag, abs(f - mx) < tol, f"model, all {len(gam)} heights at Re 1/2 +- {mp.nstr(e, 3)}: line read-off {mp.nstr(f, 6)} against max Re rho = {mp.nstr(mx, 4)} (deviation {mp.nstr(abs(f - mx), 3)})")
    u0 = point(model_poles(gam)); u2 = point(model_poles(gam, steps[-1])); at_zero = sig / (j + 2)
    q.ok("S4", abs(u0 - u2) < mp.mpf("0.01") and abs(u0 - at_zero) < tol,
         f"control (failing twin) - the point read-off is blind to the off-axis quadruples: {mp.nstr(u0, 5)} at eps = 0 and {mp.nstr(u2, 5)} at eps = {mp.nstr(steps[-1], 2)} both sit at the double pole at 0 "
         f"(sigma/(j+2) = {mp.nstr(at_zero, 5)}), moving by {mp.nstr(abs(u0 - u2), 2)}; only the line reading sees beta_*")
    dmax = max(abs(f - mx) for _, mx, f in rows)
    q.ok("S5", dmax < tol and all(rows[k][2] < rows[k + 1][2] for k in range(len(rows) - 1)),
         f"the line read-off tracks beta_* monotonically (deviation up to {mp.nstr(dmax, 3)} at order {j}): " + ", ".join(f"eps {mp.nstr(e, 3)}->{mp.nstr(f, 5)}" for e, _, f in rows))
    k = 6; e7 = mp.mpf("0.1"); P7 = model_poles(gam, e7, only=k); f7 = line(P7)
    q.ok("S6", abs(f7 - beta(P7)) < tol and abs(f7 - half()) > mp.mpf("0.05"), f"failing twin read back - one off-line quadruple at Re 1/2 +- {mp.nstr(e7, 2)}, height gamma_{k + 1}, the other {len(gam) - 1} heights on the line: line read-off {mp.nstr(f7, 6)} (max Re rho {mp.nstr(beta(P7), 3)}), not 1/2")
    # S7, S8: the remainder of the reading is itself a reading.  At a finite order the read-off is not beta: with the nearest
    # pole at distance d1 and the next one at the same height at distance d2, r = d1 / d2,
    #     sigma - sup|A_j| / sup|A_(j+1)| = beta - d1 r^(j+1) (1 - r) / (1 + r^(j+2))        (two unit poles on one horizontal),
    # so what the reading leaves out holds the position of the second pole.  Two scenes that the leading reading cannot
    # tell apart (both return beta) are told apart by it:
    #     moved   the zero at height gamma_5 moved off the line with its mirror: the next pole is the mirror, at 1 - beta;
    #     added   a pole added at beta while the on-line zero stays and no mirror is added: the next pole is at 1/2.
    # From three consecutive orders the remainder gives r (the ratio of successive differences) and beta (the limit), hence
    # the second pole sigma - (sigma - beta) / r.  In the moved scene the two readings sum to 1: the reflection is read, not
    # assumed.  Orders and tolerances are declared here, before the run; poles at other heights enter at their own r^(j+1).
    b = mp.mpf("0.65"); k5 = 4; low, high = 132, 220
    scenes = {"moved": (model_poles(gam, b - half(), only=k5), 1 - b),
              "added": (model_poles(gam) + [b + 1j * gam[k5], b - 1j * gam[k5]], half())}
    d1 = sig - b
    law = {}; rows7 = []
    for name, (P, second) in scenes.items():
        r = d1 / (sig - second)
        for order in (low, high):
            rem = b - read_sup(sig, order, P, double, gam)
            law[(name, order)] = (rem, abs(rem / (d1 * r ** (order + 1) * (1 - r) / (1 + r ** (order + 2))) - 1))
        rows7.append(f"{name}: remainder {mp.nstr(law[(name, low)][0], 4)} at order {low} (law to {mp.nstr(law[(name, low)][1], 2)}), {mp.nstr(law[(name, high)][0], 4)} at order {high} (law to {mp.nstr(law[(name, high)][1], 2)})")
    apart = law[("added", low)][0] / law[("moved", low)][0]
    q.ok("S7", all(law[(n_, low)][1] < mp.mpf("1e-3") and law[(n_, high)][1] < mp.mpf("1e-5") for n_ in scenes) and apart > 10,
         f"the remainder of the line reading is d1 r^(j+1) (1 - r) / (1 + r^(j+2)), r set by the next pole on the same horizontal -- " + "; ".join(rows7)
         + f". Both scenes read beta = {mp.nstr(b, 3)} to {mp.nstr(max(law[(n_, low)][0] for n_ in scenes), 2)} at order {low}; their remainders differ by a factor {mp.nstr(apart, 3)}")
    rows8 = []; found = {}
    for name, (P, second) in scenes.items():
        R = [read_sup(sig, high + i, P, double, gam) for i in range(3)]
        r_read = (R[2] - R[1]) / (R[1] - R[0])
        b_read = R[0] + (R[1] - R[0]) / (1 - r_read)
        partner = sig - (sig - b_read) / r_read
        found[name] = (b_read, partner, second)
        rows8.append(f"{name}: beta {mp.nstr(b_read, 7)}, second pole {mp.nstr(partner, 5)} (placed at {mp.nstr(second, 3)}), sum {mp.nstr(b_read + partner, 6)}")
    q.ok("S8", all(abs(v[0] - b) < mp.mpf("1e-5") and abs(v[1] - v[2]) < mp.mpf("1e-3") for v in found.values())
         and abs(sum(found["moved"][:2]) - 1) < mp.mpf("1e-3") and abs(sum(found["added"][:2]) - 1) > mp.mpf("0.1"),
         f"the remainder read at orders {high}, {high + 1}, {high + 2}: " + "; ".join(rows8)
         + " -- with the mirror in the scene the two readings sum to 1; with the on-line zero left in place they do not (the twin)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: carrier

def group_carrier():
    """Complement in a declared carrier (not a bit flip, and not a numeric 0).  K is the set of
    t = ((rho - 1/2) / i)^2 over the zeros read; H its real positive part (t > 0 real exactly when rho is on the line;
    t nonreal exactly when it is off it).  K \\ H (off the line) is kept apart from three other cells: an
    unresolved alias, a balanced zero t = 0 (a valid value, the equipoise), and out of domain.  On this carrier RH is |K \\ H| = 0, with any
    t = 0 kept in its own cell.  The carrier is read, not typed: the zeros are found by two-dimensional root-finding of
    zeta from starts off the line.  The failing twin is an actual function with an off-line zero (Davenport-Heilbronn:
    a functional equation, no Euler product): its carrier must show one off-line complement element."""
    mp.mp.dps = 30
    q = Lines()
    tol = mp.mpf(10) ** -15

    def on_line(t):
        return abs(mp.im(t)) <= tol * abs(t) and mp.re(t) > 0

    def cells(tvals):
        H = [t for t in tvals if on_line(t)]                                   # admitted: real and positive
        zero = [t for t in tvals if abs(t) <= tol]                             # balanced zero, kept apart
        return H, [t for t in tvals if t not in H and t not in zero], zero     # third: the complement K \ H
    to_t = lambda r: ((r - half()) / 1j) ** 2
    gam = ordinates(); start_re = mp.mpf("0.6")
    found = [mp.findroot(mp.zeta, mp.mpc(start_re, g)) for g in gam]
    K = [to_t(r) for r in found]
    H, comp, _ = cells(K)
    dev = max(abs(mp.re(r) - half()) for r in found); dev_h = max(abs(r.imag - g) for r, g in zip(found, gam))
    q.ok("N1", len(H) == len(gam) and not comp and dev_h < mp.mpf(10) ** -9,
         f"zeta, carrier read from {len(found)} zeros found from starts at Re {mp.nstr(start_re, 2)}: admitted |H| = {len(H)} (t real > 0), complement |K\\H| = {len(comp)}; "
         f"largest |Re rho - 1/2| = {mp.nstr(dev, 3)}; the heights found agree with the stored ordinates to {mp.nstr(dev_h, 2)}")
    kap = (mp.sqrt(10 - 2 * mp.sqrt(5)) - 2) / (mp.sqrt(5) - 1)
    dh = lambda s: (1 - 1j * kap) / 2 * mp.dirichlet(s, [0, 1, 1j, -1j, -1]) + (1 + 1j * kap) / 2 * mp.dirichlet(s, [0, 1, -1j, 1j, -1])
    z_off = mp.findroot(dh, mp.mpc("0.8085", "85.6993"))
    z_on = mp.findroot(dh, mp.mpc(start_re, "5.1"))                             # a zero of the same function on the line, for contrast
    KD = [to_t(z) for z in (z_on, z_off)]
    H2, comp2, _ = cells(KD)
    q.ok("N1-twin", len(comp2) == 1 and abs(dh(z_off)) < mp.mpf(10) ** -20,
         f"failing twin read back - Davenport-Heilbronn zeros at {mp.nstr(z_on, 8)} and {mp.nstr(z_off, 8)}: carrier gives |H| = {len(H2)}, |K\\H| = {len(comp2)} (t = {mp.nstr(KD[1], 6)} is not real)")
    print(f"[RECORD] N2: carrier balance D = |H| - |K\\H| = {len(H) - len(comp)} = 2|H| - |K excl. the balanced zero| -- not a check: it holds by the definition of the cells")
    third = mp.mpf("0.333")
    on_axis = [mp.mpf(1), half(), third, mp.mpf("0.2")]
    off_axis = [mp.mpf(1), half(), mp.mpc("0.3", "0.2"), mp.mpc("0.3", "-0.2")]
    unit = [mp.mpf(1)] * len(on_axis); size = 3
    n_on = negative_index(on_axis, unit, size); n_off = negative_index(off_axis, unit, size)
    q.ok("N3", n_on == 0 and n_off == 1, f"off-axis form: an excluded element is a conjugate pair (complex t); the Hankel signature counts it - {n_on} negative eigenvalues on the line, {n_off} with one pair off = |K\\H| "
         "(the count in full: group field; the exact form: group discriminant)")
    # N4.  Carrier-relative complement against a bit flip (1 - indicator of t real > 0).  Domain: carriers without a
    # balanced zero (zeta's, the twin's): the two agree.  Edge: zeta's carrier with t = 0 adjoined: the bit flip counts
    # one more than the carrier complement.
    bitflip = lambda Kc: [t for t in Kc if not on_line(t)]
    K0 = K + [mp.mpf(0)]
    agree = len(bitflip(K)) == len(cells(K)[1]) and len(bitflip(KD)) == len(cells(KD)[1])
    more = len(bitflip(K0)) - len(cells(K0)[1])
    q.ok("N4", agree and more == 1 and len(cells(K0)[2]) == 1,
         f"domain: with no balanced zero in the carrier the bit-flip and carrier-relative complements agree (zeta: {len(bitflip(K))} = {len(cells(K)[1])}; DH: {len(bitflip(KD))} = {len(cells(KD)[1])}); "
         f"edge: with t = 0 adjoined the bit flip counts {more} more -- it puts the balanced zero into the excluded cell; the carrier complement keeps it apart")
    # N5 (direction).  A modulus-only reader |t| against the reader of t.  Domain: an on-line carrier, |t| = t, nothing
    # lost.  Edge: the twin's carrier with the conjugate of its off-line t: equal modulus, so the pair is merged.
    KDp = KD + [mp.conj(KD[1])]
    distinct = lambda vals: len({mp.nstr(v, 12) for v in vals})
    seen, there = distinct([abs(t) for t in KDp]), distinct(KDp)
    q.ok("N5", distinct([abs(t) for t in K]) == distinct(K) and seen == there - 1,
         f"domain: on zeta's on-line carrier the modulus reader sees all {len(K)} values (|t| = t); edge: on the DH carrier with the conjugate pair it sees "
         f"{seen} values where there are {there} -- the pair stays an unresolved alias; direction: t fixes |t|, |t| does not fix t off the line "
         "(the line reading of group balance resolves it)")
    return q.res


# ----------------------------------------------------------------------------------------------- group: field

def group_field():
    """Theorem N's count on four small measures, by two routes.  On t = x^2 the involution is conjugation, with the real
    axis as its fixed set: a real atom is a fixed point, a pair {t, conj t} an orbit of size two.  For a
    conjugation-closed atomic measure the Hankel form of its moments has negative index
        n_- = (number of nonreal conjugate pairs) + (number of real atoms of negative weight),
    each pair giving one positive and one negative direction.  With the weights equal to the atoms, as on the even-site
    chain of section 5 (the measure sum_j t_j delta_(t_j)), n_- = 0 exactly when every atom is a positive real: the
    critical line.  (A negative real t would be a zero of zeta on (0, 1), excluded separately because zeta < 0 there.)
    Each measure is read twice: eigenvalues at 40 digits, and the exact inertia from the characteristic polynomial.
    This checks the form of the statement only; that the zeta measure has n_- = 0 is section 8.1, not computed here."""
    mp.mp.dps = 40
    q = Lines()
    third, fifth = Fr(1, 3), Fr(1, 5)
    cases = [
        ("F1", "four positive real atoms", [Fr(1), Fr(1, 2), third, fifth], [], 0, ""),
        ("F2", "two real atoms and one conjugate pair", [Fr(1), Fr(1, 2)], [G(Fr(2, 5), Fr(1, 5))], 1, ": one per pair"),
        ("F3", "two conjugate pairs", [], [G(Fr(3, 5), Fr(1, 10)), G(Fr(3, 10), Fr(1, 5))], 2, ""),
        ("F4", "a negative real atom with weight equal to itself", [Fr(1), Fr(1, 2), third, -fifth], [], 1,
         ") -- on the axis, yet not positive: the real axis is the fixed set, and positivity selects its positive half"),
    ]
    to_mp = lambda v: mp.mpf(v.numerator) / v.denominator
    index = {}
    for tag, what, real, pairs, expected, note in cases:   # four atoms, size four: full rank, so the index has saturated
        atoms = [to_mp(t) for t in real] + [z for p in pairs for z in (mp.mpc(to_mp(p.a), to_mp(p.b)), mp.mpc(to_mp(p.a), -to_mp(p.b)))]
        by_eigen = negative_index(atoms, atoms, len(atoms))
        exact = inertia(exact_scene([(t, t) for t in real], [(p, p) for p in pairs])[0])
        index[tag] = (by_eigen, 2 * len(pairs))
        tail = note if note.startswith(")") else note + ")"
        q.ok(tag, by_eigen == expected and exact == (len(atoms) - expected, 0, expected),
             f"{what}: n_- = {by_eigen} by eigenvalues and {exact[2]} by the exact inertia {exact} (expected {expected}{tail}")
    per_atom = all(index[tag][0] != index[tag][1] for tag in ("F2", "F3"))
    q.ok("F-twin", per_atom, f"counting one per off-axis atom instead of one per pair (which predicts {index['F2'][1]} and {index['F3'][1]}) is refuted")
    return q.res


# ----------------------------------------------------------------------------------------------- group: discriminant

def group_discriminant():
    """The tower at full order is the discriminant.  For N atoms t_j with weights w_j, the N x N Hankel determinant of
    the moments c_k = sum w_j t_j^k has a single Cauchy-Binet term:  det H_N = prod w_j * prod_(i<j) (t_i - t_j)^2.
    Conjugate pairs carry conjugate weights (so every moment is real); a pair contributes |w|^2 > 0 to prod w and one
    factor (t - conj t)^2 = -4 (Im t)^2 < 0 to the Vandermonde square.  Hence, for DISTINCT atoms, exactly,
        sign det H_N = (-1)^(number of off-axis pairs) * sign(prod of the REAL weights),
        n_-(H_N)     = (number of off-axis pairs) + (number of real atoms with negative weight),
    so with positive real weights (the even-site tower, w_j = t_j > 0 on the axis) the zeros of det in heat time are
    exactly the meetings and n_- is the number of off-axis pairs.  The edge of the law is a coincident atom (a meeting):
    det = 0 and the form loses a direction; a pair landing on the axis as a double atom loses its negative square.
    All arithmetic is exact: det by elimination and by the product formula (two routes); inertia from the exact
    characteristic polynomial."""
    q = Lines()
    R = Fr
    sign = lambda v: (v > 0) - (v < 0)
    c1 = G(R(1, 3), R(1, 7)); c2 = G(R(1, 6), R(1, 11))
    for tag, real, prs in (("D1", [R(1), R(1, 2), R(1, 3), R(1, 5)], []), ("D2", [R(1), R(1, 2)], [c1]), ("D3", [R(1)], [c1, c2])):
        H, det, rhs = exact_scene([(t, t) for t in real], [(t, t) for t in prs])
        npl, n0, nmi = inertia(H)
        q.ok(tag, det == rhs and n0 == 0 and nmi == len(prs) and sign(det) == (-1) ** len(prs),
             f"{len(real)} atoms on the axis, {len(prs)} pair(s) off it: det by elimination = product formula = {str(Decimal(shown(det, 6)))} (exact); "
             f"exact inertia (n+, n0, n-) = ({npl}, {n0}, {nmi})")

    def rr(g, lo=-6, hi=6, den=7):
        v = 0
        while v == 0:
            v = R(next(g) % (hi - lo + 1) + lo, next(g) % den + 1)
        return v
    seed, draws = 20261201, 60                       # declared before the run
    g = lcg(seed)
    law_sign = law_neg = law_det = tw_sign = tw_neg = tested = with_negw = 0
    for _ in range(draws):
        nr = next(g) % 4; npair = next(g) % 3
        if nr + 2 * npair == 0:
            nr = 1
        real = [(rr(g), rr(g)) for _ in range(nr)]
        if len({t for t, _ in real}) < nr:           # distinct atoms only: a coincidence is the edge (D4)
            continue
        prs = [(G(rr(g), rr(g, 1, 6)), G(rr(g), rr(g))) for _ in range(npair)]
        H, det, rhs = exact_scene(real, prs)
        npl, n0, nmi = inertia(H)
        negw = sum(1 for _, w in real if w < 0)
        sgn_w = sign(math.prod(w for _, w in real)) if real else 1
        tested += 1; with_negw += negw > 0
        law_det += det == rhs
        law_sign += sign(det) == (-1) ** npair * sgn_w
        law_neg += (n0 == 0 and nmi == npair + negw)
        tw_sign += sign(det) == (-1) ** npair        # twin: the sign law without sign(prod w)
        tw_neg += nmi == npair                       # twin: n_- = pairs, ignoring negative real weights
    q.ok("D5", law_det == law_sign == law_neg == tested and tested >= 50,
         f"{tested} random exact scenes (distinct atoms; up to 3 real, up to 2 conjugate pairs, weights of both signs): det = prod w * Vandermonde^2 in {law_det}, "
         f"sign det = (-1)^pairs sign(prod real w) in {law_sign}, n- = pairs + #negative real weights in {law_neg}")
    q.ok("D5-twin", tw_sign < tested and tw_neg < tested and with_negw > 0,
         f"failing twin rejected - the sign law with sign(prod w) dropped holds in only {tw_sign} of {tested}; n- = pairs alone in only {tw_neg} of {tested} "
         f"({with_negw} scenes carry a negative real weight): the weight sign is part of the law")
    # D4.  Domain: distinct atoms (D1-D5).  Edge: a coincident atom.  (i) two real atoms meet: det exactly 0, one zero
    # direction, n- unchanged; (ii) a conjugate pair landing on the axis becomes a double real atom: n- drops by exactly
    # one, n0 = 1; (iii) a near-meeting (atoms 10^-6 apart) is still inside the domain: no zero direction.
    Hm, dm, _ = exact_scene([(R(1), R(1)), (R(1, 2), R(1, 2)), (R(1, 2), R(1, 2))], [])
    Hp = exact_scene([(R(1), R(1))], [(G(R(1, 3), R(1, 7)), G(R(1, 3)))])[0]
    Hq, dq, _ = exact_scene([(R(1), R(1)), (R(1, 3), R(1, 3)), (R(1, 3), R(1, 3))], [])
    im_, ip_, iq_ = inertia(Hm), inertia(Hp), inertia(Hq)
    apart = R(1, 10 ** 6)
    inear = inertia(exact_scene([(R(1), R(1)), (R(1, 2), R(1, 2)), (R(1, 2) + apart, R(1, 2))], [])[0])
    q.ok("D4", dm == 0 and im_ == (2, 1, 0) and ip_[2] == 1 and dq == 0 and iq_ == (2, 1, 0) and inear[1] == 0,
         f"domain: distinct atoms (D1-D5), det != 0, no zero direction (near-meeting {apart} apart: inertia {inear}); "
         f"edge: two real atoms meeting give det = {dm} and inertia {im_} (one zero direction, n- unchanged); "
         f"a pair at 1/3 +- i/7 (inertia {ip_}) landing on the axis as a double atom gives det = {dq} and inertia {iq_}: its negative square is gone")
    return q.res


# ----------------------------------------------------------------------------------------------- group: pair

def group_pair():
    """The first failing order of a Hankel tower when one conjugate pair has left the real axis.  Real atoms t_j with
    weights w_j; a pair c, conj(c) with weights w_c, conj(w_c).  With K_n(x, y) = v(x)^T H_n^-1 v(y) (H_n the Hankel
    matrix of the real atoms alone, v(x) = (1, x, ..., x^(n-1))):
        det H_n(with pair) / det H_n(real) = |1 + w_c B_n|^2 - |w_c|^2 A_n^2,   A_n = K_n(c, conj c), B_n = K_n(c, c).
    So the first failing order is the least n with |w_c| A_n >= |1 + w_c B_n|.  Leading form for c = t0 + i eta:
    2 W eta^2 K11_n(t0) > 1, K11_n = sum_(k<n) p_k'(t0)^2 (W = Re w_c): close, not exact (L2)."""
    mp.mp.dps = 400
    q = Lines()
    top = 60; out = (6, 7); orders = 26
    atoms = [mp.mpf(1) / (j * j) for j in range(1, top + 1) if j not in out]
    t0 = (mp.mpf(1) / out[0] ** 2 + mp.mpf(1) / out[1] ** 2) / 2

    def run(s, eta):
        wr = [t ** (s + 1) for t in atoms]
        c = mp.mpc(t0, eta); wc = c ** (s + 1)
        mr = [mp.fsum(w * t ** k for t, w in zip(atoms, wr)) for k in range(2 * orders)]
        mfull = [mr[k] + 2 * mp.re(wc * c ** k) for k in range(2 * orders)]
        direct = law = lead = None
        for n in range(1, orders + 1):
            Hr = mp.matrix([[mr[i + j] for j in range(n)] for i in range(n)])
            Hf = mp.matrix([[mfull[i + j] for j in range(n)] for i in range(n)])
            if direct is None and mp.det(Hf) <= 0:
                direct = n
            vc = mp.matrix([c ** k for k in range(n)]); vb = mp.matrix([mp.conj(c) ** k for k in range(n)])
            sol = mp.lu_solve(Hr, vc)
            B = sum(vc[k] * sol[k] for k in range(n)); A = mp.re(sum(vb[k] * sol[k] for k in range(n)))
            if law is None and abs(wc) * A >= abs(1 + wc * B):
                law = n
            v1 = mp.matrix([k * mp.mpf(t0) ** (k - 1) if k else 0 for k in range(n)])
            K11 = sum(v1[k] * x for k, x in enumerate(mp.lu_solve(Hr, v1)))
            if lead is None and 2 * mp.re(wc) * eta * eta * K11 > 1:
                lead = n
            if direct and law and lead:
                break
        return direct, law, lead
    res = []
    shifts = (0, 1, 2); etas = ("1e-2", "3e-3", "1e-3", "3e-4", "1e-4", "3e-5")
    print(f"pair at t0 = (1/{out[0] ** 2} + 1/{out[1] ** 2})/2 among atoms 1/j^2 (j <= {top}, j != {out[0]}, {out[1]}); first failing order")
    print(" s   eta        direct   exact law   leading law")
    for s in shifts:
        for eta in etas:
            d, l, a = run(s, mp.mpf(eta)); res.append((d, l, a))
            print(f" {s}   {eta:8s}   {str(d):6s}   {str(l):9s}   {a}", flush=True)
    differ = sum(1 for d, _, a in res if d != a)
    q.ok("L1", all(d == l for d, l, _ in res), f"the exact law gives the directly computed order in all {len(res)} cases")
    q.ok("L2", differ > 0, f"control - the leading form is not exact: it differs in {differ} of {len(res)} cases")
    per = len(etas)
    q.ok("L3", all(res[i][0] <= res[i + 1][0] for s in range(len(shifts)) for i in range(per * s, per * s + per - 1) if res[i][0] and res[i + 1][0]),
         "the order does not fall as the pair approaches the axis")
    return q.res


# ----------------------------------------------------------------------------------------------- group: window

def group_window():
    """The one-sided window criterion (section 3, Theorem 1' and Corollary 1.1) for any window [Y, Y^(1+lam)].  The kernel
    K_j(u) = u^j e^(-s u) / j! is the density of a sum of j+1 equal exponentials.  With v = s u / j the mass is
    (v e^(1-v))^j: rate I(v) = v - 1 - ln v.  A window [a, (1+lam) a] in v has equal rates at both ends exactly when
    a = ln(1+lam)/lam, and then the mass outside is e^(-c j) with c(lam) = a - 1 - ln a.  The criterion holds for sigma
    with (sigma-theta)/(sigma-1) < e^c (outside the window |G(x)| << x log x suffices).
    Checks: the balanced placement by root-finding (a second route to the closed form); the rate by the incomplete
    gamma function; c(lam) > 0 certified by interval arithmetic for lam in [1e-4, 1e3] (a(lam) = ln(1+lam)/lam is
    decreasing and I is decreasing on (0, 1), so c >= I(a(lam_k)) on [lam_k, lam_(k+1)]); below 1e-4 the series
    c = lam^2/8 - lam^3/8 + 65 lam^4/576 - ..., in exact rational power-series arithmetic, against the direct value.
    The edge is an unbalanced window
    whose lower end sits at the mean (a = 1): there the outside mass no longer decays exponentially (W5-twin)."""
    mp.mp.dps = 40
    q = Lines()
    I = lambda v: v - 1 - mp.log(v)
    a_of = lambda lam: mp.log(1 + lam) / lam

    def outside(j, lo, hi):          # fraction of int u^j e^(-u) du outside [j lo, j hi]
        return mp.gammainc(j + 1, 0, j * lo, regularized=True) + mp.gammainc(j + 1, j * hi, mp.inf, regularized=True)
    lam = mp.mpf(1) / 2; a = a_of(lam); c = I(a)
    lams = (lam, mp.mpf(2), mp.mpf("0.1"))
    roots = [mp.findroot(lambda v: I(v) - I((1 + L) * v), (mp.mpf("0.05"), mp.mpf("0.999")), solver="anderson") for L in lams]
    dev = max(abs(rt - a_of(L)) for rt, L in zip(roots, lams))
    q.ok("W1", dev < mp.mpf(10) ** -30, f"balanced placement by root-finding I(v) = I((1+lam)v) at lam = {', '.join(mp.nstr(L, 3) for L in lams)} equals ln(1+lam)/lam to {mp.nstr(dev, 3)}; at lam = 1/2: a = {mp.nstr(a, 8)}, c = {mp.nstr(c, 8)}")
    js = (500, 2000, 8000, 32000)
    rates = [-mp.log(outside(j, a, (1 + lam) * a)) / j for j in js]
    q.ok("W2", abs(rates[-1] - c) < 3e-4 and all(rates[i] > rates[i + 1] for i in range(len(js) - 1)), f"measured -ln(mass outside)/j at j = {', '.join(str(j) for j in js)}: " + ", ".join(mp.nstr(v, 6) for v in rates) + f" -> c = {mp.nstr(c, 6)} (last gap {mp.nstr(rates[-1] - c, 3)})")
    e_lo, e_hi = mp.mpf(4) / 5, mp.mpf(6) / 5; cor = mp.mpf("0.008")          # Corollary 1.1's placement and constant
    src = [-mp.log(outside(j, e_lo, e_hi)) / j for j in js]
    q.ok("W3", abs(src[-1] - I(e_hi)) < 3e-4 and src[-1] < rates[-1] and cor < I(e_hi), f"control - the placement with ends 4/5, 6/5 has rates {mp.nstr(I(e_lo), 6)} and {mp.nstr(I(e_hi), 6)}; measured {mp.nstr(src[-1], 6)} at j = {js[-1]}, below the balanced {mp.nstr(c, 6)}; Corollary 1.1's constant is {mp.nstr(cor, 2)}")
    sig = lambda cc, th, g: (g * mp.exp(cc) - th) / (mp.exp(cc) - 1)          # least sigma with (sigma-theta)/(sigma-g) = e^c
    print(f"[RECORD] W4: sigma for every theta in (0,1): Corollary 1.1 constants (c = {mp.nstr(cor, 2)}, growth e^(2u)) {mp.nstr(sig(cor, 0, 2), 5)}; balanced with growth e^(u+): "
          f"{mp.nstr(sig(c, 0, 1), 4)}; at theta = 1/2: {mp.nstr(sig(c, mp.mpf(1) / 2, 1), 4)} -- not a check: values of the formula for sigma, compared with constants")
    print("   lam       a          c(lam)       lam^2/8     sigma (theta -> 0)")
    for L in ("2", "1", "0.5", "0.25", "0.1", "0.01"):
        l = mp.mpf(L); aa = a_of(l); cc = I(aa)
        print(f"   {L:6s} {mp.nstr(aa, 7):10s} {mp.nstr(cc, 6):12s} {mp.nstr(l * l / 8, 6):11s} {mp.nstr(sig(cc, 0, 1), 5)}")
    # W5: c(lam) > 0 on the whole range, certified by interval arithmetic on geometric cells (declared before the run):
    # a(lam) = ln(1+lam)/lam is decreasing and I is decreasing on (0, 1), so c >= I(a(lam_k)) on [lam_k, lam_(k+1)].
    iv = mp.iv; iv.dps = 30
    lo, hi, K = mp.mpf("1e-4"), mp.mpf(1000), 2000
    rq = (hi / lo) ** (mp.mpf(1) / K); worst = None; badcells = 0
    for k in range(K):
        l0 = iv.mpf(lo * rq ** k)
        ab = (iv.log(1 + l0) / l0).b                   # upper bound of a on the cell
        cl = mp.mpf((iv.mpf(ab) - 1 - iv.log(iv.mpf(ab))).a.a) if ab < 1 else mp.mpf(-1)
        badcells += not cl > 0
        worst = cl if worst is None else min(worst, cl)
    q.ok("W5", badcells == 0, f"c(lam) > 0 for every lam in [{mp.nstr(lo, 2)}, {mp.nstr(hi, 2)}]: interval lower bound positive on all {K} cells (least {mp.nstr(worst, 4)}); any window Y..Y^(1+lam) carries the criterion")
    # W5b: below that range, the series of c(lam) = a - 1 - ln a through lam^5 in exact rational arithmetic:
    #   a = sum_n (-1)^n lam^n/(n+1);  with b = a - 1 = O(lam),  ln a = sum_(m=1..5) (-1)^(m+1) b^m/m  (b^6 = O(lam^6) drops out)
    D = 6                                              # power series are coefficient lists mod lam^6
    mul = lambda p, r: [sum(p[i] * r[k - i] for i in range(k + 1)) for k in range(D)]
    b = [Fr(0)] + [Fr((-1) ** n, n + 1) for n in range(1, D)]
    log_, bm = [Fr(0)] * D, [Fr(1)] + [Fr(0)] * (D - 1)
    for m in range(1, D):
        bm = mul(bm, b)
        log_ = [x + Fr((-1) ** (m + 1), m) * y for x, y in zip(log_, bm)]
    coef = [x - y for x, y in zip(b, log_)][2:6]       # c(lam) = b - ln(1 + b)
    devs = []
    for L in ("1e-2", "1e-3", "1e-4"):
        l = mp.mpf(L); direct = I(a_of(l)); s3 = sum(mp.mpf(coef[k].numerator) / coef[k].denominator * l ** (k + 2) for k in range(3))
        devs.append((L, abs(direct - s3) / abs(mp.mpf(coef[3].numerator) / coef[3].denominator * l ** 5)))
    q.ok("W5b", coef[0] == Fr(1, 8) and all(dv < 1.1 for _, dv in devs), f"series c = {coef[0]} lam^2 + ({coef[1]}) lam^3 + {coef[2]} lam^4 + ({coef[3]}) lam^5 + ...; direct value minus three terms over the fourth: " + ", ".join(f"{L}: {mp.nstr(v, 5)}" for L, v in devs) + " (-> 1: the remainder is the next term); sigma ~ 8/lam^2")
    twin = [-mp.log(outside(j, mp.mpf(1), mp.mpf(3) / 2)) / j for j in (js[1], js[-1])]
    q.ok("W5-twin", twin[-1] < mp.mpf("1e-3") < c, f"failing twin rejected - the window placed at a = 1 decays at rate {mp.nstr(twin[-1], 3)} (j = {js[-1]}) -> 0, not c = {mp.nstr(c, 5)}")
    j, s = 2000, mp.mpf(30)                            # the kernel as a positive average in log-scale
    dens = lambda u: mp.exp(j * mp.log(u) - s * u - mp.loggamma(j + 1) + (j + 1) * mp.log(s))
    m1 = mp.quad(lambda u: u * dens(u), [0, j / s, 4 * j / s]); m2 = mp.quad(lambda u: u * u * dens(u), [0, j / s, 4 * j / s])
    q.ok("W6", abs(m1 - (j + 1) / s) < 1e-20 and abs(m2 - m1 ** 2 - (j + 1) / s ** 2) < 1e-20, f"K_j normalised is the density of a sum of j+1 exponentials of rate sigma: mean (j+1)/sigma, variance (j+1)/sigma^2 by quadrature (j = {j}, sigma = {mp.nstr(s, 3)})")
    return q.res


GROUPS = {"ladder": group_ladder, "intercept": group_intercept, "order": group_order, "balance": group_balance,
          "carrier": group_carrier, "field": group_field, "discriminant": group_discriminant, "pair": group_pair,
          "window": group_window}


def main(argv):
    names = argv or list(GROUPS)
    unknown = [a for a in names if a not in GROUPS]
    if unknown:
        print(f"usage: abscissa.py [{' | '.join(GROUPS)}]   (got: {' '.join(unknown)!r})")
        return 2
    res = []
    for name in names:
        print(f"--- {name}")
        res += GROUPS[name]()
    print(f"{sum(res)} of {len(res)} lines pass")
    return 0 if res and all(res) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
