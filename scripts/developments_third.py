# -*- coding: utf-8 -*-
"""
developments_third.py  --  developments, third set
(exact where Fraction is used, mpmath floating point elsewhere; standard library + mpmath only,
no numpy -- each replaced numpy line is kept beside its replacement as "# numpy: ..."). Theorem A is UNCONDITIONAL (G12): the inverse continuation done at the Hankel-matrix level
derives native positivity from tile positivity, so no positive carrier is assumed; its progression
step is Lemma A.0 of the manuscript (proved there; Li-Radziwill is the stronger cited result).

Run:  python3 developments_third.py
"""
import math
from fractions import Fraction as Fr
from itertools import product
import mpmath as mp

mp.mp.dps = 50
PASS = []
def check(name, cond, detail=""):
    PASS.append(bool(cond))
    print(("[ OK ] " if cond else "[FAIL] ") + name + ("  " + detail if detail else ""))

# ----------------------------------------------------------------------
# G1.  det G threshold  --  corrects the earlier "critical rho = 1/sqrt3".
#   Equal magnitude |a|=|b|=|c|=r, unit diagonal, loop phase theta (abc=r^3 e^{i th}).
#   det G = 1 - 3 r^2 + 2 r^3 cos(theta).   min over theta at cos=-1:
#   (1+r)^2 (1-2r).  >=0  iff  r <= 1/2.   NOT 1/sqrt3.
# ----------------------------------------------------------------------
def detG(r, costh):
    # Gram with unit diagonal, |a|=|b|=|c|=r, 2Re(abc)=2 r^3 costh
    return 1 - 3*r**2 + 2*r**3*costh

# algebraic identity min_theta detG = (1+r)^2 (1-2r)
rs = [Fr(i,20) for i in range(0,21)]
ident = all( (1 - 3*r**2 - 2*r**3) == (1+r)**2*(1-2*r) for r in rs )
check("G1a  min_theta detG = (1+r)^2(1-2r) exactly", ident)

# all-phases-admissible boundary is r=1/2 (not 1/sqrt3~0.577)
below = all(detG(r, -1.0) >= -1e-12 for r in (0.5*i/50 for i in range(51)))   # numpy: np.linspace(0,0.5,51)
above = detG(0.5001, -1.0) < 0
check("G1b  all phases admissible iff r<=1/2", below and above,
      f"detG(0.5001,-1)={detG(0.5001,-1.0):.3e}")
check("G1c  1/sqrt3 is NOT the boundary (detG(1/sqrt3,-1)<0)",
      detG(1/math.sqrt(3), -1.0) < 0, f"={detG(1/math.sqrt(3),-1.0):.4f}")   # numpy: np.sqrt

# at r=3/4 the PSD threshold is cos theta >= 22/27 (as in developments_second.py)
r = Fr(3,4)
costh_thr = (3*r**2 - 1)/(2*r**3)      # detG=0  => cos = (3r^2-1)/(2r^3)
check("G1d  r=3/4 PSD threshold cos=22/27", costh_thr == Fr(22,27), f"={costh_thr}")

# ----------------------------------------------------------------------
# G2.  Tile v_p type  --  CORRECTS "even for each tile prime" (universal).
#   FULL Euler tile prime p: inverse support has v_p=0.
#   SQUARE-FREE tile prime p: inverse support has v_p EVEN.
#   {1+nQ}, Q=prod(tile primes): v_p=0 (even AND zero) -> lands in BOTH.
# ----------------------------------------------------------------------
def valp(k, p):
    v = 0
    while k % p == 0:
        v += 1; k //= p
    return v

def inv_euler_support(full_primes, sqfree_primes, K):
    """Membership rule for the inverse missing-generator semigroup:
       FULL tile prime p -> v_p(k)=0 ; SQUARE-FREE tile prime p -> v_p(k) even."""
    sup = []
    for k in range(1, K+1):
        ok = True
        for p in full_primes:
            if valp(k, p) != 0: ok = False
        for p in sqfree_primes:
            if valp(k, p) % 2 != 0: ok = False
        if ok: sup.append(k)
    return set(sup)

# The rule above is compared with the support COMPUTED from the product itself (an independent route): the inverse of
# prod_g (1 - g^-s) over the missing generators g is prod_g sum_j g^-js, whose coefficient d(k) counts the ways to write k
# as a product of generators.  Full tile {2,3}: the missing generators are the primes outside the tile.  Square-free tile
# {2,3}: they are 4, 9 and the primes outside the tile.
def _support_from_product(gens, K):
    d = {1: 1}
    for g in gens:
        nd = {}
        for k, v in d.items():
            kk = k
            while kk <= K:
                nd[kk] = nd.get(kk, 0) + v
                kk *= g
        d = nd
    return {k for k, v in d.items() if v > 0}
_K2 = 60
_primes_out = [q for q in range(5, _K2 + 1) if all(q % r for r in range(2, int(q**0.5) + 1))]
dsup_full = _support_from_product(_primes_out, _K2)
dsup_sq = _support_from_product([4, 9] + _primes_out, _K2)
# full tile {2,3}: support = integers coprime to 6
sup_full = inv_euler_support([2,3], [], _K2)
check("G2a  full tile {2,3}: the support computed from the product is the rule v_2 = v_3 = 0 (k <= 60), and is not the square-free tile's",
      dsup_full == sup_full and len(dsup_full) == 20 and dsup_full != dsup_sq, f"{len(dsup_full)} places")
# square-free tile {2,3}: support = v2,v3 even
sup_sq = inv_euler_support([], [2,3], _K2)
check("G2b  square-free tile {2,3}: the support computed from the product is the rule v_2, v_3 even (k <= 60); edge: 4, 9, 36 in it and not in the full tile's, 2, 3, 8 in neither",
      dsup_sq == sup_sq and {4, 9, 36} <= dsup_sq and not ({4, 9, 36} & dsup_full) and not ({2, 3, 8} & (dsup_sq | dsup_full)),
      f"{len(dsup_sq)} places")
# {1+nQ} with Q=6 lands in BOTH supports
Q = 6
prog = {1+n*Q for n in range(0,10)}
check("G2c  {1+nQ} subset of full-tile support", prog <= sup_full)
check("G2d  {1+nQ} subset of square-free support", prog <= sup_sq)
print("[RECORD] G2e  {1+nQ} is an arithmetic progression of difference Q -- true by its definition, recorded and not counted")

# ----------------------------------------------------------------------
# G3.  Pin calculus (section B).  J_a - J_b = (b-a) I  exactly.
#   Joint map (P,Q) |-> J_a P + J_b Q on deg<=N-1 has rank N+1, kernel dim N-1.
# ----------------------------------------------------------------------
# G3 is now exact: a = 3/10, b = -17/10 as Fractions (the floats 0.3, -1.7 before), rank by exact elimination
# instead of a thresholded SVD, and the matrix identity G3b by exact equality instead of np.allclose.
def mult_by_Xminus(a, N):
    # matrix of P |-> (X-a)P  from basis {1..X^{N-1}} (dim N) to {1..X^N} (dim N+1)
    M = [[Fr(0)]*N for _ in range(N+1)]  # numpy: M = np.zeros((N+1, N))
    for j in range(N):
        M[j+1][j] += 1        # X * X^j
        M[j][j]   += -a       # -a X^j
    return M
def rank_exact(M):
    """Rank of a rational matrix by Gaussian elimination in exact arithmetic (no tolerance: a pivot is nonzero or it is not)."""
    A = [row[:] for row in M]; r = 0
    for col in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][col] != 0), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(r+1, len(A)):
            f = A[i][col]/A[r][col]
            A[i] = [x - f*y for x, y in zip(A[i], A[r])]
        r += 1
    return r
for N in (1,2,3,5,8):
    a, b = Fr(3,10), Fr(-17,10)          # numpy: a, b = 0.3, -1.7
    Ja, Jb = mult_by_Xminus(a,N), mult_by_Xminus(b,N)
    Joint = [ra + rb for ra, rb in zip(Ja, Jb)]   # (N+1) x (2N)    numpy: np.hstack([Ja, Jb])
    rank = rank_exact(Joint)             # numpy: np.linalg.matrix_rank(Joint, tol=1e-9)
    ker = 2*N - rank
    exp_rank = N+1 if N>=1 else 0
    # For N=1 intersection is zero; rank = min(N+1,2N). N=1: 2N=2, N+1=2 -> rank 2, ker 0.
    check(f"G3  N={N}: joint rank=N+1={exp_rank}, ker={ker}",
          rank==exp_rank and ker==(2*N-exp_rank), f"rank={rank}")
# J_a - J_b = (b-a) I  (as maps deg<=N-1 -> deg<=N, the top row of Ja-Jb is 0)
N=5; a,b=Fr(3,10),Fr(-17,10)           # numpy: a,b=0.3,-1.7
diff = [[x - y for x, y in zip(ra, rb)] for ra, rb in zip(mult_by_Xminus(a,N), mult_by_Xminus(b,N))]
want = [[Fr(0)]*N for _ in range(N+1)]  # numpy: np.zeros((N+1,N))
for j in range(N): want[j][j]=(b-a)
check("G3b  J_a - J_b = (b-a) I (embedded)", diff == want)   # numpy: np.allclose(diff, want)

# ----------------------------------------------------------------------
# G4.  Jacobi site-cut (section C).  <e_n,(zI-J)^{-1}e_n> = 1/D_n(z),
#   D_n = z - b_n - beta_n^2 g_L - beta_{n+1}^2 g_R.
#   Inertia:  N_J(a)=N_L(a)+N_R(a)+1[D_n(a)<0]  (eigs strictly above a).
#   Residue of 1/D_n at simple eig lambda = |eigvec component at n|^2.
# ----------------------------------------------------------------------
# The random draws are numpy's default_rng(7) stream, frozen here as literals (the exact float values numpy returned, in draw
# order), so G4-G6 test the same matrices as before without numpy.  Linear algebra runs in mpmath at mp.dps = 50 (set above):
# inverse -> mp.inverse, eigvalsh/eigh -> mp.eigsy (eigenvalues sorted ascending, as numpy returns them).
# numpy: rng = np.random.default_rng(7); bdiag = rng.normal(size=m); beta = rng.uniform(0.5,1.5,size=m-1)
RNG7_BDIAG = [0.0012301533574825742, 0.2987455375084699, -0.2741378553622176, -0.8905918387572742,
              -0.45467078517172255, -0.9916465549964624, 0.060143602597438485]
RNG7_BETA = [1.3212284183827663, 1.2970694287520463, 0.9679349528437208, 0.8030324268193135,
             0.7784256121007733, 0.7548695876541246]
# numpy: Aroot = rng.normal(size=(6,6)); Vv = rng.normal(size=(6,3))   (G5, drawn next)
RNG7_AROOT = [[-0.9304680447082047, -0.02925182246327349, 0.6953031944582878, -1.344214547285082, -0.45761576104021817, -1.901222739800844],
              [-1.289537739784976, -1.8417350377917323, -0.23509113107468127, -1.2674464814437032, 0.2712643588217015, 0.15675108662422516],
              [-0.18693094462995438, -2.516759710820513, -0.5386928958466366, -0.048500945401071985, 0.11330898600330756, -1.5301357655053935],
              [-0.47775327603393064, -0.9785190780566395, -0.8088372394255993, 1.0608986233860787, -0.8075346753318965, -0.0325217049455206],
              [0.8843898673831739, -0.583600432743302, -0.11170194958415963, 0.11046414324948059, 0.06378177425506196, -1.2250558264176934],
              [0.0761402303770081, 1.3588234217415376, -1.5471446781284823, 0.8593826880215982, 0.11935402569658124, -0.6414703941072214]]
RNG7_VV = [[2.000416546342423, 0.7622597120847118, -1.1992889021052233], [0.07451622877146342, 0.5766895836701853, -0.1887821253507493],
           [0.682910267195206, -0.06651732014941557, 0.6672475608343279], [1.438522591656152, -0.6756622510056528, 0.20313861038960904],
           [-0.46330757653841514, 0.12726841122583082, -1.18719452785014], [-0.5793015965026732, -0.1961959728044967, 0.8987638721004078]]
# numpy: a_, b_ = rng.normal(), rng.normal()   (G6a, three times)
RNG7_G6 = [(1.145222007454132, -1.323527792484255), (-0.7946423659870495, 0.6469034225734218),
           (-1.9924197841744944, -0.46316986495236695)]
def block(M, lo, hi):
    """Principal submatrix on indices lo..hi-1 (numpy: M[lo:hi, lo:hi])."""
    return mp.matrix([[M[i, j] for j in range(lo, hi)] for i in range(lo, hi)])
def eigsy_sorted(M):
    """Eigenvalues ascending and the matching eigenvector columns (numpy: np.linalg.eigh)."""
    E, Q = mp.eigsy(M)
    order = sorted(range(M.rows), key=lambda i: E[i])
    return [E[i] for i in order], [[Q[r, i] for i in order] for r in range(M.rows)]
def jacobi(bdiag, beta):
    m=len(bdiag); J=mp.diag(bdiag)       # numpy: J=np.diag(bdiag).astype(float)
    for i in range(m-1):
        J[i,i+1]=beta[i]; J[i+1,i]=beta[i]
    return J
m=7; n=3
bdiag=[mp.mpf(x) for x in RNG7_BDIAG]; beta=[mp.mpf(x) for x in RNG7_BETA]   # same floats, carried at mp.dps = 50
J=jacobi(bdiag,beta)
# left block sites 0..n-1, right block sites n+1..m-1
L=block(J,0,n); R=block(J,n+1,m)        # numpy: L=J[:n,:n]; R=J[n+1:,n+1:]
bL=beta[n-1] if n>=1 else 0.0          # coupling to left boundary site (n-1)
bR=beta[n]   if n<m-1 else 0.0         # coupling to right boundary site (n+1)
z=mp.mpc(2.3, 0.0)                     # numpy: z=complex(2.3, 0.0)
# g_L at boundary site = (n-1) i.e. last index of L ; g_R at site n+1 = first index of R
def gboundary(block, z, which):
    if block.rows==0: return mp.mpc(0)
    Rm=mp.inverse(z*mp.eye(block.rows)-block)    # numpy: np.linalg.inv(z*np.eye(block.shape[0])-block)
    idx = block.rows-1 if which=='L' else 0
    return Rm[idx,idx]
gL=gboundary(L,z,'L'); gR=gboundary(R,z,'R')
Dn = z - bdiag[n] - bL**2*gL - bR**2*gR
full=mp.inverse(z*mp.eye(m)-J)          # numpy: np.linalg.inv(z*np.eye(m)-J)
check("G4a  <e_n,(zI-J)^{-1}e_n> = 1/D_n(z)",
      abs(full[n,n]-1.0/Dn)<1e-9, f"diff={float(abs(full[n,n]-1/Dn)):.2e}")
# inertia law
a=0.7
def n_above(Msym,a):
    w=mp.eigsy(Msym)[0]; return sum(1 for i in range(Msym.rows) if w[i]>a)   # numpy: int(np.sum(np.linalg.eigvalsh(Msym)>a))
NJ=n_above(J,a); NL=n_above(L,a) if L.rows else 0; NR=n_above(R,a) if R.rows else 0
Dn_real = a - bdiag[n] - bL**2*gboundary(L,mp.mpc(a),'L').real - bR**2*gboundary(R,mp.mpc(a),'R').real
check("G4b  N_J(a)=N_L+N_R+1[D_n(a)<0]",
      NJ==NL+NR+(1 if Dn_real<0 else 0), f"{NJ} vs {NL}+{NR}+{int(Dn_real<0)}")
# residue at simple eigenvalue = squared eigvec component
w,V=eigsy_sorted(J)                    # numpy: w,V=np.linalg.eigh(J)
lam=w[4]; comp2=V[n][4]**2
# Numeric residue of G_nn at the simple eigenvalue lam, via (z-lam)*G_nn(z)
# as z -> lam. The tolerance is DERIVED, not chosen: from
#   G_nn(z) = sum_k |V[n,k]|^2/(z-w_k),
#   (z-lam_j) G_nn(z) = |V[n,j]|^2 + (z-lam_j) sum_{k!=j} |V[n,k]|^2/(z-w_k),
# the finite-h estimate at z = lam+h carries first-order error h*S with
#   S = sum_{k!=j} |V[n,k]|^2/(lam_j - w_k),
# computable from the diagonalisation this check already has. The bound is
# 10x that term, so it tracks the matrix instead of being a number somebody
# picked -- the earlier 1e-3 passed with four orders to spare, which would
# have admitted a residue wrong in its fourth digit.
h = 1e-6
S = sum(V[n][k]**2 / (lam - w[k]) for k in range(m) if k != 4)
tol_g4c = 10.0*abs(h*S) + 1e-12
zz = lam + h
res = (zz-lam)*mp.inverse(zz*mp.eye(m)-J)[n, n]      # numpy: np.linalg.inv(zz*np.eye(m)-J)[n, n]
check("G4c  Res_{lam} 1/D_n = |v_n(lam)|^2", abs(res-comp2) < tol_g4c,
      f"res={float(res):.9f} comp2={float(comp2):.9f} |diff|={float(abs(res-comp2)):.2e} "
      f"derived tol={float(tol_g4c):.2e} (= 10*h*S, S={float(S):.3f})")

# ----------------------------------------------------------------------
# G5.  Full signed-perturbation inertia (strengthens 6B(iii)):
#   H_+ PD:  n_-(H_+ - V V^T) = #{eig(V^T H_+^{-1} V) > 1},
#            n_0 = #{eig = 1}.
# ----------------------------------------------------------------------
d=6; k=3
Aroot=mp.matrix(RNG7_AROOT); Hp=Aroot*Aroot.T + d*mp.eye(d)   # PD     numpy: Aroot@Aroot.T + d*np.eye(d)
Vv=mp.matrix(RNG7_VV)
Hm=Hp - Vv*Vv.T                        # numpy: Hp - Vv@Vv.T
w=mp.eigsy(Hm)[0]; n_neg=sum(1 for i in range(d) if w[i]<-1e-9)       # numpy: np.linalg.eigvalsh(Hm); int(np.sum(w<-1e-9))
ev=mp.eigsy(Vv.T*mp.inverse(Hp)*Vv)[0]                                # numpy: np.linalg.eigvalsh(Vv.T@np.linalg.inv(Hp)@Vv)
n_gt1=sum(1 for i in range(k) if ev[i]>1+1e-9)
check("G5  n_-(H_+-VV^T)=#{eig(V^T H_+^{-1}V)>1}", n_neg==n_gt1, f"{n_neg} vs {n_gt1}")

# ----------------------------------------------------------------------
# G6.  Infinite inertia / shift sign (CORRECTS line 435):
#   nonreal pair weight w=a+ib at z, block [[2a,-2b],[-2b,-2a]], eigs +-2|w|.
#   A multiplicative shift by z reverses sign on a negative COORDINATE,
#   NOT on a negative-WEIGHT positive atom. sup_N n_- = #neg-real + #pairs.
# ----------------------------------------------------------------------
for a_,b_ in RNG7_G6:                  # numpy: a_,b_=rng.normal(),rng.normal()
    B=mp.matrix([[2*a_,-2*b_],[-2*b_,-2*a_]])
    ev=mp.eigsy(B)[0]; aev=sorted(abs(ev[i]) for i in range(2))       # numpy: np.linalg.eigvalsh(B); sorted(abs(ev))
    check("G6a  conj-pair block eigs = +-2|w|",
          abs(aev[0]-2*mp.hypot(a_,b_))<1e-9 and abs(aev[1]-2*mp.hypot(a_,b_))<1e-9)
# negative direction comes from negative WEIGHT at a positive atom (weight -1 at x=+1 is PSD-breaking),
# positive weight +1 at x=-1 is still PSD (location sign irrelevant to Hankel PSD).
def hankel_from_atoms(atoms, Nmom):   # atoms: list of (weight, location)
    mom=[sum(wt*loc**k for wt,loc in atoms) for k in range(2*Nmom-1)]
    return mp.matrix([[mom[i+j] for j in range(Nmom)] for i in range(Nmom)])   # numpy: np.array(...)
Hpos_negloc = hankel_from_atoms([(1.0,-1.0),(1.0,2.0),(1.0,5.0)],3)
Hneg_wt     = hankel_from_atoms([(-1.0,1.0),(1.0,2.0),(1.0,5.0)],3)
check("G6b  +weight at negative location stays PSD",
      all(x>-1e-9 for x in mp.eigsy(Hpos_negloc)[0]))      # numpy: np.all(np.linalg.eigvalsh(Hpos_negloc)>-1e-9)
check("G6c  negative WEIGHT gives a negative direction",
      any(x<-1e-9 for x in mp.eigsy(Hneg_wt)[0]))          # numpy: np.any(np.linalg.eigvalsh(Hneg_wt)<-1e-9)

# ----------------------------------------------------------------------
# G7.  Heat contour-cluster: cross-cluster p_2 contribution = 4|A||B|.
#   sum_{a in A,b in B} ( a/(a-b) + b/(b-a) ) = |A||B|   (each term =1).
# ----------------------------------------------------------------------
A=[1.3,2.7,-0.5]; Bc=[10.1,11.4]
s=sum( a/(a-b)+b/(b-a) for a in A for b in Bc )
_s_twin = sum( a/(a-b)-b/(b-a) for a in A for b in Bc )     # the sign-flipped twin: each term is (a+b)/(a-b), not 1
check("G7  cross p2 term 4*sum = 4|A||B|; the sign-flipped twin is rejected", abs(4*s-4*len(A)*len(Bc))<1e-9 and abs(_s_twin-len(A)*len(Bc))>1e-3, f"4s={4*s}, twin={_s_twin}")

# ----------------------------------------------------------------------
# G8.  Laguerre product counterexample (CORRECTS first-phase<=>RH converse):
#   F=(x^2-1)((x-1)^2+1)((x+1)^2+1) = product of two translates of x(x^2+1).
#   First Laguerre L(f)=f'^2-f f'' >=0 everywhere, yet F has 4 nonreal roots.
# ----------------------------------------------------------------------
# G8 is now exact: integer coefficients (lowest degree first), the real roots counted by Sturm's theorem (exact, instead of
# numerical roots with |Im| < 1e-9), and L(F) evaluated in Fractions on the same 2001-point grid x = -6 + 3i/500.
def pmul(p, q):                        # numpy: np.polynomial.polynomial.polymul(p, q)
    out = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return out
coeffs = pmul(pmul([ -1,0,1],[2,-2,1]),   # (x^2-1)((x-1)^2+1)=(x^2-1)(x^2-2x+2)
              [2,2,1])                    # ((x+1)^2+1)=x^2+2x+2
pderiv = lambda p: [k*p[k] for k in range(1, len(p))] or [0]          # numpy: P.deriv()
peval = lambda p, x: sum(c*x**k for k, c in enumerate(p))             # numpy: P(xs)
def prem(a, b):
    """Remainder of a by b, exact (Fractions)."""
    a = [Fr(x) for x in a]
    while len(a) >= len(b) and any(a):
        f, sh = a[-1]/b[-1], len(a)-len(b)
        for i, y in enumerate(b): a[i+sh] -= f*y
        while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def sturm_real_roots(p):
    """Number of distinct real roots, exact: V(-inf) - V(+inf) on the chain p, p', -rem, ...  (numpy: P.r, count |Im| < 1e-9)."""
    ch = [[Fr(x) for x in p], [Fr(x) for x in pderiv(p)]]
    while len(ch[-1]) > 1:
        r = prem(ch[-2], ch[-1])
        if not any(r): break
        ch.append([-x for x in r])
    chg = lambda s: (lambda t: sum(1 for u, v in zip(t, t[1:]) if u*v < 0))([x for x in s if x != 0])
    return chg([q[-1]*(-1)**(len(q)-1) for q in ch]) - chg([q[-1] for q in ch])
deg = len(coeffs)-1
def pgcd(a, b):
    a, b = [Fr(x) for x in a], [Fr(x) for x in b]
    while any(b): a, b = b, prem(a, b)
    return a
if len(pgcd(coeffs, pderiv(coeffs))) != 1:   # gcd(F, F') constant: F is squarefree, so Sturm's distinct count is the full count
    raise SystemExit("G8: F is not squarefree; the Sturm count would not count multiplicity")
n_real=sturm_real_roots(coeffs)
n_nonreal=deg-n_real
# first Laguerre on a grid
xs=[Fr(-6)+Fr(3*i,500) for i in range(2001)]                          # numpy: np.linspace(-6,6,2001)
d1, d2 = pderiv(coeffs), pderiv(pderiv(coeffs))
Lf=[peval(d1,x)**2-peval(coeffs,x)*peval(d2,x) for x in xs]           # numpy: fp**2-f*fpp
check("G8a  F has exactly 2 real, 4 nonreal roots", n_real==2 and n_nonreal==4, f"real={n_real}")
check("G8b  first Laguerre L(F)>=0 everywhere on grid", all(v>=-1e-9 for v in Lf), f"min={float(min(Lf)):.3e}")   # numpy: np.all(Lf>=-1e-9)

# ----------------------------------------------------------------------
# G9.  Pole structure of F (CORRECTS "double pole at s=1"):
#   F(s) = -zeta'/(s(s-1)zeta) - 1/(s-1)^2 + (1+g)/(s-1).
#   -> HOLOMORPHIC (removable) at s=1 ; SIMPLE pole at s=0, residue log(2pi).
# ----------------------------------------------------------------------
g=mp.euler
def Fs(s):
    s=mp.mpf(s) if not isinstance(s,mp.mpc) else s
    return -mp.zeta(s,derivative=1)/(s*(s-1)*mp.zeta(s)) - 1/(s-1)**2 + (1+g)/(s-1)
# rigorous pole-order test at s=1: a pole of any order makes (s-1)*F tend to a
# nonzero residue or blow up; holomorphic (removable) <=> (s-1)*F(s) -> 0.
eps_seq=[mp.mpf(10)**(-k) for k in (4,6,8,10)]
r1=[ e*Fs(1+e) for e in eps_seq ]
r2=[ e*e*Fs(1+e) for e in eps_seq ]
vals=[Fs(1+e) for e in eps_seq]
check("G9a  F holomorphic (removable) at s=1: (s-1)F->0, no double pole",
      abs(r1[-1])<1e-6 and abs(r2[-1])<1e-10,
      f"(s-1)F->{mp.nstr(r1[-1],4)}, F(1)->{mp.nstr(vals[-1],8)}")
# residue at s=0: lim s*F(s) = log(2pi)
res0=[ (mp.mpf(10)**(-k))*Fs(mp.mpf(10)**(-k)) for k in (4,6,8) ]
check("G9b  simple pole at s=0, residue = log(2pi)",
      abs(res0[-1]-mp.log(2*mp.pi))<1e-4, f"res={mp.nstr(res0[-1],8)} log2pi={mp.nstr(mp.log(2*mp.pi),8)}")

# ----------------------------------------------------------------------
# G10.  Valuation bound (section G, lines 119-121):
#   v_p([z^a] U) >= -(a-1)/(p^2-1), U = comp. inverse of l(X)=X+sum X^{p^{2j}}/p^j.
# ----------------------------------------------------------------------
def U_coeffs(p, A):
    """compositional inverse U of l(X)=X+sum_{j>=1} X^{p^{2j}}/p^j, coeffs u[1..A]."""
    u=[Fr(0)]*(A+1); u[1]=Fr(1)
    def poly_pow(coef, e):
        res=[Fr(0)]*(A+1); res[0]=Fr(1)
        for _ in range(e):
            new=[Fr(0)]*(A+1)
            for i in range(A+1):
                if res[i]==0: continue
                for jj in range(1,A+1-i):
                    if coef[jj]==0: continue
                    new[i+jj]+=res[i]*coef[jj]
            res=new
        return res
    for k in range(2,A+1):
        val=u[k]; j=1
        while p**(2*j)<=k:
            val+=poly_pow(u, p**(2*j))[k]/Fr(p**j); j+=1
        u[k]=-val
    return u
def vp_frac(fr, p):
    if fr==0: return 999
    num,den=fr.numerator,fr.denominator; v=0
    while num%p==0: v+=1; num//=p
    while den%p==0: v-=1; den//=p
    return v
for p in (2,3):
    A=12
    u=U_coeffs(p,A)
    ok=all( vp_frac(u[a],p) >= -Fr(a-1,p*p-1) for a in range(1,A+1) if u[a]!=0 )
    check(f"G10  p={p}: v_p([z^a]U) >= -(a-1)/(p^2-1)", ok)

# ----------------------------------------------------------------------
# G11.  Trade law (section E): single adjacent exchange 10->01 at (i,i+1),
#   h odd digits in suffix beyond:  B_{w'}-B_w = q * 2^i * 3^h  ;  v_2(disp)=i.
#   C_w = sum_i e_i 2^i 3^{#odd after i}, B_w=q C_w, offset diff mod W.
# ----------------------------------------------------------------------
def Cw(word, q=1):
    # word: list of digits (1=odd/ "1", 0=even/"0"); positions low->high index i
    L=len(word);
    C=0
    for i in range(L):
        if word[i]==1:
            odd_after=sum(1 for jj in range(i+1,L) if word[jj]==1)
            C+= (2**i)*(3**odd_after)
    return C
import random as _r
_r.seed(3)
ok_all=True
for _ in range(200):
    L=_r.randint(3,9); i=_r.randint(0,L-2)
    suf=[_r.randint(0,1) for _ in range(L)]
    suf[i],suf[i+1]=1,0   # "10" at i,i+1  (low index i has the 1)
    w=suf[:]
    wp=suf[:]; wp[i],wp[i+1]=0,1  # "01"
    h=sum(1 for jj in range(i+2,L) if suf[jj]==1)
    q=1
    disp = q*(Cw(wp)-Cw(w))
    expect = q*(2**i)*(3**h)
    if disp!=expect: ok_all=False;break
check("G11  trade 10->01: B'-B = q 2^i 3^h (200 random words)", ok_all)

# ----------------------------------------------------------------------
# G12.  THEOREM A LIFT -- inverse continuation at the Hankel-MATRIX level.
#   C(s)=prod_{g in G}(1-g^{-s}) has Dirichlet coeffs c(k); its inverse 1/C(s) has
#   coeffs d(k) supported on the semigroup <G>.  The lift's exact arithmetic core:
#     (a) d(k) >= 0 ,   (b) c*d = delta_1  (d is the Dirichlet inverse of c).
#   These give, entrywise,  a_{i+j} = sum_k d(k) k^{-(2(i+j)+2)} b_{i+j}  with
#   b_m = C(2m+2) a_m, i.e. the MATRIX identity
#         H_N(a) = sum_k d(k) k^{-2} D_k H_N(b) D_k ,   (D_k)_ii = k^{-2i},
#   a NONNEGATIVE combination of congruences.  Hence (c) all H_N(b) PSD => all
#   H_N(a) PSD: native positivity is DERIVED from tile positivity, not assumed as
#   a SOURCE carrier.  (Recognition lemma a_* PSD <=> zeros real&positive is
#   classical Hamburger+Cauchy-transform; the tile contradiction is Li-Radziwill.)
# ----------------------------------------------------------------------
def _C_coeffs(gens, K):
    """Dirichlet coeffs c(k) of prod_g (1 - g^{-s}), k<=K (exact, signed)."""
    c = {1: Fr(1)}
    for g in gens:
        nc = dict(c)
        for k, v in list(c.items()):
            kk = k*g
            if kk <= K:
                nc[kk] = nc.get(kk, Fr(0)) - v
        c = nc
    return c
def _invC_coeffs(gens, K):
    """Dirichlet coeffs d(k) of prod_g 1/(1-g^{-s}) = prod_g sum_{m>=0} g^{-ms}."""
    d = {1: 1}
    for g in gens:
        nd = {}
        for k, v in d.items():
            kk = k
            while kk <= K:
                nd[kk] = nd.get(kk, 0) + v
                kk *= g
        d = nd
    return d
_G = [2, 3]; _K = 3**6
_cc = _C_coeffs(_G, _K); _dd = _invC_coeffs(_G, _K)
check("G12a  d(k) >= 0 on inverse semigroup <G>", all(v >= 0 for v in _dd.values()))
# (b) Dirichlet convolution c*d = delta_1, exact, for k <= K//max(G) (no top truncation)
_conv_ok = True
for k in range(1, _K // max(_G) + 1):
    s = Fr(0)
    for m in range(1, k+1):
        if k % m == 0:
            s += _cc.get(m, Fr(0)) * _dd.get(k//m, 0)
    if s != (Fr(1) if k == 1 else Fr(0)):
        _conv_ok = False; break
check("G12b  c*d = delta_1  (d is the exact Dirichlet inverse of c)", _conv_ok)
# (c) nonneg combination preserves PSD: build PSD H_N(b) from a positive measure,
#     reconstruct H_N(a) by the matrix formula, check PSD exactly (LDL pivots).
_posb = [(Fr(1), Fr(1,3)), (Fr(2), Fr(1,4)), (Fr(1), Fr(1,9))]
_N = 5
_b = [sum(w*(t**m) for (w, t) in _posb) for m in range(2*_N)]
_Hrec = [[Fr(0)]*_N for _ in range(_N)]
for k, dk in _dd.items():
    for i in range(_N):
        for j in range(_N):
            _Hrec[i][j] += Fr(dk) * Fr(1, k**2) * Fr(1, k**(2*i)) * _b[i+j] * Fr(1, k**(2*j))
def _psd_rational(Mat):
    n = len(Mat); A = [row[:] for row in Mat]; piv = []
    for i in range(n):
        p = A[i][i]; piv.append(p)
        if p == 0:
            if any(A[i][j] != 0 for j in range(i, n)): return False
            continue
        if p < 0: return False
        for r in range(i+1, n):
            f = A[r][i]/p
            for c2 in range(i, n):
                A[r][c2] -= f*A[i][c2]
    return all(x >= 0 for x in piv)
check("G12c  nonneg combination => reconstructed H_N(a) PSD (tile-PSD => native-PSD)",
      _psd_rational(_Hrec))

# ----------------------------------------------------------------------
# G13.  NEGATIVE / MUTATION CONTROLS -- a deliberately wrong value must be REJECTED.
#   (Flipping a critical constant or sign triggers a failure,
#    so the suite is not vacuously green.)
# ----------------------------------------------------------------------
# G13a: the Gram all-phase threshold is sharp at r=1/2; r=51/100 must break PSD (exact).
check("G13a  mutation r=51/100>1/2 breaks all-phase PSD", detG(Fr(51,100), Fr(-1)) < 0)
# G13b: d(k) is the UNIQUE Dirichlet inverse of c(k); perturbing one coeff breaks c*d=delta_1.
_dmut = dict(_dd); _dmut[6] = _dmut.get(6,0) + 1
_conv6 = sum(_cc.get(m, Fr(0)) * _dmut.get(6//m, 0) for m in range(1,7) if 6 % m == 0)
check("G13b  mutation: perturbing one inverse coeff breaks c*d=delta_1", _conv6 != 0)
# G13c: inverse-support is sharp -- a k divisible by a tile prime is NOT in the coprime-to-6 support.
check("G13c  mutation: with the generator 2 put back, 6 and 12 enter the computed support; without it they are absent",
      (6 not in dsup_full) and (12 not in dsup_full)
      and {6, 12} & _support_from_product([2] + _primes_out, _K2) == set()      # 3 is still missing: 6 = 2*3 stays out
      and {6, 12} <= _support_from_product([2, 3] + _primes_out, _K2))
# G13d: nonnegativity of d is load-bearing -- negating the k=1 term breaks the PSD transport.
_Hmut = [[Fr(0)]*_N for _ in range(_N)]
for k, dk in _dd.items():
    s = Fr(-1) if k == 1 else Fr(1)
    for i in range(_N):
        for j in range(_N):
            _Hmut[i][j] += s * Fr(dk) * Fr(1, k**2) * Fr(1, k**(2*i)) * _b[i+j] * Fr(1, k**(2*j))
check("G13d  mutation: negating an inverse coeff breaks PSD transport (nonneg is load-bearing)",
      not _psd_rational(_Hmut))

# ----------------------------------------------------------------------
# G14: the Theorem-A-lift PD / indefinite verdicts in EXACT rational arithmetic
#   (exact leading minors have no conditioning, so no interval arithmetic is needed for these verdicts).
#   Reuses the primitives of verify_matrix_inverse_continuation_exact.py.
# ----------------------------------------------------------------------
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from verify_matrix_inverse_continuation_exact import (
    a_native as _a_native, pair_powersums as _psum, hankel as _hk,
    leading_minors as _lminors, C as _Cfn, N_ATOMS as _NAT)
_Mx = 12
_ax = _a_native(_Mx)
_lmx = _lminors(_hk(_ax, 6))
check("G14a  native H(a) PD through order %d and EXACTLY singular at %d (exact minors; rank=#atoms)" % (_NAT, _NAT + 1),
      all(_lmx[k] > 0 for k in range(_NAT)) and _lmx[_NAT] == 0)
# the scalar identity behind the matrix one: 1/C(s) = sum over 3-smooth k of k^-s (b_m/C = a_m is only the definition of b)
_geo = lambda g, s: sum(Fr(1, g**(j*s)) for j in range(31))
check("G14b  C(s) * (sum over 3-smooth k, exponents <= 30, of k^-s) = (1-2^-31s)(1-3^-31s) exactly, s = 2..24 even",
      all(_Cfn(s) * _geo(2, s) * _geo(3, s) == (1 - Fr(1, 2**(31*s))) * (1 - Fr(1, 3**(31*s))) for s in range(2, 25, 2)))
# teeth: off-line conjugate pair -> a strictly negative leading minor (certified indefinite)
_px = _psum(Fr(2, 5), Fr(1, 4), _Mx)
_a2 = _a_native(_Mx, extra_pairsum=_px)
check("G14c  off-line conjugate pair drives a leading minor < 0 exactly (certified indefinite, native carrier)",
      any(any(x < 0 for x in _lminors(_hk(_a2, NN))) for NN in range(2, 7)))

# ----------------------------------------------------------------------
# summary
# ----------------------------------------------------------------------
print("\n%d/%d checks passed (exact where Fraction is used; floating-point where mpmath is)" % (sum(PASS), len(PASS)))
raise SystemExit(0 if all(PASS) else "a check FAILED")   # not an assert: python -O must not turn a failure into success
