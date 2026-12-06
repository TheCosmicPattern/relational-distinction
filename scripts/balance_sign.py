"""The one sign the equipoise reads: the fold read-off is max_rho Re rho, a sign-definite functional of the scene.
  unfolded   A_j(sigma)/A_{j+1}(sigma)              -> sigma - (nearest pole to the point) : BLIND to where the zeros sit
  folded     max_k|A_j(sigma+i gamma_k)|/max_k|A_{j+1}(sigma+i gamma_k)| -> sigma - max_rho Re rho  : reports it
So link 5 is one number. RH is max_rho Re rho = 1/2. Plant an off-axis quadruple rho = (1/2 +- eps) +- i gamma:
the folded read-off returns 1/2 + eps (it sees the pair); the unfolded read-off does not move (stays at the pole at 0).
Equivalently every normalised gap delta_j is real and positive (zeros real in t=x^2 and on the line); max Re rho = 1/2 is that.
MODEL check: the scene is the ten lowest ordinates with the zeros PLACED by hand (on the line, or moved off it); the line is read
at the ten zero heights at the predeclared order j = 110 (sigma = 6).  Tolerance 0.02; the measured deviations are printed.
Direction: the folded reading determines the unfolded one's blindness, not conversely (S4).  Failing twin: one off-line pair
planted at a single height (gamma_7) among on-line zeros must be read back (S6)."""
import mpmath as mp
mp.mp.dps = 30
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
gam = [mp.mpf(g) for g in ["14.134725142","21.022039639","25.010857580","30.424876126","32.935061588",
                           "37.586178159","40.918719012","43.327073281","48.005150881","49.773832478"]]
a0 = mp.mpf(1)                      # non-zero part of F: a unit double pole at 0
def poles(eps, only=None):         # eps=0: on the line (pair); eps>0: off-axis quadruple beta, 1-beta each +- i gamma (at height index `only` if given)
    out=[]
    for k, g in enumerate(gam):
        b = mp.mpf("0.5") + (eps if only is None or k == only else 0)
        if b == mp.mpf("0.5"): out += [b+1j*g, b-1j*g]
        else:      out += [b+1j*g, b-1j*g, (1-b)+1j*g, (1-b)-1j*g]
    return out, max(mp.re(p) for p in out)
def A(sig, j, P, line):            # ladder rung read at sigma (line=False) or max over the zero heights on Re s=sigma (line=True)
    if not line:
        z = sum((1/(sig-p)**(j+1)).real for p in P) + a0*(j+1)/sig**(j+2)
        return abs(z)
    best = mp.mpf(0)
    for g in gam:
        v = abs(sum(1/((sig+1j*g)-p)**(j+1) for p in P) + a0*(j+1)/(sig+1j*g)**(j+2))
        best = max(best, v)
    return best
sig = mp.mpf(6); j = 110
for eps, tag in [(mp.mpf(0),"S1"), (mp.mpf("0.1"),"S2"), (mp.mpf("0.2"),"S3")]:
    P, mx = poles(eps)
    folded = sig - A(sig,j,P,True)/A(sig,j+1,P,True)
    ok(tag, abs(folded-mx) < mp.mpf("0.02"), f"model, all ten zeros at Re 1/2+{mp.nstr(eps,3)}: folded read-off {mp.nstr(folded,6)} against max Re rho = {mp.nstr(mx,4)} (deviation {mp.nstr(abs(folded-mx),3)})")
# the failing twin: the unfolded reading is blind to eps - it returns sigma - pole-at-0 regardless
P0,_=poles(mp.mpf(0)); P2,m2=poles(mp.mpf("0.2"))
u0 = sig - A(sig,j,P0,False)/A(sig,j+1,P0,False); u2 = sig - A(sig,j,P2,False)/A(sig,j+1,P2,False)
ok("S4", abs(u0-u2) < mp.mpf("0.01") and abs(u0-sig*(1-(j+1)/(j+2))) < mp.mpf("0.02"),
   f"control (failing twin) - the UNFOLDED read-off is blind to the off-axis pair: {mp.nstr(u0,5)} at eps=0 and {mp.nstr(u2,5)} at eps=0.2 both sit at the pole at 0 ({mp.nstr(sig/(j+2),5)}), moving by {mp.nstr(abs(u0-u2),2)}; only the fold sees the sign")
rows=[]
for eps in ("0","0.05","0.1","0.15","0.2"):
    e=mp.mpf(eps); P,mx=poles(e); f=sig-A(sig,j,P,True)/A(sig,j+1,P,True); rows.append((e,mx,f))
dmax = max(abs(f-mx) for _,mx,f in rows)
ok("S5", dmax < mp.mpf("0.02") and all(rows[k][2]<rows[k+1][2] for k in range(4)),
   "the one number tracks the sign monotonically (deviation up to " + mp.nstr(dmax,3) + " at order 110): " + ", ".join(f"eps {mp.nstr(e,3)}->{mp.nstr(f,5)}" for e,_,f in rows))
# S6: failing twin -- one off-line pair at a single height among on-line zeros (planted at gamma_7) is read back
P7, m7 = poles(mp.mpf("0.1"), only=6)
f7 = sig - A(sig,j,P7,True)/A(sig,j+1,P7,True)
ok("S6", abs(f7-m7) < mp.mpf("0.02") and abs(f7-mp.mpf("0.5")) > mp.mpf("0.05"), f"failing twin read back - one off-line quadruple at Re 1/2 +- 0.1, height gamma_7, the other nine on the line: folded read-off {mp.nstr(f7,6)} (max Re rho {mp.nstr(m7,3)}), not 1/2")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
