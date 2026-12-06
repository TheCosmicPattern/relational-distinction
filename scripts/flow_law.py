"""One flowing function (section 5.5): the whole order-ladder is F(s-z); beta_* is its singularity nearest the critical line.

Taylor generating identity: A_j(s) = (-1)^j F^(j)(s)/j!, so  sum_{j>=0} A_j(s) z^j = F(s - z)  inside the disc of convergence
(|z| < distance from s to the nearest singularity of F); outside that disc the series diverges.  The ladder
of rungs is one analytic function flowing in z, and its radius of convergence in z is the distance from s to the nearest
singularity of F (for the F of section 1: the pole at 0 and the zeros rho).

G1 checks the ladder on an actual function rather than the model: for Lxi = xi'/xi (whose poles are exactly the zeros of zeta,
residue = multiplicity) the Taylor coefficients of Lxi at s, computed from zeta, zeta' and digamma, must equal the pole sum
sum_rho (s - rho)^-(j+1) over the zeros (mpmath zetazero, 50 of them) plus the Riemann-von Mangoldt tail integral.  A planted
off-line zero is the failing twin.  (The F of section 1 has the same poles with other residues; the law is the same.)

Below that, the nearest-singularity readings are verified on the pole model (the low zeros + a unit pole at 0), a model check:
  - at a real point s=sigma: radius = distance to the pole at 0 (= sigma)      [the unfolded reading];
  - along the line Re s=sigma: radius = distance to the nearest zero (sigma - max_rho Re rho)  [the fold], read at every
    zero height t = gamma_k (a single height can miss an off-line zero at another height: G4b).
Conclusive form: RH <=> the one flow's singularity nearest the critical line lies on it, beta_* = max_rho Re rho = 1/2.

Coordinate interworking: z (order/ladder), tau (heat, F_tau=-F_xx), x (position) are three coordinates of the one F;
beta_* is a property of its singularities, read identically in each."""
import mpmath as mp
mp.mp.dps = 40
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)

gam = [mp.mpf(g) for g in ["14.134725142","21.022039639","25.010857580","30.424876126","32.935061588",
                           "37.586178159","40.918719012","43.327073281","48.005150881","49.773832478"]]
rho = [mp.mpf("0.5")+1j*g for g in gam] + [mp.mpf("0.5")-1j*g for g in gam]
a0 = mp.mpf(1)                                  # unit pole at 0 (F's non-zero singular part, modelled)
half = mp.mpf(1)/2
def Fm(s):  return sum(1/(s-r) for r in rho) + a0/s
def Aj(s,j):return sum(1/(s-r)**(j+1) for r in rho) + a0/s**(j+1)   # (-1)^j F^(j)/j! for simple poles

# ---- G1: the ladder of an actual function (xi'/xi) against its pole sum -- two routes ----
mp.mp.dps = 30
def Lxi(s): return 1/s + 1/(s-1) - mp.log(mp.pi)/2 + mp.digamma(s/2)/2 + mp.zeta(s, derivative=1)/mp.zeta(s)
s1 = mp.mpc(2, 20); M = 50
tc = mp.taylor(Lxi, s1, 6)
zs = [mp.zetazero(n).imag for n in range(1, M+1)]; Tcut = (zs[-1] + mp.zetazero(M+1).imag)/2
def polesum(pts, j): return sum(1/(s1-p)**(j+1) for p in pts)
on = [half+1j*g for g in zs] + [half-1j*g for g in zs]
off = [p for p in on if abs(p.imag) != zs[2]] + [mp.mpc("0.51", zs[2]), mp.mpc("0.51", -zs[2])]      # twin: zero 3 moved to Re 0.51
rel = []; twin = []
for j in range(2, 7):
    A = (-1)**j*tc[j]
    tail = mp.quad(lambda t: (1/(s1-half-1j*t)**(j+1) + 1/(s1-half+1j*t)**(j+1))*mp.log(t/(2*mp.pi))/(2*mp.pi), [Tcut, mp.inf])
    rem = abs(A - polesum(on, j) - tail)
    rel.append(rem/abs(tail)); twin.append(abs(A - polesum(off, j) - tail)/rem)
ok("G1", max(rel) < mp.mpf("0.005"),
   f"ladder of xi'/xi at s = 2+20i, j = 2..6: Taylor coefficients (from zeta, zeta', digamma) = pole sum over {M} zeros + von Mangoldt tail; "
   f"what remains is at most {mp.nstr(max(rel),2)} of the tail (the tail's own smoothing error)")
ok("G1-twin", min(twin) > 10**5, f"failing twin rejected - with zero 3 planted at Re 0.51 the mismatch grows by a factor of at least {mp.nstr(min(twin),3)}")
mp.mp.dps = 40
# G1m scoped: the generating-function law on the pole model.  Domain: |z| below the radius (here 4, the pole at 0 seen from s = 4):
# partial sums converge to F(s - z).  Edge: z just outside the disc (z = 4.4): the partial sums must diverge, growing by
# (4.4/4)^40 = 45 between 80 and 120 terms, while F(s - z) itself is finite.
s0 = mp.mpf(4)
dom = max(abs(sum(Aj(s0,j)*z**j for j in range(400)) - Fm(s0-z)) for z in (mp.mpf("0.7"), mp.mpf("3.2"), mp.mpf("-3.2")))
zo = mp.mpf("4.4"); p80 = sum(Aj(s0,j)*zo**j for j in range(80)); p120 = sum(Aj(s0,j)*zo**j for j in range(120))
grow = abs(p120 - Fm(s0-zo))/abs(p80 - Fm(s0-zo))
ok("G1m", dom < mp.mpf(10)**-30 and abs(grow/(zo/4)**40 - 1) < mp.mpf("0.05"),
   f"domain: inside the disc |z| < 4 (z = 0.7, +-3.2, 400 terms) sum_j A_j(4) z^j = F(4 - z) to {mp.nstr(dom,2)}; "
   f"edge: at z = 4.4, outside, the partial-sum error grows by {mp.nstr(grow,5)} from 80 to 120 terms (predicted (1.1)^40 = {mp.nstr((zo/4)**40,5)}): "
   "the ladder is F(s - z) only inside the disc")

# ---- G2: radius at a real point = distance to the nearest singularity (the pole at 0) ----
def radius(s, jlo=60, jhi=90, A=Aj):
    j = jhi-1                                           # |A_j/A_{j+1}| -> radius, read at the predeclared order jhi-1
    return abs(A(s,j)/A(s,j+1))
rad_pt = radius(mp.mpf(4))
ok("G2", abs(rad_pt-4) < mp.mpf("1e-6"),
   f"model: at the real point s=4 the z-radius -> nearest singularity = the pole at 0 (=4); measured {mp.nstr(rad_pt,12)} (unfolded reading)")

# ---- G3: radius along the line = distance to the nearest zero, read at every zero height -> max Re rho ----
def line_read(sig, A=Aj):
    return max(sig - radius(sig + 1j*g, 120, 160, A) for g in gam)
devs = []
for sig in (mp.mpf(4), mp.mpf(6)):
    rd = line_read(sig); devs.append(abs(rd-half))
    print(f"   line Re s = {int(sig)}: max over the ten zero heights of sigma - radius (order 159) = {mp.nstr(rd, 12)}")
ok("G3", max(devs) < mp.mpf("1e-3"), f"model: along Re s = 4 and 6 the read-off max Re rho is 1/2 at order 159 (deviations {', '.join(mp.nstr(d_,3) for d_ in devs)}): the fold")
r10 = line_read(mp.mpf(10)); r10b = max(mp.mpf(10) - radius(mp.mpf(10)+1j*g, 0, 1200) for g in gam)
print(f"[RECORD] G3b: at Re s = 10 the same order-159 reading over all ten heights gives {mp.nstr(r10,8)}, not 1/2; at order 1199 it gives {mp.nstr(r10b,8)} "
      "-- a convergence measurement, not a check: where two zeros are nearly equidistant from the reading point (gamma_9, gamma_10: 9.5 against 9.66) "
      "the ratio converges slowly; the order needed grows with sigma; a reading at gamma_1 alone does not show this")

# ---- G4: control -- an off-axis pair MOVES the reading; at a different height it is missed by a one-height reader ----
eps = mp.mpf("0.2")
def Aplant(k):
    pts = [p for p in rho if abs(p.imag) != gam[k]] + [half+eps+1j*gam[k], half+eps-1j*gam[k], half-eps+1j*gam[k], half-eps-1j*gam[k]]
    return lambda s, j: sum(1/(s-r)**(j+1) for r in pts) + a0/s**(j+1)
A0 = Aplant(0); rd0 = line_read(mp.mpf(4), A0)
ok("G4", abs(rd0 - (half+eps)) < mp.mpf("1e-6"), f"control: plant an off-axis pair at Re = 1/2+{mp.nstr(eps,2)} at gamma_1; the read-off becomes {mp.nstr(rd0,10)} = 1/2+eps")
A6 = Aplant(6); one = mp.mpf(4) - radius(mp.mpf(4)+1j*gam[0], 120, 160, A6); allh = line_read(mp.mpf(4), A6)
ok("G4b", abs(one-half) < mp.mpf("1e-3") and abs(allh-(half+eps)) < mp.mpf("1e-6"),
   f"failing twin rejected - with the pair planted at gamma_7, reading at t = gamma_1 alone returns {mp.nstr(one,8)} (misses it); reading at every zero height returns {mp.nstr(allh,10)}")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
