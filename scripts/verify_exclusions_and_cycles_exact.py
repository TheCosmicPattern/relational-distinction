#!/usr/bin/env python3
"""Exact checks for Theorem 8 (section 6B) and the cycle reduction of section 6A.

Theorem 8: the two exclusions of a reading are independent.
  X1  indistinguishability without incompatibility   (K = F2^2, one reader)
  X2  incompatibility without indistinguishability   (K = diagonal of F2^2, two readers)
  X3  incompatibility invisible to every proper sub-family: K = {x in F2^n : sum x = 0},
      readers the n coordinates; every n-1 of them attain all of F2^(n-1), all n attain half
  X3b base-b zero-sum hyperplane (b = 2..5, n = 3..4): every n-1 attain b^(n-1), all n attain 1/b of b^n
  X4  a reading is a bijection of K onto the product exactly when both exclusions are empty
Section 6A, the arithmetic alignment field:
  C1  for a contracting word w (2^L > 3^k) with k >= 1 odd steps and odd q, a positive integer
      cycle running w exists iff the check H_w = q C_w mod mu vanishes; then its start is q C_w / mu
      (k = 0, the all-even word, has only the fixed point 0)
  C2  the vanishing of H_w is the same for every rotation of w (one test per necklace)
Every group has a failing twin.  Standard library only.
"""
from itertools import product
import sys

if not __debug__:
    raise SystemExit("verify_exclusions_and_cycles_exact.py: refusing to run under python -O")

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
    for n in range(3, 8):
        K = [x for x in product(F2, repeat=n) if sum(x) % 2 == 0]
        readers = [lambda x, i=i: x[i] for i in range(n)]
        _, inc_all = exclusions(K, readers)
        sub_ok = all(not exclusions(K, readers[:i] + readers[i + 1:])[1] for i in range(n))
        ok3 &= inc_all and sub_ok and len({tuple(x) for x in K}) == 2 ** (n - 1)
    check("X3 even-weight words, n = 3..7: every n-1 coordinates attain everything; all n do not", ok3)
    ok3b = True
    for b in (2, 3, 4, 5):
        B = tuple(range(b))
        for n in (3, 4):
            Kb = [x for x in product(B, repeat=n) if sum(x) % b == 0]
            rb = [lambda x, i=i: x[i] for i in range(n)]
            _, inc_b = exclusions(Kb, rb)
            sub_b = all(not exclusions(Kb, rb[:i] + rb[i + 1:])[1] for i in range(n))
            ok3b &= inc_b and sub_b and len(Kb) == b ** (n - 1)
    check("X3b base-b zero-sum hyperplane (b=2..5, n=3..4): every n-1 attain b^(n-1), all n attain 1/b of b^n", ok3b)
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


def run_word(x, q, w):
    for b in w:
        if x % 2 != b:
            return None
        x = (3 * x + q) // 2 if b else x // 2
    return x


def offset(w):
    C, k = 0, sum(w)
    o = 0
    for j, b in enumerate(w):
        if b:
            C += (1 << j) * 3 ** (k - 1 - o)
            o += 1
    return C


def c_checks():
    bad1 = bad2 = cycles = tested = 0
    for L in range(1, 15):
        W = 1 << L
        for w in product((0, 1), repeat=L):
            k = sum(w)
            mu = W - 3 ** k
            if mu <= 0 or k == 0:      # k = 0 (all even): the only fixed point is 0, not positive
                continue
            for q in (1, 5, 7):
                C = q * offset(w)
                H = C % mu
                tested += 1
                if H == 0:
                    a = C // mu
                    if not (a > 0 and run_word(a, q, w) == a):
                        bad1 += 1
                    cycles += 1
                else:
                    # no positive start of the cylinder returns to itself: the fixed point is not an integer
                    u = (C * pow(mu % W, -1, W)) % W
                    if run_word(u, q, w) == u and u > 0:
                        bad1 += 1
                rot = w[1:] + w[:1]
                if (q * offset(rot) % mu == 0) != (H == 0):
                    bad2 += 1
    check(f"C1 positive cycle running w exists iff H_w = 0 (contracting words with an odd step, L <= 14, q = 1, 5, 7; {cycles} cycles)",
          bad1 == 0, f"{tested} (word, q) pairs")
    check("C2 H_w = 0 is invariant under rotation of w", bad2 == 0)
    # twin: with the check taken mod W instead of mu the equivalence fails
    w, q = (1, 0), 1
    check("C1 twin: the check modulo W in place of mu misses the cycle 1 -> 2 -> 1",
          offset(w) % (1 << len(w)) != 0 and offset(w) % ((1 << 2) - 3) == 0)


if __name__ == "__main__":
    x_checks()
    c_checks()
    print(f"\n{LINES - len(FAILS)}/{LINES} exact checks passed")
    if FAILS:
        print("FAILED: " + ", ".join(FAILS))
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")
