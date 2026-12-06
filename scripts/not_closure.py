"""The one way, through the NOTs (the carrier-relative complement): the NOT is the carrier-relative complement !H = K\\H in a DECLARED
carrier K - not a bit flip, not numeric 0 - and it keeps four cells apart: excluded (K\\H), unresolved alias
(H minus the horizon), BALANCED ZERO (a valid 0, the equipoise), empty/out-of-domain. Every closure in the corpus is
one statement in this form: the NOT-set is empty. RH's link 5 is |K\\H| = 0 with the on-axis equipoise points sitting
in the balanced-zero cell, NOT the excluded cell; the Collatz instance (developed separately) is K cap Z_{>0} = empty in the same form.
Here the carrier is READ, not typed: t = ((rho - 1/2)/i)^2 for zeros rho found by two-dimensional root-finding of zeta from
starts off the line (t > 0 real <=> rho on the line; t non-real <=> off it).  The failing twin is an actual function with an
off-line zero (Davenport-Heilbronn, no Euler product): its carrier must show one NOT element."""
import mpmath as mp
mp.mp.dps = 30
res = []
def ok(tag, c, msg): print(f"[{'PASS' if c else 'FAIL'}] {tag}: {msg}"); res.append(c)
half = mp.mpf(1)/2
def cells(tvals, tol=mp.mpf(10)**-15):
    H = [t for t in tvals if abs(mp.im(t)) <= tol*abs(t) and mp.re(t) > 0]      # admitted: real and positive (on the line)
    zero = [t for t in tvals if abs(t) <= tol]                                    # balanced zero (equipoise) kept apart
    notH = [t for t in tvals if t not in H and t not in zero]                     # the NOT: off the line
    return H, notH, zero
# N1: the carrier of zeta's first ten zeros, each found by 2D root-finding from a start at Re s = 0.6 (no on-line assumption)
starts = [mp.mpf(g) for g in ("14.13", "21.02", "25.01", "30.42", "32.94", "37.59", "40.92", "43.33", "48.01", "49.77")]
found = [mp.findroot(mp.zeta, mp.mpc("0.6", g)) for g in starts]
K = [((r - half)/1j)**2 for r in found]
H, notH, zero = cells(K)
dev = max(abs(mp.re(r) - half) for r in found)
ok("N1", len(H) == 10 and len(notH) == 0 and len({mp.nstr(r.imag, 8) for r in found}) == 10,
   f"zeta, carrier read from 10 zeros found from starts at Re 0.6: admitted |H| = {len(H)} (t real > 0), NOT-set |K\\H| = {len(notH)}; largest |Re rho - 1/2| = {mp.nstr(dev, 3)}")
# N1-twin: an actual off-line zero -- Davenport-Heilbronn (functional equation, no Euler product)
chi5 = [0, 1, 1j, -1j, -1]
kap = (mp.sqrt(10 - 2*mp.sqrt(5)) - 2)/(mp.sqrt(5) - 1)
dh = lambda s: (1 - 1j*kap)/2*mp.dirichlet(s, chi5) + (1 + 1j*kap)/2*mp.dirichlet(s, [0, 1, -1j, 1j, -1])
zdh = mp.findroot(dh, mp.mpc("0.8085", "85.6993"))
zon = mp.findroot(dh, mp.mpc("0.6", "5.1"))                         # a DH zero near the line, for contrast
KD = [((z - half)/1j)**2 for z in (zon, zdh)]
H2, notH2, _ = cells(KD)
ok("N1-twin", len(notH2) == 1 and abs(dh(zdh)) < mp.mpf(10)**-20,
   f"failing twin read back - Davenport-Heilbronn zeros at {mp.nstr(zon, 8)} and {mp.nstr(zdh, 8)}: carrier gives |H| = {len(H2)}, |NOT| = {len(notH2)} (t = {mp.nstr(KD[1], 6)} is not real)")
print(f"[RECORD] N2: carrier balance D = |H| - |NOT| = {len(H) - len(notH)} = 2|H| - |K excl. the balanced zero| -- not a check: it holds by the definition of the cells")
# N3: the Hankel form's signature reads |NOT| as its count of negative eigenvalues (a conjugate pair off the axis)
def hankel_negs(atoms, w, N):
    mom = [sum(w[k]*atoms[k]**p for k in range(len(atoms))).real for p in range(2*N-1)]
    Hm = mp.matrix([[mom[i+j] for j in range(N)] for i in range(N)])
    ev = mp.eigsy(Hm, eigvals_only=True)
    return sum(1 for e in ev if e < -mp.mpf(10)**-20)
onaxis = [mp.mpf("1"), mp.mpf("0.5"), mp.mpf("0.333"), mp.mpf("0.2")]; w = [mp.mpf(1)]*4
offaxis = [mp.mpf("1"), mp.mpf("0.5"), mp.mpf("0.3")+mp.mpf("0.2")*1j, mp.mpf("0.3")-mp.mpf("0.2")*1j]
n_on = hankel_negs(onaxis, w, 3); n_off = hankel_negs(offaxis, w, 3)
ok("N3", n_on == 0 and n_off == 1, f"off-axis form: the NOT element is a conjugate pair (complex t); the Hankel signature counts it - {n_on} negative eigenvalues on the line, {n_off} with one pair off = |NOT-set| (exact form in discriminant_tower.py)")
# N4 scoped: carrier-relative NOT (off the line) against a bit-flip 'not' (t <= 0, i.e. 1 - indicator of t > 0).
# Domain: carriers without a balanced zero (the zeta carrier of N1, the DH carrier) -- the two agree.
# Edge: the same zeta carrier with the balanced zero t = 0 adjoined -- the bit flip must count exactly one more than the carrier NOT.
bitflip = lambda Kc: [t for t in Kc if not (abs(mp.im(t)) <= mp.mpf(10)**-15*abs(t) and mp.re(t) > 0)]
K0 = K + [mp.mpf(0)]
agree_dom = len(bitflip(K)) == len(cells(K)[1]) and len(bitflip(KD)) == len(cells(KD)[1])
diff_edge = len(bitflip(K0)) - len(cells(K0)[1])
ok("N4", agree_dom and diff_edge == 1 and len(cells(K0)[2]) == 1,
   f"domain: with no balanced zero in the carrier the bit-flip and carrier-relative NOTs agree (zeta: {len(bitflip(K))} = {len(cells(K)[1])}; DH: {len(bitflip(KD))} = {len(cells(KD)[1])}); "
   f"edge: with t = 0 adjoined the bit flip counts {diff_edge} more -- it swallows the balanced zero into the excluded cell; the carrier NOT keeps it apart")
# N5 scoped (direction): a modulus-only reader |t| against the sign-seeing reader t.
# Domain: an on-line carrier (t real > 0) -- |t| = t, the modulus reader loses nothing (same number of distinct values).
# Edge: the DH carrier with its off-line zero -- t and conj t have the same modulus, so the modulus reader merges the conjugate pair.
# Direction: t determines |t| (always); |t| does not determine t off the line.
KDp = KD + [mp.conj(KD[1])]
dom5 = len({mp.nstr(abs(t), 12) for t in K}) == len({mp.nstr(t, 12) for t in K})
edge5 = len({mp.nstr(abs(t), 12) for t in KDp}), len({mp.nstr(t, 12) for t in KDp})
ok("N5", dom5 and edge5[0] == edge5[1] - 1,
   f"domain: on zeta's on-line carrier the modulus reader sees all {len(K)} values (|t| = t); edge: on the DH carrier with the conjugate pair it sees "
   f"{edge5[0]} values where there are {edge5[1]} -- the pair stays an unresolved alias; direction: t fixes |t|, |t| does not fix t off the line "
   "(the sign-seeing fold read-off of balance_sign.py resolves it)")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)    # nonzero exit when any FAIL line was printed
