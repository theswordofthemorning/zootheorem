#!/usr/bin/env python3
"""Independent check of the numbers cited in the paper on Gao's question.

Written on 9 December 2026 from the definitions in the paper. It does not
reuse the laboratory's scripts (pandas_gao.py, verificar_pandas.py): the
counts come from the shortcut map T(x) = x/2 or (3x+1)/2, one of whose steps
is one halving of the classical map C, and an odd T-step also contains one
step 3n+1 of C. Residues are compared exactly, as products of integers.

This is a finite computation. It proves nothing for all n.

For 1 <= n <= 2^M it computes sigma(n) (halvings of C until 1), S(n) (steps
3n+1 until 1) and h(n) = sigma(n) + S(n) (the height), and checks:
  1. 3^S(n) * n <= 2^sigma(n), that is Res(n) >= 1;
  2. the largest residue on [1, 2^M) and every n where it is attained;
  3. the pairs n, n+1 < 2^M with h(n) = h(n+1), and how many of them have
     sigma(n) != sigma(n+1);
  4. for those pairs, the first step j with C^j(n) = C^j(n+1): how many have
     2^j + 3 < 15n, and the largest value of j - log2(n);
  5. Gao's run 943..949 (his page 262: height 36, sigma = 26).

Usage: python3 -I comprobar_pandas.py [M]      (default M = 20, about 30 s)
"""
import math
import sys
import time
from fractions import Fraction

M = int(sys.argv[1]) if len(sys.argv) > 1 else 20
N = 1 << M
t0 = time.time()

# sigma[n], S[n] for 1 <= n <= N by descent along T until the first value < n.
sigma = [0] * (N + 1)
S = [0] * (N + 1)
for n in range(2, N + 1):
    x, a, b = n, 0, 0
    while x >= n:
        if x & 1:
            x = (3 * x + 1) >> 1
            b += 1
        else:
            x >>= 1
        a += 1
    sigma[n] = a + sigma[x]
    S[n] = b + S[x]

P2 = [1] * (max(sigma) + 1)
for i in range(1, len(P2)):
    P2[i] = 2 * P2[i - 1]
P3 = [1] * (max(S) + 1)
for i in range(1, len(P3)):
    P3[i] = 3 * P3[i - 1]


def height(n):
    return sigma[n] + S[n]


def residue(n):
    return Fraction(P2[sigma[n]], P3[S[n]] * n)


def greater(m, n):
    """Res(m) > Res(n), exactly."""
    return P2[sigma[m]] * P3[S[n]] * n > P2[sigma[n]] * P3[S[m]] * m


def equal(m, n):
    return P2[sigma[m]] * P3[S[n]] * n == P2[sigma[n]] * P3[S[m]] * m


print(f"Independent check, M = {M}: 1 <= n < 2^{M} = {N}")

# 1. Res >= 1.
below_one = sum(1 for n in range(1, N) if P3[S[n]] * n > P2[sigma[n]])
print(f"1. n with Res(n) < 1: {below_one}")

# 2. Largest residue.
best = 1
for n in range(2, N):
    if greater(n, best):
        best = n
attained = [n for n in range(1, N) if equal(n, best)]
r = residue(best)
print(f"2. largest residue at n = {best}: h = {height(best)}, sigma = {sigma[best]}, "
      f"S = {S[best]}")
print(f"   Res = {r.numerator}/{r.denominator} = {float(r):.12f}")
print(f"   attained at {attained}")
print(f"   3^32 * 993 = {3**32 * 993}; 2^61 = {2**61}; "
      f"equal to Res(993): {r == Fraction(2**61, 3**32 * 993)}")
print(f"   3 * 2^61 < 4 * 3^32 * 993 (base below 4/3): {3 * 2**61 < 4 * 3**32 * 993}; "
      f"3 * Res = {3 * float(r):.6f}")

# 3. and 4. Pairs of equal height.
pairs = differ = covered = 0
worst = (-1.0, 0, 0)
largest_pair_res = (Fraction(0), 0)
for n in range(1, N - 1):
    if height(n) != height(n + 1):
        continue
    pairs += 1
    if sigma[n] != sigma[n + 1]:
        differ += 1
    x, y, j = n, n + 1, 0
    while x != y:
        x = x >> 1 if x % 2 == 0 else 3 * x + 1
        y = y >> 1 if y % 2 == 0 else 3 * y + 1
        j += 1
    if (1 << j) + 3 < 15 * n:
        covered += 1
    gap = j - math.log2(n)
    if gap > worst[0]:
        worst = (gap, n, j)
    for m in (n, n + 1):
        if residue(m) > largest_pair_res[0]:
            largest_pair_res = (residue(m), m)
print(f"3. pairs n, n+1 < 2^{M} with h(n) = h(n+1): {pairs}; "
      f"with sigma(n) != sigma(n+1): {differ}")
print(f"4. first meeting at a step j with 2^j + 3 < 15n: {covered}; "
      f"other pairs: {pairs - covered}")
gap, n, j = worst
print(f"   largest j - log2(n): {gap:.3f} at n = {n}, j = {j}; "
      f"h = {height(n)}, sigma = {sigma[n]}, S = {S[n]}, "
      f"Res(n) = {float(residue(n)):.6f}, Res(n+1) = {float(residue(n + 1)):.6f}")
print(f"   largest residue among members of these pairs: "
      f"{float(largest_pair_res[0]):.6f} at {largest_pair_res[1]}")

# 5. Gao's run 943..949.
print("5. Gao's run 943..949:")
for n in range(943, 950):
    print(f"   n = {n}: h = {height(n)}, sigma = {sigma[n]}, S = {S[n]}, "
          f"Res = {float(residue(n)):.6f}")
print(f"Time: {time.time() - t0:.1f} s")
