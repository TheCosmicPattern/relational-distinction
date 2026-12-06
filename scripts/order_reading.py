"""Order is the carrier-free thing. Reading G by order j at a real point sigma is reading one rung of the ladder
   A_j(s) = (-1)^j F^(j)(s)/j! = sum_p res_p /(s - p)^(j+1),   poles p of F: the zeros rho (on Re = 1/2), a double pole at 0.
The window [Y, Y^(1+lam)] and the height sigma are carriers: they only fix which order j ~ sigma*U/a is read (Thm 1').
Two readings of the SAME ladder at the SAME order:
   average first   A_j(sigma)            -> nearest pole to the point sigma      (the double pole at 0; rate sigma)
   fold first      max_k |A_j(sigma+i gamma_k)| -> nearest pole to the line Re s = sigma (a zero at 1/2; rate sigma - 1/2)
The fold is the whole content: it turns the reading of the real point into a reading of the line, and 1/2 is read off as
   1/2 = sigma - (fold rate).   No window ratio, no sigma, enters that number.
MODEL check: the poles are the ten lowest zeros placed on the line plus a unit double pole at 0.  The double pole belongs to the
model, not to F: the actual F has a SIMPLE pole at 0 (residue log 2 pi) and is holomorphic at s = 1 (manuscript, section 3), so the
(j+1)/(j+2) factor O1 reads is the model's, and on the actual F the point-ratio tends to sigma without it; the line is read at the ten
zero heights t = gamma_k (where the line value peaks), not as a supremum over all t.  The order read at each carrier is
PREDECLARED, j(sigma) = 22 sigma (88, 132, 220 at sigma = 4, 6, 10); a planted off-line pair is the failing twin."""
import mpmath as mp
mp.mp.dps = 30
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
gam = [mp.mpf(g) for g in ["14.134725142","21.022039639","25.010857580","30.424876126","32.935061588",
                           "37.586178159","40.918719012","43.327073281","48.005150881","49.773832478"]]
rho = [mp.mpf("0.5")+1j*g for g in gam] + [mp.mpf("0.5")-1j*g for g in gam]
a0, b0 = mp.mpf(1), mp.mpf(0)      # unit double pole at 0 (the part of F not from the zeros)
def Areal(sig, j, P=rho):          # (-1)^j F^(j)/j! read at real sigma: the ladder rung j
    z = sum((1/(sig-r)**(j+1)).real for r in P)
    return z + a0*mp.binomial(j+1, j+1)*(j+1)/sig**(j+2) + b0/sig**(j+1)
def Asup(sig, j, P=rho):           # max over the zero heights t = gamma_k of |A_j(sigma+it)|
    best = mp.mpf(0)
    for g in gam:
        t = g
        val = abs(sum(1/((sig+1j*t)-r)**(j+1) for r in P) + a0*(j+1)/(sig+1j*t)**(j+2) + b0/(sig+1j*t)**(j+1))
        best = max(best, val)
    return best
sig = mp.mpf(6)
js = list(range(30, 91, 10))
rp = [Areal(sig, j)/Areal(sig, j+1) for j in js]
rl = [Asup(sig, j)/Asup(sig, j+1) for j in js]
print("   j      point-ratio (-> sigma)   line-ratio (-> sigma - 1/2)")
for a, j in enumerate(js): print(f"   {j:3d}    {mp.nstr(rp[a],8):16s}       {mp.nstr(rl[a],8)}")
d1 = max(abs(rp[a]-sig*(js[a]+1)/(js[a]+2)) for a in range(len(js)))
ok("O1", d1 < mp.mpf("1e-6"), f"model: average first reads the model's double pole at 0 (the actual F's pole there is simple): point-ratio = sigma*(j+1)/(j+2) to {mp.nstr(d1,3)}, -> sigma = 6; last three {', '.join(mp.nstr(q,6) for q in rp[-3:])}")
ok("O2", all(abs(q-(sig-mp.mpf("0.5"))) < mp.mpf("0.02") for q in rl[-3:]), f"fold first reads the line: line-ratio -> sigma - 1/2 = 5.5 (last three {', '.join(mp.nstr(q,6) for q in rl[-3:])}; they oscillate by up to {mp.nstr(max(abs(q-mp.mpf('5.5')) for q in rl[-3:]),3)} because the max can switch height between orders)")
jof = lambda s: int(22*s)
half = sig - Asup(sig, jof(sig))/Asup(sig, jof(sig)+1)
ok("O3", abs(half-mp.mpf("0.5")) < mp.mpf("0.005"), f"1/2 read off as sigma - (fold rate) at the predeclared order {jof(sig)}: {mp.nstr(half,8)}, with no window and no special sigma in it")
# O4: the same invariant at three carriers, each at its predeclared order (no search over orders)
reads = [(s_, jof(s_), s_ - Asup(s_, jof(s_))/Asup(s_, jof(s_)+1)) for s_ in (mp.mpf(4), mp.mpf(6), mp.mpf(10))]
spread = max(h for _, _, h in reads) - min(h for _, _, h in reads)
ok("O4", all(abs(h-mp.mpf("0.5")) < mp.mpf("0.005") for _, _, h in reads), "carriers sigma = 4, 6, 10 at orders 22 sigma read the line back: " + ", ".join(f"{mp.nstr(h,7)} (sigma {int(s_)}, order {j})" for s_, j, h in reads) + f"; spread {mp.nstr(spread,3)}")
lowj = mp.mpf(10) - Asup(mp.mpf(10), 88)/Asup(mp.mpf(10), 89)
print(f"[RECORD] O4b: at sigma = 10 the order 88 that serves sigma = 4 reads {mp.nstr(lowj,7)} -- a measurement, not a check: the carrier sets the order")
# O5 scoped: the fold max(r, 0) = (r + |r|)/2.  Domain: r != 0, where it is differentiable with slope 0 (r < 0) or 1 (r > 0),
# by central differences at r = -0.1 and 0.1 against the definition max(r, 0).  Edge: the seam r = 0, where the central difference
# gives 1/2 -- neither one-sided slope: the fold has a corner there, and no slope continues across it (the heat-side seam
# dg/dtau = 2 at g = 0 is the same corner in t, t^2 = 2(tau - tau*)).
fold = lambda r: (r + abs(r))/2
hh = mp.mpf(10)**-12
cd = lambda r: (fold(r+hh) - fold(r-hh))/(2*hh)
agree = all(fold(r) == max(r, 0) for r in (mp.mpf("-0.1"), mp.mpf("0.1"), mp.mpf(0)))
ok("O5", agree and abs(cd(mp.mpf("-0.1"))) < 1e-9 and abs(cd(mp.mpf("0.1"))-1) < 1e-9 and abs(cd(mp.mpf(0))-mp.mpf("0.5")) < 1e-9,
   f"domain: off the seam (r = -0.1, 0.1) the fold (r+|r|)/2 equals max(r,0) with slopes {mp.nstr(cd(mp.mpf('-0.1')),3)} and {mp.nstr(cd(mp.mpf('0.1')),3)}; "
   f"edge: at r = 0 the central difference is {mp.nstr(cd(mp.mpf(0)),3)}, neither one-sided slope -- the kernel-side reflection has a corner, nothing continues across it")
# O6: failing twin -- an off-line pair planted at gamma_5 (Re 1/2 + 0.15) must be read back at every carrier, same orders
eps = mp.mpf("0.15")
P2 = [p for p in rho if abs(p.imag) != gam[4]] + [mp.mpf("0.5")+eps+1j*gam[4], mp.mpf("0.5")+eps-1j*gam[4], mp.mpf("0.5")-eps+1j*gam[4], mp.mpf("0.5")-eps-1j*gam[4]]
tw = [(s_, s_ - Asup(s_, jof(s_), P2)/Asup(s_, jof(s_)+1, P2)) for s_ in (mp.mpf(4), mp.mpf(6), mp.mpf(10))]
ok("O6", all(abs(h-(mp.mpf("0.5")+eps)) < mp.mpf("0.005") for _, h in tw), "failing twin read back - an off-line pair at Re 1/2 + 0.15 (height gamma_5) moves every carrier's read-off to " + ", ".join(mp.nstr(h,6) for _, h in tw) + " (1/2 is not returned)")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
