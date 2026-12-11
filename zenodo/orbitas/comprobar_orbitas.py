#!/usr/bin/env python3
"""Independent finite checks for the preprint on injective Collatz orbits.

Map: T(n) = n/2 for even n, (3n+1)/2 for odd n.  S_k(n) counts odd entries
among n, T(n), ..., T^{k-1}(n); P_k = 3^{S_k}/2^k; I_k = 1/P_k; R_k = T^k(n) I_k.

Everything is exact (integers and Fraction).  These checks are finite
controls of the identities and constants used in the paper; the universal
statements come from the written proofs and the Lean formalization.
Standard library only.  Usage:  python3 comprobar_orbitas.py
"""
from fractions import Fraction
from math import comb
import sys


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def orbit(n, k):
    xs = [n]
    for _ in range(k):
        xs.append(T(xs[-1]))
    return xs


fails = 0


def check(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL:", msg)
    return cond


# 1. Numerical constants of the image count -------------------------------
check(3**100 < 2**159, "3^100 < 2^159")
check(3**5 < 2**8, "3^5 < 2^8")
check(2**158 < 3**100, "2^158 < 3^100 (so 159 is the least exponent)")
# (3/2)^100 <= 2^59, used for 3^k/2^k <= 2^{59m} with k = 100m
check(3**100 <= 2**159, "(3/2)^100 <= 2^59")
print("constants: 3^100 < 2^159, 3^5 < 2^8, (3/2)^100 <= 2^59 ... ok")

# 2. Weighted count of parity patterns with many odd steps, exact for m<=8
for m in range(0, 9):
    k = 100 * m
    B = sum(comb(k, s) for s in range(60 * m, k + 1))
    check(B * 2**(60 * m) <= 3**k, f"weighted bound m={m}")
    check(B <= 2**(99 * m), f"B <= 2^(99m) m={m}")
    if m in (1, 2, 8):
        print(f"m={m}: #patterns with >=60m odd steps = 2^{B.bit_length()-1}..2^{B.bit_length()}, "
              f"bound 2^{99*m}")

# 3. Parity-vector bijection, affine formula and inequality (3), k <= 14 ---
for k in range(0, 15):
    words = set()
    for n in range(2**k):
        xs = orbit(n, k)
        w = tuple(x % 2 for x in xs[:k])
        words.add(w)
        s = sum(w)
        Bk = 2**k * xs[k] - 3**s * n
        check(0 <= Bk <= 3**k - 2**k, f"affine remainder k={k} n={n}")
        check(2**k * (xs[k] + 1) <= 3**s * n + 3**k, f"ineq (3) k={k} n={n}")
    check(len(words) == 2**k, f"bijection k={k}")
print("parity bijection, 2^k T^k(n) = 3^S n + B with 0<=B<=3^k-2^k, ineq (3): k<=14 ok")

# 4. Few odd steps => small image (scaled check of the same algebra):
#    if n < 2^k and 3^S <= 2^a then T^k(n)+1 <= 2^a + (3/2)^k.
for k in range(1, 15):
    for n in range(2**k):
        xs = orbit(n, k)
        s = sum(x % 2 for x in xs[:k])
        check(Fraction(xs[k] + 1) <= Fraction(3**s * n, 2**k) + Fraction(3**k, 2**k),
              f"few-odd-steps bound k={k} n={n}")
print("few-odd-steps bound: k<=14 ok")

# 5. Identities of Sections 3-4 along orbits n<=200, k<=120 ---------------
cnt = 0
for n in range(1, 201):
    xs = orbit(n, 121)
    P = Fraction(1)
    S = 0
    prod = Fraction(1)
    sum_odd = Fraction(0)    # sum over odd j<k of I_j
    sum_even = Fraction(0)   # sum over even j<k of I_j
    for k in range(0, 121):
        I = 1 / P
        R = xs[k] * I
        A = (xs[k] + 1) * I
        check(R == n * prod, f"product identity n={n} k={k}")
        check(R == n + sum_odd / 3, f"additive identity n={n} k={k}")
        check(A == n + 1 + sum_even, f"augmented identity n={n} k={k}")
        check(sum_odd + sum_even == 4 * (R - n) + I - 1, f"total identity n={n} k={k}")
        cnt += 1
        # step
        if xs[k] % 2 == 1:
            prod *= 1 + Fraction(1, 3 * xs[k])
            sum_odd += I
            P *= Fraction(3, 2)
            S += 1
        else:
            sum_even += I
            P *= Fraction(1, 2)
print(f"product, additive, augmented and total identities: {cnt} cases ok")

# 6. Finite tails with cut K.
#    finite tails; check identity (5):
#    t_k^{(K)} = (R_K - R_k)/I_k = 1 + sum_{k<=j<K, even} I_j/I_k - I_K/I_k.
cnt = 0
for n in range(1, 129):
    xs = orbit(n, 97)
    Ps = [Fraction(1)]
    for k in range(96):
        Ps.append(Ps[-1] * (Fraction(3, 2) if xs[k] % 2 else Fraction(1, 2)))
    I = [1 / p for p in Ps]
    R = [xs[k] * I[k] for k in range(97)]
    for k in range(0, 96, 7):
        for K in range(k, 97, 5):
            lhs = (R[K] - R[k]) / I[k]
            rhs = 1 + sum(I[j] / I[k] for j in range(k, K) if xs[j] % 2 == 0) - I[K] / I[k]
            check(lhs == rhs, f"finite tail (5) n={n} k={k} K={K}")
            cnt += 1
# edge case n=1, k=0, K=1: x_0=1, x_1=2, I_0=1, I_1=2/3, R_0=1, R_1=4/3
check((Fraction(2) * Fraction(2, 3) - 1) / 1 == Fraction(1, 3), "edge n=1,k=0,K=1")
print(f"finite tail identity (5): {cnt} cases ok; edge n=1, k=0, K=1 gives 1/3")

# 7. Prefixes 1^{2q} 0^q 11 with finite tail (5/9) 2^q, q<=64 --------------
for q in range(1, 65):
    K = 3 * q + 2
    M = 2**K
    Bq = 9 * (3**(2 * q) - 2**(2 * q)) + 5 * 2**(3 * q)
    nq = (-Bq * pow(3**(2 * q + 2), -1, M)) % M
    check(0 < nq < M, f"n_q range q={q}")
    xs = orbit(nq, K)
    w = [x % 2 for x in xs[:K]]
    check(w == [1] * (2 * q) + [0] * q + [1, 1], f"word q={q}")
    check(M * xs[K] == 3**(2 * q + 2) * nq + Bq, f"affine q={q}")
    P = Fraction(1)
    Ps = [P]
    for b in w:
        P *= Fraction(3, 2) if b else Fraction(1, 2)
        Ps.append(P)
    check(all(p >= 1 for p in Ps), f"forecasts >= 1 q={q}")
    k = 2 * q
    I = [1 / p for p in Ps]
    R = [xs[j] * I[j] for j in range(K + 1)]
    tail = (R[K] - R[k]) / I[k]
    check(tail == Fraction(5, 9) * 2**q, f"tail (5/9)2^q q={q}")
print("prefixes 1^(2q) 0^q 11: least representative, word, forecasts >= 1, tail (5/9)2^q: q<=64 ok")

# 8. n_L = 2^L - 1: T^j(n_L) = 3^j 2^(L-j) - 1 for 0<=j<=L, L<=256 --------
for L in range(1, 257):
    xs = orbit(2**L - 1, L)
    check(all(xs[j] == 3**j * 2**(L - j) - 1 for j in range(L + 1)), f"n_L L={L}")
print("T^j(2^L-1) = 3^j 2^(L-j) - 1: L<=256 ok")

# 9. The 5x+1 neighbour: 13 crosses at step 7 and never goes below 13 -----
def T5(n):
    return n // 2 if n % 2 == 0 else (5 * n + 1) // 2


xs = [13]
for _ in range(14):
    xs.append(T5(xs[-1]))
s7 = sum(x % 2 for x in xs[:7])
check(5**s7 < 2**7 and all(5**sum(x % 2 for x in xs[:j]) >= 2**j for j in range(7)),
      "first crossing of 13 under (5x+1)/2 at step 7")
check(xs[7] == 13 and min(xs) == 13, "13 lies on a cycle with minimum 13")
print("(5x+1)/2: 13 ->", xs[:8], "first crossing at k=7 (5^3 < 2^7), cycle minimum 13 ok")

# 10. Over one period of the cycle 1 -> 2 -> 1 the forecast contracts ----
xs = orbit(1, 2)
check(xs == [1, 2, 1] and 3**1 < 2**2, "cycle 1,2: 3^1 < 2^2")
print("cycle (1, 2): 3^1 < 2^2 ok")

if fails:
    print(f"{fails} FAILURES")
    sys.exit(1)
print("all checks passed")
