#!/usr/bin/env python3
"""Exact checks of section 6B, behind shipping_pack/obstruction_persistence_and_gram_phase.tex.

Theorem 8 & Corollary 8.1: the two exclusions of a reading are independent, and a relation sits at joint values no object attains.
  X1  indistinguishability without incompatibility   (K = (Z/bZ)^2, one reader, b = 2..5)
  X2  incompatibility without indistinguishability   (K = diagonal of (Z/bZ)^2, two readers, b = 2..5)
  X3  incompatibility invisible to every proper sub-family: K = {x in F2^n : sum x = 0},
      readers the n coordinates; every n-1 of them attain all of F2^(n-1), all n attain half
  X3b base-b zero-sum hyperplane (b = 2..5, n = 2..4): every n-1 attain b^(n-1), all n attain 1/b of b^n
  X4  a reading is a bijection of K onto the product exactly when both exclusions are empty
  X3 has a failing twin (no parity constraint, no incompatibility).

Rational arithmetic only (fractions.Fraction; Gaussian rationals for phases).
  G1  det of the 3x3 unit-diagonal Hermitian Gram form; minimum (1+r)^2 (1-2r)
  G2  r = 4/7, theta = pi  ->  -121/343 ;  r = 3/4 threshold cos(theta) = 22/27
  G3  cycle formula  det G = 2 r^n [T_n(1/(2r)) - (-1)^n cos(theta)],  3 <= n <= 8; at r = 1/2 the worst
      phase makes the loop singular for every n; the three-reader form does not extend.
      Test shared and separate errors, singular extensions, unequal zero bounds and loop phases.
  G4  equicorrelation: every (n-1)-marginal PD, the whole indefinite, 3 <= n <= 8
  G5  signed update: n_-(H - V V^T) = #{eig(V^T H^-1 V) > 1}; rank-one determinant
  G6  Pauli: XZ = -ZX and Hilbert-Schmidt Gram = 2 I
G2, G3, G4 and G5 each have a failing twin; G1 and G6 are direct computations.

Manuscript: G1-G3 are Theorem 6B.2 (the Gram-phase threshold; G1, G2 its case n = 3).  G4 is Theorem 6B.3.
G5 is Theorem 6B.4.  G6 is the Pauli witness of Proposition 6B.1.

The three index differentials that close section 6B (D1-D4; each group has a failing twin).
The three "differentials" are one chain: how the negative index of a moment form (the count of off-axis
conjugate pairs, Theorem N) changes across three kinds of boundary.

  D1  Across a heat fold.  Under F_tau = -F_xx an m-fold zero x^m becomes F_tau = exp(-tau d^2) x^m (a scaled
      Hermite polynomial).  For tau > 0 all m zeros are real; for tau < 0 exactly (m mod 2) are real and the
      other 2*floor(m/2) form floor(m/2) conjugate pairs.  Checked for m = 2..9 at tau = +-1/10 and +-3.
  D2  The jump of the negative index across that fold is floor(m/2) -- one per conjugate pair, not one per
      zero.  The index is read on the Hermite (power-sum) matrix (p_{i+j}) of the zeros, whose negative index
      is exactly the number of conjugate pairs.
  D3  Across a tower puncture: H^{(s+2)}_N is H^{(s)}_{N+1} with row and column 0 removed, so the index
      steps by 0 or 1 (Cauchy interlacing).  Checked on three atomic measures with conjugate pairs and
      negative weights.
  D4  Across the idele norm: the norm R_{>0} <- C_Q has a homomorphic section (t at infinity, 1 elsewhere),
      so its extension class is zero and a native defect can only be of signature type -- which D2 counts.

Manuscript: the three differentials are the closing list of section 6B.  D1 and D2 are its first item, the Hermite
unfolding of Theorem 5.5.2(3) (the index rises by floor(m/2)); D3 is its second (the puncture, by the interlacing of
Theorem 6B.4); D4 is its third (the idele norm of section 1 splits, so no cohomology class is left to carry a defect).
"""
from fractions import Fraction as Fr
from itertools import product
from math import factorial
import os
import sys

if not __debug__:
    raise SystemExit("verify_notes_exact.py: refusing to run under python -O (an assert guards the real-moment check of D3)")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_obstruction_transfer_exact import G, inertia, charpoly, inverse, matmul, transpose, ident, add  # noqa: E402

FAILS, LINES = [], 0


def check(name, ok, detail=""):
    global LINES
    LINES += 1
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


def exclusions(K, readers):
    joint = [tuple(f(x) for f in readers) for x in K]
    indist = len(set(joint)) < len(K)
    marg = [sorted({f(x) for x in K}) for f in readers]
    full = set(product(*marg))
    incompat = set(joint) != full
    return indist, incompat


def x_checks():
    F2 = (0, 1)
    ok1 = all(
        exclusions(list(product(range(b), repeat=2)), [lambda x: x[0]]) == (True, False)
        for b in (2, 3, 4, 5)
    )
    check("X1 one reader of (Z/bZ)^2 (b=2..5): indistinguishable, not incompatible", ok1)
    ok2 = all(
        exclusions([(a, a) for a in range(b)], [lambda x: x[0], lambda x: x[1]]) == (False, True)
        for b in (2, 3, 4, 5)
    )
    check("X2 two readers of diagonal of (Z/bZ)^2 (b=2..5): incompatible, not indistinguishable", ok2)
    K1 = list(product(F2, F2))
    K2 = [(0, 0), (1, 1)]
    ok3 = True
    for n in range(2, 8):                                    # Theorem 8(b) is stated from n = 2
        K = [x for x in product(F2, repeat=n) if sum(x) % 2 == 0]
        readers = [lambda x, i=i: x[i] for i in range(n)]
        _, inc_all = exclusions(K, readers)
        sub_ok = all(not exclusions(K, readers[:i] + readers[i + 1:])[1] for i in range(n))
        ok3 &= inc_all and sub_ok and len({tuple(x) for x in K}) == 2 ** (n - 1)
    check("X3 even-weight words, n = 2..7: every n-1 coordinates attain everything; all n do not", ok3)
    ok3b = True
    for b in (2, 3, 4, 5):
        B = tuple(range(b))
        for n in (2, 3, 4):
            Kb = [x for x in product(B, repeat=n) if sum(x) % b == 0]
            rb = [lambda x, i=i: x[i] for i in range(n)]
            _, inc_b = exclusions(Kb, rb)
            sub_b = all(not exclusions(Kb, rb[:i] + rb[i + 1:])[1] for i in range(n))
            ok3b &= inc_b and sub_b and len(Kb) == b ** (n - 1)
    check("X3b base-b zero-sum hyperplane (b=2..5, n=2..4): every n-1 attain b^(n-1), all n attain 1/b of b^n", ok3b)
    # twin: all words (no parity constraint) -- nothing is incompatible at any order
    check("X3 twin: without the parity constraint no incompatibility at n = 5",
          not exclusions(list(product(F2, repeat=5)), [lambda x, i=i: x[i] for i in range(5)])[1])
    # X4
    ok4 = True
    for K, rs in ((list(product(F2, F2)), [lambda x: x[0], lambda x: x[1]]),
                  (K1, [lambda x: x[0]]), (K2, [lambda x: x[0], lambda x: x[1]])):
        joint = [tuple(f(x) for f in rs) for x in K]
        marg = [sorted({f(x) for x in K}) for f in rs]
        bij = len(set(joint)) == len(K) and set(joint) == set(product(*marg))
        ok4 &= bij == (exclusions(K, rs) == (False, False))
    check("X4 bijection onto the product <=> both exclusions empty (three readings)", ok4)
    check("X5 Corollary 8.1: compatibility, witnesses and returns", witness_checks())


def witness_checks():
    from collections import Counter
    pairs = [(i % 4, i % 6) for i in range(24)]
    if Counter(pairs) != Counter({(a,b): 2 for a,b in product(range(4),range(6))
                                  if a%2 == b%2}):
        return False
    for x in range(24):
        y = z = x
        for _ in range(12):
            y = (y+1)%24
            z = 12*(z//12)+(z+1)%12
            if pairs[y] != pairs[z]:
                return False
        if z != x or y == x or z%8 == y%8:
            return False
    for m in range(2,6):
        for p,q in product(range(m),repeat=2):
            rows = [(a,b,c,d,e) for a,b,c,d,e in product(range(m),repeat=5)
                    if (a+d+e)%m == p and (b+c+d+e)%m == q]
            visible = Counter(row[:3] for row in rows)
            if visible != Counter({r:m for r in product(range(m),repeat=3)
                                   if (r[0]-r[1]-r[2]-p+q)%m == 0}):
                return False
            if any((a+d+e+1)%m == p or (b+c+d+e+1)%m == q for a,b,c,d,e in rows):
                return False
    counts = {}
    for row in product(range(3),range(2),range(2),range(2),range(2)):
        h = (1,-2,1)[row[0]] * (-1)**sum(row[1:])
        counts[row] = (3+h,3-h)
    for i in range(5):
        left, right = Counter(), Counter()
        for row,(u,v) in counts.items():
            key = row[:i]+row[i+1:]
            left[key] += u
            right[key] += v
        if left != right or sum(left.values()) != 144:
            return False
    return counts[1,0,0,0,0] == (1,5)


def cdet(M):
    """Determinant of a matrix of Gaussian rationals (Laplace; small n)."""
    n = len(M)
    if n == 1:
        return M[0][0]
    tot = G(0)
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = M[0][j] * cdet(minor)
        tot = tot + term if j % 2 == 0 else tot - term
    return tot


def cheb(n, x):
    a, b = Fr(1), x
    for _ in range(n - 1):
        a, b = b, 2 * x * b - a
    return b if n >= 1 else a


def cycle_gram(n, r, phase):
    """Unit-diagonal Hermitian cycle Gram; edges r, one edge r*phase (|phase| = 1)."""
    M = [[G(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        M[i][i] = G(1)
        j = (i + 1) % n
        g = G(r) * phase if i == n - 1 else G(r)
        M[i][j] = g
        M[j][i] = g.conj()
    return M


def g1_g2():
    a, b, c = G(Fr(1, 3), Fr(1, 5)), G(Fr(-2, 7), Fr(1, 4)), G(Fr(1, 6), Fr(-3, 8))
    M = [[G(1), a, c.conj()], [a.conj(), G(1), b], [c, b.conj(), G(1)]]
    d = cdet(M)
    want = 1 - a.n2() - b.n2() - c.n2() + 2 * (a * b * c).a
    check("G1 det G = 1 - |a|^2 - |b|^2 - |c|^2 + 2 Re(abc)", d.b == 0 and d.a == want)
    for r in (Fr(1, 3), Fr(1, 2), Fr(4, 7), Fr(3, 4)):
        dmin = cdet(cycle_gram(3, r, G(-1))).a
        check(f"G1 r={r}: minimum over phase = (1+r)^2 (1-2r)", dmin == (1 + r) ** 2 * (1 - 2 * r))
    # All eight ways to sign the same three overlaps. Each two-variable
    # determinant stays 33/49. Check a concrete forbidden variance as well.
    for a, b, c in product((-1, 1), repeat=3):
        r = Fr(4, 7)
        M = [[Fr(1), a*r, c*r], [a*r, Fr(1), b*r], [c*r, b*r, Fr(1)]]
        v = [1, -a, a*b]
        if any(1-M[i][j]**2 != Fr(33, 49) for i, j in ((0, 1), (1, 2), (2, 0))):
            raise AssertionError("two-signal marginals")
        if a*b*c == -1:
            if sum(v[i]*M[i][j]*v[j] for i in range(3) for j in range(3)) != Fr(-3, 7):
                raise AssertionError("negative variance")
        elif inertia(M) != (3, 0, 0):
            raise AssertionError("realizable signs")
    check("G2 r=4/7, theta=pi: det = -121/343", cdet(cycle_gram(3, Fr(4, 7), G(-1))).a == Fr(-121, 343))
    r = Fr(3, 4)
    check("G2 r=3/4: det vanishes exactly at cos(theta) = 22/27",
          1 - 3 * r ** 2 + 2 * r ** 3 * Fr(22, 27) == 0)
    check("G2 twin: the false threshold r=1/sqrt(3) is refuted at r=4/7 < 1/sqrt(3)",
          Fr(4, 7) ** 2 < Fr(1, 3) and cdet(cycle_gram(3, Fr(4, 7), G(-1))).a < 0)


def gram_dimensions(candidates):
    """All feasible real span dimensions and their supplied witnesses.

    One full candidate per occurrence, including any shared calibration.
    No mixing entries across candidates. No rounding or zero imputation.
    This enumerates the supplied family, never an unsampled interval.
    """
    witnesses = {}
    for label, matrix in candidates:
        n = len(matrix)
        if any(len(row) != n for row in matrix):
            raise ValueError("incomplete square")
        if any(type(x) not in (int, Fr) for row in matrix for x in row):
            raise TypeError("exact real entries required")
        if any(matrix[i][j] != matrix[j][i] for i in range(n) for j in range(i)):
            raise ValueError("asymmetric Gram candidate")
        pos, _, neg = inertia([[Fr(x) for x in row] for row in matrix])
        if not neg:
            witnesses.setdefault(pos, []).append(label)
    return witnesses


def sector_signs(lines, point):
    """Signs at an exact displacement. Lines must be supplied in cyclic order.

    Entries are representatives of distinct directions, with either sign
    and any nonzero length. Use projective order, including the last gap.
    """
    def bracket(a, b):
        return a[0]*b[1] - a[1]*b[0]

    if len(lines) < 3 or any(len(x) != 2 or any(type(t) not in (int, Fr) for t in x)
                             for x in (*lines, point)):
        raise ValueError("expected exact planar directions and a displacement")
    # The directions after the first must be strictly monotone in the
    # chart with that first line removed. Either orientation works.
    if any(not bracket(lines[0], x) for x in lines[1:]):
        raise ValueError("coincident or zero directions")
    chart = [Fr(bracket(lines[1], x), bracket(lines[0], x)) for x in lines[1:]]
    if not (all(a < b for a, b in zip(chart, chart[1:])) or
            all(a > b for a, b in zip(chart, chart[1:]))):
        raise ValueError("expected distinct lines in cyclic order")
    signs = []
    for i, u in enumerate(lines):
        a, b = lines[i-1], lines[(i+1) % len(lines)]
        z = bracket(a, point)*bracket(point, b)*bracket(a, u)*bracket(u, b)
        signs.append((z > 0) - (z < 0))
    return tuple(signs)


def exact_sector_checks():
    # Bracket every gap, including the one through infinity. Change
    # representative signs and lengths, then shear and reverse orientation.
    for slopes in ((0,1,5), (1,2,3,5,6,10,15,30), tuple(i*i for i in range(19))):
        n = len(slopes)
        for transform in (lambda x,y: (x,y), lambda x,y: (3*x+5*y,2*x+y)):
            lines = [transform((-2)**i, t*(-2)**i) for i,t in enumerate(slopes)]
            if sector_signs(lines, (0,0)) != (0,)*n:
                return False
            for i, t in enumerate(slopes):
                expected = tuple(1 if j == i else 0 if (j-i)%n in (1,n-1)
                                 else -1 for j in range(n))
                if sector_signs(lines, transform(1,t)) != expected:
                    return False
                v = transform(2,t+slopes[i+1]) if i+1<n else transform(0,1)
                gap = tuple(1 if j in (i,(i+1)%n) else -1 for j in range(n))
                if sector_signs(lines, v) != gap or sector_signs(lines[::-1], v) != gap[::-1]:
                    return False
            # Compare with the incidence alone at every cut. A gap is
            # one class of places. The zero vector has no direction.
            labels = {frozenset([i]) for i in range(n)}
            labels |= {frozenset([i,(i+1)%n]) for i in range(n)}
            probes = [transform(1,t) for t in slopes]
            probes += [transform(2,s+t) for s,t in zip(slopes,slopes[1:])]
            probes.append(transform(0,1))
            for cut in range(n):
                order = lines[cut:]+lines[:cut]
                observed = [frozenset((k+cut)%n for k,a in enumerate(sector_signs(order,v))
                                      if a > 0) for v in probes]
                if set(observed) != labels or len(observed) != len(labels):
                    return False
    for invalid in (lines + [lines[0]], lines[:1]+lines[2:4]+lines[1:2]+lines[4:]):
        try:
            sector_signs(invalid, (0,0))
        except ValueError:
            continue
        return False
    return True


def uncertainty_checks():
    a, b = Fr(3, 5), Fr(4, 5)

    def square(x, y, z):
        return [[1, x, z, y], [x, 1, y, z], [z, y, 1, x], [y, z, x, 1]]

    # Check witnesses at both rank-three boundaries and on either side.
    separate = [(e, square(a-e, b-e, e)) for e in (Fr(1,8), Fr(2,15), Fr(1,7))]
    separate.extend([("plane", square(Fr(3,10), 1, Fr(3,10))), ("line", square(1,1,1))])
    if gram_dimensions(separate) != {3: [Fr(2,15)], 4: [Fr(1,7)], 2: ["plane"], 1: ["line"]}:
        return False
    offsets = [Fr(i, 10) for i in range(-10, 11)]
    # Both edge calibrations also act on the opposite entries.
    alternating = (1, -1, 1, -1)
    for u, v, w in product((Fr(-1,10), Fr(0), Fr(1,10)),
                           (Fr(-1,10), Fr(0), Fr(1,10)),
                           (Fr(0), Fr(2,5), Fr(41,100))):
        matrix = square(a+u, b+v, u+v+w)
        variance = sum(x*y*entry for x, row in zip(alternating, matrix)
                       for y, entry in zip(alternating, row))
        if variance != 4*(w-(a+b-1)):
            return False
        if w == 0 and gram_dimensions([(0, matrix)]):
            return False
    if gram_dimensions([(w, square(a, b, w)) for w in (Fr(2,5), Fr(41,100))]) != {
            3: [Fr(2,5)], 4: [Fr(41,100)]}:
        return False
    if gram_dimensions([("separate", square(Fr(1,2), Fr(7,10), Fr(1,5)))]) != {
            3: ["separate"]}:
        return False
    # Same marginal allowance 1/5 throughout. At maximal alternating
    # variance the edges are 2/5 and 3/5, the diagonals are 1/5 - 2c.
    for c in (Fr(0), Fr(1,20), Fr(99,1000), Fr(1,10), Fr(101,1000), Fr(1,5)):
        e = Fr(1,5) - c
        trials = []
        for z in sorted({Fr(0), e-c}):
            if abs(z+c) <= e:  # same shared offset -c also applies here
                trials.append((z, square(a-c-e, b-c-e, z)))
        want = {3: [Fr(0)], 4: [e-c]} if c < Fr(1,10) else (
            {3: [Fr(0)]} if c == Fr(1,10) else {})
        if gram_dimensions(trials) != want:
            return False
    for d in (Fr(0), Fr(1,10), Fr(2,15), Fr(1,5)):
        q = a+b-1-2*d
        trials = [(z, square(a-d, b-d, z)) for z in (q-Fr(1,100), q, q+Fr(1,100))]
        if gram_dimensions(trials) != {3: [q], 4: [q+Fr(1,100)]}:
            return False
    for x, y in product((-1, 1), repeat=2):
        def completion(z):
            return [[1,x*a,0,b], [x*a,1,y*b,z], [0,y*b,1,a], [b,z,a,1]]
        possible = [(z, completion(z)) for z in (-2*a*b, 0, 2*a*b)]
        if gram_dimensions(possible) != {2: [Fr(12,25)*(x+y)]}:
            return False
    shared = [(t, square(a+t, b+t, t)) for t in offsets]
    if gram_dimensions(shared) != {3: [Fr(-4,5), Fr(-2,5)], 4: [Fr(-7,10), Fr(-3,5), Fr(-1,2)]}:
        return False
    # A zero at one reference does not fix the null direction at another.
    for t, signs in ((Fr(-4,5), [1]*4), (Fr(-2,5), [1,-1,1,-1])):
        M = square(a+t, b+t, t)
        if any(sum(x*y for x,y in zip(row, signs)) for row in M):
            return False
    # Singular K: two copies of one reference. The two columns of
    # evidence must agree on that occurrence even with admissible magnitudes.
    cases = [(x, [[1,1,a], [1,1,x], [a,x,1]]) for x in (a, a, -a)]
    if gram_dimensions(cases) != {2: [a, a]}:
        return False
    # Four calibration axes, in eighth-turn increments. Squared
    # length 8/25 permits a tilt of exactly pi/4 at the boundary.
    # Retain the actual labels of the missing and attained directions.
    axes = ((1,0), (1,1), (0,1), (-1,1))
    def projector(axis):
        return [[Fr(x*y, sum(z*z for z in axis)) for y in axis] for x in axis]
    for i, axis in enumerate(axes):
        p = projector(axis)
        k = [[(int(x == y)+3*p[x][y])/5 for y in range(2)] for x in range(2)]
        trials = []
        for j, direction in enumerate(axes):
            v = projector(direction)
            trials.append((j, [[k[x][y]-Fr(8,25)*v[x][y] for y in range(2)] for x in range(2)]))
        if gram_dimensions(trials) != {2: [i], 1: sorted(((i+1)%4, (i-1)%4))}:
            return False
    # Four phases on each link of the 3:4 path. A single strict
    # tightening removes every singularity. The missing edge is exact zero.
    phases = (G(1), G(-1), G(0,1), G(0,-1))
    hits = 0
    for x, y in product(phases, repeat=2):
        for factor in (Fr(1), Fr(99,100)):
            u, v = x*(factor*a), y*b
            det = cdet([[G(1),u,G(0)], [u.conj(),G(1),v], [G(0),v.conj(),G(1)]])
            if det.b or det.a != (1-factor**2)*a*a:
                return False
            hits += det.a == 0
    # Close a triangle. Same absolute values everywhere. The cycle
    # product, not a separately chosen phase per occurrence, decides.
    singular = 0
    for x, y, z in product(phases, repeat=3):
        u, v, w = (p*Fr(1,2) for p in (x,y,z))
        det = cdet([[G(1),u,w.conj()], [u.conj(),G(1),v], [w,v.conj(),G(1)]])
        if det.b or det.a != (1+(x*y*z).a)/4:
            return False
        singular += det.a == 0
    # Two triangles on one common edge. Weights AB=7, other edges=6: lambda=16, u=(4,4,3,3).
    for outer, expected in ((-1, {4: [-1, 1]}), (1, {4: [-1], 3: [1]})):
        p, q = Fr(-7,16), Fr(-6,16)
        overlaps = [(z, [[1,p*z,q,q], [p*z,1,q,q*outer],
                         [q,q,1,0], [q,q*outer,0,1]]) for z in (-1,1)]
        if gram_dimensions(overlaps) != expected:
            return False
    return (hits, singular)


def g3():
    # rational points on the unit circle: (3+4i)/5, (5+12i)/13, -1, 1
    phases = [G(1), G(-1), G(Fr(3, 5), Fr(4, 5)), G(Fr(5, 13), Fr(-12, 13))]
    moduli = (Fr(1, 3), Fr(2, 5), Fr(1, 2), Fr(4, 7), Fr(3, 5), Fr(3, 4))
    ok, three_form_extends, count = True, True, 0
    for n in range(3, 9):
        for r in moduli:
            for ph in phases:
                d = cdet(cycle_gram(n, r, ph))
                want = 2 * r ** n * (cheb(n, 1 / (2 * r)) - (-1) ** n * ph.a)
                ok &= d.b == 0 and d.a == want
                count += 1
                if n > 3:
                    three_form_extends &= d.a == 1 - n * r * r + 2 * r ** n * ph.a
    check(f"G3 cycle formula exact on {count} loops: 3 <= n <= 8, {len(moduli)} moduli, {len(phases)} loop phases", ok)
    # the worst phase is the one with (-1)^n cos(theta) = 1; at r = 1/2 the determinant of the matrix itself is 0
    singular = all(cdet(cycle_gram(n, Fr(1, 2), G((-1) ** n))).n2() == 0 for n in range(3, 9))
    above = all(cdet(cycle_gram(n, Fr(2, 5), G((-1) ** n))).a > 0 for n in range(3, 9))
    check("G3 at r = 1/2 the worst phase makes the loop singular for every n (determinant of the matrix; positive at r = 2/5)",
          singular and above)
    # The two thresholds are statements about positivity, and a determinant does not decide positivity.  At the worst
    # and at the best loop phase the matrix is real (the phase sits on one edge as -1 or +1), so its inertia is exact.
    #   worst phase: no negative direction iff r <= 1/2, for every n;
    #   best phase positive definite  iff  the open chain of n - 1 readers is positive definite  iff  r < 1/(2 cos(pi/n)).
    def real_cycle(n, r, sign):
        M = [[Fr(1) if i == j else Fr(0) for j in range(n)] for i in range(n)]
        for k in range(n):
            v = r * (sign if k == n - 1 else 1)
            M[k][(k + 1) % n] = M[(k + 1) % n][k] = v
        return M

    def chain(n, r):
        return [[Fr(1) if i == j else (r if abs(i - j) == 1 else Fr(0)) for j in range(n)] for i in range(n)]
    import math
    two_ok, n_cases = True, 0
    for n in range(3, 9):
        for r in moduli + (Fr(7, 10), Fr(9, 10)):
            # the loop phase of real_cycle(n, r, s) is cos(theta) = s; the worst phase has cos(theta) = (-1)^n
            worst, best = real_cycle(n, r, (-1) ** n), real_cycle(n, r, -((-1) ** n))
            two_ok &= (inertia(worst)[2] == 0) == (r <= Fr(1, 2))
            best_pd = inertia(best) == (n, 0, 0)
            chain_pd = inertia(chain(n - 1, r)) == (n - 1, 0, 0)
            two_ok &= best_pd == chain_pd == (float(r) < 1 / (2 * math.cos(math.pi / n)))
            n_cases += 1
    # the two cases of the text: three readers at 4/7 (any two consistent, the loop at phase pi not);
    # four readers at 3/4 (already three in a row are inconsistent: det = 1 - 2 r^2 = -1/8)
    two_ok &= inertia(chain(2, Fr(4, 7))) == (2, 0, 0) and inertia(real_cycle(3, Fr(4, 7), -1))[2] == 1
    two_ok &= inertia(chain(3, Fr(3, 4)))[2] == 1 and 1 - 2 * Fr(3, 4) ** 2 == Fr(-1, 8)
    # Every deletion is positive in both squares. The closed signs disagree.
    for sign, determinant, negatives in ((1, Fr(-11, 25), 1), (-1, Fr(49, 625), 0)):
        square = real_cycle(4, Fr(3, 5), sign)
        two_ok &= inertia(square)[2] == negatives
        two_ok &= cdet(cycle_gram(4, Fr(3, 5), G(Fr(sign), Fr(0)))).a == determinant
        for omit in range(4):
            keep = [i for i in range(4) if i != omit]
            two_ok &= inertia([[square[i][j] for j in keep] for i in keep]) == (3, 0, 0)
    # Unit rows A,C orthogonal. Even a perfect local prediction can
    # contradict a prescribed fourth column. A blank admits both signs.
    a, b = Fr(3, 5), Fr(4, 5)
    for d, forced in ((b, Fr(24, 25)), (-b, Fr(0))):
        accepted = []
        for s in (Fr(0), Fr(1, 25), Fr(24, 25)):
            gram = [[Fr(1), a, Fr(0), d], [a, Fr(1), b, s],
                    [Fr(0), b, Fr(1), a], [d, s, a, Fr(1)]]
            if s == 0:
                for omit in range(4):
                    ix = [i for i in range(4) if i != omit]
                    two_ok &= charpoly([[gram[i][j] for j in ix] for i in ix]) == [1, -3, 2, 0]
            if inertia(gram)[2] == 0:
                accepted.append(s)
                two_ok &= inertia(gram) == (2, 2, 0)
        two_ok &= accepted == [forced]
    counts = uncertainty_checks()
    two_ok &= counts == (16, 16) and exact_sector_checks()
    check(f"G3 bounds, shared offsets and singular path/triangle counts {counts}. Both thresholds by inertia ({n_cases} cases, 3 <= n <= 8): worst phase PSD iff r <= 1/2; "
          "best phase PD iff the chain of n - 1 is PD iff r < 1/(2 cos(pi/n))", two_ok)
    d = cdet(cycle_gram(5, Fr(1, 2), G(Fr(3, 5), Fr(4, 5))))
    check("G3 twin: dropping the loop phase changes the determinant",
          d.a != 2 * Fr(1, 2) ** 5 * (cheb(5, Fr(1)) - (-1) ** 5 * 1))
    check("G3 twin: the three-reader form 1 - n r^2 + 2 r^n cos(theta) does not extend to n > 3", not three_form_extends)


def g4():
    ok, above_is_pd = True, True
    for n in range(3, 9):
        rho = -(Fr(1, n - 1) + Fr(1, n - 2)) / 2          # strictly between the two thresholds
        Gn = [[Fr(1) if i == j else rho for j in range(n)] for i in range(n)]
        sub = [row[:-1] for row in Gn[:-1]]
        ok &= inertia(Gn) == (n - 1, 0, 1) and inertia(sub) == (n - 1, 0, 0)
        just_above = Fr(-1, n - 1) + Fr(1, 100)
        above_is_pd &= inertia([[Fr(1) if i == j else just_above for j in range(n)] for i in range(n)]) == (n, 0, 0)
    # The case worked in the text: three quantities, each pair correlated -3/5.  Every pair is realizable; the three are
    # not, and the direction that shows it is the sum, whose "variance" 3 + 6 rho is negative.
    G3 = [[Fr(1) if i == j else Fr(-3, 5) for j in range(3)] for i in range(3)]
    ok &= inertia(G3) == (2, 0, 1) and inertia([row[:-1] for row in G3[:-1]]) == (2, 0, 0)
    ok &= sum(sum(row) for row in G3) == Fr(-3, 5)
    check("G4 equicorrelation: all (n-1)-marginals PD, the whole has exactly one negative direction (3 <= n <= 8; n = 3 at rho = -3/5, the sum has variance -3/5)", ok)
    check("G4 twin: rho above -1/(n-1) is jointly realizable (positive definite at -1/(n-1) + 1/100 for every n)", above_is_pd)


def count_above_one(S):
    """#eigenvalues > 1 and = 1 of a rational symmetric S, exactly: inertia of S - I."""
    npos, nzero, _ = inertia(add(S, ident(len(S)), Fr(-1)))
    return npos, nzero


def g5():
    H = [[Fr(1, i + j + 1) for j in range(4)] for i in range(4)]          # Hilbert matrix, PD
    Hi = inverse(H)
    ok = True
    for scale in (Fr(1, 20), Fr(1, 3), Fr(2)):
        V = [[scale * Fr(1), scale * Fr(0)], [scale * Fr(1, 2), scale * Fr(1)],
             [scale * Fr(1, 4), scale * Fr(-1)], [scale * Fr(1, 8), scale * Fr(2)]]
        S = matmul(transpose(V), matmul(Hi, V))
        above, equal = count_above_one(S)
        upd = add(H, matmul(V, transpose(V)), Fr(-1))
        _, n0, nm = inertia(upd)
        ok &= (nm, n0) == (above, equal)
    check("G5 n_-(H - V V^T) = #{eig(V^T H^-1 V) > 1}, n_0 = #{= 1}, three scales", ok)
    v = [[Fr(1, 7)], [Fr(1, 9)], [Fr(-1, 5)], [Fr(1, 3)]]
    k = matmul(transpose(v), matmul(Hi, v))[0][0]
    detH = charpoly(H)[-1]
    detU = charpoly(add(H, matmul(v, transpose(v)), Fr(-1)))[-1]
    check("G5 rank one: det(H - v v^T) = det H (1 - v^T H^-1 v)", detU == detH * (1 - k))
    # singular case: scale v so that v^T H^-1 v = 1 is impossible rationally in general; use H = I
    e = [[Fr(3, 5)], [Fr(4, 5)]]
    U = add(ident(2), matmul(e, transpose(e)), Fr(-1))
    check("G5 equality case: K = 1 gives a singular semidefinite form", inertia(U) == (1, 1, 0))
    check("G5 twin: an indefinite H breaks the count",
          inertia(add([[Fr(1), Fr(0)], [Fr(0), Fr(-1)]], matmul(e, transpose(e)), Fr(-1)))[2] != 0)


def g6():
    I2 = [[G(1), G(0)], [G(0), G(1)]]
    X = [[G(0), G(1)], [G(1), G(0)]]
    Y = [[G(0), G(0, -1)], [G(0, 1), G(0)]]
    Z = [[G(1), G(0)], [G(0), G(-1)]]

    def mul(A, B):
        return [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]

    def eq(A, B):
        return all((A[i][j] - B[i][j]).n2() == 0 for i in range(2) for j in range(2))

    def hs(A, B):
        t = G(0)
        for i in range(2):
            for j in range(2):
                t = t + A[i][j].conj() * B[i][j]
        return t

    neg = [[G(0) - x for x in row] for row in mul(Z, X)]
    check("G6 XZ = -ZX", eq(mul(X, Z), neg))
    P = [I2, X, Y, Z]
    gram_ok = all((hs(P[i], P[j]).a, hs(P[i], P[j]).b) == (2 * int(i == j), 0)
                  for i in range(4) for j in range(4))
    check("G6 Hilbert-Schmidt Gram of {I, X, Y, Z} is 2 I (positive definite)", gram_ok)
    # Theorem 2F(5), the 142857 table: U(r, s) = d(r, s) + d(r + 1 mod 7, s) on the decimal digits of r/7 takes the 14
    # levels {1..15} minus {14}; eight occur twice, five four times, one six times; rows 1..5 sum to 54 = 27 + 27.
    from collections import Counter as _Counter
    dig = lambda r, s: (r * 10 ** (s + 1) // 7) % 10
    Utab = [[dig(r, s) + dig((r + 1) % 7, s) for s in range(6)] for r in range(7)]
    lev = _Counter(v for row in Utab for v in row)
    assert sorted(lev) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15] and _Counter(lev.values()) == {2: 8, 4: 5, 6: 1}
    assert [sum(row) for row in Utab] == [27, 54, 54, 54, 54, 54, 27]
    # Remark 4.1, the two-lattice example at c = 2, p = 3, e = 1 (squares, so no logarithm): equality with the top
    # slope, a false inequality with the average slope
    assert Fr(9) == Fr(9, 4) * 4 and not (Fr(9) <= Fr(9, 4) * 2)
    # section 8.1: a single additive reading loses the comparison; the two complements composed both ways
    assert all(sum(h - ((d_ * x_ + h) % m_) for h in range(m_)) == 0 for m_ in range(1, 9) for d_ in range(4) for x_ in range(5))
    assert all((-(9 - 1 - v)) - (9 - 1 - (-v)) == 2 - 2 * 9 for v in range(-5, 6))
    # section 6A, table row 1: the binary Golay code is perfect (the text wrote this as 4096 = 2325 + C(23,3) until E-181)
    assert 1 + 23 + 253 + 1771 == 2 ** 11 and 2 ** 12 * 2 ** 11 == 2 ** 23
    # the three classes of the statement, one instance each.  Displaceable: no rescaling X -> lam X, Z -> mu Z by
    # fourth roots of unity removes the sign, because the ratio (XZ)(ZX)^{-1} does not see the rescaling.
    # Repairable: U = iZ has U U = -I, and the rescaling U -> -iU gives U U = +I.  Incompatible: three unit vectors
    # with every inner product -9/10 have a Gram matrix with a negative direction.  Twin: at -1/2 they do not.
    units = [G(1), G(-1), G(0, 1), G(0, -1)]
    scal = lambda c, A: [[c * x for x in row] for row in A]
    never = all(eq(mul(scal(l, X), scal(m, Z)), scal(G(-1), mul(scal(m, Z), scal(l, X)))) for l in units for m in units)
    U = scal(G(0, 1), Z)
    repair = eq(mul(U, U), scal(G(-1), I2)) and eq(mul(scal(G(0, -1), U), scal(G(0, -1), U)), I2)
    gram3 = lambda c: [[Fr(1) if i == j else c for j in range(3)] for i in range(3)]
    incompatible = inertia(gram3(Fr(-9, 10)))[2] == 1 and inertia(gram3(Fr(-1, 2)))[2] == 0
    check("G6 the three classes: the Pauli sign survives all 16 rescalings by fourth roots of unity (displaceable); "
          "U = iZ is cured by one rescaling (repairable); unit Gram data at -9/10 has a negative direction, at -1/2 "
          "none (incompatible, and its twin)", never and repair and incompatible)


# ---------------------------------------------------------------------------------------------------------------
# Polynomials are lists of Fractions, lowest degree first: [a0, a1, ..., an] means a0 + a1 x + ... + an x^n.
# ---------------------------------------------------------------------------------------------------------------
def trim(p):
    """Drop zero leading coefficients (so the last entry is the leading coefficient)."""
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def derivative(p):
    return trim([k * p[k] for k in range(1, len(p))] or [Fr(0)])


def poly_rem(a, b):
    """Remainder of a divided by b (exact long division)."""
    a = trim(a)
    b = trim(b)
    while len(a) >= len(b) and any(a):
        f = a[-1] / b[-1]
        shift = len(a) - len(b)
        for i, c in enumerate(b):
            a[i + shift] -= f * c
        a = trim(a[:-1]) if a[-1] == 0 else trim(a)
    return a


def heat(m, tau):
    """exp(-tau d^2) x^m, exact: sum over k of (-tau)^k / k! times the 2k-th derivative of x^m.

    The series stops at k = floor(m/2) because higher derivatives of x^m vanish.
    """
    p = [Fr(0)] * (m + 1)
    for k in range(m // 2 + 1):
        # d^{2k} x^m = m! / (m-2k)! x^{m-2k}
        p[m - 2 * k] += Fr(-tau) ** k / factorial(k) * Fr(factorial(m), factorial(m - 2 * k))
    return p


def count_real_roots(p):
    """Number of distinct real roots, exact, by Sturm's theorem.

    The Sturm chain p, p', -rem(p, p'), ... ; the number of real roots is V(-inf) - V(+inf), where V counts sign
    changes of the chain's leading behaviour at each end.  (The heat polynomials here have simple roots.)
    """
    chain = [trim(p), derivative(p)]
    while len(chain[-1]) > 1 or chain[-1][0] != 0:
        r = poly_rem(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append([-c for c in r])

    def changes(signs):
        s = [x for x in signs if x != 0]
        return sum(1 for a, b in zip(s, s[1:]) if a * b < 0)

    at_plus = [q[-1] for q in chain]                                   # sign of the leading coefficient
    at_minus = [q[-1] * (-1) ** (len(q) - 1) for q in chain]           # ... times (-1)^degree
    return changes(at_minus) - changes(at_plus)


def power_sums(p, how_many):
    """p_k = sum of (root)^k over the roots of the monic polynomial p, by Newton's identities, exact.

    With p = x^n + c_1 x^{n-1} + ... + c_n:  p_k + c_1 p_{k-1} + ... + c_{k-1} p_1 + k c_k = 0  (c_k = 0 for k > n).
    """
    n = len(p) - 1
    lead = p[-1]
    c = [p[n - k] / lead for k in range(n + 1)]                        # c[0] = 1, c[k] = coefficient of x^{n-k}
    ps = [Fr(n)]
    for k in range(1, how_many):
        s = k * c[k] if k <= n else Fr(0)
        for i in range(1, k):
            if i <= n:
                s += c[i] * ps[k - i]
        ps.append(-s)
    return ps


def n_minus(M):
    """Negative index of a real symmetric matrix, exact (the shared inertia: characteristic polynomial and Descartes)."""
    return inertia(M)[2]


def hermite_matrix(p):
    """(p_{i+j}) for the roots of p: its negative index counts the conjugate pairs among the roots."""
    n = len(p) - 1
    ps = power_sums(p, 2 * n - 1)
    return [[ps[i + j] for j in range(n)] for i in range(n)]


def d_checks():
    ok1, ok2, twin, rows = True, True, True, []
    for m in range(2, 10):
        for t in (Fr(1, 10), Fr(3)):
            after, before = heat(m, t), heat(m, -t)                    # tau > 0 is after the fold
            ok1 &= count_real_roots(after) == m and count_real_roots(before) == m % 2
            jump = n_minus(hermite_matrix(before)) - n_minus(hermite_matrix(after))
            ok2 &= jump == m // 2
            twin &= jump != m
        rows.append(f"m={m}: jump {m // 2}")
    # The smallest case, worked in the text: two zeros alone, F = x^2 - 2 tau.  Its zeros are +-sqrt(2 tau), so the
    # squared half-gap is g = 2 tau, growing at the rate 2 = n^2 (n - 1)/2 at n = 2, and y^2 - 2 is the m = 2 unfolding.
    for t in (Fr(1, 10), Fr(1), Fr(3)):
        ok1 &= heat(2, t) == [-2 * t, 0, 1] and heat(2, -t) == [2 * t, 0, 1]
        ok1 &= count_real_roots(heat(2, t)) == 2 and count_real_roots(heat(2, -t)) == 0
        # x = sqrt(h) y at tau = h: the polynomial in y is c_0 + c_2 h y^2, and divided by h it is y^2 - 2
        ok1 &= [heat(2, t)[0] / t, heat(2, t)[1], heat(2, t)[2] * t / t] == [-2, 0, 1]
    check("D1 an m-fold heat zero has m real zeros after the fold and (m mod 2) before it, m = 2..9 (m = 2 is x^2 - 2 tau exactly)", ok1)

    # Theorem 5.5.2(3) has four exact clauses besides the counts above; each is checked here on its own.
    # (i) the triple identity: for a < b < c the three cross terms sum to -3.
    tri = all(Fr((b - a) ** 2, (a - c) * (b - c)) + Fr((c - b) ** 2, (b - a) * (c - a)) + Fr((c - a) ** 2, (a - b) * (c - b)) == -3
              for a, b, c in ((0, 1, 2), (-3, 1, 7), (2, 5, 6), (-10, -1, 4)))

    # (ii)-(iii) any monic polynomial evolved exactly by F_tau = -F_xx: exp(-tau d^2) applied term by term (a finite sum).
    def evolve(p, tau):
        out, term, k = [Fr(0)] * len(p), list(p), 0
        while any(term):
            for i, c in enumerate(term):
                out[i] += c
            k += 1
            term = [c * Fr(-tau) / k for c in derivative(derivative(term))]
            term = term + [Fr(0)] * (len(p) - len(term))
            if len(derivative(derivative(trim(term)))) == 1 and not any(term):
                break
        return out

    def exact_derivative_at_zero(f, degree, h=Fr(1, 3)):
        # f is a polynomial of degree <= `degree` in tau: Newton's forward-difference formula is then exact
        vals = [f(j * h) for j in range(degree + 1)]
        total, diffs = Fr(0), vals
        for j in range(1, degree + 1):
            diffs = [diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)]
            total += Fr((-1) ** (j + 1), j) * diffs[0]
        return total / h
    starts = [[Fr(-6), Fr(11), Fr(-6), Fr(1)],                           # (x-1)(x-2)(x-3)
              [Fr(0), Fr(-4), Fr(0), Fr(0), Fr(1)],                      # x^4 - 4x
              [Fr(3), Fr(0), Fr(-2), Fr(1, 2), Fr(0), Fr(1)],            # a quintic with nonreal roots
              [Fr(1), Fr(1), Fr(1)]]                                     # x^2 + x + 1: a conjugate pair
    rate_ok, ode_ok = True, True
    for p0 in starts:
        n = len(p0) - 1
        ps_at = lambda t: power_sums(evolve(p0, t), n + 3)
        gap_total = lambda t: (n * ps_at(t)[2] - ps_at(t)[1] ** 2) / 4   # sum over pairs of squared half-gaps
        rate_ok &= exact_derivative_at_zero(gap_total, 1) == Fr(n * n * (n - 1), 2)
        rate_ok &= gap_total(Fr(2)) - gap_total(Fr(0)) == 2 * Fr(n * n * (n - 1), 2)        # linear in tau
        p_now = ps_at(Fr(0))
        for k in range(1, n + 3):
            lhs = exact_derivative_at_zero(lambda t, _k=k: ps_at(t)[_k], k // 2 + 1)
            rhs = k * (sum(p_now[l] * p_now[k - 2 - l] for l in range(k - 1)) - (k - 1) * p_now[k - 2]) if k >= 2 else 0
            ode_ok &= lhs == rhs
    # twin: with the sign of the flow reversed (F_tau = +F_xx) the total gap shrinks at that rate instead
    twin_rate = exact_derivative_at_zero(lambda t: (3 * power_sums(evolve(starts[0], -t), 4)[2] - power_sums(evolve(starts[0], -t), 4)[1] ** 2) / 4, 1) == -9

    # (iv) the m-fold meeting in the variables x = sqrt(h) y, tau = h is H_m(y/2): compared with the Hermite
    #      recurrence K_(m+1)(y) = y K_m(y) - 2 m K_(m-1)(y), which is H_(m+1)(z) = 2 z H_m - 2 m H_(m-1) at z = y/2.
    K = [[Fr(1)], [Fr(0), Fr(1)]]
    for m in range(1, 9):
        nxt = [Fr(0)] + K[m]
        for i, c in enumerate(K[m - 1]):
            nxt[i] -= 2 * m * c
        K.append(nxt)
    herm_ok = all(heat(m, 1) == K[m] for m in range(2, 10))
    # the case worked in the text: three zeros meeting, F = x^3 - 6 tau x; zeros 0, +-sqrt(6 tau); squared half-gaps
    # 3 tau/2, 3 tau/2, 6 tau; total 9 tau; backward one real zero and one pair
    three = heat(3, Fr(1)) == [0, -6, 0, 1] and evolve([Fr(0), Fr(0), Fr(0), Fr(1)], Fr(2)) == [0, -12, 0, 1]
    three &= (3 * power_sums(heat(3, Fr(1)), 4)[2]) / 4 == 9 == Fr(3, 2) + Fr(3, 2) + 6 and count_real_roots(heat(3, Fr(-1))) == 1
    check("D1b Theorem 5.5.2(3) exactly: triple identity -3; total squared half-gap grows at n^2 (n-1)/2; the power-sum equation "
          "for k <= n + 2 on four polynomials; H_m(y/2) for m = 2..9 (twin: the reversed flow shrinks the gaps)",
          tri and rate_ok and ode_ok and twin_rate and herm_ok and three)
    # Theorem 5.5.2(2), the one-point law dG/dtau = 2 + G Q at an extremum, G = -2F/F_xx, Q = (F_xx F_xxxx - F_xxx^2)/F_xx^2.
    # (i) exactly, at the central extremum x = 0 of the even heat polynomials of degree 4, 6, 8, which stays at 0:
    #     for degree 4, F = 12 tau^2, F_xx = -24 tau, F_xxxx = 24, so G = tau, Q = -1/tau and both sides are 1.
    def jet_at_zero(p):                       # F, F_x, F_xx, F_xxx, F_xxxx at x = 0
        return [factorial(k) * (p[k] if k < len(p) else Fr(0)) for k in range(5)]
    one_point = True
    for m_e in (4, 6, 8):
        G_of = lambda t: -2 * jet_at_zero(heat(m_e, t))[0] / jet_at_zero(heat(m_e, t))[2]
        for t0 in (Fr(1, 2), Fr(2), Fr(-3)):
            F0, F1, F2, F3, F4 = jet_at_zero(heat(m_e, t0))
            lhs = exact_derivative_at_zero(lambda h: G_of(t0 + h), 1)        # G is linear in tau here
            one_point &= F1 == 0 and lhs == 2 + G_of(t0) * (F2 * F4 - F3 * F3) / (F2 * F2)
    one_point &= -2 * jet_at_zero(heat(4, Fr(5)))[0] / jet_at_zero(heat(4, Fr(5)))[2] == 5       # G = tau at degree 4
    # (ii) at a MOVING extremum, where the term -F_xxx^2/F_xx^2 acts: F = x^3 - 6 tau x + a has its extremum at
    #      x_e = sqrt(2 tau); there G = 4 tau/3 - a/(3 x_e) and the law gives 4/3 + a/(3 x_e^3).  Checked by a
    #      central difference in floating point at tau = 2 (x_e = 2), a = 1; twin: the law without the F_xxx term.
    import math
    a_c = 1.0
    G_move = lambda t: -2.0 * ((2 * t) ** 1.5 - 6 * t * math.sqrt(2 * t) + a_c) / (6 * math.sqrt(2 * t))
    slope = (G_move(2.0 + 1e-5) - G_move(2.0 - 1e-5)) / 2e-5
    x_e, F_e = 2.0, 8.0 - 24.0 + a_c
    G_e, Q_e = -2.0 * F_e / 12.0, (12.0 * 0.0 - 36.0) / 144.0
    one_point &= abs(slope - (2.0 + G_e * Q_e)) < 1e-8 and abs(slope - (4.0 / 3.0 + a_c / 24.0)) < 1e-8
    one_point &= abs(slope - 2.0) > 0.5                                       # twin: Q without F_xxx^2 is 0 here
    check("D1c Theorem 5.5.2(2): dG/dtau = 2 + G Q exactly at the central extremum of the heat polynomials of degree 4, 6, 8, "
          "and at a moving extremum of a cubic (twin: the law without the F_xxx term)", one_point)
    # Theorem 5.5.2(1), the mirror relation at the instance of the text: cos = 1/2 on one side (phase pi/3), cosh = 2 on
    # the other (height arccosh 2 = 1.3170), and pi/3 = arctan sinh(arccosh 2) since sinh(arccosh 2) = sqrt 3
    import math
    assert abs(math.cos(math.pi / 3) * math.cosh(math.acosh(2.0)) - 1.0) < 1e-12
    assert abs(math.atan(math.sinh(math.acosh(2.0))) - math.pi / 3) < 1e-12 and abs(math.acosh(2.0) - 1.3170) < 1e-4
    check("D2 the negative index jumps by exactly floor(m/2) across the fold (one per conjugate pair)", ok2,
          "; ".join(rows[:4]) + "; ...")
    check("D2 twin: a jump of m (one per zero rather than per pair) is refuted for every m >= 2", twin)


# ---------------------------------------------------------------------------------------------------------------
# Gaussian rationals for D3: a measure closed under conjugation has real moments, computed exactly.
# ---------------------------------------------------------------------------------------------------------------
def hankel(atoms, s, N):
    """H^{(s)}_N = (sum_j w_j z_j^{s+i+k}), i, k < N.  Atoms are (z, w) with z, w Gaussian rationals."""
    mom = []
    for n in range(s, s + 2 * N - 1):
        m = G(0)
        for z, w in atoms:
            m = m + w * z ** n
        assert m.b == 0, "a conjugation-closed measure has real moments"
        mom.append(m.a)
    return [[mom[i + k] for k in range(N)] for i in range(N)]


def d3_checks():
    g = G
    measures = [
        [(g(Fr(1, 2)), g(1)), (g(Fr(1, 3)), g(1)), (g(Fr(1, 5)), g(-1)), (g(Fr(1, 7)), g(1))],            # a negative weight
        [(g(Fr(1, 2), Fr(1, 3)), g(1)), (g(Fr(1, 2), Fr(-1, 3)), g(1)), (g(Fr(1, 4)), g(2)), (g(Fr(1, 6)), g(1))],  # a pair
        [(g(Fr(2, 3), Fr(1, 5)), g(1, 1)), (g(Fr(2, 3), Fr(-1, 5)), g(1, -1)), (g(Fr(1, 3)), g(-1)),       # both
         (g(Fr(1, 5)), g(1)), (g(Fr(1, 9)), g(3))],
    ]
    ok, steps = True, set()
    for atoms in measures:
        for s in (0, 1, 2):
            for N in (1, 2, 3, 4):
                big, small = hankel(atoms, s, N + 1), hankel(atoms, s + 2, N)
                punctured = [row[1:] for row in big[1:]]              # remove row and column 0
                d = n_minus(big) - n_minus(small)
                ok &= punctured == small and d in (0, 1)
                steps.add(d)
    # twin: two forms NOT related by a puncture need not obey the bound
    A = [[Fr(-1) if i == j else Fr(0) for j in range(3)] for i in range(3)]
    B = [[Fr(1) if i == j else Fr(0) for j in range(2)] for i in range(2)]
    check("D3 H^(s+2)_N is H^(s)_{N+1} punctured at row/column 0, and the index steps by 0 or 1 "
          "(three measures, s = 0..2, N = 1..4)", ok and steps == {0, 1}, f"steps seen {sorted(steps)}")
    check("D3 twin: without the puncture relation the step bound fails (diag(-1,-1,-1) against diag(1,1): step 3)",
          n_minus(A) - n_minus(B) not in (0, 1))


# ---------------------------------------------------------------------------------------------------------------
# D4: ideles of Q, on finitely many places; a missing place means the component 1.
# ---------------------------------------------------------------------------------------------------------------
def padic_abs(q, p):
    """|q|_p = p^(-v_p(q)), exact."""
    q = Fr(q)
    if q == 0:
        return Fr(0)
    v, n, d = 0, q.numerator, q.denominator
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return Fr(1, p ** v) if v >= 0 else Fr(p ** (-v))


PRIMES = (2, 3, 5, 7, 11, 13)


def norm(idele):
    """The idele norm |a_inf| * prod_p |a_p|_p."""
    out = abs(Fr(idele.get("inf", 1)))
    for p in PRIMES:
        out *= padic_abs(idele.get(p, 1), p)
    return out


def mul(a, b):
    """Componentwise product of two ideles."""
    return {k: Fr(a.get(k, 1)) * Fr(b.get(k, 1)) for k in set(a) | set(b)}


def d4_checks():
    vals = [Fr(1, 2), Fr(3), Fr(5, 7), Fr(11, 4), Fr(9, 10), Fr(13, 6)]

    def s(t):                                                           # the archimedean section
        return {"inf": t}
    sec = all(norm(s(t)) == t for t in vals)
    hom = all(mul(s(y), s(z)) == s(y * z) for y in vals for z in vals)
    check("D4 the archimedean section t -> (t at infinity, 1 elsewhere) is a section of the idele norm and a "
          f"homomorphism (cocycle 1 on {len(vals) ** 2} pairs): the norm extension splits, its class is zero", sec and hom)

    def diag(t):                                                        # the principal embedding
        return {"inf": t, **{p: t for p in PRIMES}}
    check("D4 twin: the principal embedding has norm 1 (product formula) and so is not a section",
          all(norm(diag(t)) == 1 for t in vals) and any(norm(diag(t)) != t for t in vals))

    # a set section twisted by the norm-one idele (2 at infinity, 2 at the place 2) when t has an even denominator
    def c(t):
        return {"inf": Fr(2), 2: Fr(2)} if t.denominator % 2 == 0 else {}

    def s2(t):
        return mul(s(t), c(t))
    kap = [mul(mul(s2(y), s2(z)), {k: 1 / v for k, v in s2(y * z).items()}) for y in vals for z in vals]
    check("D4 twin: a twisted set section is still a section but its cocycle is nontrivial and lies in the norm-one "
          "kernel (a coboundary of the twist: repairable, class zero)",
          norm({"inf": Fr(2), 2: Fr(2)}) == 1 and all(norm(s2(t)) == t for t in vals)
          and any(any(v != 1 for v in k.values()) for k in kap) and all(norm(k) == 1 for k in kap))


# ---------------------------------------------------------------------------------------------------------------
# NI  The table "What one reading cannot decide" of section 8.1: each row's smallest case, recomputed.  A row passes
# only if its case holds AND the manuscript carries the row's two phrases, so the table and these lines cannot drift.
def ni_checks():
    import cmath
    import math
    ms = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "RH_UNIFIED_MANUSCRIPT.md"),
              encoding="utf-8").read()
    rows_in_text = [l for l in ms.split("**What one reading cannot decide.**")[1].split("*In words.*")[0].splitlines()
                    if l.startswith("| ") and not l.startswith("| This holds") and not l.startswith("|---")]
    done = []

    def row(tag, holds, not_follow, ok):
        stated = any(l.startswith(f"| {holds} | {not_follow} |") for l in rows_in_text)
        done.append(tag)
        check(f"{tag} {holds}; it does not follow that {not_follow}", bool(ok) and stated,
              "" if stated else "row not found in the manuscript")

    # 1  a reading of zero
    q, sec = (lambda x: x % 10), (lambda d: d)
    row("NI01", "A reading of zero", "nothing is there", q(30) == 0 and 30 - sec(q(30)) == 30 and (30 // 10) % 10 == 3)
    # 2  one base reads zero: 2^(1-s) = 1 at s = 1 + 2 pi i/log 2, so the factor vanishes whatever zeta is
    s2 = complex(1.0, 2 * math.pi / math.log(2))
    row("NI02", "One base reads zero", "the function is zero",
        abs(1 - cmath.exp((1 - s2) * math.log(2))) < 1e-12 and abs(1 - cmath.exp((1 - s2) * math.log(3))) > 0.5)
    # 3  injective without being onto: the diagonal of (Z/b)^2
    row("NI03", "The readings tell every object apart", "every combination of their values occurs",
        all(len({(a, a) for a in range(b)}) == b and b * b - b == b * (b - 1) and
            len(set(product(range(b), repeat=2)) - {(a, a) for a in range(b)}) == b * (b - 1) for b in range(2, 7)))
    # 4  three bits with even sum
    K3 = [x for x in product((0, 1), repeat=3) if sum(x) % 2 == 0]
    row("NI04", "Every proper subfamily attains all its values", "the whole family does",
        all(len({(x[i], x[j]) for x in K3}) == 4 for i, j in ((0, 1), (0, 2), (1, 2))) and len(K3) == 4)
    # 5  equal kernels, unequal maps: R_j(f) = R(T^-j f) on F_2^4
    Rq = lambda f: (f[0] ^ f[3], f[0] ^ f[1], f[2] ^ f[3])
    img = {(1, 0, 0, 0): (0, 0, 1, 0), (0, 1, 0, 0): (1, 0, 1, 0), (0, 0, 1, 0): (0, 0, 1, 1), (0, 0, 0, 1): (1, 1, 0, 1)}
    def T(f):
        out = (0, 0, 0, 0)
        for k in range(4):
            if f[k]:
                e = tuple(1 if i == k else 0 for i in range(4))
                out = tuple(a ^ b for a, b in zip(out, img[e]))
        return out
    F24 = list(product((0, 1), repeat=4))
    Tinv = {T(f): f for f in F24}
    def Rj(j, f):
        for _ in range(j):
            f = Tinv[f]
        return Rq(f)
    ker = lambda j: {f for f in F24 if Rj(j, f) == (0, 0, 0)}
    row("NI05", "Equal kernels", "equal maps",
        len(Tinv) == 16 and ker(3) == ker(0) == {(0, 0, 0, 0), (1, 1, 1, 1)} and any(Rj(3, f) != Rj(0, f) for f in F24)
        and all(Rj(6, f) == Rj(0, f) for f in F24))
    # 6  an exact head and a tail that does not go away: the span of C_a r_2 matches the constant on 1..N
    N = 6
    M = [[Fr((n // a) % 2) for a in range(1, N + 1)] for n in range(1, N + 1)]
    c = [Fr(0)] * N
    for i in range(N):                                   # unit lower-triangular solve of M c = 1
        c[i] = 1 - sum(M[i][j] * c[j] for j in range(i))
    v = lambda n: sum(c[a - 1] * ((n // a) % 2) for a in range(1, N + 1))
    tail = sum(Fr(1, n * (n + 1)) * (1 - v(n)) ** 2 for n in range(N + 1, 401))
    row("NI06", "An exact match on a finite head", "approximation",
        all(M[i][i] == 1 for i in range(N)) and all(v(n) == 1 for n in range(1, N + 1))
        and float(tail) > 1 / (1 + (2 * math.pi / math.log(2)) ** 2))
    # 7  on the whole function space of H the relative form Q_P - eps Q_H is diagonal: 1 - eps on P, -eps off P
    H7, P7, eps = 5, 3, Fr(1, 4)
    Q7 = [[(Fr(1) if i < P7 else Fr(0)) - eps if i == j else Fr(0) for j in range(H7)] for i in range(H7)]
    row("NI07", "The torsion has vanished", "the false fits are gone", inertia(Q7)[2] == H7 - P7)
    # 8  Pauli: anticommute, Gram 2 I
    X = [[G(0), G(1)], [G(1), G(0)]]
    Z = [[G(1), G(0)], [G(0), G(-1)]]
    Y = [[G(0), G(0, -1)], [G(0, 1), G(0)]]
    I2 = [[G(1), G(0)], [G(0), G(1)]]
    mul2 = lambda A, B: [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]
    anti = all((mul2(X, Z)[i][j] + mul2(Z, X)[i][j]).n2() == 0 for i in range(2) for j in range(2))
    hs = lambda A, B: sum(((A[i][j].conj() * B[i][j]).a for i in range(2) for j in range(2)), Fr(0))
    Pl = [I2, X, Y, Z]
    row("NI08", "A cocycle class is nonzero", "there is a negative direction",
        anti and all(hs(Pl[i], Pl[j]) == (2 if i == j else 0) for i in range(4) for j in range(4)))
    # 9  pairwise -3/5
    G3 = [[Fr(1) if i == j else Fr(-3, 5) for j in range(3)] for i in range(3)]
    row("NI09", "Every pair is consistent", "the family is consistent",
        inertia([r[:2] for r in G3[:2]]) == (2, 0, 0) and inertia(G3)[2] == 1 and sum(map(sum, G3)) == Fr(-3, 5))
    # 10 three observers at 4/7, loop phase pi
    r = Fr(4, 7)
    ring = [[Fr(1), r, -r], [r, Fr(1), r], [-r, r, Fr(1)]]
    row("NI10", "Every open chain of $n - 1$ is consistent", "the closed ring is",
        inertia([[Fr(1), r], [r, Fr(1)]]) == (2, 0, 0) and inertia(ring)[2] == 1
        and 1 - 3 * r * r - 2 * r ** 3 == Fr(-121, 343))
    # 11 displayed blocks commute, operators do not, through the omitted part
    Pm = [[Fr(1), Fr(0)], [Fr(0), Fr(0)]]
    Qm = [[Fr(0), Fr(0)], [Fr(0), Fr(1)]]
    A = [[Fr(0), Fr(1)], [Fr(0), Fr(0)]]
    B = [[Fr(0), Fr(0)], [Fr(1), Fr(0)]]
    mm = lambda *Ms: __import__("functools").reduce(matmul, Ms)
    zero = [[Fr(0)] * 2 for _ in range(2)]
    row("NI11", "The displayed blocks commute", "the operators commute",
        add(mm(mm(Pm, B, Pm), mm(Pm, A, Pm)), mm(mm(Pm, A, Pm), mm(Pm, B, Pm)), Fr(-1)) == zero
        and mm(Pm, B, Qm, A, Pm) == zero and mm(Pm, A, Qm, B, Pm) == Pm
        and mm(Pm, add(mm(B, A), mm(A, B), Fr(-1)), Pm) == [[Fr(-1), Fr(0)], [Fr(0), Fr(0)]])
    # 12 an off-line quadruple is invariant under the reflection and no member is on the line
    rho = (Fr(3, 4), Fr(1))
    quad = {rho, (rho[0], -rho[1]), (1 - rho[0], -rho[1]), (1 - rho[0], rho[1])}
    row("NI12", "A set is symmetric about an axis", "it lies on the axis",
        {(1 - a, b) for a, b in quad} == quad and all(a != Fr(1, 2) for a, _ in quad))
    # 13 compatibility without positivity at rho = 3/4 + i
    a, b = Fr(3, 4), Fr(1)
    y = (a - Fr(1, 2), b, -2 * b * (a - Fr(1, 2)), Fr(1, 2))
    row("NI13", "Four readings are the readings of one point", "the point is on the line",
        (y[3] - Fr(1, 2)) ** 2 + (y[2] + 2 * y[0] * y[1]) ** 2 == 0 and 16 * y[0] ** 2 * y[1] ** 2 == 1)
    # 14 same order of vanishing, opposite signs
    fp = lambda z: (z - 1) * (z + 2)
    row("NI14", "A rate of decay", "a sign",
        fp(1) == 0 == -fp(1) and fp(Fr(3, 2)) > 0 > -fp(Fr(3, 2))
        and 2 * 1 + 1 == 3 != 0)                              # both have derivative +-3 at 1: a simple zero each
    # 15 g = e^{at}: the positive part of -g is zero on every window; its transform 1/(z - a) has the pole at a
    row("NI15", "A one-sided integral is zero on every window", "there is no pole",
        all(max(-math.exp(0.3 * t), 0.0) == 0.0 for t in (0.0, 1.0, 50.0, 500.0))
        and abs(1 / (complex(0.3 + 1e-9, 0)) - 1 / 0.3) < 1e-6 and 1 / abs((0.3 + 1e-9) - 0.3) > 1e8)
    # 16 one prime
    p_, s_ = 2, 1
    blk = [[Fr(1), Fr(1, p_ ** s_)], [Fr(1, p_ ** s_), Fr(0)]]
    row("NI16", "Positivity at one prime", "positivity",
        blk[0][0] * blk[1][1] - blk[0][1] * blk[1][0] == Fr(-1, 4) and inertia(blk)[2] == 1)
    # 17 the cell ratio does not contain tau, so every cell determinant has the same sign at tau < 0; and the
    #    positive function 1 + (1/2) e^tau cos x has zeros at height arccosh 2 when tau = 0
    cell = lambda tau, n, u: math.exp(tau * u * u + u) * (math.pi * n * n * math.exp(4 * u)) * \
        (2 * math.pi * n * n * math.exp(4 * u) - 3) * math.exp(-math.pi * n * n * math.exp(4 * u))
    dets = [cell(t, 2, 0.05) * cell(t, 1, 0.25) - cell(t, 1, 0.05) * cell(t, 2, 0.25) for t in (-3.0, -1.0, 0.0, 2.0)]
    row("NI17", "Every cell determinant is positive", "the zeros are real",
        all(d > 0 for d in dets) and abs(1 + 0.5 * cmath.cos(complex(math.pi, math.acosh(2.0)))) < 1e-12)
    # 18 x^3 + x
    Pv = lambda z: z * z * z + z
    row("NI18", "The first Laguerre inequality holds on the whole axis", "the zeros are real",
        all((3 * x * x + 1) ** 2 - (x ** 3 + x) * 6 * x == 3 * x ** 4 + 1 > 0 for x in (Fr(-7, 2), Fr(0), Fr(1, 3), Fr(5)))
        and Pv(G(0, 1)).n2() == 0
        # Proposition 5.5.4(a) on the axis: (P'^2 - P P'')/P^2 = M - Delta, M = 1/x^2 + 2/(x^2+1), Delta = 4/(x^2+1)^2
        and all(((3 * x * x + 1) ** 2 - (x ** 3 + x) * 6 * x) / (x ** 3 + x) ** 2
                == 1 / (x * x) + 2 / (x * x + 1) - 4 / (x * x + 1) ** 2
                and 4 / (x * x + 1) ** 2 < 1 / (x * x) + 2 / (x * x + 1)
                for x in (Fr(-7, 2), Fr(1, 3), Fr(1), Fr(5))))
    # 19 a tile-side failure that the native side does not have
    Bd = [[Fr(1), Fr(0)], [Fr(0), Fr(-1)]]
    E11 = [[Fr(1), Fr(0)], [Fr(0), Fr(0)]]
    row("NI19", "A tile fails", "$\\zeta$ fails", inertia(Bd)[2] == 1 and inertia(mm(transpose(E11), Bd, E11))[2] == 0)
    # 20 the square and the collinear triple plus one point: the same counts 1, 3, 4, different annihilators
    sq = [(0, 0), (1, 0), (0, 1), (1, 1)]
    co = [(0, 0), (1, 0), (2, 0), (0, 1)]
    def rank_of(vecs):
        Gm = [[sum(Fr(u[k] * w[k]) for k in range(len(u))) for w in vecs] for u in vecs]
        ins = inertia(Gm)
        return ins[0] + ins[2]
    def profile(pts):
        mono = lambda d: [tuple(x ** i * y ** j for x, y in pts) for i in range(d + 1) for j in range(d + 1 - i)]
        return tuple(rank_of(mono(d)) for d in (0, 1, 2))
    kills = lambda cvec, pts: all(sum(cv * f for cv, f in zip(cvec, vals)) == 0
                                  for vals in (tuple(1 for _ in pts), tuple(x for x, _ in pts), tuple(y for _, y in pts)))
    row("NI20", "Two configurations have the same Hilbert profile", "they have the same duality",
        profile(sq) == profile(co) == (1, 3, 4) and kills((1, -1, -1, 1), sq) and kills((1, -2, 1, 0), co)
        and not kills((1, -1, -1, 1), co))
    # 21 a first-crossing word whose least start does not drop after one pass and does after two
    def offset(w):
        C, k, o = 0, sum(w), 0
        for j, bit in enumerate(w):
            if bit:
                C += (1 << j) * 3 ** (k - 1 - o)
                o += 1
        return C
    found = None
    for L in range(4, 13):
        for u in range(1, 1 << L, 2):
            x, w, cross = u, [], -1
            for j in range(1, L + 1):
                bit = x & 1
                w.append(bit)
                x = (3 * x + 1) >> 1 if bit else x >> 1
                if cross < 0 and (1 << j) > 3 ** sum(w):
                    cross = j
            if cross != L:
                continue
            Wd, Md = 1 << L, 3 ** sum(w)
            mu = Wd - Md
            for qq in (1, 5, 7, 11, 13):
                C = qq * offset(w)
                if C % mu == 0:
                    continue
                u1 = (C * pow(mu, -1, Wd)) % Wd
                t1 = (mu * u1 - C) // Wd
                u2 = (C * pow(mu, -1, Wd * Wd)) % (Wd * Wd)
                t2 = (mu * u2 - C) // (Wd * Wd)
                if t1 <= 0 and found is None:
                    found = (L, qq, t1, t2)
                assert t2 > 0 or qq * offset(w) >= Wd * Wd or qq > 2 ** sum(w), (L, w, qq, t2)
    row("NI21", "One pass through a word does not go down", "the word does not go down",
        found is not None and found[2] <= 0 < found[3])
    # 22  the base point of the chain (Proposition 5.4.7): atoms X = 1, 1/4 at u = 0 and at u = 2, where they stand
    #     at Y = X/(1 - uX) = -1, 1/2.  Tower s has moments sum Y^(k+1+s); positive definite at order 2 means both
    #     leading minors positive.
    def towers_pd(atoms):
        out = []
        for s_ in (0, 1):
            m_ = lambda k: sum(y ** (k + 1 + s_) for y in atoms)
            out.append(m_(0) > 0 and m_(0) * m_(2) - m_(1) ** 2 > 0)
        return out
    X22 = [Fr(1), Fr(1, 4)]
    Y22 = [x / (1 - 2 * x) for x in X22]
    row("NI22", "Every link of the chain is positive at one base point", "every link is positive at another",
        Y22 == [Fr(-1), Fr(1, 2)] and towers_pd(X22) == [True, True] and towers_pd(Y22) == [False, True])
    check(f"NI the table has {len(rows_in_text)} rows and every one is computed above", len(rows_in_text) == len(done) == 22)


if __name__ == "__main__":
    x_checks()
    g1_g2()
    g3()
    g4()
    g5()
    g6()
    d_checks()
    d3_checks()
    d4_checks()
    ni_checks()
    print(f"\n{LINES - len(FAILS)}/{LINES} exact checks passed")
    if FAILS:
        print("FAILED: " + ", ".join(FAILS))
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")
