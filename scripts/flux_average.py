"""Joined form of the prefix/tail flux: w = F/T, K = T^2 w' = -W, and the positive average in heat time.
F_tau(x) = 2 int_0^inf exp(tau u^2) Phi(u) cos(xu) du; C = cell n=1, T = cells n>=2.
"""
import mpmath as mp
mp.mp.dps = 25
NMAX = 7
def cell(n, u):
    return (2*mp.pi**2*n**4*mp.e**(9*u) - 3*mp.pi*n**2*mp.e**(5*u))*mp.e**(-mp.pi*n**2*mp.e**(4*u))
def tr(ns, tau, x, d=0):
    f = lambda u: mp.e**(tau*u*u)*sum(cell(n, u) for n in ns)*(mp.cos(x*u) if d == 0 else (-u*mp.sin(x*u) if d == 1 else -u*u*mp.cos(x*u)))
    return 2*mp.quadgl(f, mp.linspace(0, 1.6, 9))
PRE, TAIL, ALL = [1], list(range(2, NMAX+1)), list(range(1, NMAX+1))
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}", flush=True); return c
res = []
# W1: K = T^2 (F/T)' = T F' - F T' = -(C T' - C' T) at tau = 0
x = mp.mpf(20)
C, C1, T, T1 = tr(PRE, 0, x), tr(PRE, 0, x, 1), tr(TAIL, 0, x), tr(TAIL, 0, x, 1)
F, F1 = C+T, C1+T1
K, W = T*F1 - F*T1, C*T1 - C1*T
print(f"[RECORD] W1: K = {mp.nstr(K, 12)}, W = {mp.nstr(W, 12)} at x = 20 (K + W = {mp.nstr(K+W, 3)}) -- not a check: with F = C + T, "
      "T F' - F T' = -(C T' - C' T) is algebra on the same four numbers; it reads as T^2 w' only where T != 0 (that edge is not computed here)")
# W2: F_(tau-d) = G_d * F_tau, same for T; hence w_(tau-d)(x) is an average of w_tau with weights G_d(x-y) T_tau(y) > 0
d = mp.mpf('0.02')
G = lambda z: mp.e**(-z*z/(4*d))/mp.sqrt(4*mp.pi*d)
errs, tpos = [], True
for x in [mp.mpf(18), mp.mpf('28.2695'), mp.mpf(33)]:
    ys = mp.linspace(x-3, x+3, 13)
    num = mp.quadgl(lambda y: G(x-y)*tr(ALL, d, y), ys)
    den = mp.quadgl(lambda y: G(x-y)*tr(TAIL, d, y), ys)
    F0, T0 = tr(ALL, 0, x), tr(TAIL, 0, x)
    errs.append(abs(num/den - F0/T0)/max(abs(F0/T0), mp.mpf(10)**-30))
    tpos = tpos and T0 > 0 and all(tr(TAIL, d, y) > 0 for y in ys)
    print(f"   x = {mp.nstr(x, 7)}: w_0 = {mp.nstr(F0/T0, 10)}, average of w_d = {mp.nstr(num/den, 10)}, T_0 = {mp.nstr(T0, 6)}")
res.append(ok("W2", max(errs) < mp.mpf(10)**-8 and tpos, f"w_0(x) = int G_d(x-y) T_d(y) w_d(y) dy / int G_d(x-y) T_d(y) dy with T_d > 0 at the 13 panel ends of each y-quadrature (sampled, not certified between them) and T_0 > 0 at x; largest relative gap {mp.nstr(max(errs), 3)}"))
# W2b: the positivity of T_d as a theorem, not a sample.  T_d(x) = 2 int_0^inf g(u) cos(xu) du with g = exp(d u^2) sum_(n>=2) cell(n, u).
# Half-line Polya: if g is convex on [0, inf) and tends to 0, it decreases, and int_0^inf g cos(xu) du = (1/x) int_0^inf (-g') sin(xu) du,
# the sine transform of a decreasing positive function: positive.  Domain: g'' > 0 certified by interval arithmetic on the exact second
# derivative over 3000 cells of [0, 3], at d = 0 and d = 0.02 (beyond u = 3 every term is below exp(-4 pi e^12)).  Edge: the
# prefix cell n = 1 rises at u = 0 (g'(0) > 0), so the criterion does not apply to the whole F -- which has zeros.
# The second derivative is written out by hand (no symbolic package).  With cell(n, u) = P_n(u) X_n(u),
#   P_n = A e^(9u) - B e^(5u),  X_n = exp(-c e^(4u)),  A = 2 pi^2 n^4,  B = 3 pi n^2,  c = pi n^2,   X_n' = -4c e^(4u) X_n:
#   cell'  = (P' - 4c e^(4u) P) X,          cell'' = (P'' - 8c e^(4u) P' + (16 c^2 e^(8u) - 16 c e^(4u)) P) X,
#   g = e^(d u^2) S,  S = sum_(n>=2) cell(n, u):   g'' = e^(d u^2) ((2d + 4 d^2 u^2) S + 4 d u S' + S'').
# Every operation is an interval operation (mpmath.iv), so the value returned on a cell encloses g'' on the whole cell; a positive
# lower end is a proof, not a sample.  The formula itself is checked against mpmath's numerical second derivative of this file's
# own cell() below, before it is used.
# sympy:  _u = sp.symbols("u")
# sympy:  def _cellx(n): return (2*sp.pi**2*n**4*sp.exp(9*_u) - 3*sp.pi*n**2*sp.exp(5*_u))*sp.exp(-sp.pi*n**2*sp.exp(4*_u))
# sympy:  _g2 = sp.lambdify(_u, sp.diff(sp.exp(dd*_u**2)*sum(_cellx(n) for n in TAIL), _u, 2), modules=[{"exp": _iv.exp, "pi": _iv.pi, "mpf": _iv.mpf}, "mpmath"])
_iv = mp.iv; _iv.dps = 30


def _g2(U, dd, ar):
    """g''(U) for g = exp(dd u^2) sum_(n in TAIL) cell(n, u); ar is the arithmetic (mpmath.iv for enclosures, mpmath.mp for points).
    Each cell's factor X_n is pulled out of its three terms (g'' = e^(d u^2) sum_n X_n [(2d + 4d^2 u^2) P + 4du (P' - 4c e^(4u) P)
    + P'' - ...]) so that, on an interval, X_n's enormous relative width on a cell multiplies one bracket instead of being
    paired against itself across terms of opposite sign (the interval dependency problem)."""
    out = 0
    e4, e5, e9 = ar.exp(4*U), ar.exp(5*U), ar.exp(9*U)
    for n in TAIL:
        A, B, c = 2*ar.pi**2*n**4, 3*ar.pi*n**2, ar.pi*n**2
        P0, P1, P2 = A*e9 - B*e5, 9*A*e9 - 5*B*e5, 81*A*e9 - 25*B*e5
        d1 = P1 - 4*c*e4*P0                                            # cell' / X
        d2 = P2 - 8*c*e4*P1 + (16*c**2*e4**2 - 16*c*e4)*P0               # cell'' / X
        out += ((2*dd + 4*dd**2*U**2)*P0 + 4*dd*U*d1 + d2)*ar.exp(-c*e4)
    return ar.exp(dd*U**2)*out


for _dd in (mp.mpf(0), mp.mpf(1)/50):                # the hand formula against numerical differentiation of cell(), at sample points
    for _p in (mp.mpf("0.05"), mp.mpf("0.4"), mp.mpf("1.1")):
        _num = mp.diff(lambda u: mp.e**(_dd*u*u)*sum(cell(n, u) for n in TAIL), _p, 2)
        if abs(_g2(_p, _dd, mp) - _num) > mp.mpf(10)**-12*max(1, abs(_num)):
            raise SystemExit(f"W2b: hand-derived g'' disagrees with mpmath's numerical g'' at u = {_p}, d = {_dd}")
cert = []
for dd in (_iv.mpf(0), _iv.mpf(1)/50):               # d = 0 and d = 1/50 (the latter as an interval enclosing 1/50)
    cert.append(sum(1 for k in range(3000) if not _g2(_iv.mpf([mp.mpf(3)*k/3000, mp.mpf(3)*(k+1)/3000]), dd, _iv).a > 0))
rise1 = mp.diff(lambda u: cell(1, u), 0)          # the prefix cell's slope at u = 0, from this file's own cell (mpmath)
res.append(ok("W2b", cert == [0, 0] and rise1 > 0,
              f"domain: the tail cells times exp(d u^2) are convex on [0, 3] (g'' > 0 certified on all 3000 interval cells at d = 0 and d = 0.02; uncertified {cert}), "
              f"so T_d > 0 for every x by the half-line Polya argument; edge: the prefix cell rises at u = 0 (g'(0) = {mp.nstr(rise1, 6)}), and the whole F, which has zeros, is outside the criterion"))
# control: the kernel taken toward the other side of heat time fails
x = mp.mpf(18); ys = mp.linspace(x-3, x+3, 13)
num = mp.quadgl(lambda y: G(x-y)*tr(ALL, 0, y), ys); Fd = tr(ALL, d, x)
res.append(ok("W3", abs(num-Fd) > mp.mpf(10)**-3*abs(Fd), f"control: G_d * F_0 is not F_d (ratio {mp.nstr(num/Fd, 8)})"))
# W4: size of w on the first ordinates: sup |w| on [10, 40]
vals = [tr(ALL, 0, mp.mpf(t))/tr(TAIL, 0, mp.mpf(t)) for t in mp.linspace(10, 40, 61)]
print("   w = F/T on [10, 40]: min", mp.nstr(min(vals), 6), "max", mp.nstr(max(vals), 6))
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
