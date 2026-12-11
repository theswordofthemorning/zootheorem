# conteo_mapas.py
#
# Exact counts a_{q,r}(n) of balanced merging classes for the maps
#     T(x) = x/2 (x even),  (q*x + r)/2 (x odd),   q, r odd,
# extending papers/02 of zootheorem. a_{q,r}(n) is the number of residues
# x0 mod 2^n such that, for some t <= n, T^t(x0) = T^t(x0+1) and both
# trajectories have used the odd branch equally often up to time t.
# No convergence of trajectories is assumed: the event is decided by the
# parity vector of length n of x0 (Terras), for every odd q and r.
#
# Method (exact, no sampling).  Write s_x, s_y for the odd counts of the
# pair (x, y) = (x_t, y_t), k = s_x - s_y and
#     E = q^k y - x        (k >= 0),
#     E = y - q^|k| x      (k <  0).
# E is an integer independent of x0 given the parity history, and
# y = x + E (mod 2).  So the parity bit b of x_t is a fresh bit and the
# pair (k, E) evolves deterministically from (0, 1) with absorption at
# (0, 0), which is exactly balanced merging.  With N_t the number of
# length-t bit strings absorbed first at step t,
#     a(n) = sum_{t <= n} N_t 2^(n-t).
# N_t is computed by meeting in the middle: forward states at depth m,
# backward first-passage counts to (0, 0) at depth j, N_{m+j} =
# sum_S F_m(S) B_j(S).  Small n are checked against direct simulation.
#
# Usage: python3 conteo_mapas.py [M_FORWARD] [J_BACKWARD]
# Standard library only.

import functools
import sys

print = functools.partial(print, flush=True)
from collections import defaultdict


def step(k, E, b, q, r):
    """One forward step of the pair chain given the parity b of x."""
    c = b ^ (E & 1)
    if b == 0 and c == 0:
        return k, E // 2
    if k >= 0:
        if b == 1 and c == 1:
            return k, (q * E + r * (q ** k - 1)) // 2
        if b == 1 and c == 0:
            return k + 1, (q * E - r) // 2
        if k >= 1:
            return k - 1, (E + q ** (k - 1) * r) // 2
        return -1, (q * E + r) // 2
    j = -k
    if b == 1 and c == 1:
        return k, (q * E + r * (1 - q ** j)) // 2
    if b == 1 and c == 0:
        return k + 1, (E - q ** (j - 1) * r) // 2
    return k - 1, (q * E + r) // 2


def predecessors(k1, E1, q, r):
    """All (k, E) with a bit b such that step(k, E, b) = (k1, E1),
    excluding the absorbed state (0, 0)."""
    out = []
    # both even
    out.append((k1, 2 * E1))
    # both odd: E even
    if k1 >= 0:
        num = 2 * E1 - r * (q ** k1 - 1)
    else:
        num = 2 * E1 - r * (1 - q ** (-k1))
    if num % q == 0 and (num // q) % 2 == 0:
        out.append((k1, num // q))
    # x odd, y even: from k = k1 - 1, E odd
    k = k1 - 1
    if k >= 0:
        num = 2 * E1 + r
        if num % q == 0 and (num // q) % 2 == 1:
            out.append((k, num // q))
    else:
        E = 2 * E1 + q ** (-k - 1) * r
        if E % 2 == 1:
            out.append((k, E))
    # x even, y odd: from k = k1 + 1, E odd
    k = k1 + 1
    if k >= 1:
        E = 2 * E1 - q ** (k - 1) * r
        if E % 2 == 1:
            out.append((k, E))
    else:
        num = 2 * E1 - r
        if num % q == 0 and (num // q) % 2 == 1:
            out.append((k, num // q))
    return [s for s in out if s != (0, 0)]


def first_passage(q, r, m, J):
    """N_t for t = 1 .. m + J."""
    N = [0] * (m + J + 1)
    F = {(0, 1): 1}
    for t in range(1, m + 1):
        G = defaultdict(int)
        for (k, E), w in F.items():
            for b in (0, 1):
                s = step(k, E, b, q, r)
                if s == (0, 0):
                    N[t] += w
                else:
                    G[s] += w
        F = G
    B = {(1, -r): 1, (-1, r): 1}
    for j in range(1, J + 1):
        if len(B) < len(F):
            N[m + j] = sum(w * F.get(s, 0) for s, w in B.items())
        else:
            N[m + j] = sum(w * B.get(s, 0) for s, w in F.items())
        if j == J:
            break
        C = defaultdict(int)
        for (k, E), w in B.items():
            for s in predecessors(k, E, q, r):
                C[s] += w
        B = C
    return N


def counts(N):
    a, out = 0, []
    for t in range(1, len(N)):
        a = 2 * a + N[t]
        out.append(a)
    return out


def a_direct(n, q, r):
    count = 0
    for x0 in range(2 ** n):
        x, y, sx, sy = x0, x0 + 1, 0, 0
        for _ in range(n):
            sx += x & 1
            sy += y & 1
            x = (q * x + r) // 2 if x & 1 else x // 2
            y = (q * y + r) // 2 if y & 1 else y // 2
            if x == y:
                count += sx == sy
                break
    return count


def self_test():
    # the step and predecessor maps are inverse to each other
    for q, r in ((3, 1), (5, 1), (7, -3), (9, 5)):
        for k in range(-4, 5):
            for E in range(-40, 41):
                for b in (0, 1):
                    k1, E1 = step(k, E, b, q, r)
                    if (k, E) != (0, 0) and (k, E) not in predecessors(k1, E1, q, r):
                        raise SystemExit("predecessor missing %r" % ((q, r, k, E, b),))
    # chain counts agree with direct simulation and with each split m + J
    for q, r in ((3, 1), (5, 1), (7, 1), (3, -1), (3, 3), (5, 5), (5, 3), (9, 1)):
        ref = [a_direct(n, q, r) for n in range(1, 14)]
        for m in (0, 3, 7, 13):
            got = counts(first_passage(q, r, m, 13 - m))
            if got != ref:
                raise SystemExit("MISMATCH q=%d r=%d m=%d" % (q, r, m))
    print("self-test: inverse maps consistent; chain = direct for n <= 13 "
          "on 8 maps and 4 splits")


# The 29 terms of OEIS A398794 (q = 5) and A398795 (q = 7) as published on
# 10 December 2026: a(1)-a(22) from zootheorem papers/02, a(23)-a(29)
# computed independently by Sean A. Irvine (August 2026).
OEIS_TERMS = {
    5: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 11, 28, 70, 161, 370, 835, 1840,
        4021, 8621, 18401, 38859, 81609, 170522, 354345, 734214, 1514485,
        3116549],
    7: [0, 0, 0, 1, 2, 5, 11, 23, 48, 99, 203, 413, 838, 1694, 3419, 6881,
        13843, 27811, 55818, 111980, 224511, 449933, 901415, 1805400, 3615145,
        7237666, 14487753, 28996767, 58029789],
}


def d_index(q, r):
    """Largest divisor of r coprime to q (the obstruction index for l = 2)."""
    from math import gcd
    d, g = abs(r), gcd(abs(r), q)
    while g > 1:
        d //= g
        g = gcd(d, q)
    return d


def mersenne_check(jmax):
    """For q = 2^j - 1 and r = 1, x0 = 2^j and x0 + 1 merge at time j + 1,
    each with one odd step, at 2^(j-1); and no class merges earlier."""
    for j in range(2, jmax + 1):
        q = 2 ** j - 1
        x, y, sx, sy = 2 ** j, 2 ** j + 1, 0, 0
        for t in range(j + 1):
            sx += x & 1
            sy += y & 1
            x = (q * x + 1) // 2 if x & 1 else x // 2
            y = (q * y + 1) // 2 if y & 1 else y // 2
            if x == y:
                break
        ok = (x == y == 2 ** (j - 1) and t == j and sx == sy == 1)
        a = counts(first_passage(q, 1, j + 1, 0))
        if not ok or a[j - 1] != 0 or a[j] < 1:
            raise SystemExit("Mersenne check fails at j=%d" % j)
    print("Mersenne family: for q = 2^j - 1, j = 2..%d, the pair (2^j, 2^j+1)"
          " merges at time j+1 with one odd step each, and a(j) = 0." % jmax)


def bound_check(qmax):
    """Theorem A(b) for r = 1: a merge at time t needs 2^(t-1) >= q + 1.
    Print a(bound) for odd q <= qmax, bound = 1 + ceil(log2(q + 1))."""
    out = []
    for q in range(3, qmax + 1, 2):
        b = (q + 1 - 1).bit_length() + 1      # 1 + ceil(log2(q + 1))
        a = counts(first_passage(q, 1, b, 0))
        if any(a[:b - 1]):
            raise SystemExit("bound of Theorem A(b) violated for q=%d" % q)
        out.append("%d:%d" % (q, a[b - 1]))
    print("Theorem A(b), r=1: a(n)=0 below the bound for odd q=3..%d; "
          "q:a(bound) = %s" % (qmax, " ".join(out)))


if __name__ == "__main__":
    self_test()
    mersenne_check(12)
    bound_check(39)
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    J = int(sys.argv[2]) if len(sys.argv) > 2 else 18
    for q, r in ((3, 1), (5, 1), (7, 1)):
        a = counts(first_passage(q, r, M, J))
        if q in OEIS_TERMS:
            k = len(OEIS_TERMS[q])
            if a[:k] != OEIS_TERMS[q]:
                raise SystemExit("MISMATCH with the OEIS terms for q=%d" % q)
            print("q=%d: a(1)..a(%d) agree with the published OEIS terms" % (q, k))
        print("q=%d r=%d  n=1..%d" % (q, r, M + J))
        print("  a:", ", ".join(map(str, a)))
        print("  a(n)/2^n at n=%d: %.9f" % (M + J, a[-1] / 2.0 ** (M + J)))
    n2 = 36
    print()
    print("r = 1, odd q <= 33, n = %d: a(n), a(n)/2^n, first n with a(n) > 0"
          % n2)
    for q in range(1, 34, 2):
        # for q = 1 the backward search is not pruned, but the forward
        # states stay bounded, so the forward pass alone is used
        m2 = n2 if q == 1 else n2 // 2
        a = counts(first_passage(q, 1, m2, n2 - m2))
        first = next((i + 1 for i, v in enumerate(a) if v), None)
        print("  q=%2d  a=%d  dens=%.9f  first=%s" % (q, a[-1], a[-1] / 2.0 ** n2, first))
    print()
    # when q divides r the backward search is pruned less, so a shorter
    # horizon keeps memory bounded
    n3 = 30
    print("other offsets r, n = %d (d = largest divisor of r coprime to q)" % n3)
    for q, r in ((3, 1), (3, -1), (3, 3), (3, -3), (3, 9), (3, 5), (3, 15),
                 (5, 1), (5, -1), (5, 5), (5, 25), (5, 3), (7, 1), (7, -1), (7, 7),
                 (7, 3), (9, 1), (9, 3), (9, 5)):
        a = counts(first_passage(q, r, n3 // 2, n3 - n3 // 2))
        print("  q=%d r=%3d  d=%d  a=%d  dens=%.9f" % (q, r, d_index(q, r), a[-1], a[-1] / 2.0 ** n3))
