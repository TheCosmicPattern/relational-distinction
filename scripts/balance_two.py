"""One number for each neighbouring two zeros, against all the rest.
x_j = 2 gamma_j.  g = ((x_b - x_a)/2)^2,  R = sum over every other zero k (both signs) of 1/((x_a - x_k)(x_b - x_k)).
From dx_j/dtau = 2 sum_k 1/(x_j - x_k):   dg/dtau = 2 - 4 g R   exactly.   Put e = 2 g R.
e = 1: the two stand in balance with the rest (an evenly spaced row has e = 1 at every spacing).
e < 1: toward smaller heat time they close on each other;  e > 1: they open.
The first thirty zeros are read from zeros_v_tau0.json; the rest is computed here: the sum over all zeros of 1/x^2 is -(1/8) Xi''(0)/Xi(0) (Hadamard product, computed from xi); the zeros at
tau = -1 and the slope of g for zeros 9, 10 near tau = -1.5 are computed here by continuation of the real zeros of F_tau
(trapezoid rule on the theta integral, 50 digits)."""
import json, os as _os
import mpmath as mp
mp.mp.dps = 30
_HERE = _os.path.dirname(_os.path.abspath(__file__))
# the first thirty ordinates, from the stored list (zeros_v_tau0.json, regenerated from zeta by heat_plane_generate.py)
G = [mp.mpf(z["gamma"]) for z in json.load(open(_os.path.join(_HERE, "zeros_v_tau0.json")))[:30]]
_MEET = dict(zip((13, 9, 4, 7, 2), [float(p[1]) for p in json.load(open(_os.path.join(_HERE, "meeting_set.json")))]))
X = [2*g for g in G]
xi = lambda t: (lambda s: s*(s-1)/2*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s))(mp.mpf(1)/2+1j*t).real
P1 = -mp.diff(xi, 0, 2)/xi(0)/8                  # sum over all positive zeros of 1/x^2 = (1/4) sum 1/gamma^2 (Hadamard)
tail = P1 - mp.fsum(1/x**2 for x in X)           # zeros above the 30 listed, to leading order 1/x_k^2 each side
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(bool(c))
print(f"   sum over all zeros of 1/x^2 from Xi''(0)/Xi(0): {mp.nstr(P1, 11)}; beyond the 30 listed: {mp.nstr(tail, 6)}")
# control 1: an evenly spaced row has e = 1
d = mp.mpf("0.7"); row = [d*k for k in range(-4000, 4001)]
Rrow = mp.fsum(1/((0-xk)*(d-xk)) for xk in row if xk not in (0, d))
ok("E1", abs(2*(d/2)**2*Rrow - 1) < mp.mpf("1e-3"), f"evenly spaced row (8000 terms): e = {mp.nstr(2*(d/2)**2*Rrow, 8)} (truncation 2.5e-4)")
def e_of(a):
    xa, xb = X[a], X[a+1]; g = ((xb-xa)/2)**2
    R = mp.fsum(1/((xa-xk)*(xb-xk)) for k, xk in enumerate(X) if k not in (a, a+1))
    R += mp.fsum(1/((xa+xk)*(xb+xk)) for xk in X) + 2*tail
    return g, R, 2*g*R
# The same number from the source at the two zeros, with no list of the others: v_j = dx_j/dtau = F''/F' at the zero (stored,
# regenerated from the kernel by heat_plane_generate.py), e = 1 - ((x_b - x_a)/4)(v_b - v_a).  This is the exact value; the
# list form above is exact only in its first thirty terms (its tail enters to leading order, 1/x_k^2 on each side).
V = [mp.mpf(z["v"]) for z in json.load(open(_os.path.join(_HERE, "zeros_v_tau0.json")))[:30]]
def e_src(a, sign=1): return 1 - (X[a+1]-X[a])/4*sign*(V[a+1]-V[a])
print(" zeros   gap in gamma   g        R (source)   e (source)   e (list of 30 + tail)   dg/dtau = 2(1 - e)")
E = {}
for a in range(0, 14):
    g, R, e = e_of(a); E[a+1] = e_src(a)
    print(f" {a+1:2d},{a+2:<2d}   {mp.nstr(G[a+1]-G[a], 5):10s}   {mp.nstr(g, 5):7s}  {mp.nstr(E[a+1]/(2*g), 5):11s}  {mp.nstr(E[a+1], 5):11s}  {mp.nstr(e, 5):22s}  {mp.nstr(2-2*E[a+1], 5)}")
_d12 = max(abs(e_of(a)[2] - e_src(a)) for a in range(12)); _d14 = max(abs(e_of(a)[2] - e_src(a)) for a in range(14))
_rev = max(abs(e_of(a)[2] - e_src(a, -1)) for a in range(12))
ok("E0", _d12 < mp.mpf("0.03") and _rev > 3, f"source form against list form: 12 of 12 agree to within the list's omitted tail (largest difference {mp.nstr(_d12, 2)}; "
   f"{mp.nstr(_d14, 2)} through the fourteenth); with the sign reversed the two forms differ by up to {mp.nstr(_rev, 2)}")
# the real zeros of F_tau, followed from tau = 0 (the heat flow itself, not the zero-set ODE)
mp.mp.dps = 50
# Trapezoid rule in u on [0, 1.3] (the kernel is even, analytic in |Im u| < pi/8 and below 1e-240 at 1.3).  On that strip
# cos(x u) grows as exp(pi x / 8) against F of size exp(-pi x / 8), so the rule's relative error is exp((pi/8)(2x - 2 pi/du)):
# with du = 1/170 that is 1e-117 at x = 200.  (The tanh-sinh rule used here before, step 1/64, kept only about six digits
# near x = 100, where zeros 9 and 10 sit; the checks below were unaffected, their tolerances being wider.)
def cs(u, ns):
    e4 = mp.e**(4*u)
    return sum((2*mp.pi**2*n**4*mp.e**(9*u) - 3*mp.pi*n*n*mp.e**(5*u))*mp.e**(-mp.pi*n*n*e4) for n in ns)
_du = mp.mpf(1)/170
ALL = [(k*_du, (_du/2 if k == 0 else _du)*cs(k*_du, range(1, 12))) for k in range(222)]
def F(tau, x, dd=0):
    if dd == 0: return 2*mp.fsum(a*mp.e**(tau*u*u)*mp.cos(x*u) for u, a in ALL)
    if dd == 2: return -2*mp.fsum(a*mp.e**(tau*u*u)*u*u*mp.cos(x*u) for u, a in ALL)
    return -2*mp.fsum(a*mp.e**(tau*u*u)*u*mp.sin(x*u) for u, a in ALL)
def newton(tau, x):
    for _ in range(40):
        dx = F(tau, x)/F(tau, x, 1); x -= dx
        if abs(dx) < mp.mpf(10)**-25: return x
    raise SystemExit("Newton did not converge")
z = X[:12]
for st in (1, 2):
    z = [newton(-mp.mpf(st)/2, x0) for x0 in z]
Gm1 = [v/2 for v in z]
if any(Gm1[i+1] <= Gm1[i] for i in range(11)):
    raise SystemExit("continuation lost the order of the zeros")
pr = [newton(mp.mpf("-1.25"), x0) for x0 in z[8:10]]
gs = {}; qs = {}
for tt in ("-1.45", "-1.5", "-1.55"):
    q = [newton(mp.mpf(tt), x0) for x0 in pr]; gs[tt] = ((q[1]-q[0])/2)**2; qs[tt] = q; pr = q
# the rest of zeros 9, 10 at tau = -1.5 by two routes at ONE instant: from the slope of g (central difference over 0.1),
# and from the source at the two zeros there, e = 1 - ((x_b - x_a)/4)(v_b - v_a) with v = F''/F'
_va, _vb = (F(mp.mpf("-1.5"), x0, 2)/F(mp.mpf("-1.5"), x0, 1) for x0 in qs["-1.5"])
mp.mp.dps = 30
slope = (gs["-1.55"] - gs["-1.45"])/mp.mpf("-0.1"); g15 = gs["-1.5"]
Rmeas = (2 - slope)/(4*g15)
Rsrc15 = (1 - (qs["-1.5"][1]-qs["-1.5"][0])/4*(_vb - _va))/(2*g15)
g9 = ((X[9]-X[8])/2)**2; R9 = E[9]/(2*g9); R9_list = e_of(8)[1]
# E2: one instant, two routes; then the two instants.  (The list of thirty with its leading-order tail gives 0.04983 at
# tau = 0: its omitted tail, 1.4%, is by chance the size of the rest's fall between tau = 0 and tau = -1.5.)
ok("E2", abs(Rmeas/Rsrc15 - 1) < mp.mpf("0.002") and Rsrc15 < R9 and abs(R9_list/R9 - 1) < mp.mpf("0.02"),
   f"R for zeros 9, 10 at tau = -1.5: from the slope of g (dg/dtau = {mp.nstr(slope, 5)} at g = {mp.nstr(g15, 4)}) {mp.nstr(Rmeas, 5)}, from the source at "
   f"the two zeros there {mp.nstr(Rsrc15, 5)} ({mp.nstr(100*abs(Rmeas/Rsrc15-1), 2)}% apart: one instant, two routes); at tau = 0 the source gives {mp.nstr(R9, 5)} "
   f"(the list of thirty with its leading-order tail, {mp.nstr(R9_list, 5)}): the rest has fallen by {mp.nstr(100*(1-Rsrc15/R9), 3)}% between the two instants")
agree = []
for a in range(11):
    opened = (Gm1[a+1]-Gm1[a]) > (G[a+1]-G[a])
    agree.append(opened == (E[a+1] > 1))
    print(f"   zeros {a+1},{a+2}: e = {mp.nstr(E[a+1], 4):7s} gap {mp.nstr(G[a+1]-G[a], 5)} -> {mp.nstr(Gm1[a+1]-Gm1[a], 5)}  {'opened' if opened else 'closed'}")
ok("E3", all(agree), f"sign of e - 1 against the flow: in {sum(agree)} of {len(agree)} neighbouring twos below gamma = 57 the gap opened toward tau = -1 when e > 1 and closed when e < 1")
# E4, twin that must fail: e computed from the gap alone (R replaced by its mean) does not sort them
_gq = lambda a: ((X[a+1]-X[a])/2)**2
Rm = mp.fsum(E[a+1]/(2*_gq(a)) for a in range(11))/11
bad = [((Gm1[a+1]-Gm1[a]) > (G[a+1]-G[a])) == (2*_gq(a)*Rm > 1) for a in range(11)]
ok("E4", not all(bad), f"control - with the rest replaced by its average the rule fails in {bad.count(False)} of 11")
_low = sorted(k for k in E if E[k] < 1)
print("   e below 1 among the first 14:", _low, " stored folds (meeting_set.json): " + ", ".join(f"{k},{k+1} at tau* = {_MEET[k]:.3f}" for k in sorted(_MEET)))
ok("E5", set(_MEET) <= set(_low), f"every stored fold among the first 14 twos has e < 1 at tau = 0: {sorted(_MEET)} within {_low}")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
