"""Exact law for the first failing order of a Hankel tower when one conjugate pair has left the real axis.
Real atoms t_j with weights w_j; a pair c, conj(c) with weights w_c, conj(w_c). With K_n(x, y) = v(x)^T H_n^-1 v(y)
(H_n the Hankel matrix of the real atoms alone, v(x) = (1, x, ..., x^(n-1))):
    det H_n(with pair) / det H_n(real) = |1 + w_c B_n|^2 - |w_c|^2 A_n^2,   A_n = K_n(c, conj c), B_n = K_n(c, c).
So the first failing order is the least n with |w_c| A_n >= |1 + w_c B_n|.
Leading form for c = t0 + i eta: 2 W eta^2 K11_n(t0) > 1, K11_n = sum_{k<n} p_k'(t0)^2 (W = Re w_c).
"""
import mpmath as mp
mp.mp.dps = 400
J = 60
atoms = [mp.mpf(1)/(j*j) for j in range(1, J+1) if j not in (6, 7)]
def moments(pts, wts, M): return [mp.fsum(w*t**k for t, w in zip(pts, wts)) for k in range(M)]
def run(s, t0, eta, N=26):
    wr = [t**(s+1) for t in atoms]
    c = mp.mpc(t0, eta); wc = c**(s+1)
    mr = moments(atoms, wr, 2*N)
    mfull = [mr[k] + 2*mp.re(wc*c**k) for k in range(2*N)]
    direct = law = lead = None
    for n in range(1, N+1):
        Hr = mp.matrix([[mr[i+j] for j in range(n)] for i in range(n)])
        Hf = mp.matrix([[mfull[i+j] for j in range(n)] for i in range(n)])
        if direct is None and mp.det(Hf) <= 0: direct = n
        vc = mp.matrix([c**k for k in range(n)]); vb = mp.matrix([mp.conj(c)**k for k in range(n)])
        sol = mp.lu_solve(Hr, vc)
        B = sum(vc[k]*sol[k] for k in range(n)); A = mp.re(sum(vb[k]*sol[k] for k in range(n)))
        if law is None and abs(wc)*A >= abs(1 + wc*B): law = n
        v1 = mp.matrix([k*mp.mpf(t0)**(k-1) if k else 0 for k in range(n)])
        K11 = sum(v1[k]*x for k, x in enumerate(mp.lu_solve(Hr, v1)))
        if lead is None and 2*mp.re(wc)*eta*eta*K11 > 1: lead = n
        if direct and law and lead: break
    return direct, law, lead
t0 = (mp.mpf(1)/36 + mp.mpf(1)/49)/2
res = []
print("pair at t0 = (1/36 + 1/49)/2 among atoms 1/j^2 (j <= 60, j != 6, 7); first failing order")
print(" s   eta        direct   exact law   leading law")
for s in (0, 1, 2):
    for eta in ("1e-2", "3e-3", "1e-3", "3e-4", "1e-4", "3e-5"):
        d, l, a = run(s, t0, mp.mpf(eta)); res.append((d, l, a))
        print(f" {s}   {eta:8s}   {str(d):6s}   {str(l):9s}   {a}", flush=True)
ok1 = all(d == l for d, l, _ in res)
ok2 = sum(1 for d, _, a in res if d != a)
print(f"[{'PASS' if ok1 else 'FAIL'}] L1: the exact law gives the directly computed order in all {len(res)} cases")
print(f"[{'PASS' if ok2 > 0 else 'FAIL'}] L2: control - the leading form is not exact: it differs in {ok2} of {len(res)} cases")
mono = all(res[i][0] <= res[i+1][0] for s in range(3) for i in range(6*s, 6*s+5) if res[i][0] and res[i+1][0])
print(f"[{'PASS' if mono else 'FAIL'}] L3: the order does not fall as the pair approaches the axis")
raise SystemExit(0 if (ok1 and ok2 > 0 and mono) else 1)    # nonzero exit when any FAIL line was printed
