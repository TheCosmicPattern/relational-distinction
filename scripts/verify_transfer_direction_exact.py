#!/usr/bin/env python3
"""Exact checks of the direction of section 5's transfer block.

They cover what verify_obstruction_transfer_exact.py left unexercised:
  D1  Theorem T   a transport that is not the identity: v with v^T B v >= 0 and
                  v^T A v < 0, whose transported T_k v is the witness on B
  D2  Theorem C   the real negative-atom case (n_0 = 1, alpha = 0), with SIGNED
                  inner atoms, so V_r is a total variation
  D3  Remark      an average of congruences can gain negative directions, and can lose them

Rational arithmetic only; model instances, not proofs.  Each group has a failing twin.
"""
from fractions import Fraction as Fr
import os
import sys

if not __debug__:
    raise SystemExit("verify_transfer_direction_exact.py: refusing to run under python -O")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_obstruction_transfer_exact import (  # noqa: E402
    hankel, ident, inertia, polymul, quad, transfer)

FAILS, LINES = [], 0


def check(name, ok, detail=""):
    global LINES
    LINES += 1
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


def d1():
    n = 3
    B = [[Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(-1), Fr(0)], [Fr(0), Fr(0), Fr(1)]]
    swap = [[Fr(0), Fr(1), Fr(0)], [Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(0), Fr(1)]]
    A = transfer(B, [ident(n), swap], [Fr(1), Fr(3)])
    v = [Fr(1), Fr(0), Fr(0)]
    moved = [sum(swap[i][j] * v[j] for j in range(n)) for i in range(n)]
    qa, qb = quad(v, A), quad(v, B)
    check("D1 v is no witness on B, is one on A, and the transported T_2 v is one on B",
          qb >= 0 and qa < 0 and quad(moved, B) < 0, f"v^T B v = {qb}, v^T A v = {qa}")
    check("D1 twin: without the transporting term, v is no witness on A",
          quad(v, transfer(B, [ident(n)], [Fr(1)])) >= 0)


def d2():
    z0, c0 = Fr(-2, 3), Fr(-1)
    outer = [(Fr(3, 4), Fr(1))]
    inner = [(Fr(1, 4), Fr(2)), (Fr(-1, 5), Fr(-3)), (Fr(1, 8), Fr(1, 2))]   # signed; |z| < r
    r = Fr(1, 3)

    def mom(m):
        return c0 * z0 ** m + sum(w * x ** m for x, w in outer + inner)

    E = [-outer[0][0], Fr(1)]
    Ez0 = z0 - outer[0][0]
    Emax = r + outer[0][0]
    Vr = sum(abs(w) for _, w in inner)
    kappa2 = (Emax / abs(Ez0)) ** 2
    ratio = (r / abs(z0)) ** 2
    M = 0
    while Vr * kappa2 * ratio ** M >= abs(c0):
        M += 1
    beta = 1 / (z0 ** M * Ez0)
    P = [beta * x for x in polymul([Fr(0)] * M + [Fr(1)], E)]
    val = quad(P, hankel(mom, len(P)))
    tail = val + abs(c0)
    check(f"D2 real negative atom, M = {M}: value = -|c0| + tail with |tail| <= V_r kappa^2 (r/|z0|)^(2M) < |c0|",
          abs(tail) <= Vr * kappa2 * ratio ** M < abs(c0) and val < 0, f"value = {val}")
    check(f"D2 the bound is not yet below |c0| at M - 1 = {M - 1}",
          M == 0 or Vr * kappa2 * ratio ** (M - 1) >= abs(c0))

    def mom_pos(m):
        return -c0 * z0 ** m + sum(w * x ** m for x, w in outer) + Fr(1, 2) * Fr(1, 8) ** m

    check("D2 twin: the same atom with positive weight, positive inner atoms: no witness",
          all(inertia(hankel(mom_pos, k))[2] == 0 for k in range(1, 4)))


def d3():
    B = [[Fr(1), Fr(0)], [Fr(0), Fr(-1)]]
    E21 = [[Fr(0), Fr(0)], [Fr(1), Fr(0)]]
    E22 = [[Fr(0), Fr(0)], [Fr(0), Fr(1)]]
    E11 = [[Fr(1), Fr(0)], [Fr(0), Fr(0)]]
    check("D3 the average can gain negative directions: n_-(B) = 1, n_-(A) = 2",
          inertia(B)[2] == 1 and inertia(transfer(B, [E21, E22], [Fr(1), Fr(1)]))[2] == 2)
    check("D3 and can lose them: n_-(B) = 1, A positive semidefinite",
          inertia(transfer(B, [E11], [Fr(1)]))[2] == 0)
    check("D3 twin: a positive semidefinite B never yields a negative direction",
          inertia(transfer(ident(2), [E21, E22, E11], [Fr(1), Fr(2), Fr(3)]))[2] == 0)


if __name__ == "__main__":
    d1()
    d2()
    d3()
    print(f"\n{LINES - len(FAILS)}/{LINES} exact checks passed")
    if FAILS:
        print("FAILED: " + ", ".join(FAILS))
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")
