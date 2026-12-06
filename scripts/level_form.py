"""The row law as one level against one wave, read by several views at once.
Row of identical twos: F(x, tau) = exp(kappa tau) cos(pi rho x) - c, kappa = (pi rho)^2, solves F_tau = -F_xx; its zeros are
cos(pi rho x) = u(tau), u = c exp(-kappa tau).  So  du/dtau = -kappa u  (linear), and
   u = 0        the even row (gap = mean spacing): the level sits on the wave's midline;
   |u| < 1      all zeros on the axis;      u = +1 / -1   meeting at the crests / at the troughs (the two ways of pairing the row);
   |u| > 1      no crossing: the zeros are off the axis, cosh(pi rho eps) = |u|;
   u -> -u      the other pairing of the same row (shift by half a period).
Every reader of a two gives a pair (u, kappa) and the time to the horizon  tau* = ln(u)/kappa:
   two zeros and the rest: (1 - e, 4R);   gap and density: (cos(pi rho s), (pi rho)^2);   one point: (1 - e_pt, -Q).
The one-point jet (G, e_pt) is computed here from the zeros themselves (Hadamard product of F_0(x) = Xi(x/2): the log-derivatives
at the extremum are sums over the 79 stored zeros plus the Riemann-von Mangoldt tail), a second route to the quadrature of
one_point.py, which it reproduces to about 3e-4.
The symbolic lines V1-V4 are scoped: each states its domain and is checked at its edge (direction of the heat flow, |u| = 1,
a shift other than the half period, a point that is not an extremum).  They are exact and need only the standard library
(a small Laurent-polynomial ring with the two derivations, below); the sympy line each replaces is kept beside it."""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))
import mpmath as mp, json
from fractions import Fraction as Fr
# import sympy as sp                                   # only the commented "# sympy:" lines below use it
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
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

F = E*C - c                                                            # sympy: F = sp.exp(k*t)*sp.cos(sp.pi*rho*x) - c
Ffwd = Einv*C - c                                                      # sympy: Ffwd = sp.exp(-k*t)*sp.cos(sp.pi*rho*x) - c
# sympy:  sp.simplify(sp.diff(F, t) + sp.diff(F, x, 2)) == 0 and sp.simplify(sp.diff(Ffwd, t) + sp.diff(Ffwd, x, 2)) != 0
fwd = Dt(Ffwd) + Dx(Dx(Ffwd))                                          # = -2 kappa exp(-kappa tau) cos(pi rho x)
ok("V1", (Dt(F) + Dx(Dx(F))).is_zero() and fwd.at(AT) != 0,
   "domain: exp(kappa tau) cos(pi rho x) - c solves the backward equation F_tau = -F_xx for all x, tau (symbolic); "
   "edge/direction: the forward-decaying row exp(-kappa tau) cos(pi rho x) - c does not -- the law runs one way in heat time")
u = c*Einv                                                             # sympy: u = c*sp.exp(-k*t)
# zeros on the axis: at x = acos(u)/(pi rho) the atom C = cos(acos u) is u.
# sympy:  sp.simplify(sp.diff(u, t) + k*u) == 0 and sp.simplify(F.subs(x, sp.acos(u)/(sp.pi*rho))) == 0
on_axis = (Dt(u) + k*u).is_zero() and F.subs({"C": u}).is_zero()
# edge |u| > 1: no real crossing; at x = i eps the atom C is cos(pi rho i eps) = cosh(pi rho eps) = H, and c = H exp(kappa tau)
# sympy:  off_axis = sp.simplify((sp.exp(k*t)*sp.cos(sp.pi*rho*sp.I*eps) - c).subs(c, uu*sp.exp(k*t))) == 0
off_axis = F.subs({"C": H}).subs({"c": H*E}).is_zero()
mp.mp.dps = 25
ok("V2", on_axis and off_axis and all(abs(mp.cos(mp.pi*xx) - mp.mpf("1.2")) > mp.mpf("0.19") for xx in mp.linspace(0, 2, 401)),
   "domain |u| <= 1: the zeros are cos(pi rho x) = u with du/dtau = -kappa u (symbolic); edge |u| > 1: no real x solves it (u = 1.2: cos stays >= 0.2 "
   "away on a fine grid of a full period) and the zero moves to x = i eps with cosh(pi rho eps) = |u| (symbolic)")
# x -> x + 1/rho turns the angle pi rho x by pi: (C, S) -> (-C, -S);  x -> x + 1/(2 rho) by pi/2: (C, S) -> (-S, C).
# sympy:  quarter = sp.simplify(F.subs(x, x + 1/(2*rho)) + F.subs(c, -c)) == 0
qdiff = F.subs({"C": -S, "S": C}) + F.subs({"c": -c})                  # = exp(kappa tau) (cos - sin)(pi rho x), 1 at AT
quarter = qdiff.at(AT) == 0
# sympy:  sp.simplify(F.subs(x, x + 1/rho) + F.subs(c, -c)) == 0
ok("V3", (F.subs({"C": -C, "S": -S}) + F.subs({"c": -c})).is_zero() and not quarter,
   "domain: u -> -u is the same row shifted by half a period, F(x + 1/rho; c) = -F(x; -c) (symbolic); edge: a quarter-period shift x + 1/(2 rho) does not give it")
# V4: G = -2F/F_xx, Q = F_xxxx/F_xx.  Clearing the denominator F_xx^2 (nonzero wherever it is used, shown below):
#   1 + G Q/2 - u = 0   <=>   F_xx^2 - F F_xxxx - u F_xx^2 = 0;      Q + kappa = 0   <=>   F_xxxx + kappa F_xx = 0.
F2, F4 = Dx(Dx(F)), Dx(Dx(Dx(Dx(F))))
r_eq, r_q = F2*F2 - F*F4 - u*F2*F2, F4 + k*F2
crest = {"C": 1, "S": 0}                                               # the crest x = 0
# sympy:  G = sp.simplify((-2*F/sp.diff(F, x, 2)).subs(x, 0)); Q = sp.simplify((sp.diff(F, x, 4)/sp.diff(F, x, 2)).subs(x, 0))
# sympy:  sp.simplify(1 + G*Q/2 - u) == 0 and sp.simplify(Q + k) == 0
crest_ok = F2.at(AT) != 0 and r_eq.subs(crest).is_zero() and r_q.subs(crest).is_zero()
# Edge x0 = 1/(8 rho): C = cos(pi/8).  r_eq and F_xx involve only E, C, w, c; at the attained E = w = c = 1 each is a polynomial in
# C.  cos(pi/8) is a root of 8C^4 - 8C^2 + 1 (cos 4t = 8 cos^4 t - 8 cos^2 t + 1, and cos(pi/2) = 0); a polynomial is nonzero at
# cos(pi/8) when it shares no root with that one, i.e. when their gcd over Q is a constant (Euclid's algorithm, exact).
# sympy:  Go = sp.simplify((-2*F/sp.diff(F, x, 2)).subs(x, xo)); Qo = sp.simplify((sp.diff(F, x, 4)/sp.diff(F, x, 2)).subs(x, xo))
# sympy:  off_ok = sp.simplify(1 + Go*Qo/2 - u) != 0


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
ok("V4", crest_ok and off_ok,
   "domain: at a crest of the row (F_x = 0): 1 - e_pt = 1 + GQ/2 = u and -Q = kappa exactly (symbolic); edge: at x = 1/(8 rho), not an extremum, "
   "1 + GQ/2 is not u -- the one-point reading needs the extremum")
# three readers at the five folds
mp.mp.dps = 25
Z = json.load(open(_os.path.join(_HERE, 'zeros_v_tau0.json'))); Gm = [mp.mpf(z["gamma"]) for z in Z]; V = [mp.mpf(z["v"]) for z in Z]
FOLDS = {a: mp.mpf(tt) for a, tt in zip((13, 9, 4, 7, 2), [p[1] for p in json.load(open(_os.path.join(_HERE, 'meeting_set.json')))])}
XK = [2*g for g in Gm]
def Pn(n, xx):        # n-th derivative of log F_0 at xx from the zeros (pairs +-x_k) and the smooth tail beyond gamma = 200
    s = mp.fsum(1/(xx-xk)**n + 1/(xx+xk)**n for xk in XK)
    tail = mp.quad(lambda tt: (1/(xx-2*tt)**n + 1/(xx+2*tt)**n)*mp.log(tt/(2*mp.pi))/(2*mp.pi), [mp.mpf(200), mp.inf])
    return (-1)**(n-1)*mp.factorial(n-1)*(s + tail)
def one_point(a):     # extremum between zeros a, a+1 (P' = 0 by bisection), then G = -2F/F_xx and e_pt = -G Q / 2
    lo, hi = XK[a-1]+mp.mpf("1e-6"), XK[a]-mp.mpf("1e-6"); flo = Pn(1, lo)
    for _ in range(80):
        m = (lo+hi)/2
        if (Pn(1, m) > 0) == (flo > 0): lo = m
        else: hi = m
    xe = (lo+hi)/2; p2, p3, p4 = Pn(2, xe), Pn(3, xe), Pn(4, xe)
    Gp = -2/p2; Qp = (p2*(p4+3*p2**2) - p3**2)/p2**2
    return Gp, -Gp*Qp/2
print(" zeros   reader             u         kappa      ln(u)/kappa   fold")
worst2 = 0; worst1 = 0; mixed = 0; TS = {}
for a in (13, 9, 4, 7, 2):
    xa, xb = 2*Gm[a-1], 2*Gm[a]; s = (xb-xa)/2; g = s*s
    e = 1 - (xb-xa)/4*(V[a]-V[a-1]); R = e/(2*g)
    r = mp.log((xa+xb)/2/(4*mp.pi))/(4*mp.pi)
    Gp, ep = one_point(a)
    readers = [("two zeros + rest", 1-e, 4*R), ("gap + density", mp.cos(mp.pi*r*s), (mp.pi*r)**2), ("one point", 1-ep, 2*ep/Gp)]
    for i, (name, uu_, kk) in enumerate(readers):
        ts = mp.log(uu_)/kk; TS[(a, i)] = ts
        if i < 2: worst2 = max(worst2, abs(ts/FOLDS[a]-1))
        else: worst1 = max(worst1, abs(ts/FOLDS[a]-1))
        print(f"  {a:2d},{a+1:<2d}  {name:17s}  {mp.nstr(uu_, 5):8s}  {mp.nstr(kk, 5):9s}  {mp.nstr(ts, 6):12s}  {mp.nstr(FOLDS[a], 6)}")
    mixed = max(mixed, abs(mp.log(readers[2][1])/readers[1][2]/FOLDS[a]-1))
# V5 checks the manuscript's own table (section 5, "Three views of one two"), not a tolerance fitted to this run: the printed times to
# the horizon, to their printed digits (the one-point column by this file's Hadamard route, a second route to one_point.py, to 0.005),
# and the sentence "the one-point view worst, 27% on the slow two".
PT = {0: ("-1.286", "-1.880", "-3.978", "-4.051", "-13.04"), 1: ("-1.262", "-1.842", "-3.911", "-3.914", "-12.34"), 2: ("-1.262", "-1.753", "-3.556", "-3.723", "-9.114")}
rep = all(abs(TS[(a, i)] - mp.mpf(PT[i][n])) <= (mp.mpf("0.005") if (i == 2 or "." in PT[i][n] and len(PT[i][n].split(".")[1]) == 2) else mp.mpf("0.0005"))
          for i in PT for n, a in enumerate((13, 9, 4, 7, 2)))
worst_reader = max(range(3), key=lambda i: max(abs(TS[(a, i)]/FOLDS[a]-1) for a in (13, 9, 4, 7, 2)))
slow27 = int(mp.nint(100*abs(TS[(2, 2)]/FOLDS[2]-1))) == 27
ok("V5", rep and worst_reader == 2 and slow27,
   f"the manuscript's three-views table is reproduced to its printed digits (two zeros + rest and gap + density within {mp.nstr(100*worst2, 3)}% of the folds), "
   f"and the one-point view is the worst, {mp.nstr(100*worst1, 3)}% at the slow two 2,3 (printed: 27%)")
ok("V6", mixed > mp.mpf("0.5"), f"control - u from one reader with kappa from another misses by up to {mp.nstr(100*mixed, 3)}%")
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
ok("V7", count == 78 and abs(tot-count) < 1, f"tally against the actual count (mpmath nzeros: {count} zeros above gamma_1 up to gamma_79): the normalised gaps sum to {mp.nstr(tot, 7)}, "
   f"surplus {mp.nstr(tot-count, 4)} = smooth minus actual count, under one lap, while single gaps run from 0.3 to 1.9")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
