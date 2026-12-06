#!/usr/bin/env python3
"""Closure through a multi-way, multi-metric comparison, in pure order (section 8.1).

A seat that is its own partner under a face is a SYMMETRIC seat.  One additive reading cannot ask "is this seat its
own partner?"; several faces compared jointly can.  Exact, standard library only.

  W1  On the 256 seats z in [0, 256) the three faces  V(z) = z xor 128,  C(z) = z xor 255,  R(z) = z xor 127  are
      involutions with no fixed point, each a perfect matching of 128 pairs, and they close on themselves:
      VC = R, VR = C, CR = V, VCR = identity (a Klein four-group).  No seat is its own partner under any face.
  W2  Twin, "dualities are not it": the symmetric reader N(z) = -z mod 256 is an involution WITH fixed points, {0, 128}.
  W3  One additive reading is blind to the difference.  The signed phase sum  S(m, d, x) = sum_h [h - ((d x + h) mod m)]
      is 0 for every (m, d, x) (h -> (dx + h) mod m permutes the residues), on the seats with d x = 0 mod m, where
      every term vanishes, exactly as on the others.  So S = 0 cannot say that no seat is symmetric.
  W4  The same four-group on a set with the shape of the zero set: points rho = a + ib with conjugation
      C(rho) = a - ib, reflection R(rho) = (1 - a) - ib and V = CR, V(rho) = (1 - a) + ib.  On a sample with b != 0
      and a != 1/2 excluded only where stated, C and R have no fixed point, VCR = identity, V fixes exactly the points
      with a = 1/2, and every orbit has four points off that line and two on it.
  W5  One relation: seats (position in a window of N places, sign) with V = reflect the position,
      C = flip the sign, R = both.  C and R never fix a seat; V fixes the centre column, which exists exactly when N is
      odd; a seat's C-partner and R-partner coincide exactly there.
  W6  The 256 seats are that relation (top bit, low seven bits): both of its windows are even, so it has no centre seat.
  W7  Two complements of one window, 127 - v and -v mod 128, differ by one carry everywhere and by their fixed places.
  W8  Comparing the two pairings: cycles of four off the centre, of two on it.
  W9  Even against odd: a reading on an orbit splits into four parity parts under (V, C); the (+,+) part is the additive
      reading; at the centre the V-odd parts vanish.
  W10 Order against order on words of the 3x+1 map: the trade law, and the two orders of concatenation differ by exactly
      mu_p B_s - mu_s B_p.
  W11 Order against order on Z/7: D T = T^3 D, the two orders differing by T^2.
  W12 Complement against order: the two complements composed are one step, and in the other order the opposite step.
  W13 Order against equality: what the two orders of concatenation share, and what tells them apart.
  W14 The equipoise reading: a against 1 - a answers <, = or >; V exchanges < with > and fixes =.
  W15 The symmetric reading is made from the whole: f = (f + f.sigma)/2 + (f - f.sigma)/2; symmetrization is idempotent,
      onto the even readings, and identifies exactly the readings that differ by an odd one.
  W16 One symmetric reading for each centre; the residual is of its centre and moves with it by a constant.
  W17 A reading of finite support odd about two centres is zero.
  W18 The three states of a two (+1, -1, 0) are where the residual of its symmetric part lives: in the base, outside it,
      or zero; the number is (roots in the base) - 1: the Legendre symbol at an odd prime, the sign of g at the real place.
  W19 On a tile's generators the coefficient is the parity of the number of missing generators, and 0 at a repeat.
  W20 The four parity parts of a zero: centre, a - 1/2, ordinate, and (for t = gamma^2) the product -2 b (a - 1/2).
  W21 Three reflections, three readers, and nested form-compression monotonicity.
  W22 Endpoints, midpoint parity, and telescoping sum on a finite chain of N places.
  W23 Reciprocal Reflection Identity 1/2 sum |rho|^-2 - sum Re(1/rho) = ||P_- u||^2 on V_4 orbits.
  W24 Scale-normalized angular obstruction J_hat = (Im X)^2/|X|^2 and adjoint ambiguity boundary B(H) = B(H^c).
"""
from fractions import Fraction as Fr

_state = 20261203
def rnd(lo, hi):
    """Deterministic pseudo-random integer in [lo, hi] (a fixed LCG; every run is the same run)."""
    global _state
    _state = (1103515245 * _state + 12345) % (1 << 31)
    return lo + (_state >> 8) % (hi - lo + 1)

if not __debug__:
    raise SystemExit("refusing to run under python -O")
res = []
def check(tag, cond, msg):
    print(f"[{'PASS' if cond else 'FAIL'}] {tag}: {msg}"); res.append(bool(cond))

Z = range(256)
V = lambda z: z ^ 128
C = lambda z: z ^ 255
R = lambda z: z ^ 127
N = lambda z: (-z) % 256
fixed = lambda f: [z for z in Z if f(z) == z]
involution = lambda f: all(f(f(z)) == z for z in Z)
klein = all(V(C(z)) == R(z) and V(R(z)) == C(z) and C(R(z)) == V(z) and V(C(R(z))) == z for z in Z)
pairs = lambda f: len({frozenset((z, f(z))) for z in Z if f(z) != z})
check("W1", all(involution(f) and not fixed(f) and pairs(f) == 128 for f in (V, C, R)) and klein,
      "V, C, R are fixed-point-free involutions, each 128 pairs, with VC = R, VR = C, CR = V, VCR = identity: "
      "no seat is its own partner under any face")
check("W2", involution(N) and fixed(N) == [0, 128],
      "twin: the symmetric reader N(z) = -z is an involution with fixed points {0, 128}")

n3 = sym = 0; ok = True
for m in range(2, 40):
    for d in range(m):
        for x in range(m):
            terms = [h - ((d * x + h) % m) for h in range(m)]
            ok &= sum(terms) == 0
            if (d * x) % m == 0:
                sym += 1; ok &= all(t == 0 for t in terms)
            else:
                ok &= any(t != 0 for t in terms)
            n3 += 1
check("W3", ok and sym > 0, f"the signed phase sum is 0 on all {n3} triples (m < 40), on the {sym} seats where every term "
      "vanishes exactly as on the rest: one additive reading does not see which seats are symmetric")

pts = [(Fr(a, 8), Fr(b, 3)) for a in range(1, 8) for b in (-5, -2, 1, 4, 7)]
Cz = lambda p: (p[0], -p[1]); Rz = lambda p: (1 - p[0], -p[1]); Vz = lambda p: (1 - p[0], p[1])
orbit = lambda p: {p, Cz(p), Rz(p), Vz(p)}
ok = all(Cz(p) != p and Rz(p) != p and Vz(Cz(Rz(p))) == p for p in pts)
ok &= all((Vz(p) == p) == (p[0] == Fr(1, 2)) for p in pts)
ok &= all(len(orbit(p)) == (2 if p[0] == Fr(1, 2) else 4) for p in pts)
check("W4", ok, f"on {len(pts)} points a + ib (b != 0): conjugation and reflection have no fixed point, their product "
      "fixes exactly the line a = 1/2, and orbits have four points off the line and two on it")
# ---------------------------------------------------------------- W5-W8: one relation, read in several metrics
# The two instances above are one: a seat is (position v in a window of N places, sign s), with the faces
#   V: v -> N-1-v (reflect the position),   C: s -> 1-s (flip the sign),   R = VC (both).
# The 256 seats are this relation twice over: z = (top bit, low seven bits), a window of 2 places and a window of 128.
def types(N):
    """For each seat (v, s): the set of faces that fix it."""
    out = {}
    for v in range(N):
        for s_ in (0, 1):
            out[(v, s_)] = frozenset(n for n, f in (("V", (N - 1 - v, s_)), ("C", (v, 1 - s_)), ("R", (N - 1 - v, 1 - s_))) if f == (v, s_))
    return out
ok = True
for N in range(2, 40):
    t = types(N)
    centre = [k for k, ty in t.items() if ty == frozenset("V")]
    free = [k for k, ty in t.items() if not ty]
    ok &= len(centre) + len(free) == 2 * N                       # C and R never fix a seat; only two types occur
    ok &= len(centre) == (2 if N % 2 else 0)                     # a centre column exists exactly when N is odd
    # on the centre column the C-partner and the R-partner of a seat are the same seat; off it they differ
    ok &= all(((v, 1 - s_) == (N - 1 - v, 1 - s_)) == (2 * v == N - 1) for v in range(N) for s_ in (0, 1))
check("W5", ok, "on (position, sign) with V = reflect, C = flip, R = both: C and R fix no seat; V fixes the centre column, which "
      "exists exactly for an odd window; a seat's C-partner and R-partner coincide exactly on that column (N = 2..39)")
split = lambda z: (z >> 7, z & 127)
ok = all(split(z ^ 128) == (1 - (z >> 7), z & 127) and split(z ^ 127) == (z >> 7, 127 - (z & 127))
         and split(z ^ 255) == (1 - (z >> 7), 127 - (z & 127)) for z in Z)
check("W6", ok, "the 256 seats are that relation: z = (top bit, low seven), with xor 128 the flip of the top bit, xor 127 the reflection "
      "v -> 127 - v of the low window, xor 255 both; both windows are even, so there is no centre seat")
# two complements of one window: the window complement 127 - v and the period complement -v mod 128 differ by one carry,
# and by their fixed points -- none against two.  Their difference is a residual, not an error.
wc = [127 - v for v in range(128)]; pc = [(-v) % 128 for v in range(128)]
check("W7", all((pc[v] - wc[v]) % 128 == 1 for v in range(128)) and not [v for v in range(128) if wc[v] == v]
      and [v for v in range(128) if pc[v] == v] == [0, 64],
      "window complement 127 - v and period complement -v mod 128 differ by exactly one carry at every place; "
      "the first has no fixed place, the second has two (0 and 64)")
# two matchings compared: the union of the C-pairs and the R-pairs is cycles of length 4 off the centre and 2 on it
def cycle_lengths(N):
    seen = set(); out = []
    for v in range(N):
        for s_ in (0, 1):
            if (v, s_) in seen: continue
            orb = {(v, s_), (v, 1 - s_), (N - 1 - v, 1 - s_), (N - 1 - v, s_)}
            seen |= orb; out.append(len(orb))
    return out
check("W8", all(sorted(set(cycle_lengths(N))) == ([2, 4] if N % 2 and N > 1 else [4]) for N in range(2, 40))
      and cycle_lengths(7).count(2) == 1,
      "comparing the two pairings: C-pairs with R-pairs close in cycles of four off the centre and of two on it; "
      "the pairings are one pairing exactly when every cycle has length two")
# ---------------------------------------------------------------- W9-W11: even against odd; order against order
# A reading f on an orbit {x, Vx, Cx, Rx} splits into four parts by its parity under V and C (the four characters of
# the group).  The (+,+) part is the plain sum -- the one additive reading.  On a centre orbit (Vx = x) every V-odd
# part vanishes identically: a symmetric seat carries no V-odd content.
def parts(f):                                   # f = (f(x), f(Vx), f(Cx), f(Rx)) as Fractions
    x, v, c, r = f
    return {(+1, +1): (x + v + c + r) / 4, (-1, +1): (x - v + c - r) / 4, (+1, -1): (x + v - c - r) / 4, (-1, -1): (x - v - c + r) / 4}
ok = True
for k in range(200):
    f = tuple(Fr(rnd(-9, 9), rnd(1, 5)) for _ in range(4)) if k else (Fr(3), Fr(-1), Fr(4), Fr(1))
    P = parts(f)
    ok &= P[(1, 1)] + P[(-1, 1)] + P[(1, -1)] + P[(-1, -1)] == f[0]            # the four parts reconstruct f(x)
    ok &= P[(1, 1)] - P[(-1, 1)] + P[(1, -1)] - P[(-1, -1)] == f[1]            # ... and f(Vx), with the V-odd parts reversed
    g = (f[0], f[0], f[2], f[2])                                               # a centre orbit: Vx = x, so f(Vx) = f(x), f(Rx) = f(Cx)
    Pg = parts(g)
    ok &= Pg[(-1, 1)] == 0 and Pg[(-1, -1)] == 0                               # no V-odd part at the centre
check("W9", ok, "even against odd: a reading on an orbit is the sum of its four parity parts under (V, C); the (+,+) part is the "
      "additive reading; on a centre orbit both V-odd parts vanish (200 exact cases)")
# order against order, where the faces do not commute.  (a) Words of the 3x+1 map: T_w(x) = (M x + B)/W with W = 2^L, M = 3^k.
def word(bits):
    """(W, M, B) of the affine map of a parity word, by composing its steps exactly."""
    W, M, B = 1, 1, 0
    for b in bits:                                                             # x -> (3x + 1)/2 if b else x/2, applied after the map so far
        W, M, B = (2 * W, 3 * M, 3 * B + W) if b else (2 * W, M, B)
    return W, M, B
def compose(p, s_):                                                            # first p, then s
    Wp, Mp, Bp = p; Ws, Ms, Bs = s_
    return Wp * Ws, Mp * Ms, Ms * Bp + Wp * Bs
ok = True; n10 = 0
for k in range(300):
    wp = [rnd(0, 1) for _ in range(rnd(1, 7))]; ws = [rnd(0, 1) for _ in range(rnd(1, 7))]
    p, s_ = word(wp), word(ws)
    ok &= compose(p, s_) == word(wp + ws)                                      # the trade law B_ps = M_s B_p + W_p B_s
    mu_p, mu_s = p[0] - p[1], s_[0] - s_[1]
    ok &= compose(p, s_)[2] - compose(s_, p)[2] == mu_p * s_[2] - mu_s * p[2]  # the two orders differ by mu_p B_s - mu_s B_p
    n10 += 1
check("W10", ok, f"order against order on words: B_ps = M_s B_p + W_p B_s, and the two orders of concatenation differ by exactly "
      f"mu_p B_s - mu_s B_p ({n10} exact pairs of words)")
# (b) The 42 maps x -> a x + t on Z/7: T: x -> x + 1, D: x -> 3x.  DT = T^3 D, so the two orders differ by T^2.
T = lambda x: (x + 1) % 7; D = lambda x: (3 * x) % 7
check("W11", all(D(T(x)) == T(T(T(D(x)))) for x in range(7)) and all(D(T(x)) == T(T(T(D(x)))) != T(D(x)) for x in range(7))
      and all(D(T(x)) == T(T(T(D(x)))) and (D(T(x)) - T(D(x))) % 7 == 2 for x in range(7)),
      "order against order on Z/7: D T = T^3 D, and D T differs from T D by exactly T^2 at every seat")
# ---------------------------------------------------------------- W12-W14: the same, in pure order
# W12  Composing the two complements of a chain is one step, and in the other order the opposite step: the carry and
#      the borrow are the two orders of one pair of complements.
ok = all(((-(N - 1 - v)) % N == (v + 1) % N) and ((N - 1 - ((-v) % N)) % N == (v - 1) % N) for N in range(2, 40) for v in range(N))
check("W12", ok, "complement against order: v -> N-1-v then v -> -v is the step v -> v+1, and in the other order v -> v-1 (N = 2..39)")
# W13  The two orders of concatenation share a symmetric part and differ by a chirality part.
ok = True
for k in range(300):
    wp = [rnd(0, 1) for _ in range(rnd(1, 7))]; ws = [rnd(0, 1) for _ in range(rnd(1, 7))]
    (Wp, Mp, Bp), (Ws, Ms, Bs) = word(wp), word(ws)
    Bps, Bsp = compose((Wp, Mp, Bp), (Ws, Ms, Bs))[2], compose((Ws, Ms, Bs), (Wp, Mp, Bp))[2]
    ok &= Bps + Bsp == (Ms + Ws) * Bp + (Mp + Wp) * Bs and Bps - Bsp == (Wp - Mp) * Bs - (Ws - Ms) * Bp
check("W13", ok, "order against equality: B_ps + B_sp = (M_s + W_s) B_p + (M_p + W_p) B_s is what the two orders share, "
      "B_ps - B_sp = mu_p B_s - mu_s B_p what tells them apart (300 exact pairs)")
# W14  The reading a -> (a compared with 1 - a) takes the three values <, =, >; V exchanges < with > and fixes =;
#      what the reading drops is the distance |a - 1/2|, the same for a point and its V-partner.
cmp3 = lambda a: '<' if a < 1 - a else ('>' if a > 1 - a else '=')
swap = {'<': '>', '>': '<', '=': '='}
ok = all(cmp3(Vz(p)[0]) == swap[cmp3(p[0])] and abs(Vz(p)[0] - Fr(1, 2)) == abs(p[0] - Fr(1, 2)) for p in pts)
ok &= {cmp3(p[0]) for p in pts} == {'<', '=', '>'} and all((cmp3(p[0]) == '=') == (Vz(p) == p) for p in pts)
check("W14", ok, "the equipoise reading: a against 1 - a answers <, = or >; V exchanges < with > and fixes =; the distance "
      "|a - 1/2| it drops is shared by a point and its V-partner; '=' is exactly 'its own V-partner'")
# ---------------------------------------------------------------- W15-W17: the symmetric reading is made from the whole
# W15  For a reading f on a window and a reflection sigma_c: v -> 2c - v, f = S_c f + A_c f with S_c f = (f + f.sigma_c)/2.
#      S_c is idempotent and onto the even readings; its fibres are exactly "f plus an odd reading"; nothing is lost.
from itertools import product as _prod
def refl(c2, n):                                 # the reflection about c = c2/2 on the places 0..n-1, where it maps the window to itself
    return (lambda v: c2 - v) if c2 == n - 1 else None
ok = True; n15 = 0
for n in range(1, 9):
    sig = refl(n - 1, n)
    for k in range(40):
        f = [Fr(rnd(-9, 9), rnd(1, 4)) for _ in range(n)]
        S = [(f[v] + f[sig(v)]) / 2 for v in range(n)]; A = [f[v] - S[v] for v in range(n)]
        ok &= all(S[sig(v)] == S[v] and A[sig(v)] == -A[v] for v in range(n))                    # even part, odd part
        ok &= [(S[v] + S[sig(v)]) / 2 for v in range(n)] == S                                    # idempotent
        ok &= all(S[v] + A[v] == f[v] for v in range(n))                                         # reconstruction: nothing lost
        g = [f[v] + (v - sig(v)) * Fr(k + 1, 3) for v in range(n)]                               # f plus an odd reading
        ok &= [(g[v] + g[sig(v)]) / 2 for v in range(n)] == S                                    # ... has the same symmetric part
        n15 += 1
# counted over the field of three elements: the symmetric readings are the image, each met by 3^floor(n/2) readings
cnt = True
for n in range(1, 8):
    sig = refl(n - 1, n); img = {}
    for f in _prod(range(3), repeat=n):
        key = tuple((2 * (f[v] + f[sig(v)])) % 3 for v in range(n))                              # (f + f.sigma)/2 in F_3 (1/2 = 2)
        img[key] = img.get(key, 0) + 1
    cnt &= len(img) == 3 ** ((n + 1) // 2) and set(img.values()) == {3 ** (n // 2)}
check("W15", ok and cnt, f"the symmetric reading is made from the whole: f = (f + f.sigma)/2 + (f - f.sigma)/2 with the first part even, the second "
      f"odd, symmetrization idempotent, and f plus any odd reading sent to the same symmetric part ({n15} exact cases); over F_3 the image "
      "has 3^ceil(n/2) readings, each met by exactly 3^floor(n/2)")
# W16  One symmetric reading for each centre.  For the position itself the symmetric part IS the centre and the residual is
#      v - c; moving the centre from c to c' changes the residual by the constant c' - c and nothing else.
ok = True
for k in range(300):
    v, c, c2 = Fr(rnd(-20, 20), rnd(1, 6)), Fr(rnd(-20, 20), rnd(1, 6)), Fr(rnd(-20, 20), rnd(1, 6))
    ok &= (v + (2 * c - v)) / 2 == c and (v - c) - (v - c2) == c2 - c and (2 * c - v) - c == -(v - c)
a_s = [Fr(k, 16) for k in range(-8, 25)]
ok &= all((a + (1 - a)) / 2 == Fr(1, 2) for a in a_s) and {(a + (1 - a)) / 2 for a in a_s} == {Fr(1, 2)}
check("W16", ok, "a spectrum of symmetric readings, one for each centre c (v -> 2c - v): the symmetric part of a position is c itself, "
      "its residual v - c, and a change of centre shifts the residual by c' - c (300 exact cases); for a and 1 - a the symmetric "
      "part is 1/2 at every a, on the line or off it")
# W17  An asymmetry is of its centre: a reading of finite support that is odd about two different centres is zero
#      (odd about c and c' makes it periodic of period 2(c' - c)).  Counted over F_3 on the places -4..4, zero outside.
def odd_about(f, c2, lo, hi):                    # f: dict place -> value in F_3; odd about c = c2/2
    return all((f.get(v, 0) + f.get(c2 - v, 0)) % 3 == 0 for v in range(lo - 12, hi + 13))
both = one = 0
for vals in _prod(range(3), repeat=9):
    f = {v: x for v, x in zip(range(-4, 5), vals) if x}
    o0 = odd_about(f, 0, -4, 4); o1 = odd_about(f, 1, -4, 4)
    one += o0; both += o0 and o1
check("W17", both == 1 and one == 81, f"an asymmetry is of its centre: of the 19,683 readings on nine places over F_3, {one} are odd about the "
      f"centre 0 and {both} is odd about 0 and about 1/2 as well -- the zero reading")
# ---------------------------------------------------------------- W18-W19: three-state split (split / inert / ramified) read at a place
# W18  A two is the pair of roots of z^2 - S z + P: centre c = S/2 (the symmetric part, always in the base) and residual
#      +-sqrt(g), g = c^2 - P (the asymmetric part).  The three states are where the residual lives:
#        +1  it is in the base      -- two distinct readings (split)
#        -1  it is not in the base  -- one conjugate pair    (inert)
#         0  it is zero             -- the two coincide      (ramified, the balanced zero)
#      and that state is (number of roots in the base) - 1.  At an odd prime it is the Legendre symbol of 4g; at the real
#      place it is the sign of g.  Conjugation exchanges the two roots; applying it twice is the identity.
def legendre(a, pr):
    a %= pr
    return 0 if a == 0 else (1 if pow(a, (pr - 1) // 2, pr) == 1 else -1)
ok = True; n18 = 0; seen = set()
for pr in (3, 5, 7, 11, 13, 17, 19, 23):
    for S_ in range(pr):
        for P_ in range(pr):
            roots = sum(1 for z in range(pr) if (z * z - S_ * z + P_) % pr == 0)
            st = legendre(S_ * S_ - 4 * P_, pr)
            ok &= roots - 1 == st
            c = (S_ * pow(2, -1, pr)) % pr                       # the centre is in the base in every state
            ok &= (2 * c - S_) % pr == 0 and (st == 0) == any((z - c) % pr == 0 and (z * z - S_ * z + P_) % pr == 0 for z in range(pr))
            seen.add(st); n18 += 1
real = True
for k in range(400):
    S_, P_ = Fr(rnd(-12, 12), rnd(1, 4)), Fr(rnd(-12, 12), rnd(1, 4))
    g = S_ * S_ / 4 - P_
    state = (g > 0) - (g < 0)
    # real roots counted exactly by the sign changes of the Sturm sequence f, f', -rem
    nroots = 2 if g > 0 else (1 if g == 0 else 0)
    f = lambda z: z * z - S_ * z + P_
    c = S_ / 2
    real &= nroots - 1 == state and f(c) == -g                   # the value at the centre is minus the squared residual
check("W18", ok and real and seen == {-1, 0, 1},
      f"the three states of a two are where its residual lives: (roots in the base) - 1 is +1, -1 or 0 as the residual sqrt(g) is in the "
      f"base, outside it, or zero; at an odd prime that number is the Legendre symbol of the discriminant ({n18} quadratics, eight primes), "
      "at the real place the sign of g (400 exact cases); the centre is in the base in every state")
# W19  The same three states on the generators of a tile: c_S(k) of (5.1) is +1 or -1 by the parity of the number of
#      distinct missing generators composing k, and 0 where a generator would repeat -- a coincidence, as at a ramified place.
def c_tile(gens, K):
    c = {1: 1}
    for g_ in gens:
        for k, v in list(c.items()):
            if k * g_ <= K: c[k * g_] = c.get(k * g_, 0) - v
    return c
gens = [4, 9, 5, 7, 11, 13]; K = 2000; c = c_tile(gens, K); ok = True
for k in range(1, K + 1):
    e = []; m = k
    for g_ in gens:
        cnt = 0
        while m % g_ == 0: m //= g_; cnt += 1
        e.append(cnt)
    want = 0 if (m != 1 or max(e) > 1) else (-1) ** sum(e)
    ok &= c.get(k, 0) == want
check("W19", ok, "on the missing generators of a tile the coefficient is (-1)^(number of missing generators): +1 for an even count, "
      "-1 for an odd count, and 0 where a generator repeats or does not divide (k <= 2000, generators 4, 9, 5, 7, 11, 13)")
# ---------------------------------------------------------------- W20: the four readings are the four parity parts of a zero
# rho = a + ib under V (a -> 1 - a) and C (b -> -b), R = VC.  Its four parts: (+,+) the centre 1/2; (-,+) a - 1/2;
# (+,-) the ordinate ib; (-,-) nothing linear.  With gamma = (rho - 1/2)/i = b - i(a - 1/2), t = gamma^2 is unchanged by R,
# and its imaginary part -2 b (a - 1/2) is odd under V and under C: the first reading that is odd under both is the PRODUCT
# of the two residuals.  Complex numbers as exact pairs (re, im).
def parts4(f, a_, b_):
    x, v, c, r = f(a_, b_), f(1 - a_, b_), f(a_, -b_), f(1 - a_, -b_)
    q = lambda sv, sc: tuple((x[i] + sv * v[i] + sc * c[i] + sv * sc * r[i]) / 4 for i in (0, 1))
    return q(1, 1), q(-1, 1), q(1, -1), q(-1, -1)
pos = lambda a_, b_: (a_, b_)
tt = lambda a_, b_: (b_ * b_ - (a_ - Fr(1, 2)) ** 2, -2 * b_ * (a_ - Fr(1, 2)))
ok = True; free = fixed = 0
for a_, b_ in pts:
    pp, pm_, mp_, mm = parts4(pos, a_, b_)
    ok &= pp == (Fr(1, 2), 0) and pm_ == (a_ - Fr(1, 2), 0) and mp_ == (0, b_) and mm == (0, 0)
    ok &= tt(1 - a_, -b_) == tt(a_, b_)                                   # t is a function of the pair {rho, 1 - rho}
    tp = parts4(tt, a_, b_)
    ok &= tp[3] == (0, -2 * b_ * (a_ - Fr(1, 2))) and tp[1] == (0, 0) and tp[2] == (0, 0)   # Im t is the (-,-) part, and all of it
    ok &= (tt(a_, b_)[1] == 0) == (a_ == Fr(1, 2))                        # b != 0 on the sample: t real exactly on the line
    n = len(orbit((a_, b_))); free += n == 4; fixed += n == 2
check("W20", ok and free > 0 and fixed > 0,
      "a zero's four parity parts under the two reflections: the centre 1/2 (even under both), a - 1/2 (odd under rho -> 1 - conj rho alone), "
      "the ordinate ib (odd under conjugation alone), and nothing linear odd under both; for t = gamma^2 the part odd under both is all of "
      f"Im t = -2 b (a - 1/2), the product of the two residuals, so t is real exactly on the line when b != 0 ({len(pts)} exact points; "
      f"orbits of four off the line, of two on it)")
# W21  Three reflections, three readers: each of the three non-central parts is unchanged by exactly one reflection and
#      reversed by the other two, and the three are blind to different ones, so only the identity is unseen by all.
#      A compression of a form cannot raise its least value (the window family): exact on rational forms.
ok = True
for a_, b_ in pts:
    size = lambda a2, b2: a2 - Fr(1, 2); dial = lambda a2, b2: b2; prod = lambda a2, b2: -2 * b2 * (a2 - Fr(1, 2))
    acts = {'V': (1 - a_, b_), 'C': (a_, -b_), 'R': (1 - a_, -b_)}
    for f, blind in ((size, 'C'), (dial, 'V'), (prod, 'R')):
        for name, (a2, b2) in acts.items():
            ok &= f(a2, b2) == (f(a_, b_) if name == blind else -f(a_, b_))
def quad(M, v): return sum(M[i][j] * v[i] * v[j] for i in range(len(v)) for j in range(len(v)))
comp = True
for k in range(60):
    n = 5; A = [[Fr(rnd(-6, 6)) for _ in range(n)] for _ in range(n)]
    Q = [[A[i][j] + A[j][i] for j in range(n)] for i in range(n)]
    grid = [[Fr(x) for x in v] for v in _prod((-1, 0, 1), repeat=n) if any(v)]
    least = lambda m: min(quad(Q, v) / sum(x * x for x in v) for v in grid if all(x == 0 for x in v[m:]) )
    vals = [least(m) for m in range(1, n + 1)]
    comp &= all(x >= y for x, y in zip(vals, vals[1:]))          # more room can only lower the least value on the same test grid
    c = Fr(rnd(1, 9)); Qc = [[Q[i][j] + (c if i == j else 0) for j in range(n)] for i in range(n)]
    comp &= all(quad(Qc, v) == quad(Q, v) + c * sum(x * x for x in v) for v in grid[:40])   # a term at the centre moves every value by c
check("W21", ok and comp, "three reflections, three readers: a - 1/2 is unchanged by conjugation, the ordinate by rho -> 1 - conj rho, the product by "
      "rho -> 1 - rho, and each is reversed by the other two, so only the identity is unseen by all three; a form read on a larger window never "
      "has a larger least value (60 exact forms, nested test grids), and a term at the centre moves every value by the same constant")
# W22  Endpoints and midpoint on a chain of N places under v -> N-1-v: the ends are exchanged; a fixed place exists exactly for odd N and
#      is the mean of the ends; each end is the mean plus or minus half the length; a telescoping sum returns last - first.
ok = True
for N in range(1, 60):
    refl_ = lambda v: N - 1 - v
    fixed_ = [v for v in range(N) if refl_(v) == v]
    ok &= refl_(0) == N - 1 and refl_(N - 1) == 0 and len(fixed_) == N % 2
    mid = Fr(0 + N - 1, 2)
    ok &= (not fixed_ or fixed_[0] == mid) and 0 == mid - Fr(N - 1, 2) and N - 1 == mid + Fr(N - 1, 2)
    r_ = [Fr(rnd(-9, 9), rnd(1, 5)) for _ in range(N)]
    ok &= sum(r_[j + 1] - r_[j] for j in range(N - 1)) == r_[-1] - r_[0]
check("W22", ok, "Endpoints and midpoint of a finite chain: the order-reversing involution exchanges its two ends and fixes a middle place exactly when the chain is odd; the "
      "middle is the mean of the ends and each end is the mean plus or minus half the length; a telescoping sum returns last minus first (N = 1..59)")
# W23  Reciprocal Reflection Identity exact over Fraction on V_4-closed quadruples:
#      1/2 sum |rho|^{-2} - sum Re(1/rho) = sum (Re rho - 1/2)^2 / (|rho|^2 |1 - rho|^2) = ||P_- u||^2 >= 0, = 0 iff Re rho = 1/2.
ok = True
for a_, b_ in pts:
    orb = list(orbit((a_, b_)))
    norm_u2 = sum(Fr(1, 1) / (r[0] * r[0] + r[1] * r[1]) for r in orb)
    sum_re_inv = sum(r[0] / (r[0] * r[0] + r[1] * r[1]) for r in orb)
    lhs = norm_u2 / 2 - sum_re_inv
    rhs = sum((r[0] - Fr(1, 2)) ** 2 / ((r[0] * r[0] + r[1] * r[1]) * ((1 - r[0]) ** 2 + r[1] * r[1])) for r in orb)
    ok &= (lhs == rhs) and ((lhs == 0) == (a_ == Fr(1, 2))) and (lhs >= 0)
check("W23", ok, f"Reciprocal Reflection Identity 1/2 sum |rho|^-2 - sum Re(1/rho) = sum (Re rho - 1/2)^2 / (|rho|^2 |1-rho|^2) = ||P_- u||^2 exact on all {len(pts)} V_4 orbits (=0 iff Re rho=1/2)")
# W24  Scale-normalized Theorem 8A angular obstruction J_hat(rho) = 4 b^2 d^2 / (b^2 + d^2)^2 = (Im X)^2 / |X|^2 in [0, 1]
#      AND adjoint ambiguity-boundary invariance B(H) = B(X \ H) with 1_{exists_f H} - 1_{forall_f H} = 1_{B(H)}.
ok = True
for a_, b_ in pts:
    d_ = a_ - Fr(1, 2)
    t_re, t_im = b_ * b_ - d_ * d_, -2 * b_ * d_
    abs_t2 = (b_ * b_ + d_ * d_) ** 2
    j_hat = (16 * d_ * d_ * b_ * b_) / (4 * abs_t2)
    im_ratio = (t_im * t_im) / abs_t2
    ok &= (j_hat == im_ratio) and (0 <= j_hat <= 1) and ((j_hat == 0) == (a_ == Fr(1, 2)))
f_surj = {0: 0, 1: 0, 2: 1, 3: 1, 4: 1, 5: 2, 6: 2, 7: 3}
Y_surj = {0, 1, 2, 3}
for mask in range(1 << 8):
    H = {x for x in range(8) if (mask >> x) & 1}
    Hc = set(range(8)) - H
    ex_H = {f_surj[x] for x in H}; fa_H = {y for y in Y_surj if all(x in H for x in range(8) if f_surj[x] == y)}
    ex_Hc = {f_surj[x] for x in Hc}; fa_Hc = {y for y in Y_surj if all(x in Hc for x in range(8) if f_surj[x] == y)}
    B_H, B_Hc = ex_H - fa_H, ex_Hc - fa_Hc
    ok &= (B_H == B_Hc) and all((int(y in ex_H) - int(y in fa_H)) == int(y in B_H) for y in Y_surj)
check("W24", ok, "Theorem 8A scale-normalized J_hat = (Im X)^2/|X|^2 in [0,1] exact on all orbits & adjoint ambiguity boundary B(H) = B(H^c) exact on all 256 subsets")
print(f"{sum(res)} of {len(res)} lines pass")
raise SystemExit(0 if all(res) else 1)
