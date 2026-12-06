#!/usr/bin/env python3
"""Exact finite rational checks for Theorem 2A(4) (2.7d) & Theorem D3-T(6):
sharp joint Hilbert displacement, finite Gram/Schur increments, nested
Pythagorean conservation, and non-closed-range infeasibility; not an analytic proof.
"""
from fractions import Fraction as F
import sys

if not __debug__:
    sys.exit('Refusing to run with -O (assertions disabled)')


def dot(x, y):
    return sum((F(a) * F(b) for a, b in zip(x, y)), F(0))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def scale(a, x):
    return tuple(a * b for b in x)


def tail(x, n):
    return tuple(F(0) if j < n else F(a) for j, a in enumerate(x))


def check(name, predicate):
    assert predicate, name
    print('PASS', name)


def main():
    h1, h2 = (1, 1, 0), (1, 1, 1)
    f = (1, 0, -1)
    b = dot(f, h1), dot(f, h2)
    u1, u2 = tail(h1, 1), tail(h2, 1)
    a, g, d = dot(u1, u1), dot(u1, u2), dot(u2, u2)
    det = a * d - g * g
    alpha = ((d * b[0] - g * b[1]) / det, (a * b[1] - g * b[0]) / det)
    e = add(scale(alpha[0], u1), scale(alpha[1], u2))
    # Independent primal solution: e[0]=0, e[1]=1, e[1]+e[2]=0.
    primal = (0, 1, -1)
    cost = dot(primal, primal)
    check('joint Gram equals independently solved primal',
          e == primal and dot(b, alpha) == cost == 2)
    singleton = max(b[0] ** 2 / a, b[1] ** 2 / d)
    diagonal = b[0] ** 2 / a + b[1] ** 2 / d
    check('joint strictness and diagonal-discard twin', singleton == diagonal == 1 < cost)
    gain = (b[1] - g * b[0] / a) ** 2 / (d - g * g / a)
    check('Schur increment; dropping cross-term fails', gain == cost - b[0] ** 2 / a == 1
          and b[1] ** 2 / d != gain)
    h3 = add(h1, h2)
    u3 = tail(h3, 1)
    c = (-1, -1, 1)
    null = add(add(scale(c[0], u1), scale(c[1], u2)), scale(c[2], u3))
    consistent = b + (dot(f, h3),)
    inconsistent = b + (dot(f, h3) + 1,)
    check('redundancy and inconsistent-charge twin', dot(null, null) == 0
          and dot(c, consistent) == 0 and dot(c, inconsistent) != 0)
    # At scope zero, e0 lies in span(h1,h2); independent primal minimization
    # gives equal first two coordinates with sum 1, and third coordinate -1.
    e0 = (F(1, 2), F(1, 2), -1)
    # Failing twin: replacing the exact orthogonal increment ||e - e0||^2 = 1/2
    # by the naive non-orthogonal unit tail step (1) mispredicts cost = 2 != 3/2 + 1.
    check('nested Pythagorean conservation; norm-addition twin',
          dot(sub(e, e0), e0) == 0
          and cost - dot(e0, e0) == dot(sub(e, e0), sub(e, e0)) == F(1, 2)
          and cost != dot(e0, e0) + 1)
    check('finite infeasibility: nonzero charge on zero tail',
          dot(tail(h1, 2), tail(h1, 2)) == 0 and b[0] == 1)
    # Non-closed-range model on ell^2: diagonal operator D(z)_n = z_n / n and
    # functional f_n = 1/n. On z = (1, 2, ..., k), D(z) = (1, 1, ..., 1) so
    # <f, z> = k and ||D(z)||^2 = k, forcing the finite Rayleigh ratio k^2 / k = k -> inf.
    for k in (1, 2, 8, 32, 128):
        z = tuple(range(1, k + 1))
        diag_z = tuple(F(t, n) for n, t in enumerate(z, 1))
        charge = sum((F(t, n) for n, t in enumerate(z, 1)), F(0))
        ratio = charge ** 2 / dot(diag_z, diag_z)
        check(f'nonclosed-range edge: finite ratio {k}', ratio == k)
    print('11/11 exact checks passed')


if __name__ == '__main__':
    main()
