#!/usr/bin/env python3
"""Finite checks for the manuscript (zootheorem, 13-12-2026). Standard library only.

  A. Examples quoted in the text (27 and 221, 63, 4095, 262143, 31 and 27).
  B. The three cycles of T on the negative integers and the shadowing lemma.
  C. The obstruction (Theorem C): for N = -1 mod 2^a the classes with N mod 9 in
     {0,1,3,6,7} admit no rule (any number of doublings, a <= A1); the class with
     N = 4 mod 9 falls to the ancestor (8N-5)/9.  Same search for the cycles of
     -5 and -17 (at most D2 doublings, a <= A2) and for every x in -1..-40.
  D. Chains of shadowing pieces for 27 (minimal number of pieces in its 70 steps).
  E. Arithmetic behind the corollaries of the chain-length bound.

  F. Distinctness of the open residues and the exponent table.

Usage: python3 -I cotejos.py [A1] [A2] [D2]     (defaults 60 34 6)
"""
import math
import json
from pathlib import Path
import sys

A1 = int(sys.argv[1]) if len(sys.argv) > 1 else 60
A2 = int(sys.argv[2]) if len(sys.argv) > 2 else 34
D2 = int(sys.argv[3]) if len(sys.argv) > 3 else 6


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def it(f, k, n):
    for _ in range(k):
        n = f(n)
    return n


def v2(n):
    n = abs(n)
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def v3(x):
    k = 0
    while x % 3 == 0:
        x //= 3
        k += 1
    return k


# ---------------------------------------------------------------- A. examples
print("A. Examples")
assert it(C, 77, 27) == 9232 and it(C, 80, 221) == 9232
print("  C^77(27) = C^80(221) = 9232")
for start, first in ((27, 111), (221, 114)):
    z = start
    for _ in range(first):
        assert z != 1
        z = C(z)
    assert z == 1
for N in (63, 4095, 262143):
    v, k = N, 0
    while True:
        v, k = T(v), k + 1
        if v < N:
            break
    print("  first value below %d: T^%d(%d) = %d" % (N, k, N, v))
assert it(T, 8, 63) == 182 and it(T, 6, 47) == 182
print("  T^8(63) = T^6(47) = 182 (63 merges with the smaller 47)")
for t in range(200):
    N, m = 36 * t + 31, 32 * t + 27
    assert m == (8 * N - 5) // 9 and it(T, 3, m) == N
print("  for N = 36t+31 (t < 200): m = 32t+27 = (8N-5)/9 and T^3(m) = N")
twins = sum(1 for N in range(2, 10 ** 6 + 1) if N % 12 not in (3, 7))
print("  2 <= N <= 10^6 with an explicit twin (Theorem A): %d; remaining %d"
      % (twins, 10 ** 6 - 1 - twins))

# ---------------------------------------------- B. negative cycles, shadowing
print("B. Negative cycles of T and shadowing")
cycles = []
seen = set()
for x0 in range(-1, -1001, -1):
    orbit = [x0]
    while orbit[-1] not in orbit[:-1] and len(orbit) < 10 ** 4:
        orbit.append(T(orbit[-1]))
    start = orbit.index(orbit[-1])
    cyc = orbit[start:-1]
    key = max(cyc)  # element of least absolute value
    if key not in seen:
        seen.add(key)
        i = cyc.index(key)
        cycles.append(cyc[i:] + cyc[:i])
for cyc in cycles:
    odd = sum(1 for c in cyc if c % 2)
    print("  cycle of %d: length %d, odd steps %d: %s" % (cyc[0], len(cyc), odd, cyc))
assert [c[0] for c in cycles] == [-1, -5, -17]
phases = [x for cyc in cycles for x in cyc]
assert len(phases) == 15


def parity_word(x, k):
    w = []
    for _ in range(k):
        w.append(x % 2)
        x = T(x)
    return w


bad = 0
for x in (-1, -5, -17):
    for N in range(1, 20000):
        k = v2(N - x)
        wN, wx = parity_word(N, k + 1), parity_word(x, k + 1)
        if wN[:k] != wx[:k] or wN[k] == wx[k]:
            bad += 1
print("  shadowing lemma (first v2(N-x) parities agree, the next differs),"
      " x in {-1,-5,-17}, N < 20000: failures %d" % bad)
assert bad == 0
for N, x in ((63, -1), (27, -5), (111, -17)):
    print("  %d shadows %d for exactly %d steps (binary %s)" % (N, x, v2(N - x), bin(N)[2:]))

# --------------------------------------------------------- C. the obstruction
def endpoints(alpha, beta, M, forbid, max_d):
    stack = [(alpha, beta, max_d, forbid)]
    while stack:
        al, be, d, fb = stack.pop()
        nxt = []
        if fb != "I" and al % 3 == 0 and be % 3 == 2:
            nxt.append((2 * al // 3, (2 * be - 1) // 3, d, "I"))
        if fb != "D" and d > 0:
            nxt.append((2 * al, 2 * be, d - 1, "D"))
        for na, nb, nd, mv in nxt:
            yield na, nb
            k = v3(na)
            if na * 2 ** k <= M * 3 ** k:
                stack.append((na, nb, nd, None))


def has_rule(M, a, r, max_d, strict=False):
    """Some descent or chain endpoint alpha t + beta with alpha <= M and beta < r
    (a strict rule).  Unless strict, also accept any endpoint with alpha < M
    (a late rule, valid from some t0 on), which makes "no rule" stronger."""
    A, B, last_even = M, r, None
    for j in range(a + 1):
        cands = [(A, B)] if j >= 1 else []
        forbid = None if j == 0 else ("D" if last_even else "I")
        cands = list(cands) + list(endpoints(A, B, M, forbid, max_d))
        for al, be in cands:
            if (al <= M and be < r) or (not strict and al < M):
                return True
        if j < a:
            if B % 2 == 0:
                A, B, last_even = A // 2, B // 2, True
            else:
                A, B, last_even = 3 * A // 2, (3 * B + 1) // 2, False
    return False


def residue(x, a, rho):
    """The class N = x mod 2^a, N = rho mod 9, as M t + r with 1 <= r <= M."""
    M = 9 * 2 ** a
    k = (rho - x) * pow(2 ** a, -1, 9) % 9
    r = (x + 2 ** a * k) % M
    if r == 0:
        r = M
    assert (r - x) % 2 ** a == 0 and r % 9 == rho % 9
    return M, r


print("C. Obstruction")
for a in range(2, A1 + 1):
    for rho in range(9):
        M, r = residue(-1, a, rho)
        if rho in (0, 1, 3, 6, 7):
            assert not has_rule(M, a, r, 10 ** 6), (a, rho)
        else:
            assert has_rule(M, a, r, 10 ** 6, strict=True), (a, rho)
print("  x = -1, 2 <= a <= %d, any number of doublings: the residues 0,1,3,6,7 mod 9"
      " never fall (not even to late rules); 2,4,5,8 always fall to strict rules" % A1)
for x in (-5, -17):
    res = {}
    for a in range(v2(x) + 2, A2 + 1):
        for rho in range(9):
            M, r = residue(x, a, rho)
            if not has_rule(M, a, r, D2):
                res.setdefault(rho, []).append(a)
    full = sorted(rho for rho, l in res.items() if len(l) == A2 - v2(x) - 1)
    if D2 == 6 and A2 == 34:
        assert full == [0, 1, 3, 6, 7]
    print("  x = %d, a <= %d, doublings <= %d: residues mod 9 that never fall: %s"
          % (x, A2, D2, full))
resist = []
for x in range(-1, -41, -1):
    rs = []
    for rho in range(9):
        ok = True
        for a in range(max(2, v2(x) + 2), A2 + 1):
            M, r = residue(x, a, rho)
            if has_rule(M, a, r, D2, strict=True):
                ok = False
                break
        if ok:
            rs.append(rho)
    if rs:
        resist.append((x, rs))
if D2 == 6 and A2 == 34:
    assert resist == [(x, [0, 1, 3, 6, 7]) for x in (-1, -5, -17)]
print("  x in -1..-40 with some residue mod 9 that no strict rule covers up to depth %d: %s"
      % (A2, resist))

# ----------------------------------------------------- D. pieces for 27
def pieces(x, j):
    w = parity_word(x, j)
    words = [parity_word(p, j) for p in phases]
    s, m, cuts = 0, 0, []
    while s < j:
        best = 0
        for pw in words:
            l = 0
            while s + l < j and w[s + l] == pw[l]:
                l += 1
            best = max(best, l)
        assert best >= 1
        cuts.append(best)
        s += best
        m += 1
    return m, cuts


def min_pieces(x, j):
    """Fewest pieces by dynamic programming over the cut positions (checks the greedy count)."""
    w = parity_word(x, j)
    words = [parity_word(p, j) for p in phases]
    best = [None] * (j + 1)
    best[0] = 0
    for s in range(j):
        if best[s] is None:
            continue
        reach = 0
        for pw in words:
            l = 0
            while s + l < j and w[s + l] == pw[l]:
                l += 1
            reach = max(reach, l)
        for e in range(s + 1, s + reach + 1):
            if best[e] is None or best[s] + 1 < best[e]:
                best[e] = best[s] + 1
    return best[j]


steps27 = 0
v = 27
while v != 1:
    v, steps27 = T(v), steps27 + 1
m27, lens = pieces(27, steps27)
assert min_pieces(27, steps27) == m27
print("D. 27 reaches 1 after %d steps of T; minimal number of shadowing pieces: %d %s"
      " (greedy = dynamic programming)" % (steps27, m27, lens))

# ------------------------------------------- E. corollaries of the chain bound
alpha = math.log2(3)
R = 2 * alpha ** 2 / 3
H = math.log2(2 ** 1000 + 136)
need = 2 * math.ceil(math.log((10 ** 6 / (H + 14) + 6) / 7) / math.log(R))
print("E. R = %.8f, sqrt(R) = %.5f, 2/ln R = %.5f; x < 2^1000, j >= 10^6 needs m >= %d"
      % (R, math.sqrt(R), 2 / math.log(R), need))

# ------------------------------------------------ F. Open residues and sizes
folder = Path(__file__).resolve().parent
leaves = json.loads((folder / "lista_abiertas_lean_eval.txt").read_text())
recount = list(map(int, (folder / "abiertas16_independiente.txt").read_text().split()))
assert len(set(leaves)) == len(leaves) == 6815
assert sorted(leaves) == recount
assert all(0 <= n < 589824 and n % 12 in (3, 7) for n in leaves)
for x in (-1, -5, -17):
    for rho in (0, 1, 3, 6, 7):
        assert residue(x, 16, rho)[1] in leaves
print("F. The two lists agree on 6815 distinct residues, including 15 cycle classes")


def survives(n, k):
    power = 1
    for i in range(1, k + 1):
        if n % 2:
            power *= 3
        if power <= 2 ** i:
            return False
        n = T(n)
    return True


# Each surviving word has two one-bit extensions. Count by odd terms,
# then find the least positive representative by direct iteration.
counts = {0: 1}
for k in range(1, 60):
    counts = {q: counts.get(q, 0) + counts.get(q - 1, 0)
              for q in range(1, k + 1) if 3 ** q > 2 ** k}
    if k < 7:
        continue
    least = next(n for n in range(1, 704) if survives(n, k))
    assert least == (27 if k <= 58 else 703)
    if k in (10, 20, 30):
        total = sum(counts.values())
        assert total == {10: 64, 20: 27328, 30: 12771274}[k]
        e1, e2 = math.log2(total) / k, math.log2(least) / k
        print("  k=%d K=%d n=%d e1=%.3f e2=%.3f sum=%.3f" %
              (k, total, least, e1, e2, e1 + e2))
print("  least n = 27 for k = 7..58 and 703 for k = 59")
