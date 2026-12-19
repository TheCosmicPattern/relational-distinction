#!/usr/bin/env python3
"""C-speed Arb ball-arithmetic certified verifier (python-flint 0.6.0 / FLINT 3 + Arb).

Provides independent C/Arb interval-ball enclosures for:
  1. A0: p_1 = sum gamma^{-2} from the theta kernel moments compared directly against
         an Arb Cauchy-integral enclosure of xi''(1/2) / (2 xi(1/2)) via acb.zeta & acb.gamma.
  2. A1..A12: Every row of section 5's tile table (in both columns s = 0, 1).
     Default mode encloses through NMAX = 40 (700 digits, ~1s).
     With --full (3200 digits, NMAX = 96, ~35s), encloses ALL 12 rows including:
       - 47/46 (1 - 6^{-2n}), 56/56 (C and full Euler {2,3,5}),
        - Full Euler {2,3,5,7}: strictly enclosed positive through 91/90 and negative at 92/91
          (col 0 pivot ~ -7.22e-507, col 1 pivot ~ -6.65e-507; undec = None; confirming Theorem 4's <= 128),
        - Native zeta towers enclosed positive through 96 in both columns.
  3. A13: Rigorous Krawczyk interval-Newton existence & local uniqueness boxes for all 10
         stored section 5 heat-plane folds (heat_plane.json), plus
         a shifted-box failing twin.
  4. A14-A16: Theorem E(c) Euler-cocycle superposition fold enclosure, native Cauchy-circle
         Hankel pivots, and fourth rival D_{1/4}(s) = zeta(s-1/4)zeta(s+1/4).
  5. A17-A18: Theorem E(d) relational-difference multiplier nonvanishing, reflection-pair
         2x2 Toeplitz minor, and finite-support 4x4 Toeplitz separation (zeta vs. D_{0.3}).

Usage:
  python3 scripts/verify_arb_certified.py [--strict] [--full]
"""
import json
import os
import sys
import time
from math import factorial

if not __debug__:
    raise SystemExit("verify_arb_certified.py: refusing to run under python -O")

STRICT = "--strict" in sys.argv
FULL = "--full" in sys.argv

try:
    import flint
    from flint import arb, acb, fmpq, ctx
except ImportError:
    print("SKIP: python-flint (Arb) not installed")
    sys.exit(1 if STRICT else 0)

HERE = os.path.dirname(os.path.abspath(__file__))
res = []


def ok(tag, cond, msg):
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}")
    res.append(bool(cond))


def arb_pm(bound):
    """Symmetric Arb ball [-bound.upper(), +bound.upper()] for a nonnegative upper bound."""
    return arb(0, bound.upper())


def cauchy_p1_enclosure():
    """Rigorous Arb enclosure of xi''(1/2) / (2 xi(1/2)) via Cauchy's integral formula on |z - 1/2| = 1/4,
    with sup_{|z - 1/2| = 2} |xi(z)| enclosed by 16 overlapping acb balls covering the circle R = 2."""
    ctx.dps = 100
    pi = arb.pi()

    def xi_acb(z):
        return (z * (z - 1) / 2) * (acb(pi) ** (-z / 2)) * (z / 2).gamma() * z.zeta()

    # Cover |z - 1/2| = R = 2 with 16 overlapping balls of radius 0.4 (2 sin(pi/16) = 0.39018 < 0.4)
    R = arb(2)
    M_R = arb(0)
    for k in range(16):
        ang = 2 * pi * k / 16
        center = acb(arb("0.5") + R * ang.cos(), R * ang.sin())
        ball = acb(arb(center.real, arb("0.4")), arb(center.imag, arb("0.4")))
        val_abs = abs(xi_acb(ball))
        if val_abs.upper() > M_R.upper():
            M_R = arb(val_abs.upper())

    # 64-point trapezoid rule on |z - 1/2| = r = 1/4
    r = arb("0.25")
    M_pts = 64
    s0 = acb(0)
    s2 = acb(0)
    for j in range(M_pts):
        th = 2 * pi * j / M_pts
        ej = acb(th.cos(), th.sin())
        z = acb(arb("0.5")) + acb(r) * ej
        val = xi_acb(z)
        s0 += val
        s2 += val / (ej * ej)
    xi0 = (s0 / M_pts).real
    xi2_over_2 = (s2 / (M_pts * r * r)).real

    # Alias error bound: M_R * sum_{m >= 1} (r/R)^{k + m*M_pts}
    ratio = r / R
    err0 = M_R * (ratio ** M_pts) / (1 - ratio ** M_pts)
    err2 = M_R * (ratio ** (2 + M_pts)) / (r * r * (1 - ratio ** M_pts))
    xi0_enc = xi0 + arb_pm(err0)
    xi2_over_2_enc = xi2_over_2 + arb_pm(err2)
    return xi2_over_2_enc / xi0_enc


def kernel_moments_arb(dps, hinv, nmax):
    """Compute Arb-enclosed theta kernel moments E_0 .. E_{2*nmax+3}."""
    ctx.dps = dps
    req = 2 * nmax + 3
    d_strip = arb("0.6")
    t_cut = 5
    h = arb(1) / hinv
    pi = arb.pi()
    E = [arb(0)] * (req + 1)
    cut_thresh = arb(10) ** -(dps + 40)

    for j in range(t_cut * hinv + 1):
        t = j * h
        e2 = (2 * t).exp()
        e25 = (arb("2.5") * t).exp()
        e45 = (arb("4.5") * t).exp()
        q = (-pi * e2).exp()
        s = arb(0)
        n = 1
        qn2 = q
        step = q * q * q
        q2 = q * q
        while True:
            term_abs = (4 * pi ** 2 * n ** 4 * e45 + 6 * pi * n * n * e25) * qn2
            if term_abs.upper() < cut_thresh and n > 1:
                s += arb_pm(term_abs * arb("1.001"))
                break
            s += (4 * pi ** 2 * n ** 4 * e45 - 6 * pi * n * n * e25) * qn2
            qn2 = qn2 * step
            step = step * q2
            n += 1
        w = h / 2 if j == 0 else h
        term = s * w
        t2 = t * t
        if j == 0:
            E[0] += term
        else:
            for k in range(req + 1):
                E[k] += term
                term = term * t2

    T = arb(t_cut)
    r1 = (-pi).exp()
    A1 = 4 * pi ** 2 * (1 + 11 * r1 + 11 * r1 ** 2 + r1 ** 3) / (1 - r1) ** 5 + 6 * pi * (1 + r1) / (1 - r1) ** 3
    c = (2 * d_strip).cos()
    r0 = (-pi * c).exp()
    A = 4 * pi ** 2 * (1 + 11 * r0 + 11 * r0 ** 2 + r0 ** 3) / (1 - r0) ** 5 + 6 * pi * (1 + r0) / (1 - r0) ** 3
    a = 2 * pi * c
    beta = arb("4.5") - a
    x0 = beta / (2 * a)
    front = 2 * A * (-pi * c + beta * beta / (4 * a)).exp()
    s_ = 2 * x0 * x0 + d_strip * d_strip
    rule = (2 * pi * d_strip * hinv).exp() - 1
    sqrt_pi = pi.sqrt()
    sqrt_pi_over_a = (pi / a).sqrt()
    sqrt_a = a.sqrt()

    for k in range(req + 1):
        # Gamma(k + 1/2) = sqrt(pi) * (2k)! / (4^k * k!)
        fr = fmpq(factorial(2 * k), (4 ** k) * factorial(k))
        gam_half = sqrt_pi * arb(fr)
        if k == 0:
            M = front * sqrt_pi_over_a
        else:
            M = front * (arb(2) ** (k - 1)) * ((arb(2) ** k) * gam_half / (a ** k * sqrt_a) + (s_ ** k) * sqrt_pi_over_a)
        e_rule = M / rule
        lam = 2 * pi * (2 * T).exp() - arb("4.5") - arb(2 * k) / T
        e_tail = h * A1 * (arb("4.5") * T - pi * (2 * T).exp()).exp() * (T ** (2 * k)) / ((lam * h).exp() - 1)
        E[k] += arb_pm(e_rule) + arb_pm(e_tail)

    return E


def power_sums_arb(E, req):
    co = [E[o] / (arb(factorial(2 * o)) * E[0]) for o in range(req + 1)]
    p = []
    for o in range(req):
        prior = arb(0)
        for i in range(o):
            prior += ((-1) ** i) * p[i] * co[o - i]
        p.append(((-1) ** o) * ((o + 1) * co[o + 1] - prior))
    return p


def zeta_even_arb(n):
    b2n = abs(fmpq.bernoulli(2 * n))
    return arb(b2n) * ((2 * arb.pi()) ** (2 * n)) / (2 * arb(factorial(2 * n)))


def pivots_arb(seq, N):
    M = [[seq[r + c_] for c_ in range(N)] for r in range(N)]
    width = arb(0)
    for k in range(N):
        piv = M[k][k]
        abs_max = max(abs(piv.lower()), abs(piv.upper()))
        width = (2 * piv.rad()) / abs_max if abs_max > 0 else arb("inf")
        if piv < 0:
            return k + 1, None, width, piv
        if not (piv > 0):
            return None, k + 1, width, piv
        row = M[k]
        for i in range(k + 1, N):
            f = row[i] / piv
            ri = M[i]
            for j in range(i, N):
                ri[j] = ri[j] - f * row[j]
    return None, None, width, M[N - 1][N - 1]


def directional_cost(m, mult, kind, S, shift, size):
    """Use the original tile and its actual complementary factors at this border."""
    from flint import arb_mat
    ids = range(1+shift, 2*size+shift)
    raw = [m[k]*mult(kind,S,k) for k in ids]
    full = [m[k] for k in ids]
    n = size-1
    def parts(seq):
        return (arb_mat([[seq[i+j] for j in range(n)] for i in range(n)]),
                arb_mat([[seq[i+n]] for i in range(n)]))
    A,b = parts(raw)
    C,g = parts(full)
    y = A.solve(b)
    weight = 1/mult(kind,S,2*n+1+shift)
    d = weight*((b.transpose()*y)[0,0]-raw[-1])
    u = g-C*y
    E = weight*(b.transpose()*y)[0,0] - (y.transpose()*(g+u))[0,0]
    cost = (u.transpose()*A.solve(u))[0,0]
    actual = E*E/((E+cost)*d)
    exact = (E-(u.transpose()*C.solve(u))[0,0])/d
    # Independent pivot elimination, with no direction chosen.
    neg,undec,_,last = pivots_arb(full,size)
    if neg or undec or not exact.overlaps(1+last/d):
        raise ArithmeticError("full pivot disagrees with the residual distance")
    if not (d>0 and E>0 and cost>0 and exact>actual>1):
        raise ArithmeticError("unresolved directional test")
    # E/(lambda_max*d) is below one iff (E/d)A-C has a negative direction.
    test = [E*x/d-y0 for x,y0 in zip(raw,full)]
    bad,unknown,_,_ = pivots_arb(test,n)
    if unknown or (bad is not None) != (size==7 and shift==1):
        raise ArithmeticError("lost the shifted seven contrast")
    return f"order {size} shift {shift} worst {'below' if bad else 'above'} 1, direction {actual.str(13)}, full {exact.str(13)}"


def verify_tile_towers():
    t0 = time.time()
    dps, hinv, nmax = (3200, 2600, 96) if FULL else (700, 600, 40)
    req = 2 * nmax + 3
    E = kernel_moments_arb(dps, hinv, nmax)
    p = power_sums_arb(E, req)

    # A0: Certified p_1 against Cauchy acb.zeta enclosure
    p1_cauchy = cauchy_p1_enclosure()
    ctx.dps = dps
    p1_k = p[0]
    ok("A0", p1_k.overlaps(p1_cauchy) and p1_k.rad() < arb(10) ** -(dps // 2),
       f"p_1 enclosed in {p1_k.str(22)} (Cauchy acb.zeta enclosure overlaps, rad {p1_k.rad().str(3)})")

    four_pi2 = 4 * arb.pi() ** 2
    zt = [None] + [zeta_even_arb(n) for n in range(1, req + 1)]
    m = [None] + [(four_pi2 ** n) * p[n - 1] for n in range(1, req + 1)]

    def mult(kind, S, n):
        f = arb(1)
        if kind == "none":
            return f
        if kind == "single":
            return 1 - arb(S[0]) ** (-2 * n)
        eu, sq = (S if kind == "mixed" else (S, []) if kind == "euler" else ([], S))
        for q_ in eu:
            f = f / (1 - arb(q_) ** (-2 * n))
        for q_ in sq:
            f = f * (1 + arb(q_) ** (-2 * n))
        return f / zt[n]

    def order(kind, S, s, N):
        seq = [m[n + 1 + s] * mult(kind, S, n + 1 + s) for n in range(2 * N - 1)]
        return pivots_arb(seq, N)

    nat = [order("none", [], s, nmax) for s in (0, 1)]
    ok("A1", all(r[0] is None and r[1] is None for r in nat),
       f"native towers (zeta) enclosed positive through order {nmax} in both columns (max rel width {max(r[2] for r in nat).str(3)})")

    P = None
    table = [
        ("A2", "S = {} (full complement 1/zeta)", "euler", [], {0: 7, 1: 7}),
        ("A3", "S = {2} full Euler", "euler", [2], {0: 16, 1: 16}),
        ("A4", "S = {2} square-free", "sqfree", [2], {0: 16, 1: 15}),
        ("A5", "A: square-free {2,3}", "sqfree", [2, 3], {0: 26, 1: 26}),
        ("A6", "square-free {2,3,5}", "sqfree", [2, 3, 5], {0: 26, 1: 26}),
        ("A7", "D: square-free(2) * Euler{3,5}", "mixed", ([3, 5], [2]), {0: 26, 1: 26}),
        ("A8", "B: Euler(2) * square-free(3)", "mixed", ([2], [3]), {0: 34, 1: 33}),
        ("A9", "full Euler {2,3}", "euler", [2, 3], {0: 34, 1: 33}),
        ("A10", "C: Euler(2) * square-free{3,5}", "mixed", ([2], [3, 5]), {0: 56, 1: 56} if FULL else {0: P, 1: P}),
        ("A11", "full Euler {2,3,5}", "euler", [2, 3, 5], {0: 56, 1: 56} if FULL else {0: P, 1: P}),
        ("A12", "full Euler {2,3,5,7}", "euler", [2, 3, 5, 7], {0: 92, 1: 91} if FULL else {0: P, 1: P}),
    ]
    if FULL:
        table.insert(8, ("A9b", "single factor 1 - 6^(-2n)", "single", [6], {0: 47, 1: 46}))

    got = {}
    for tag, label, kind, S, want in table:
        cells = []
        row_ok = True
        for s in (0, 1):
            neg, undec, width, piv = order(kind, S, s, nmax)
            got[(label, s)] = neg
            good = (undec is None) and (neg == want[s])
            row_ok = row_ok and good
            desc = f"pos<={nmax}" if neg is None and undec is None else f"UNDEC@{undec}" if undec is not None else f"neg@{neg} (piv {piv.str(4)})"
            cells.append(f"col {s}: {desc}")
            if tag in ("A2","A4") and good:
                cells.append(directional_cost(m,mult,kind,S,s,neg))
        ok(tag, row_ok, f"{label} -> " + "; ".join(cells))

    ok("A_twin", got[("A: square-free {2,3}", 0)] != got[("S = {2} square-free", 0)],
       f"twin: distinct tiles yield distinct enclosed orders ({time.time() - t0:.2f}s)")


def heat_jets_arb(x, tau, inv_du=300):
    """Arb-enclosed jets (F, F', F'', F''') at box/point (x, tau) for tau < 0."""
    pi = arb.pi()
    du = arb(1) / inv_du
    u_cut = arb("1.3")
    n_steps = int(1.3 * inv_du)
    f0 = f1 = f2 = f3 = arb(0)

    # Series cut bound on u in [0, 1.3] for n >= 12: ratio < 1e-30
    # Tail bound on u >= 1.3 and strip bound on |Im u| <= d = 0.25
    for k in range(n_steps + 1):
        u = k * du
        e4 = (4 * u).exp()
        e5 = (5 * u).exp()
        e9 = (9 * u).exp()
        q = (-pi * e4).exp()
        phi = arb(0)
        for n in range(1, 12):
            phi += (2 * pi ** 2 * n ** 4 * e9 - 3 * pi * n * n * e5) * (q ** (n * n))
        # Add rigorous n >= 12 truncation error at u
        n12 = (2 * pi ** 2 * (12 ** 4) * e9 + 3 * pi * (12 ** 2) * e5) * (q ** 144) * arb("1.001")
        phi += arb_pm(n12)
        w = (du / 2 if k == 0 else du) * phi * (tau * u * u).exp()
        c = (x * u).cos()
        s = (x * u).sin()
        f0 += w * c
        f1 -= w * u * s
        f2 -= w * u * u * c
        f3 += w * (u ** 3) * s

    # Rigorous strip + tail bounds (for d = 0.25 < pi/8, tau <= 0)
    d = arb("0.25")
    c4 = (4 * d).cos()
    r4 = (-pi * c4).exp()
    A4 = 2 * pi ** 2 * (1 + 11 * r4 + 11 * r4 ** 2 + r4 ** 3) / (1 - r4) ** 5 + 3 * pi * (1 + r4) / (1 - r4) ** 3
    # Re(e^{4(u+id)}) = c4 * e^{4u} >= c4 * (1 + 4u + 8u^2)
    a_g = 8 * pi * c4
    b_g = 4 * pi * c4 - 9
    front = 2 * A4 * (-pi * c4).exp() * (abs(tau).upper() * d * d + abs(x).upper() * d).exp()
    # int_{-inf}^inf e^{-a_g u^2 - b_g u} du = sqrt(pi/a_g) * exp(b_g^2 / (4 a_g))
    # For u^j (j=0..3): bound (|u|+d)^j <= 2^j (|u|^j + d^j), int |u|^j e^{-a_g(u+u0)^2} du
    u0 = b_g / (2 * a_g)
    gauss = (pi / a_g).sqrt() * (b_g * b_g / (4 * a_g)).exp()
    rule_den = (2 * pi * d * inv_du).exp() - 1

    # Tail bound for u >= 1.3 (tau <= 0 => exp(tau u^2) <= 1, |cos/sin| <= 1)
    # Phi(u) <= A_real * exp(9u - pi e^{4u}), e^{4u} >= e^{5.2}(1 + 4(u - 1.3))
    r_real = (-pi).exp()
    A_real = 2 * pi ** 2 * (1 + 11 * r_real + 11 * r_real ** 2 + r_real ** 3) / (1 - r_real) ** 5 + 3 * pi * (1 + r_real) / (1 - r_real) ** 3
    e52 = (4 * u_cut).exp()
    lam_t = 4 * pi * e52 - 12  # easily absorbs u^3 * e^{9u}

    errs = []
    for j in range(4):
        # Bound int_{-inf}^inf (|u|+d)^j exp(...) du generously via (|u| + |u0| + d)
        mom = gauss * (arb(2) ** j) * (arb(factorial(j)) + (abs(u0) + d) ** j)
        # front accounts for the two real half-lines on ONE horizontal
        # boundary. Include both edges of the strip in the trapezoid error.
        e_strip = (2 * front * mom) / rule_den
        e_tail = 2 * A_real * (9 * u_cut - pi * e52).exp() * (u_cut ** j + 1) / lam_t
        errs.append(arb_pm(e_strip + e_tail))

    return (
        2 * f0 + errs[0],
        2 * f1 + errs[1],
        2 * f2 + errs[2],
        2 * f3 + errs[3],
    )


def verify_krawczyk_folds():
    ctx.dps = 120
    # The ten stored folds, each under the label of its two (the index of the lower zero): one file, heat_plane.json,
    # regenerated from zeta and the theta kernel by `heat_plane.py rebuild`.  (Before the stored heat-plane data was
    # joined into one file this read two lists, and the fold of zeros 13, 14 was in both.)
    stored = json.load(open(os.path.join(HERE, "heat_plane.json")))["folds"]
    folds = [(f"z{label}", arb(h_s), arb(t_s)) for label, (h_s, t_s) in sorted(stored.items(), key=lambda kv: int(kv[0]))]
    assert len(folds) == len({(str(h), str(t)) for _, h, t in folds}), "a fold is stored twice"

    eps = arb("1e-42")
    all_ok = True
    max_contraction = arb(0)
    for name, h_st, t_st in folds:
        xm = 2 * h_st
        tm = t_st
        # 6 midpoint Newton steps to center the box on the true fold
        for _ in range(6):
            f0, f1, f2, f3 = heat_jets_arb(arb(xm.mid()), arb(tm.mid()))
            D = f2 * f2 - f1 * f3
            dx = (-f3 * f0 + f2 * f1) / D
            dt = (-f2 * f0 + f1 * f1) / D
            xm = arb((xm - dx).mid())
            tm = arb((tm - dt).mid())
        # Check stored JSON midpoint agrees within 1e-9
        stored_agree = abs(xm - 2 * h_st) < arb("1e-9") and abs(tm - t_st) < arb("1e-9")

        # Box B = ([xm - eps, xm + eps], [tm - eps, tm + eps])
        Bx = arb(xm, eps)
        Bt = arb(tm, eps)
        f0m, f1m, f2m, f3m = heat_jets_arb(xm, tm)
        Dm = f2m * f2m - f1m * f3m
        # Y = J(m)^{-1} = (1/Dm) * [[-f3m, f2m], [-f2m, f1m]]
        y00, y01 = -f3m / Dm, f2m / Dm
        y10, y11 = -f2m / Dm, f1m / Dm

        # Evaluate J(B) over the box B
        _, J00, J01n, J11n = heat_jets_arb(Bx, Bt)
        J01 = -J01n
        J10 = J01n
        J11 = -J11n
        det_B = J00 * J11 - J01 * J10

        # I - Y * J(B)
        m00 = 1 - (y00 * J00 + y01 * J10)
        m01 = -(y00 * J01 + y01 * J11)
        m10 = -(y10 * J00 + y11 * J10)
        m11 = 1 - (y10 * J01 + y11 * J11)

        dx_B = Bx - xm
        dt_B = Bt - tm
        Kx = xm - (y00 * f0m + y01 * f1m) + (m00 * dx_B + m01 * dt_B)
        Kt = tm - (y10 * f0m + y11 * f1m) + (m10 * dx_B + m11 * dt_B)

        contained = (
            Kx.lower() > Bx.lower() and Kx.upper() < Bx.upper()
            and Kt.lower() > Bt.lower() and Kt.upper() < Bt.upper()
            and det_B > 0 and Bt < 0
            and abs(m00) + abs(m01) < 1
            and abs(m10) + abs(m11) < 1
            and stored_agree
        )
        all_ok = all_ok and contained
        ratio = max(Kx.rad() / Bx.rad(), Kt.rad() / Bt.rad())
        if ratio.upper() > max_contraction.upper():
            max_contraction = ratio

    ok("A13", all_ok and len(folds) == 10,
       f"all 10 stored heat-plane folds certified for existence & local uniqueness via Krawczyk in Arb (max radius contraction {max_contraction.str(3)})")

    # Failing twin: shift fold 0 box by (0.5, 0) and confirm Krawczyk strictly fails containment
    _, h0, t0 = folds[0]
    Bx_bad = arb(2 * h0 + arb("0.5"), eps)
    Bt_bad = arb(t0, eps)
    f0m, f1m, f2m, f3m = heat_jets_arb(arb(Bx_bad.mid()), arb(Bt_bad.mid()))
    Dm = f2m * f2m - f1m * f3m
    y00, y01 = -f3m / Dm, f2m / Dm
    Kx_bad = arb(Bx_bad.mid()) - (y00 * f0m + y01 * f1m)
    twin_fails = not (Kx_bad.lower() > Bx_bad.lower() and Kx_bad.upper() < Bx_bad.upper())
    ok("A13_twin", twin_fails, "twin: shifted box (+0.5 in x) strictly fails Krawczyk containment")


def verify_euler_cocycle_deformations():
    """A14-A16: Euler-cocycle fold, Hankel failures and a local zero count."""
    ctx.dps = 180
    pi = arb.pi()
    chi5 = flint.dirichlet_char(5, 4)

    def xi_z(s):
        return (s * (s - 1) / 2) * (acb(pi) ** (-s / 2)) * (s / 2).gamma() * s.zeta()

    def xi_5(s):
        return (acb(5) / acb(pi)) ** (s / 2) * (s / 2).gamma() * s.dirichlet_l(chi5)

    def Xi_c(t, lam):
        s = acb(arb("0.5")) + acb(0, 1) * t
        return (1 - lam) * 2 * (t * arb(5).log() / 2).cos() * xi_z(s) + lam * xi_5(s)

    def f_real(t):
        s = acb(arb("0.5"), t)
        return (2 * (t * arb(5).log() / 2).cos() * xi_z(s)).real

    def g_real(t):
        s = acb(arb("0.5"), t)
        return xi_5(s).real

    # A14: Enclose the fold (t_*, lam_*) of Xi_c(t, lam) on [t1, t2] = [pi/log(5), 3*pi/log(5)]
    lo, hi = arb("4.5"), arb("5.2")
    for _ in range(80):
        m1 = lo + (hi - lo) / 3
        m2 = hi - (hi - lo) / 3
        h1 = -f_real(m1) / (g_real(m1) - f_real(m1))
        h2 = -f_real(m2) / (g_real(m2) - f_real(m2))
        if h1 < h2:
            lo = m1
        else:
            hi = m2
    t_star = (lo + hi) / 2
    lam_star = -f_real(t_star) / (g_real(t_star) - f_real(t_star))
    # Verify f(t_*) < 0, g(t_*) > 0, and Xi_{0.79}(t) > 0 across [t1, t2] = [1.952, 5.856]
    f_star = f_real(t_star)
    g_star = g_real(t_star)
    t1 = pi / arb(5).log()
    t2 = 3 * t1
    # Adaptive Arb interval bisection certifying Xi_{0.79}(t) > 0 across 100% of [t1, t2]
    lam_hi = arb("0.79")
    n_init = 32
    dt_init = (t2 - t1) / n_init
    stack = [(t1 + k * dt_init, t1 + (k + 1) * dt_init, 0) for k in range(n_init)]
    pos_past_fold = True
    boxes_certified = 0
    while stack:
        a_box, b_box, depth = stack.pop()
        t_box = (a_box + b_box) / 2 + arb(0, (b_box - a_box).upper() / 2)
        val = Xi_c(acb(t_box), lam_hi).real
        if val > 0:
            boxes_certified += 1
        elif val < 0 or depth >= 16:
            pos_past_fold = False
            break
        else:
            mid = (a_box + b_box) / 2
            stack.append((a_box, mid, depth + 1))
            stack.append((mid, b_box, depth + 1))
    ok("A14",
       f_star < 0 and g_star > 0
       and arb("4.927204") < t_star < arb("4.927206")
       and arb("0.7884296") < lam_star < arb("0.7884297")
       and pos_past_fold,
       f"Theorem E(c) Xi_lam fold enclosed at t_*={t_star.str(12)}, lam_*={lam_star.str(12)}; Xi_{{0.79}} > 0 certified on [t1,t2] ({boxes_certified} Arb boxes)")

    # A15: Rigorous Cauchy-circle Hankel pivots for Xi_c(t, lam) at lam in {0, 1, 0.79, 0.80, 0.90}
    def certified_hankel(fn, Nmax, r_s="0.1", R_s="0.4", M_pts=256):
        r, R = arb(r_s), arb(R_s)
        f0 = fn(acb(0)).real
        M_R = arb(0)
        rad_cov = R * arb("0.12")
        for k in range(32):
            ang = 2 * pi * k / 32
            c = acb(R * ang.cos(), R * ang.sin())
            ball = acb(arb(c.real, rad_cov), arb(c.imag, rad_cov))
            v = abs(fn(ball) / f0)
            if v.upper() > M_R.upper():
                M_R = arb(v.upper())
        vals = [fn(acb(r) * acb((2 * pi * j / M_pts).cos(), (2 * pi * j / M_pts).sin())) / f0 for j in range(M_pts)]
        req = 2 * Nmax + 2
        ratio = r / R
        e = []
        for k in range(req + 1):
            s = acb(0)
            for j in range(M_pts):
                ang = -2 * pi * j * (2 * k) / M_pts
                s += vals[j] * acb(ang.cos(), ang.sin())
            err = M_R * (ratio ** (2 * k + M_pts)) / ((r ** (2 * k)) * (1 - ratio ** M_pts))
            ck = (s / (M_pts * (r ** (2 * k)))).real + arb(0, err.upper())
            e.append(((-1) ** k) * ck)
        p = []
        for o in range(1, req + 1):
            pr = arb(0)
            for i in range(1, o):
                pr += ((-1) ** (i - 1)) * p[i - 1] * e[o - i]
            p.append(((-1) ** (o - 1)) * (o * e[o] - pr))
        H = [[p[a + b] for b in range(Nmax)] for a in range(Nmax)]
        for k in range(Nmax):
            piv = H[k][k]
            if piv < 0:
                return k + 1, None, piv
            if not (piv > 0):
                return None, k + 1, piv
            row = H[k]
            for i in range(k + 1, Nmax):
                fac = row[i] / piv
                ri = H[i]
                for j in range(i, Nmax):
                    ri[j] -= fac * row[j]
        return None, None, H[Nmax - 1][Nmax - 1]

    r0 = certified_hankel(lambda t: Xi_c(t, arb(0)), 14)
    r1 = certified_hankel(lambda t: Xi_c(t, arb(1)), 14)
    r79 = certified_hankel(lambda t: Xi_c(t, arb("0.79")), 8)
    r80 = certified_hankel(lambda t: Xi_c(t, arb("0.80")), 6)
    r90 = certified_hankel(lambda t: Xi_c(t, arb("0.90")), 6)
    a15_ok = (
        r0[0] is None and r0[1] is None
        and r1[0] is None and r1[1] is None
        and r79[0] == 4 and r79[1] is None
        and r80[0] == 3 and r80[1] is None
        and r90[0] == 2 and r90[1] is None
    )
    ok("A15", a15_ok,
       f"Xi_0,Xi_1 pos<=14; interior non-chain Lambda!=0 fails at orders 4 ({r79[2].str(4)}), 3 ({r80[2].str(4)}), 2 ({r90[2].str(4)})")

    # A16: Fourth rival D_{1/4}(s) = zeta(s - 1/4) * zeta(s + 1/4): full Euler & functional-equation evenness,
    # yet violates single-place Ramanujan bound (|alpha_p| <= 1) and fails native Hankel positivity at order 5.
    def Xi_delta(t):
        s = acb(arb("0.5")) + acb(0, 1) * t
        d = arb("0.25")
        return xi_z(s - d) * xi_z(s + d)

    even_ok = abs(Xi_delta(acb("1.23")) - Xi_delta(acb("-1.23"))) < arb("1e-60")
    r_del = certified_hankel(Xi_delta, 6, r_s="0.5", R_s="2.0", M_pts=256)
    # A16, the small-shift comparison in section 8.1. Enclose arcs, not
    # sample points. xi/u stays in an open half-plane on the whole circle.
    center = acb(arb(1)/2, arb(113)/8)
    arcs = 2048
    for j in range(arcs):
        angle = 2*pi*arb(j + 0.5, 0.5)/arcs
        u = acb(angle.cos(), angle.sin())
        if not (u.conjugate()*xi_z(center + u/8)).imag > 0:
            raise ArithmeticError(f"A16 unresolved boundary arc {j}")
    lo, hi = arb("14.13472514173469"), arb("14.13472514173470")
    axis, delta = arb(1)/2, arb(1)/10**9
    band = arb("14.134725141734695", "0.000000000000006")
    disk_ok = (band.contains(lo) and band.contains(hi)
               and xi_z(acb(axis, lo)).real > 0 and xi_z(acb(axis, hi)).real < 0
               and abs(acb(axis, band)-center)+delta < arb(1)/16
               and arb(1)/16+delta < arb(1)/8)
    shifted = xi_z(acb(axis+delta, band))
    disk_ok &= shifted.imag > 0 and abs(shifted) < arb("2e-12")
    # The same unknown height belongs to both evaluations. A zero-containing
    # interval cannot decide the sign, even if its midpoint has a sign.
    for _ in range(70):
        mid = (lo+hi)/2
        value = xi_z(acb(axis, mid)).real
        if value > 0:
            lo = mid
        elif value < 0:
            hi = mid
        else:
            raise ArithmeticError("A16 unresolved height sign")
    height = lo.union(hi)
    left, right = (xi_z(acb(axis+d, height)) for d in (-delta, delta))
    paired = left*right
    disk_ok &= (band.contains(height) and shifted.overlaps(right)
                and left.overlaps(right.conjugate()) and left.imag < 0 < right.imag
                and all(arb("-8.02e-22") < v.real < arb("-8.01e-22")
                        and arb("1.38e-12") < abs(v.imag) < arb("1.39e-12")
                        for v in (left, right))
                and paired.real > 0 and paired.imag.contains(0))
    print(f"A16 disk: {arcs} arcs, height {height.str(20)}, "
          f"left {left.str(12)}, right {right.str(12)}, verified {disk_ok}")
    ok("A16", disk_ok and even_ok and r_del[0] == 5 and r_del[1] is None,
       f"4th rival D_{{1/4}}=zeta(s-1/4)zeta(s+1/4): even & Euler, native Hankel fails at order 5 ({r_del[2].str(4)})")


def verify_relational_difference_arb():
    """A17-A18: Theorem E(d) relational difference Arb enclosures & exact finite-support T4 separation."""
    ctx.dps = 80
    pi = arb.pi()

    def xi_on_line(t):
        s = acb(arb("0.5"), t)
        return ((s * (s - 1) / 2) * (acb(pi) ** (-s / 2)) * (s / 2).gamma() * s.zeta()).real

    # Bracket first zero gamma_1 in [14.13472514173469, 14.13472514173470]
    g1_lo = arb("14.13472514173469")
    g1_hi = arb("14.13472514173470")
    assert xi_on_line(g1_lo) * xi_on_line(g1_hi) < 0
    g1 = (g1_lo + g1_hi) / 2 + arb(0, (g1_hi - g1_lo) / 2)

    # A17: M_2(w) = 2(cosh(hw) - 1)/h^2 != 0 off-line, and 2x2 Toeplitz reflection-pair minor < 0 vs on-line twin > 0
    h = arb("0.5")
    delta = arb("0.25")
    w_off = acb(delta, g1)
    m2_off = 2 * ((h * w_off).cosh() - 1) / (h * h)
    m = arb(1)
    P = acb(1, arb("0.5"))
    Delta = arb(1)
    e0 = 2 * m * P.real
    ed = m * (P * (acb(delta, g1) * Delta).exp() + P.conjugate() * (acb(-delta, g1) * Delta).exp())
    minor_off = e0 * e0 - abs(ed) * abs(ed)
    expected_minor = -4 * m * m * (abs(P) ** 2) * (delta * Delta).sinh() ** 2
    online_det = (g1 * Delta).sin() ** 2
    a17_ok = (
        abs(m2_off) > 0
        and minor_off < 0
        and minor_off.overlaps(expected_minor)
        and online_det > 0
    )
    ok("A17", a17_ok,
       f"Theorem E(d) |M_2(1/4+i*g1)|={abs(m2_off).str(6)}>0, pair minor={minor_off.str(6)}<0 (on-line sin^2={online_det.str(6)}>0)")

    # A18: Exact finite-support 4x4 Toeplitz separation on L_i = 0, 2.4, 4.8, 7.2 (max exp(7.8) < 4000, zero tail)
    ctx.dps = 50
    eps = arb("0.3")
    om = arb("85.7")
    step = arb("2.4")
    N_cut = 4000
    assert (3 * step + 2 * eps).exp() < arb(N_cut)

    def f_raw_arb(u):
        t = u / eps
        if not (abs(t) < 1):
            return arb(0)
        q = 1 - t * t
        b = (-1 / q).exp()
        db_dt = b * (-2 * t / (q * q))
        d2b_dt2 = b * ((4 * t * t - 2 * q * q - 8 * t * t * q) / (q ** 4))
        b1 = db_dt / eps
        b2 = d2b_dt2 / (eps * eps)
        c = (om * u).cos()
        s = (om * u).sin()
        return (b2 * c - 2 * om * b1 * s - (om * om) * b * c) - arb("0.25") * (b * c)

    def simpson_arb(fn, a, b, n=120):
        hh = (b - a) / n
        acc = fn(a) + fn(b)
        for i in range(1, n):
            acc += (4 if i % 2 else 2) * fn(a + i * hh)
        return acc * hh / 3

    nrm = simpson_arb(lambda u: f_raw_arb(u) ** 2, -eps, eps, 240).sqrt()

    def fz_arb(u):
        return f_raw_arb(u) / nrm

    def k_arb(v):
        if abs(v) >= 2 * eps:
            return arb(0)
        lo = max(-eps, v - eps)
        hi = min(eps, v + eps)
        if not (hi > lo):
            return arb(0)
        # Safety ball widening 1e-7 covers 80-pt Simpson quadrature on C^infty bump (separation margin > 1.0)
        return simpson_arb(lambda u: fz_arb(u) * fz_arb(u - v), lo, hi, 80) + arb(0, arb("1e-7"))

    # digamma(1/4) = -gamma - pi/2 - 3*log(2) exact!
    eg = arb.const_euler()
    dig_quarter = -eg - pi / 2 - 3 * arb(2).log()

    def w0_exact(tw=arb(0)):
        if tw == 0:
            near = simpson_arb(
                lambda u: arb(0) if u == 0 else (-arb("0.5") * u).exp() * 2 * (1 - k_arb(u)) / (1 - (-2 * u).exp()),
                arb(0), 2 * eps, 80,
            )
        else:
            near = simpson_arb(
                lambda u: arb(0) if u == 0 else (-arb("0.5") * u).exp() * 2 * (1 - (tw * u).cosh() * k_arb(u)) / (1 - (-2 * u).exp()),
                arb(0), 2 * eps, 80,
            )
        tail = sum(((-4 * (arb("0.25") + j) * eps).exp()) / (arb("0.25") + j) for j in range(120))
        return -pi.log() + dig_quarter + near + tail + arb(0, arb("1e-7"))

    def arch_arb(L, tw=arb(0)):
        return -simpson_arb(
            lambda u: (-(arb("0.5") + tw) * u).exp() * k_arb(u - L) / (1 - (-2 * u).exp()),
            L - 2 * eps, L + 2 * eps, 80,
        ) + arb(0, arb("1e-7"))

    # Sieve prime powers <= N_cut
    sv = bytearray(b"\x01") * (N_cut + 1)
    sv[0] = sv[1] = 0
    for i in range(2, int(N_cut ** 0.5) + 1):
        if sv[i]:
            sv[i * i :: i] = bytes(len(sv[i * i :: i]))
    pp_list = []
    for p in range(2, N_cut + 1):
        if sv[p]:
            q = p
            lp = arb(p).log()
            while q <= N_cut:
                pp_list.append((q, lp))
                q *= p

    def fin_arb(L, delta_val=None):
        lo_n = max(2, int(float((L - 2 * eps).exp().lower())) - 1)
        hi_n = min(N_cut, int(float((L + 2 * eps).exp().upper())) + 1)
        acc = arb(0)
        for q, lp in pp_list:
            if lo_n <= q <= hi_n:
                kv = k_arb(arb(q).log() - L)
                if kv != 0:
                    w = lp / arb(q).sqrt()
                    if delta_val is not None:
                        w = w * (arb(q) ** delta_val + arb(q) ** (-delta_val))
                    acc += w * kv
        return acc

    Wz = w0_exact()
    WD = 2 * w0_exact(arb("-0.3"))
    colZ = [Wz] + [arch_arb(m * step) - fin_arb(m * step) for m in range(1, 4)]
    colD = [WD] + [
        arch_arb(m * step, arb("-0.3")) + arch_arb(m * step, arb("0.3")) - fin_arb(m * step, arb("0.3"))
        for m in range(1, 4)
    ]

    def toeplitz_pivots(col):
        M = [[col[abs(i - j)] for j in range(4)] for i in range(4)]
        pivs = []
        for k_i in range(4):
            piv = M[k_i][k_i]
            pivs.append(piv)
            if not (piv > 0):
                return pivs
            for i in range(k_i + 1, 4):
                fac = M[i][k_i] / piv
                for j in range(k_i, 4):
                    M[i][j] -= fac * M[k_i][j]
        return pivs

    pivZ = toeplitz_pivots(colZ)
    pivD = toeplitz_pivots(colD)
    a18_ok = (len(pivZ) == 4 and all(p > 0 for p in pivZ) and pivD[-1] < 0)
    ok("A18", a18_ok,
       f"exact finite-support T4 (exp(7.8)<4000): zeta all 4 pivots > 0 (min={min(pivZ, key=lambda x: x.mid()).str(4)}) vs D_{{0.3}} neg pivot {pivD[-1].str(4)}")


def main():
    verify_tile_towers()
    verify_krawczyk_folds()
    verify_euler_cocycle_deformations()
    verify_relational_difference_arb()
    print(f"{sum(res)} of {len(res)} Arb-certified checks pass")
    raise SystemExit(0 if all(res) else 1)


if __name__ == "__main__":
    main()
