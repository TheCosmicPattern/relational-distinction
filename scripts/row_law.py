"""A row of identical twos solves exactly, on both sides of the horizon.
Zeros at k D +- s (all k): every two has half-gap s, the rows have density rho = 2/D. With dx_j/dtau = 2 sum 1/(x_j - x_k):
    ds/dtau = pi rho cot(pi rho s)        =>   cos(pi rho s) = exp(-(pi rho)^2 (tau - tau*))            (on the axis, tau > tau*)
and with s = i eps below the meeting
    d eps/d(-tau) = pi rho coth(pi rho eps)  =>  cosh(pi rho eps) = exp((pi rho)^2 (tau* - tau)).
Near the horizon both give the local form (half-gap^2 = 2 (tau - tau*)); far above, the even row (gap = 1/rho);
far below, two rows separating at speed pi rho.  Meeting time from the gap and the density alone:
    tau* = ln cos(pi rho s) / (pi rho)^2,      a two wider than the mean spacing (pi rho s > pi/2) does not meet.
For the zeros of F_0, rho(x) = ln(x / 4 pi) / (4 pi): compared with the five folds found in the plane.
Scope: R1/R2 hold for the identical row (summed directly against the closed form); on the actual zeros the law holds to the
measured percent (R3, R5).  The far side (R5) is read against the complex zero of the actual F_tau near zeros 9, 10, solved here by
Newton at tau = -4, -8, -15 from rough starts (theta-integral form), computed here, not copied from an earlier run."""
import os as _os; _HERE = _os.path.dirname(_os.path.abspath(__file__))
import mpmath as mp, json
mp.mp.dps = 30
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
# R1: the row identity, summed directly
D = mp.mpf(3); s = mp.mpf("0.4"); rho = 2/D
# velocity of zero at +s: 2 * [ 1/(2s) + sum_{k != 0} ( 1/(s - kD - s) + 1/(s - kD + s) ) ]; the first inner sum cancels in pairs
vel = 2*(1/(2*s) + mp.nsum(lambda k: 1/(2*s - k*D) + 1/(2*s + k*D), [1, mp.inf]))
ok("R1", abs(vel - mp.pi*rho/mp.tan(mp.pi*rho*s)) < mp.mpf("1e-12"), f"ds/dtau for a row of identical twos, summed over the row = {mp.nstr(vel, 12)} = pi rho cot(pi rho s) = {mp.nstr(mp.pi*rho/mp.tan(mp.pi*rho*s), 12)}")
velc = mp.im(2*(1/(2j*s) + mp.nsum(lambda k: 1/(2j*s - k*D) + 1/(2j*s + k*D), [1, mp.inf])))
ok("R2", abs(-velc - mp.pi*rho/mp.tanh(mp.pi*rho*s)) < mp.mpf("1e-12"), f"below the meeting: d eps/d(-tau) = {mp.nstr(-velc, 12)} = pi rho coth(pi rho eps)")
# R3: the five folds from gap and density alone
G0 = [mp.mpf(z["gamma"]) for z in json.load(open(_os.path.join(_HERE, 'zeros_v_tau0.json')))[:14]]      # the stored list, regenerated from zeta by heat_plane_generate.py
FOLDS = {a: mp.mpf(t) for a, t in zip((13, 9, 4, 7, 2), [p[1] for p in json.load(open(_os.path.join(_HERE, 'meeting_set.json')))])}
print(" zeros   gap/mean spacing   tau* from gap and density   fold found   ratio    free value -g/2")
worst = 0; rows = []
for a in range(13):
    xa, xb = 2*G0[a], 2*G0[a+1]; s = (xb-xa)/2; rho = mp.log((xa+xb)/2/(4*mp.pi))/(4*mp.pi)
    y = mp.pi*rho*s
    ts = mp.log(mp.cos(y))/(mp.pi*rho)**2 if y < mp.pi/2 else None
    rows.append((a+1, 2*s*rho, ts))
    f = FOLDS.get(a+1)
    if f is not None: worst = max(worst, abs(ts/f-1))
    print(f"  {a+1:2d},{a+2:<2d}   {mp.nstr(2*s*rho, 4):15s}   {mp.nstr(ts, 6) if ts is not None else 'none':24s}   {mp.nstr(f, 6) if f is not None else '-':10s}   {mp.nstr(ts/f, 4) if f is not None else '':6s}   {mp.nstr(-s*s/2, 5)}")
ok("R3", worst < mp.mpf("0.035"), f"all five folds from the gap and the smooth density alone, largest miss {mp.nstr(100*worst, 3)}%")
ok("R4", max(abs((-((2*G0[a+1]-2*G0[a])/2)**2/2)/FOLDS[a+1]-1) for a in (1, 3, 6, 8, 12)) > mp.mpf("0.14"), "control - the free value -g/2 misses by more than 14% on at least one")
wrong = [r[0] for r in rows if (r[2] is not None) != (r[0] in FOLDS)]
print(f"   twos the row law calls closing that have no fold down to tau = -80: {wrong} (gap/mean spacing {[float(mp.nstr(r[1], 3)) for r in rows if r[0] in wrong]})")
# R5: far side against the actual complex zero of zeros 9, 10 at tau = -4, -8, -15 (Newton on the theta integral, rough starts)
mp.mp.dps = 25
def cell(n, u): return (2*mp.pi**2*n**4*mp.e**(9*u) - 3*mp.pi*n**2*mp.e**(5*u))*mp.e**(-mp.pi*n**2*mp.e**(4*u))
def Ft(tau, z, d=0):
    f = lambda u: mp.e**(tau*u*u)*sum(cell(n, u) for n in range(1, 8))*(mp.cos(z*u) if d == 0 else -u*mp.sin(z*u))
    return 2*mp.quad(f, mp.linspace(0, 2.2, 23))
ts9 = FOLDS[9]; out = []
for tau, start in ((-4, mp.mpc(101, 2)), (-8, mp.mpc(104.5, 5)), (-15, mp.mpc(110.5, 9))):
    z = start
    for _ in range(30):
        dz = Ft(tau, z)/Ft(tau, z, 1); z -= dz
        if abs(dz) < mp.mpf(10)**-15: break
    h, eps = z.real/2, abs(z.imag)
    rho = mp.log(2*h/(4*mp.pi))/(4*mp.pi); pr = mp.pi*rho
    e_model = mp.acosh(mp.e**(pr*pr*(ts9-tau)))/pr; out.append((tau, e_model, eps, h))
print("   far side, zeros 9,10 (row-law eps / actual eps at height):", ", ".join(f"tau={t}: {mp.nstr(m, 4)}/{mp.nstr(e, 6)} at {mp.nstr(hh, 6)}" for t, m, e, hh in out))
ok("R5", abs(out[0][1]/out[0][2]-1) < mp.mpf("0.03") and out[2][1] < out[2][2], f"far side: within {mp.nstr(100*abs(out[0][1]/out[0][2]-1), 2)}% two units below the meeting; by tau = -15 the actual pair is ahead of the row law ({mp.nstr(out[2][2], 4)} against {mp.nstr(out[2][1], 4)}: some neighbours are still on the axis and push twice as hard)")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
