#!/usr/bin/env python3
"""Timing of the transitions of the chain's waveform, read at the paces of the potential.

Same chain as prct_flux_sexton.py / prct_flux_whole.py.  At a probe a (removed unit atom at height T = 2 pi / a, K ordinates
below T) and an order n, three counts are read off the one waveform and the one potential:

    z_n = transitions (sign changes) of the forward waveform P_0(a), ..., P_n(a)          (head)
    t_n = transitions of the waveform restarted at site n+1 = eigenvalues above a of the chain beyond site n   (what the
          potential beyond n can still hold)
    g_n = 1 if the remaining reciprocal flux  sum_(k>n) 1/f_k(a)  is negative, else 0     (site)

    K = z_n + g_n + t_n      at every order n          (derived: removing site n interlaces the spectrum; the remaining
                                                        reciprocal flux is <delta_n,(a-J)^-1 delta_n> / (a P_n(a)^2))

So the k-th transition of the waveform falls between the order at which the potential beyond can no longer hold
K-k+1 transitions and the order at which it can no longer hold K-k, at the first order there with g = 0.  The pace
orders are properties of the potential alone (the eigenvalues of the tails); the place inside the slot is the site bit.
The last transition, the step n*, and the exceptional intervals are read from the same record.

Run:  python3 (with mpmath) -B prct_flux_timing.py        (about one minute; prints only)
"""
import json
import os
import sys
import time

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()
out = []


def ok(tag, cond, msg):
    out.append(bool(cond))
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}", flush=True)


mp.mp.dps = 120
data = json.load(open(os.path.join(HERE, "whole_chain_hp_1300_70.json")))
h0 = mp.mpf(data["h0"])
bsq = [None] + [mp.mpf(v) for v in data["b"]]
NB = len(bsq) - 1
beta = [None] + [mp.sqrt(v) for v in bsq[1:]]
P0 = 1 / mp.sqrt(h0)
bf = [None] + [float(v) for v in beta[1:]]
b2 = [None] + [v * v for v in bf[1:]]
P0f = float(P0)
mp.mp.dps = 60
NG = 40
gam = [None] + [mp.zetazero(j).imag for j in range(1, NG + 1)]
gf = [None] + [float(g) for g in gam[1:]]
JMAX = 38
NTOP = 125          # orders used for statements about the tail (the cached chain ends at 139)


def tail_count(a, n):
    """Transitions of the waveform restarted at site n+1 (sites n+1 .. NB): eigenvalues of that chain above a."""
    if n + 1 > NB:
        return 0
    p = a
    cnt = 1 if p < 0 else 0
    for i in range(n + 2, NB + 1):
        p = a - b2[i] / p if p != 0 else -1e300
        if p < 0:
            cnt += 1
    return cnt


# ------------------------------------------------------------------ pace table: j-th largest eigenvalue of the chain beyond site n
LAM = []
for n in range(0, NB):
    size = NB - n
    row = []
    for j in range(1, min(JMAX, size // 2) + 1):
        lo, hi = 0.0, 1.0
        for _ in range(46):
            mid = (lo + hi) / 2
            if tail_count(mid, n) >= j:
                lo = mid
            else:
                hi = mid
        row.append((lo + hi) / 2)
    LAM.append(row)
print(f"pace table built: eigenvalues of every tail (sites n+1 .. {NB}), n = 0 .. {NB - 1}   [{time.time() - t0:.0f}s]", flush=True)


def t_of(a, n):
    row = LAM[n] if n < NB else []
    c = 0
    for v in row:
        if v > a:
            c += 1
        else:
            break
    return c


def forward(a, upto=NB):
    """Orders of the transitions of the forward waveform, and the step n* (double precision)."""
    Pm = P0f
    Pn = a * Pm / bf[1]
    q = a * bf[1] * Pn * Pm
    trans = []
    nstar = 1 if q >= 1.0 else None
    nxt = None
    for n in range(1, upto):
        Pnext = (a * Pn - bf[n] * Pm) / bf[n + 1]
        f = a * bf[n + 1] * Pnext * Pn
        if f < 0:
            trans.append(n + 1)
        if nstar == n:
            nxt = q + f >= 1.0
        q += f
        if nstar is None and q >= 1.0:
            nstar = n + 1
        Pm, Pn = Pn, Pnext
        if abs(Pn) > 1e140:
            Pm *= 1e-140
            Pn *= 1e-140
            q = 2.0 if nstar is not None else q * 1e-280
    return trans, nstar, nxt


def a_of(K, r):
    lo = gf[K] if K >= 1 else 0.0
    return 6.283185307179586 / (lo + r * (gf[K + 1] - lo))


def xi_logder(T):
    s = mp.mpf("0.5") + 1j * T
    v = 1 / s + 1 / (s - 1) - mp.log(mp.pi) / 2 + mp.digamma(s / 2) / 2 + mp.zeta(s, derivative=1) / mp.zeta(s)
    return (1j * v).real


# ------------------------------------------------------------------ T1. the three counts
print("\nT1. K = (transitions so far) + (site bit) + (transitions the potential beyond can still hold)")
bad = []
tested = 0
gbits = {0: 0, 1: 0}
ctl_tested = ctl_bad = 0
pend_rule_tested = pend_rule_bad = 0
for K in range(1, 21):
    for rs in ("0.1", "0.3", "0.5", "0.7", "0.9"):
        am = 2 * mp.pi / (gam[K] + mp.mpf(rs) * (gam[K + 1] - gam[K]))
        a = float(am)
        L = -(mp.pi / am) * xi_logder(2 * mp.pi / am)
        P = [P0, am * P0 / beta[1]]
        for n in range(1, NB):
            P.append((am * P[n] - beta[n] * P[n - 1]) / beta[n + 1])
        f = [None] + [am * beta[n] * P[n] * P[n - 1] for n in range(1, NB + 1)]
        rem = [mp.mpf(0)] * (NB + 2)                    # rem[n] = sum_(k>n) 1/f_k, k <= NB
        for n in range(NB - 1, -1, -1):
            rem[n] = rem[n + 1] + 1 / f[n + 1]
        R = mp.mpf(0)
        q = mp.mpf(0)
        z = 0
        nstar = None
        for n in range(1, 101):
            R += 1 / f[n]
            q += f[n]
            if nstar is None and q >= 1:
                nstar = n
            if f[n] < 0:
                z += 1
            g = 1 if rem[n] < 0 else 0
            t = t_of(a, n)
            tested += 1
            gbits[g] += 1
            if z + g + t != K:
                bad.append((K, rs, n, z, g, t))
            if abs(R - L) > mp.mpf(10) ** (-25):          # control: the same bit from the logarithmic derivative of Xi
                ctl_tested += 1
                if (1 if R > L else 0) != g:
                    ctl_bad += 1
        if nstar is not None and nstar <= 100 and t_of(a, nstar) == 0:
            zs = sum(1 for n in range(1, nstar + 1) if f[n] < 0)
            Rs = mp.fsum(1 / f[n] for n in range(1, nstar + 1))
            pend_rule_tested += 1
            if (zs < K) != (Rs > L):
                pend_rule_bad += 1
print(f"   places x orders tested: {tested}; site bit 0 at {gbits[0]}, 1 at {gbits[1]}")
ok("T1", not bad, f"the three counts add to K at every order (exceptions: {bad[:4]})")
ok("T1b", ctl_bad == 0, f"the site bit read from -(T/2) Xi'/Xi agrees with the one read from the chain ({ctl_tested} orders where the difference exceeds 1e-25)")
ok("T1c", pend_rule_bad == 0 and pend_rule_tested > 50,
   f"at the step: a transition is still to come exactly when the reciprocal flux gathered so far exceeds -(T/2) Xi'/Xi ({pend_rule_tested} places)")

# ------------------------------------------------------------------ T2. the pace curve of the potential
print("\nT2. Pace curve: the largest probe value a at which the potential beyond site n still holds one transition")
print("     n    top of the tail    beta_(n+1)+beta_(n+2)   ratio     height 2 pi / top")
rat = []
for n in (0, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120):
    top = LAM[n][0]
    est = bf[n + 1] + bf[n + 2]
    rat.append(top / est)
    print(f"   {n:4d}    {top:.8f}        {est:.8f}          {top / est:.4f}     {6.283185307179586 / top:9.4f}")
# T2 scoped.  Domain: by Cauchy interlacing the top eigenvalue of the tail cannot rise when a site is removed, and with every
# off-diagonal beta != 0 it strictly falls; second route for the pace values: the top eigenvalue of the tail matrix by dense
# symmetric eigensolution (mpmath eigsy) at n = 100, 110, 120 against the Sturm-count bisection.  Edge: a vanishing off-diagonal --
# with beta_(n0+2) = 0 the site n0+1 decouples and the pace must stop falling there: top(n0) = top(n0+1).
drops = [LAM[n][0] - LAM[n + 1][0] for n in range(0, NTOP)]
dense = []
with mp.workdps(30):
    for n in (100, 110, 120):
        size = NB - n
        Jm = mp.matrix(size, size)
        for i in range(size - 1):
            Jm[i, i + 1] = Jm[i + 1, i] = mp.mpf(bf[n + 2 + i])
        dense.append(float(abs(max(mp.eigsy(Jm, eigvals_only=True)) - LAM[n][0])))
def top_with(b2m, n):
    def cnt(a):
        p = a; c = 1 if p < 0 else 0
        for i in range(n + 2, NB + 1):
            p = a - b2m[i] / p if p != 0 else -1e300
            if p < 0:
                c += 1
        return c
    lo, hi = 0.0, 1.0
    for _ in range(46):
        mid = (lo + hi) / 2
        if cnt(mid) >= 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
n0 = 40
b2z = b2[:]; b2z[n0 + 2] = 0.0
t0z, t1z = top_with(b2z, n0), top_with(b2z, n0 + 1)
ok("T2", min(drops) > 0 and max(dense) < 1e-12 and abs(t0z - t1z) < 1e-13 and LAM[n0][0] - LAM[n0 + 1][0] > 1e-6,
   f"domain: the pace curve (top of the tail beyond site n) strictly falls for n = 0 .. {NTOP} (least drop {min(drops):.2e}); the bisection pace values "
   f"agree with dense eigensolutions of the tail at n = 100, 110, 120 to {max(dense):.1e}; edge: with beta_{n0 + 2} = 0 the pace at n = {n0}, {n0 + 1} is "
   f"{t0z:.10f}, {t1z:.10f} -- equal (it stops falling where the chain decouples), against a drop of {LAM[n0][0] - LAM[n0 + 1][0]:.2e} on the true chain")
print(f"   top of the tail over the local band edge beta_(n+1)+beta_(n+2): between {min(rat):.4f} and {max(rat):.4f} at these orders")

# ------------------------------------------------------------------ T3. each transition sits in its slot
print("\nT3. The k-th transition falls between two consecutive pace orders of the potential")
slot_bad = []
delay_hist = {}
slot_len = {}
frac_bins = [0] * 5
ntr = 0
for K in range(1, 31):
    for i in range(1, 40):
        a = a_of(K, i / 40.0)
        trans, nstar, nxt = forward(a)
        if len(trans) < K:
            continue
        tn = [t_of(a, n) for n in range(0, NTOP + 1)]
        for k in range(1, K + 1):
            chi = trans[k - 1]
            if chi > NTOP:
                continue
            lo = next((n for n in range(0, NTOP + 1) if tn[n] <= K - k), None)       # potential can no longer hold K-k+1
            hi = next((n for n in range(0, NTOP + 1) if tn[n] <= K - k - 1), None)   # ... can no longer hold K-k
            if lo is None:
                continue
            ntr += 1
            if chi < lo or (hi is not None and chi > hi):
                slot_bad.append((K, i / 40.0, k, chi, lo, hi))
            d = chi - lo
            delay_hist[d] = delay_hist.get(d, 0) + 1
            if hi is not None and hi > lo:
                slot_len[hi - lo] = slot_len.get(hi - lo, 0) + 1
                x = (chi - lo) / (hi - lo)
                frac_bins[min(4, int(x * 5))] += 1
print(f"   transitions read: {ntr}")
ok("T3", ntr > 0 and not slot_bad, f"{ntr} transitions read (at least one required); every transition lies in its slot (exceptions: {slot_bad[:3]})")
print("   orders between the pace being reached and the transition: " + ", ".join(f"{d}: {c}" for d, c in sorted(delay_hist.items())[:12]))
print("   place inside the slot (fifths, from the pace order): " + ", ".join(str(c) for c in frac_bins))
print("   slot lengths (orders): " + ", ".join(f"{d}: {c}" for d, c in sorted(slot_len.items())[:14]))

# ------------------------------------------------------------------ T4. the last transition and the step, read at the last pace
print("\nT4. When the potential's last pace is reached: is a transition still to come, and where does the step fall")
GS = 1000
late_tot = tot = 0
per_gap = {}
step_minus_pace = {}
late_delay = {}
pend_not_late = 0
pend = 0
exc = 0
exc_rule_bad = 0
stretch_gaps = set()
for K in range(1, 34):
    lt = 0
    cnt = 0
    for i in range(GS):
        a = a_of(K, (i + 0.5) / GS)
        trans, nstar, nxt = forward(a)
        if nstar is None or len(trans) < K or nstar > NTOP:
            continue
        nT = next((n for n in range(0, NTOP + 1) if t_of(a, n) == 0), None)
        if nT is None:
            continue
        z_at = sum(1 for c in trans if c <= nT)
        late = z_at < K
        cnt += 1
        tot += 1
        if late:
            lt += 1
            late_tot += 1
            d = trans[K - 1] - nT
            late_delay[d] = late_delay.get(d, 0) + 1
        d2 = nstar - nT
        step_minus_pace[d2] = step_minus_pace.get(d2, 0) + 1
        pending = trans[K - 1] > nstar
        if pending:
            pend += 1
            stretch_gaps.add(K)
            if not late:
                pend_not_late += 1
        if nxt is False:
            exc += 1
            if trans[K - 1] != nstar + 1:
                exc_rule_bad += 1
    per_gap[K] = (lt, cnt)
print(f"   places read: {tot} (gaps 1 .. 33, {GS} per gap)")
print(f"   a transition still to come when the last pace is reached: {late_tot} places = {100.0 * late_tot / tot:.2f}%")
print("   per gap, in percent: " + ", ".join(f"{K}:{100.0 * lt / cnt:.0f}" for K, (lt, cnt) in sorted(per_gap.items()) if cnt))
print("   orders from the last pace to that transition: " + ", ".join(f"{d}: {c}" for d, c in sorted(late_delay.items())[:16]))
print("   step minus last pace order: " + ", ".join(f"{d}: {c}" for d, c in sorted(step_minus_pace.items())))
print(f"   step before the last transition: {pend} places, in gaps {sorted(stretch_gaps)}; exceptional places: {exc}")
ok("T4a", pend > 0 and pend_not_late == 0, f"{pend} places where the step comes before the last transition (at least one required); wherever the step comes before the last transition, that transition was still to come when the last pace was reached")
ok("T4b", exc > 0 and exc_rule_bad == 0, f"{exc} exceptional places (at least one required); at every exceptional place the last transition is at order n* + 1")
print(f"   the step falls between {min(step_minus_pace)} and {max(step_minus_pace)} orders after the last pace order (it can come before it)")

# ------------------------------------------------------------------ T5. the record for the integer probes
print("\nT5. Timing record for a = x_1 / c: pace orders of the potential, then the transition orders of the waveform")
for c in (2, 3, 4, 5):
    T = c * gf[1]
    K = sum(1 for j in range(1, NG + 1) if gf[j] < T)
    a = 6.283185307179586 / T
    trans, nstar, nxt = forward(a)
    tn = [t_of(a, n) for n in range(0, NTOP + 1)]
    paces = [next((n for n in range(0, NTOP + 1) if tn[n] <= K - k), None) for k in range(1, K + 1)]
    print(f"   c = {c}, K = {K}, step {nstar}")
    print(f"      pace orders  (potential beyond can no longer hold K-k+1): {paces}")
    print(f"      transitions  (k-th sign change of the waveform):          {trans}")

print(f"\n{sum(out)} of {len(out)} lines pass; time {time.time() - t0:.0f}s")
raise SystemExit(0 if all(out) else 1)
