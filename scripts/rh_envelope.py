"""Back on the zeros of xi: what the heat-plane laws say about an off-axis pair at heat time 0.
A conjugate pair x_m +- i eps at tau = 0 is the far side of a fold at tau* > 0; by the row law
        tau* = ln cosh(pi rho eps) / (pi rho)^2,      rho = ln(x_m / 4 pi) / (4 pi)   (x = 2 gamma).
Local limit (pi rho eps small): tau* = eps^2 / 2, the free value; it is the classical bound 'zeros within eps of the axis at time t0
give all-real by t0 + eps^2/2'.  With the rest: for large pi rho eps, tau* ~ eps/(pi rho) - ln 2/(pi rho)^2.
The strip gives eps < 1.  So a pair first possible above height gamma_0 can fold no later than E(gamma_0) = ln cosh(pi rho)/(pi rho)^2.
Scope.  The closed forms hold for the ROW MODEL (identical twos); on the actual zeros they hold only to a measured percent (N5).
The envelope is a model value beside the published bound, not a bound (N3).  The formula is even in rho: below gamma = 2 pi, where
the smooth density rho is negative and the law has no meaning, it still returns a value (N2 edge).
"""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))
import json
import mpmath as mp
mp.mp.dps = 25
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
def rho(gamma): return mp.log(2*gamma/(4*mp.pi))/(4*mp.pi)
def env(gamma, eps=1): y = mp.pi*rho(gamma)*eps; return mp.log(mp.cosh(y))/(mp.pi*rho(gamma))**2
# N5 first (N1 uses it): a pair of the actual flow -- the complex zero of F_tau near zeros 9,10 at tau = -4, Newton from a rough start
def cell(n, u): return (2*mp.pi**2*n**4*mp.e**(9*u) - 3*mp.pi*n**2*mp.e**(5*u))*mp.e**(-mp.pi*n**2*mp.e**(4*u))
def Ft(tau, z, d=0):
    f = lambda u: mp.e**(tau*u*u)*sum(cell(n, u) for n in range(1, 8))*(mp.cos(z*u) if d == 0 else -u*mp.sin(z*u))
    return 2*mp.quad(f, mp.linspace(0, 2.2, 23))
z = mp.mpc(101, 2)
for _ in range(30):
    dz = Ft(-4, z)/Ft(-4, z, 1); z -= dz
    if abs(dz) < mp.mpf(10)**-15: break
height, eps = z.real/2, abs(z.imag)
fold9 = mp.mpf(json.load(open(_os.path.join(_HERE, 'meeting_set.json')))[1][1])       # the stored fold of zeros 9, 10
since = fold9 + 4
pr = mp.pi*rho(height)
pred = mp.log(mp.cosh(pr*eps))/pr**2
# N1 scoped.  Domain: the row model's small-angle limit, ln cosh(y)/(y^2/2) = 1 - y^2/6 + O(y^4) (direct value against the series at
# y = 1e-2, 1e-3).  Edge: the actual pair (pi rho eps = 1.66, far from small angle): the free value eps^2/2 must miss the measured time
# since the fold by more than 10%, while the full ln cosh form holds to the percent of N5.
ser = [abs((mp.log(mp.cosh(y))/(y*y/2) - 1) / (-y*y/6) - 1) for y in (mp.mpf("1e-2"), mp.mpf("1e-3"))]
free_miss = abs((eps*eps/2)/since - 1)
ok("N1", max(ser) < mp.mpf("1e-3") and free_miss > mp.mpf("0.1") and abs(pred/since - 1) < mp.mpf("0.03"),
   f"domain: ln cosh(y)/(y^2/2) - 1 = -y^2/6 to relative {mp.nstr(max(ser), 2)} at y = 1e-2, 1e-3 (tau* = eps^2/2 for the two zeros alone); "
   f"edge: on the actual pair (pi rho eps = {mp.nstr(pr*eps, 3)}) eps^2/2 = {mp.nstr(eps*eps/2, 5)} misses the time since the fold {mp.nstr(since, 5)} by "
   f"{mp.nstr(100*free_miss, 3)}%, the full ln cosh form by {mp.nstr(100*abs(pred/since-1), 2)}%")
# N2 scoped.  Domain: E = ln cosh(y)/y^2 (times eps^2) decreases in y = pi rho > 0: (y tanh y - 2 ln cosh y)' = y sech^2 y - tanh y < 0,
# certified by interval arithmetic on y in [0.05, 40] (heights 7.7 .. 1e70; on each cell [a, b] the value is below b sech^2 a - tanh a).
# Edge: below gamma = 2 pi the density rho is negative and the law is out of scope, yet the even formula returns the value at -rho:
# E(pi) must equal E(4 pi) exactly (rho(pi) = -rho(4 pi)) -- the reading drops the sign of rho.
iv = mp.iv; iv.dps = 30
def _sech2(a): e = iv.exp(iv.mpf(a)); return 4/(e + 1/e)**2
def _tanh(a): e = iv.exp(2*iv.mpf(a)); return (e - 1)/(e + 1)
a_ = mp.mpf("0.05"); cells = bad = 0
while a_ < 40:
    b_ = a_*(1 + min(a_*a_/2, mp.mpf("0.01")))
    bad += not (iv.mpf(b_)*_sech2(a_) - _tanh(a_)).b < 0
    a_ = b_; cells += 1
mirror = abs(env(mp.pi) - env(4*mp.pi))
ok("N2", bad == 0 and env(mp.mpf("14.13")) < mp.mpf("0.5") and mirror < mp.mpf(10)**-20 and rho(mp.pi) < 0,
   f"domain: the fold time at fixed eps falls with height -- derivative sign certified on {cells} interval cells of y in [0.05, 40], and E < eps^2/2 = 0.5 "
   f"(E(14.13) = {mp.nstr(env(mp.mpf('14.13')), 5)}); edge: at gamma = pi (rho = {mp.nstr(rho(mp.pi), 3)} < 0, out of scope) the formula returns "
   f"{mp.nstr(env(mp.pi), 6)} = E(4 pi): it cannot see the sign of rho")
print(" first height at which a pair could sit     latest fold time E = ln cosh(pi rho)/(pi rho)^2     free value eps^2/2")
for g in ("14.13", "1e3", "1e6", "1e9", "3e12", "1e15", "1e20", "1e30"):
    print(f"   gamma = {g:8s}                              {mp.nstr(env(mp.mpf(g)), 5):12s}                                   0.5")
e12 = env(mp.mpf("3e12"))
print(f"[RECORD] N3: with no off-axis pair below gamma = 3e12 the row law of identical twos puts every fold below {mp.nstr(e12, 4)} -- not a check: a MODEL value "
      "printed beside the published bound from that height (0.2, and 0.22 before it); it is not itself a bound")
# N4 scoped.  Domain: large height, E ln(gamma/2pi)/4 = E y = 1 - ln 2/y + ln(1 + e^(-2y))/y; the asymptotic 1 - ln 2/y must hold to e^(-2y)/y
# at gamma = 1e30, 1e40.  Edge: at gamma = 100 (y = 0.69) the asymptotic form must miss by more than 10%.
def ratio(g): return env(g)*mp.log(g/(2*mp.pi))/4
def yof(g): return mp.log(g/(2*mp.pi))/4
with mp.workdps(60):                                   # the remainder e^(-2y)/y is 1e-16 .. 1e-21 here: read it at 60 digits
    dom4 = [abs(ratio(mp.mpf(g)) - (1 - mp.log(2)/yof(mp.mpf(g)))) / (mp.e**(-2*yof(mp.mpf(g)))/yof(mp.mpf(g))) for g in ("1e30", "1e40")]
edge4 = abs(ratio(mp.mpf(100)) - (1 - mp.log(2)/yof(mp.mpf(100))))/ratio(mp.mpf(100))
ok("N4", max(dom4) < 1.01 and edge4 > mp.mpf("0.1"),
   f"domain: E ~ 4/ln(gamma/2 pi) with ratio {mp.nstr(ratio(mp.mpf('1e30')), 6)} at 1e30 = 1 - ln2/y to within {mp.nstr(max(dom4), 4)} x e^(-2y)/y; "
   f"edge: at gamma = 100 the asymptotic form misses by {mp.nstr(100*edge4, 3)}%")
ok("N5", abs(pred/since - 1) < mp.mpf("0.03"), f"on a pair of the actual flow (solved at tau = -4: height {mp.nstr(height, 7)}, eps {mp.nstr(eps, 7)}; |F| = {mp.nstr(abs(Ft(-4, z)), 2)}): "
   f"time since its fold from (eps, height) = {mp.nstr(pred, 5)} against {mp.nstr(since, 5)} from the stored fold {mp.nstr(fold9, 6)} (miss {mp.nstr(100*abs(pred/since-1), 2)}%)")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
