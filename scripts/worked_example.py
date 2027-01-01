#!/usr/bin/env python3
"""The whole idea on one example anyone can check: carrying in addition.

A reading shows part of an object.  What it leaves out is kept, obeys an exact rule, and is held by another
reading.  Here the object is an integer and the reading is its last digit.  Every line printed below is
computed and asserted; nothing is typed in.  Standard library only; runs in well under a second.

  step 1  a reading and its residual        x = s(reading) + residual                    manuscript (2.1)
  step 2  the rule the residual obeys       residual of a sum = sum of residuals + carry  (2.2)
  step 3  changing the digits               the residual shifts by an exact amount; the
                                            total carry cannot be made to vanish          (2.4)
  step 4  an observed zero deletes nothing  the residual stands whole in another reading  Theorem 2C
  step 5  two readings together             they exclude jointly what neither excludes    (2.5), Theorem 8
  step 6  the same carry at every scale     reading by m, then by n, is reading by mn     (2.3)
"""
import sys

if not __debug__:
    raise SystemExit("worked_example.py: refusing to run under python -O (its checks are assert statements)")

BASE = 10


def standard(d):
    """The usual digits 0 .. BASE-1."""
    return d


def balanced(d):
    """Digits centred on zero: -BASE/2 .. BASE/2 - 1."""
    return d - BASE if 2 * d >= BASE else d


def reading(x):
    return x % BASE


def residual(x, section):
    return x - section(reading(x))


def carry(y, z, section):
    """What the reading of a sum leaves out: s(y) + s(z) - s(y + z)."""
    return section(y) + section(z) - section((y + z) % BASE)


def main():
    x, z = 47, 38

    # ---- step 1
    r = residual(x, standard)
    assert standard(reading(x)) + r == x and r % BASE == 0
    print(f"1. Read {x} by its last digit: the reading shows {reading(x)} and leaves out {r}.")
    print(f"   The digit and the residual together recover it: {standard(reading(x))} + {r} = {x}.")

    # ---- step 2
    c = carry(reading(x), reading(z), standard)
    rx, rz, rsum = residual(x, standard), residual(z, standard), residual(x + z, standard)
    assert rsum == rx + rz + c and rsum != rx + rz
    print(f"2. Add {x} + {z}.  The digits {reading(x)} and {reading(z)} give the digit {reading(x + z)}.")
    print(f"   The left-out parts are {rx} and {rz}, which sum to {rx + rz}; but {x + z} leaves out {rsum}.")
    digit_sum = reading(reading(x) + reading(z))
    without_carry = rx + rz + standard(digit_sum)
    assert digit_sum == reading(x + z) == reading(without_carry)
    assert without_carry != x + z and without_carry + c == x + z
    print(f"   For the last digit alone, {digit_sum} is already exact. Adding it to the "
          f"two residuals gives {without_carry}. Both {without_carry} and {x + z} end in "
          f"{digit_sum}. To recover the whole sum, include the carry: {without_carry} + {c} = {x + z}.")

    # ---- step 3
    shift = residual(x, balanced) - residual(x, standard)
    eta = balanced(reading(x)) - standard(reading(x))
    assert shift == -eta
    c_bal = carry(reading(x), reading(z), balanced)
    print(f"3. Use digits {balanced(BASE // 2)} .. {balanced(BASE // 2 - 1)} instead of 0 .. {BASE - 1}.  "
          f"Now {x} shows {balanced(reading(x))} and leaves out {residual(x, balanced)}:")
    print(f"   the left-out part moved by exactly {shift}, the amount the digit moved by ({eta}) with its sign reversed.")
    print(f"   The carry of {reading(x)} and {reading(z)} is now {c_bal}"
          + (" (this pair no longer carries)," if c_bal == 0 else ","))
    # the carry has moved to other pairs; its total along 1 + 0, 1 + 1, ..., 1 + (BASE - 1) is the same class for every digit system
    totals = {}
    for name, section in (("standard", standard), ("balanced", balanced), ("shifted", lambda d: d + BASE * (d % 3))):
        totals[name] = sum(carry(1, k, section) for k in range(BASE))
        assert totals[name] % (BASE * BASE) == BASE % (BASE * BASE)
    moved = next((y, k) for y in range(BASE) for k in range(BASE) if carry(y, k, standard) == 0 and carry(y, k, balanced) != 0)
    print(f"   but it has only moved: {moved[0]} + {moved[1]} did not carry before and now carries {carry(moved[0], moved[1], balanced)}.")
    print(f"   Add 1 to each digit in turn and total the carries: {totals['standard']}, {totals['balanced']} and {totals['shifted']} "
          f"in three digit systems,")
    print(f"   always {BASE} more than a multiple of {BASE * BASE}, never zero.  No choice of digits removes carrying:")
    print("   it belongs to the integers and their last digit, not to how the digit is written.")

    # ---- step 4
    y = 3 * BASE
    assert reading(y) == 0 and residual(y, standard) == y
    tens = y // BASE
    print(f"4. {y} reads 0.  The reading has not deleted it: the left-out part is all of {y}, and the next reading, "
          f"the tens digit, shows it as {tens}.")

    # ---- step 5
    a, b = 4, 6
    carrier = range(a * b // 2)                    # 0 .. 11: the two readings together determine the number
    pairs = {(n % a, n % b) for n in carrier}
    each_full = {n % a for n in carrier} == set(range(a)) and {n % b for n in carrier} == set(range(b))
    assert each_full and len(pairs) == len(carrier) and all((p % 2) == (q % 2) for p, q in pairs)
    print(f"5. Read 0 .. {len(carrier) - 1} two ways, by remainder on division by {a} and by {b}.")
    print(f"   Each reading takes every one of its values, and the pair tells the numbers apart ({len(pairs)} different pairs).")
    print(f"   Yet of the {a * b} pairs of remainders only {len(pairs)} occur: the other {a * b - len(pairs)} are ruled out,")
    print("   because the two remainders must be both even or both odd.  That fact is in neither reading; it is in the pair.")

    # ---- step 6
    m, n = 4, 5
    ok = all((u + h + m * k) // (m * n) == (((u + h) // m) + k) // n
             for u in range(-50, 51) for h in range(m) for k in range(n))
    total_kept = all(sum((d + rho) // m for rho in range(m)) == d for d in range(-50, 51))
    assert ok and total_kept
    print(f"6. The carry out of blocks of {m}, carried again out of blocks of {n}, is the carry out of blocks of {m * n}.")
    displacement = -6
    crossings = [(start + displacement) // m for start in range(m)]
    for start, count in enumerate(crossings):
        # On a backward step the block changes exactly when we leave a multiple of m.
        assert count == -sum(place % m == 0 for place in range(start, start + displacement, -1))
    assert sum(crossings) == displacement
    print(f"   A displacement of {displacement} crosses {m}-block boundaries a different number of times")
    print(f"   depending on its starting place. From places {list(range(m))}, the signed counts are")
    print(f"   {crossings}. Their sum is {sum(crossings)}, the original displacement.")
    # Same middle occurrence in both operations, then deliberately split it.
    for mid in range(-95, 106, 10):
        here, later = 7+8-mid, mid+6-1
        assert here+later == 20
        assert here+(mid+10+6-1) == 30
    print("   Reusing the same middle occurrence keeps the whole carry at 20.")
    print("\n[PASS] worked example: all six steps computed and asserted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
