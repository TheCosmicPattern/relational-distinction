"""Continuity and scene (section 5.5). The abscissa beta_* = sup_rho Re rho is a continuous conserved invariant of one flow, read across all
coordinates at once (z order, tau heat, x position), the whole zero set moving together (all-from-all). Zero fit.

Three readings of one continuous flow of F:
  z  (order)  : radius of F(s-z) along Re s = sigma = sigma - sup_rho Re rho   -- continuous and affine in sigma;
  tau (heat)  : an off-axis pair at offset eps is the far side of a fold at tau* = ln cosh(pi rho eps)/(pi rho)^2,
                continuous in eps, tau*(0)=0  -- on-axis <=> no fold at tau>=0;
  x  (position): the zeros flow by dx_j/dtau = 2 sum_{k!=j} 1/(x_j - x_k), every zero moved by all the others.
The abscissa beta_* = sup_rho Re rho is the conserved intercept of the z-reading, equal to the heat reading's on-axis condition,
carried continuously; the x-flow moves the whole set together without collision while it holds.
A and D are MODEL checks (the ten lowest zeros placed on the line, or a pair moved off it, plus a unit pole at 0), read at
41 grid points of sigma in [2, 12] at order 149.  C1 is a second route on the actual zeros: the all-from-all velocity summed over
the 79 stored zeros (both signs) and the smooth tail, against the velocity F_xx/F_x read from the source at each zero."""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))
import json, mpmath as mp
mp.mp.dps = 40
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)

gam = [mp.mpf(g) for g in ["14.134725142","21.022039639","25.010857580","30.424876126","32.935061588",
                           "37.586178159","40.918719012","43.327073281","48.005150881","49.773832478"]]
rho = [mp.mpf("0.5")+1j*g for g in gam] + [mp.mpf("0.5")-1j*g for g in gam]
a0 = mp.mpf(1)
def Aj(s,j): return sum(1/(s-r)**(j+1) for r in rho) + a0/s**(j+1)
def radius_line(sig):
    sL = sig + 1j*gam[0]
    return abs(Aj(sL,148)/Aj(sL,149))

# ---- A: the radius along sigma (41 grid points of [2, 12]), slope 1, intercept = the sign ----
grid = [mp.mpf(2)+mp.mpf(k)/4 for k in range(0, 41)]      # sigma = 2.00, 2.25, ..., 12.00
rvals = [radius_line(s) for s in grid]
intercepts = [grid[i]-rvals[i] for i in range(len(grid))]
slopes = [(rvals[i+1]-rvals[i])/(grid[i+1]-grid[i]) for i in range(len(grid)-1)]
ok("A1", max(abs(s-1) for s in slopes) < mp.mpf("1e-6"),
   f"model: dr/dsigma = 1 at the 40 grid steps of sigma in [2,12] (max dev {mp.nstr(max(abs(s-1) for s in slopes),2)}) -- the radius-to-line moves affinely with sigma")
ok("A2", max(abs(c-mp.mpf("0.5")) for c in intercepts) < mp.mpf("1e-6"),
   f"model: the intercept sigma - r(sigma) = 1/2 at all 41 grid points (max dev {mp.nstr(max(abs(c-mp.mpf('0.5')) for c in intercepts),2)}); "
   "the 1/2 is where the model's zeros were placed -- D1 is the twin that moves it")

# ---- B: the heat coordinate (closed form of the row law) ----
def rho_h(x): return mp.log(x/(4*mp.pi))/(4*mp.pi)
x_h = mp.mpf(2)*gam[0]
def taustar(eps):
    pr = mp.pi*rho_h(x_h)
    return mp.log(mp.cosh(pr*eps))/pr**2
print(f"[RECORD] B1: tau*(0.3) = {mp.nstr(taustar(mp.mpf('0.3')),4)} from the row-law closed form (even in eps, 0 with slope 0 at eps = 0) -- not checked here: "
      "its scope test against the actual zeros is rh_envelope.py N1/N5 (holds to 2.3%) and row_law.py R5")
print("[RECORD] B2: the z-intercept 1/2 (A2) and tau*(0) = 0 (B1) are the same on-axis condition read in two coordinates -- a statement joining A2 and B1, not a computation")

# ---- C: ALL-FROM-ALL -- the real zero set flows together under dx/dtau = 2 sum 1/(x_j-x_k) ----
Z = json.load(open(_os.path.join(_HERE, "zeros_v_tau0.json")))
G = [mp.mpf(q["gamma"]) for q in Z]; VS = [mp.mpf(q["v"]) for q in Z]
mp.mp.dps = 30
x = [2*g for g in G]; n = len(x)
def V1(j, mirror=True, tail=True):
    s = mp.fsum(1/(x[j]-x[k]) for k in range(n) if k != j)
    if mirror: s += mp.fsum(1/(x[j]+x[k]) for k in range(n))
    if tail: s += mp.quad(lambda t: (1/(x[j]-2*t) + 1/(x[j]+2*t))*mp.log(t/(2*mp.pi))/(2*mp.pi), [mp.mpf(200), mp.inf])
    return 2*s
NC = 40
dv = max(abs(V1(j) - VS[j]) for j in range(NC))
ok("C1", dv < mp.mpf("0.003"), f"second route: the all-from-all velocity 2 sum_k 1/(x_j - x_k) over the 79 zeros (both signs) + smooth tail equals the source velocity F_xx/F_x "
   f"at each of the lowest {NC} zeros to {mp.nstr(dv, 3)} (v_1 = {mp.nstr(V1(0), 6)} against {mp.nstr(VS[0], 6)})")
dv_m = max(abs(V1(j, mirror=False) - VS[j]) for j in range(NC)); dv_t = max(abs(V1(j, tail=False) - VS[j]) for j in range(NC))
ok("C1-twin", dv_m > 30*dv and dv_t > 30*dv, f"failing twin rejected - without the mirror zeros -x_k the sum misses by {mp.nstr(dv_m, 3)}; without the tail beyond gamma = 200 by {mp.nstr(dv_t, 3)}")
def V(xs):
    return [2*sum(1/(xs[j]-xs[k]) for k in range(n) if k!=j) for j in range(n)]
xs = x[:]; dtau = mp.mpf("-0.0005"); mingap = mp.inf
for _ in range(40):
    vv = V(xs); xs = [xs[j] + dtau*vv[j] for j in range(n)]
    mingap = min(mingap, min(xs[j+1]-xs[j] for j in range(n-1)))
print(f"[RECORD] C2: the 79-zero truncated flow over tau in [-0.02, 0] (40 Euler steps) keeps the set ordered, least gap {mp.nstr(mingap,4)} -- "
      "a demonstration, not a check: a gap of 1.4 cannot close in heat time 0.02")

# ---- D: control -- an off-axis pair shifts the intercept to 1/2+eps, slope still 1 ----
mp.mp.dps = 40
eps = mp.mpf("0.2")
rho2 = [mp.mpf("0.5")+eps+1j*gam[0], mp.mpf("0.5")+eps-1j*gam[0], mp.mpf("0.5")-eps+1j*gam[0], mp.mpf("0.5")-eps-1j*gam[0]] + rho[2:]
def Aj2(s,j): return sum(1/(s-r)**(j+1) for r in rho2) + a0/s**(j+1)
def rad2(sig):
    sL=sig+1j*gam[0]; return abs(Aj2(sL,148)/Aj2(sL,149))
ic2 = [grid[i]-rad2(grid[i]) for i in (0,8,16,24,32)]
sl2 = [(rad2(grid[i+8])-rad2(grid[i]))/(grid[i+8]-grid[i]) for i in (0,8,16)]
dD = max(abs(c-(mp.mpf("0.5")+eps)) for c in ic2)
dS = max(abs(s-1) for s in sl2)
ok("D1", dD < mp.mpf("2e-3") and dS < mp.mpf("2e-3"),
   f"control: an off-axis pair at 1/2+{mp.nstr(eps,2)} moves the intercept to {mp.nstr(ic2[0],8)} = 1/2+eps (max dev {mp.nstr(dD,2)}; slope 1 to {mp.nstr(dS,2)}: "
   "the pair's mirror at 1/2-eps interferes at order 149) -- the intercept reads where the zeros are")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
