"""The one-sided window criterion (manuscript Theorem 1; sources/zeta_paper.txt l.2026-2093) for any window [Y, Y^(1+lam)].
The kernel K_j(u) = u^j e^{-s u}/j! is the density of a sum of j+1 equal exponentials. With v = s u/j the mass is (v e^{1-v})^j:
rate I(v) = v - 1 - ln v.  A window [a, (1+lam) a] in v has equal rates at both ends exactly when  a = ln(1+lam)/lam,
and then the mass outside is e^{-c j} with  c(lam) = a - 1 - ln a.  The criterion holds for sigma with (sigma-theta)/(sigma-1) < e^c
(outside the window |G(x)| << x log x suffices).
Checks: the balanced placement by root-finding (second route to the closed form); the rate by the incomplete gamma function;
c(lam) > 0 certified by interval arithmetic on lam in [1e-4, 1e3] (a(lam) = ln(1+lam)/lam is decreasing and I is decreasing on
(0,1), so c >= I(a(lam_k)) on [lam_k, lam_(k+1)]); below 1e-4 the series c = lam^2/8 - lam^3/8 + 65 lam^4/576 - ... (exact rational power-series arithmetic,
standard library) is checked against the direct value.  The edge of the criterion is an unbalanced window whose lower end sits at the mean (a = 1):
there the outside mass no longer decays exponentially (W5-twin)."""
import mpmath as mp
from fractions import Fraction as Fr
# import sympy as sp                 # only the commented "# sympy:" line in W5b uses it
mp.mp.dps = 40
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
I = lambda v: v-1-mp.log(v)
a_of = lambda lam: mp.log(1+lam)/lam
def outside(j, lo, hi):          # fraction of int u^j e^{-u} du outside [j*lo, j*hi]
    return mp.gammainc(j+1, 0, j*lo, regularized=True) + mp.gammainc(j+1, j*hi, mp.inf, regularized=True)
lam = mp.mpf(1)/2; a = a_of(lam); c = I(a)
# W1: second route -- the balanced placement found by root-finding I(v) = I((1+lam) v) on (0, 1), against the closed form
roots = [mp.findroot(lambda v: I(v)-I((1+L)*v), (mp.mpf("0.05"), mp.mpf("0.999")), solver="anderson") for L in (lam, mp.mpf(2), mp.mpf("0.1"))]
dev = max(abs(rt-a_of(L)) for rt, L in zip(roots, (lam, mp.mpf(2), mp.mpf("0.1"))))
ok("W1", dev < mp.mpf(10)**-30, f"balanced placement by root-finding I(v) = I((1+lam)v) at lam = 1/2, 2, 1/10 equals ln(1+lam)/lam to {mp.nstr(dev,3)}; at lam = 1/2: a = {mp.nstr(a,8)}, c = {mp.nstr(c,8)}")
rates = [-mp.log(outside(j, a, (1+lam)*a))/j for j in (500, 2000, 8000, 32000)]
ok("W2", abs(rates[-1]-c) < 3e-4 and all(rates[i] > rates[i+1] for i in range(3)), "measured -ln(mass outside)/j at j = 500, 2000, 8000, 32000: " + ", ".join(mp.nstr(x,6) for x in rates) + f" -> c = {mp.nstr(c,6)} (last gap {mp.nstr(rates[-1]-c,3)})")
src = [-mp.log(outside(j, mp.mpf(4)/5, mp.mpf(6)/5))/j for j in (500, 2000, 8000, 32000)]
ok("W3", abs(src[-1]-I(mp.mpf(6)/5)) < 3e-4 and src[-1] < rates[-1], f"control - the placement 5/4 (ends 4/5, 6/5) has rates {mp.nstr(I(mp.mpf(4)/5),6)} and {mp.nstr(I(mp.mpf(6)/5),6)}; measured {mp.nstr(src[-1],6)} at j = 32000, below the balanced {mp.nstr(c,6)}; the source's constant is 0.008")
sig = lambda c, th, g: (g*mp.exp(c)-th)/(mp.exp(c)-1)      # least sigma with (sigma-theta)/(sigma-g) = e^c
print(f"[RECORD] W4: sigma for every theta in (0,1): source constants (c = 0.008, growth e^(2u)) {mp.nstr(sig(mp.mpf('0.008'),0,2),5)}; balanced with growth e^(u+): "
      f"{mp.nstr(sig(c,0,1),4)}; at theta = 1/2: {mp.nstr(sig(c,mp.mpf(1)/2,1),4)} -- not a check: values of the formula for sigma, compared with constants")
print("   lam       a          c(lam)       lam^2/8     sigma (theta -> 0)")
for L in ("2", "1", "0.5", "0.25", "0.1", "0.01"):
    l = mp.mpf(L); aa = a_of(l); cc = I(aa); print(f"   {L:6s} {mp.nstr(aa,7):10s} {mp.nstr(cc,6):12s} {mp.nstr(l*l/8,6):11s} {mp.nstr(sig(cc,0,1),5)}")
# W5: c(lam) > 0 on the whole range, certified by interval arithmetic (2000 geometric cells, predeclared)
iv = mp.iv; iv.dps = 30
lo, hi, K = mp.mpf("1e-4"), mp.mpf(1000), 2000
rq = (hi/lo)**(mp.mpf(1)/K); worst = None; badcells = 0
for k in range(K):
    l0 = iv.mpf(lo*rq**k)
    ab = (iv.log(1+l0)/l0).b                       # upper bound of a on the cell (a decreasing in lam)
    cl = mp.mpf((iv.mpf(ab)-1-iv.log(iv.mpf(ab))).a.a) if ab < 1 else mp.mpf(-1)
    badcells += not cl > 0
    worst = cl if worst is None else min(worst, cl)
ok("W5", badcells == 0, f"c(lam) > 0 for every lam in [1e-4, 1e3]: interval lower bound positive on all {K} cells (least {mp.nstr(worst,4)}); any window Y..Y^(1+lam) carries the criterion")
# W5b: small-lam law against the series (second route: symbolic series vs direct high-precision value), remainder below the next term
# The Taylor coefficients of c(lam) = a - 1 - ln a, a = ln(1+lam)/lam, through lam^5, in exact rational arithmetic:
#   a = sum_n (-1)^n lam^n/(n+1);  with b = a - 1 = O(lam),  ln a = sum_{m=1..5} (-1)^(m+1) b^m/m  (b^6 = O(lam^6) drops out),
# so every coefficient up to lam^5 is a finite rational sum -- the same numbers a symbolic series gives.
# sympy:  ls = sp.symbols("l", positive=True); ser = sp.series(sp.log(1+ls)/ls-1-sp.log(sp.log(1+ls)/ls), ls, 0, 6).removeO()
# sympy:  coef = [sp.Rational(ser.coeff(ls, k)) for k in range(2, 6)]
_D = 6                                                      # truncation: power series are coefficient lists mod lam^6
_mul = lambda p, q: [sum(p[i]*q[k-i] for i in range(k+1)) for k in range(_D)]
_b = [Fr(0)] + [Fr((-1)**n, n+1) for n in range(1, _D)]    # b = a - 1
_log, _bm = [Fr(0)]*_D, [Fr(1)] + [Fr(0)]*(_D-1)
for _m in range(1, _D):
    _bm = _mul(_bm, _b)
    _log = [x + Fr((-1)**(_m+1), _m)*y for x, y in zip(_log, _bm)]
ser = [x - y for x, y in zip(_b, _log)]                    # c(lam) = b - ln(1 + b)
coef = [ser[k] for k in range(2, 6)]
devs = []
for L in ("1e-2", "1e-3", "1e-4"):
    l = mp.mpf(L); direct = I(a_of(l)); s3 = sum(mp.mpf(coef[k].numerator)/coef[k].denominator*l**(k+2) for k in range(3))
    devs.append((L, abs(direct-s3)/abs(mp.mpf(coef[3].numerator)/coef[3].denominator*l**5)))
ok("W5b", coef[0] == Fr(1, 8) and all(dv < 1.1 for _, dv in devs), f"series c = {coef[0]} lam^2 + ({coef[1]}) lam^3 + {coef[2]} lam^4 + ({coef[3]}) lam^5 + ...; direct value minus three terms over the fourth: " + ", ".join(f"{L}: {mp.nstr(v,5)}" for L, v in devs) + " (-> 1: the remainder is the next term); sigma ~ 8/lam^2")
# W5-twin: an unbalanced window, lower end at the mean (a = 1), has rate min(I(1), I(1+lam)) = 0: no exponential decay
twin = [-mp.log(outside(j, mp.mpf(1), mp.mpf(3)/2))/j for j in (2000, 32000)]
ok("W5-twin", twin[-1] < mp.mpf("1e-3") < c, f"failing twin rejected - the window placed at a = 1 decays at rate {mp.nstr(twin[-1],3)} (j = 32000) -> 0, not c = {mp.nstr(c,5)}")
# the kernel as a positive average in log-scale: sum of j+1 exponentials (quadrature against the closed form)
j, s = 2000, mp.mpf(30)
m1 = mp.quad(lambda u: u*mp.exp(j*mp.log(u)-s*u-mp.loggamma(j+1)+(j+1)*mp.log(s)), [0, j/s, 4*j/s]); m2 = mp.quad(lambda u: u*u*mp.exp(j*mp.log(u)-s*u-mp.loggamma(j+1)+(j+1)*mp.log(s)), [0, j/s, 4*j/s])
ok("W6", abs(m1-(j+1)/s) < 1e-20 and abs(m2-m1**2-(j+1)/s**2) < 1e-20, f"K_j normalised is the density of a sum of j+1 exponentials of rate sigma: mean (j+1)/sigma, variance (j+1)/sigma^2 by quadrature (j = 2000, sigma = 30)")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
