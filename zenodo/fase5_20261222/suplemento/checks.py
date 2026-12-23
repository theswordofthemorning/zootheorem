#!/usr/bin/env python3
"""Integer checks for two Collatz preprints of 22 December 2026.

  [W] "Where the methods stop: eight walls of a Collatz laboratory"
  [F] "Three floors of Collatz identity: numbers, V's and a map"

Every number quoted in a worked example of either paper is recomputed
here with exact integers.  Only the Python standard library is used.
These are finite checks of examples.  The general statements are proved
in the papers and in the Lean sources of the supplement.

Usage:  python3 -I -B checks.py            (reads padres.txt next to it)
Exit status 0 means that every check passed.
"""
import sys
from pathlib import Path

M = 589824                      # 9 * 2**16
HERE = Path(__file__).resolve().parent
PADRES = frozenset(int(s) for s in (HERE / "padres.txt").read_text().split())
FAILURES = []


def check(label, ok):
    print(("ok    " if ok else "FAIL  ") + label)
    if not ok:
        FAILURES.append(label)


def T(x):
    """Shortcut map: x/2 if x is even, (3x+1)/2 if x is odd."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def C(x):
    """Classical map: x/2 if x is even, 3x+1 if x is odd."""
    return x // 2 if x % 2 == 0 else 3 * x + 1


def it(x, n, f=T):
    for _ in range(n):
        x = f(x)
    return x


def orbit(x, n):
    """[T^0 x, ..., T^n x]."""
    out = [x]
    for _ in range(n):
        x = T(x)
        out.append(x)
    return out


def weight(x, n):
    """Number of odd entries among x, T x, ..., T^(n-1) x."""
    w = 0
    for _ in range(n):
        w += x % 2
        x = T(x)
    return w


def mark(x, i):
    """Coordinates of date i on the orbit of x: (height, odd steps)."""
    return (i, weight(x, i))


def steps_to_1(x):
    n = 0
    while x != 1:
        x, n = T(x), n + 1
    return n


def traveler(x):
    """x belongs to the root W, the union of the 6800 padres."""
    return x > 0 and x % M in PADRES


def P(r, t):
    return r + M * t


def direct_link(x, y, D):
    """T^i x = T^j y for some 0 <= i, j <= D."""
    return bool(set(orbit(x, D)) & set(orbit(y, D)))


print("== Setting")
check("6800 padres, all residues below 589824",
      len(PADRES) == 6800 and max(PADRES) < M)
check("583009/589824 = 98.84457058...%",
      str(583009 * 10**10 // M).startswith("988445705"))

# ----------------------------------------------------------------- [F] 1
print("== [F] Floor 1: numbers")
check("classical: C^3(196) = C^3(197) = 148",
      it(196, 3, C) == 148 and it(197, 3, C) == 148)
check("classical: C^77(27) = C^80(221) = 9232",
      it(27, 77, C) == 9232 and it(221, 80, C) == 9232)
check("T^3(8n+4) = T^3(8n+5) = 3n+2 for n < 10000",
      all(it(8 * n + 4, 3) == it(8 * n + 5, 3) == 3 * n + 2
          for n in range(10000)))

# ----------------------------------------------------------------- [W] 1
print("== [W] Wall 1: ghosts")
check("T^j(2^a s - 1) = 3^j 2^(a-j) s - 1 for j <= a "
      "(a < 40, s < 40)",
      all(it(2**a * s - 1, j) == 3**j * 2**(a - j) * s - 1
          for a in range(1, 40) for s in range(1, 40)
          for j in range(a + 1)))
check("T^16(65535) = 3^16 - 1 = 43046720",
      it(65535, 16) == 3**16 - 1 == 43046720)
FIVE = [2**16 * a - 1 for a in (1, 4, 5, 7, 8)]
check("five padres of weight 16: 65535 262143 327679 458751 524287",
      FIVE == [65535, 262143, 327679, 458751, 524287]
      and all(r in PADRES and weight(r, 16) == 16 for r in FIVE))
check("their residues mod 9 are 6 0 7 3 1",
      [r % 9 for r in FIVE] == [6, 0, 7, 3, 1])
OTHER = [2**16 * a - 1 for a in (2, 3, 6, 9)]
check("2^16 a - 1 for a = 2,3,6,9: residues 4 2 5 8, not padres",
      [r % 9 for r in OTHER] == [4, 2, 5, 8]
      and not any(r in PADRES for r in OTHER))
check("the padres of weight 16 are exactly these five",
      sorted(r for r in PADRES if weight(r, 16) == 16) == FIVE)

# ----------------------------------------------------------------- [W] 3
print("== [W] Wall 3: seventeen steps and fixed tables")
check("27327, 83103, 116731 are padres",
      all(r in PADRES for r in (27327, 83103, 116731)))
check("T^9(27327) = 116731 and T^7(83103) = 473303 = T^17(116731)",
      it(27327, 9) == 116731 and it(83103, 7) == 473303
      == it(116731, 17))
small = sorted(r for r in PADRES if r < 83103)
check("no padre below 83103 has a 17-step link with 83103",
      not any(direct_link(83103, y, 17) for y in small))
check("no padre below 27327 has a 17-step link with 27327",
      not any(direct_link(27327, y, 17) for y in small if y < 27327))


def A(n):
    return P(31483, 2 * n)


def B(n):
    return P(393319, 1 + 2 * n)


rows = all(
    it(A(39158 + 2**17 * u), 17) == A(52923 + 3**11 * u)
    and it(A(22106 + 2**17 * u), 17) == B(29876 + 3**11 * u)
    and it(B(645 + 2**12 * u), 17) == it(B(344 + 3**7 * u), 5)
    for u in range(200))
check("the three rows of the two repeatable stretches (u < 200)", rows)
ratios = all(
    2 * A(52923 + 3**11 * u) < 3 * A(39158 + 2**17 * u)
    and 2 * B(29876 + 3**11 * u) < 3 * A(22106 + 2**17 * u)
    and 5 * B(344 + 3**7 * u) < 3 * B(645 + 2**12 * u)
    for u in range(200))
check("factors below 3/2, 3/2 and 3/5 (u < 200)", ratios)
check("T^17 A(n) = 42553 + 3^13 n (n < 2000)",
      all(it(A(n), 17) == 42553 + 3**13 * n for n in range(2000)))
check("42553 is not a padre residue", 42553 not in PADRES)
check("(3/2)(3/5)^3 = 81/250 < 1/2", 3 * 27 * 1000 == 81 * 2 * 125 * 4
      and 2 * 81 < 250)

# ----------------------------------------------------------------- [W] 4
print("== [W] Wall 4: the common point at step 17")
ok = True
for a, r in zip((1, 4, 5, 7, 8), FIVE):
    for t in range(3000):
        x = P(r, t)
        z16 = it(x, 16)
        z = T(z16)
        ok &= (x + 1 == 2**16 * (a + 9 * t)
               and z16 + 1 == 3**16 * (a + 9 * t)
               and ((z + 1) % 3**17 == 0 or (2 * z + 1) % 3**16 == 0))
check("x+1 = 2^16(a+9t), T^16 x + 1 = 3^16(a+9t), T^17 x is a cut "
      "(five padres, t < 3000)", ok)
check("x = 65535: T^17 x = 21523360 and 2 T^17 x + 1 = 3^16",
      it(65535, 17) == 21523360 and 2 * 21523360 + 1 == 3**16)

# ----------------------------------------------------------------- [W] 5
print("== [W] Wall 5 and [F] floor 2: the threshold 45")
x = 1889806600921947
y = 5536542779631
check("x = P_156507(3204017810), y = P_551151(9386770), both padres",
      x == P(156507, 3204017810) and y == P(551151, 9386770)
      and 156507 in PADRES and 551151 in PADRES)
check("x reaches 1 in 219 steps of T, y in 209",
      steps_to_1(x) == 219 and steps_to_1(y) == 209)
check("T^44 x = 513801205, T^45 x = 770701808 = T^35 y",
      it(x, 44) == 513801205 and it(x, 45) == 770701808
      == it(y, 35))
check("no common point of x and y within 44 steps of each",
      not direct_link(x, y, 44))
check("y never visits 513801205",
      513801205 not in orbit(y, steps_to_1(y) + 2))


def Z(n):
    return 87377889166 + 3**24 * n


def X(n):
    return P(92923, 4926944 + 2**16 * 3**5 * n)


def Y(n):
    return P(524059, 3363460544 + 2**27 * 3**4 * n)


check("X(0) = 2906029910779 and Y(0) = 1983849752428315",
      X(0) == 2906029910779 and Y(0) == 1983849752428315)
ok = all(
    it(X(n), 32) == Z(n) and it(Y(n), 43) == Z(n)
    and 3 * it(X(n), 28) + 1 == 16 * Z(n) and it(Y(n), 38) == 32 * Z(n)
    and it(X(n), 29) == 8 * Z(n) == it(Y(n), 40) and Z(n) % 3 == 1
    for n in range(500))
check("exceptional V: T^32 X = T^43 Y = Z, 3 T^28 X + 1 = T^38 Y / 2 "
      "= 16 Z (n < 500)", ok)
check("weights of padres 92923 and 524059 are 13 and 14",
      weight(92923, 16) == 13 and weight(524059, 16) == 14)
check("5090 padres of weight 11 or 12 (2625 + 2465)",
      sum(weight(r, 16) == 11 for r in PADRES) == 2625
      and sum(weight(r, 16) == 12 for r in PADRES) == 2465)
a = P(55743, 498290451)
b = P(302623, 32920)
check("293903667026367 and 19417308703 meet at dates 46 and 2",
      a == 293903667026367 and b == 19417308703
      and it(a, 46) == it(b, 2))
check("T^45 of 293903667026367 is Z(0); T^33 X(0) = 43688944583 = T^2 "
      "of 19417308703",
      it(a, 45) == Z(0) and it(X(0), 33) == 43688944583 == it(b, 2))
check("the vertex of the exceptional V for n = 0 is 16 Z(0) = 1398046226656",
      16 * Z(0) == 1398046226656 and 3 * it(X(0), 28) + 1 == 1398046226656
      and it(Y(0), 38) // 2 == 1398046226656)
ok = all(
    it(P(119899, 1263 + 2**14 * n), 14) == 3 * P(327679, 1517 + 3**9 * n) + 1
    and P(119899, 1263 + 2**14 * n) < P(327679, 1517 + 3**9 * n)
    and it(P(91, 2**14 * n), 14) == 3 * P(111, 3**9 * n) + 1
    and P(91, 2**14 * n) < P(111, 3**9 * n)
    for n in range(300))
check("14-step pieces P_119899(1263+2^14 n) -> P_327679(1517+3^9 n) and "
      "P_91(2^14 n) -> P_111(3^9 n), smaller start (n < 300)", ok)
check("1517 + 3^9 n + 47945975647 = 3^9 (2435908 + n)",
      1517 + 47945975647 == 3**9 * 2435908)
chain = [(327679, 45, 17257616, 33, 3443741799),
         (3443741799, 45, 1023830, 18, 505023),
         (505023, 45, 12163, 27, 113767),
         (113767, 45, 917, 21, 3615),
         (3615, 41, 20, 30, 159),
         (159, 11, 4616, 45, 27)]
check("six links of 45 from 327679 to 27, all through travelers",
      all(it(u, i) == p == it(v, j) and i <= 45 and j <= 45
          and traveler(u) and traveler(v) for u, i, p, j, v in chain))
check("327679 and 27 meet at 20, at dates 122 and 64",
      it(327679, 122) == 20 and it(27, 64) == 20)

# ----------------------------------------------------------------- [W] 6
print("== [W] Wall 6: ten and eleven crossings")
check("3/2 (962/1000)^10 > 1", 3 * 962**10 > 2 * 1000**10)
check("3/2 (9631/10000)^11 < 1", 3 * 9631**11 < 2 * 10000**11)
check("3^17 / 2^27 > 0.962 and 28893/30000 = 0.9631",
      1000 * 3**17 > 962 * 2**27 and 28893 * 10000 == 9631 * 30000)
Y0 = int("8945077456483597072655611997336766317515040491697044830751289771"
         "472359265721413250656372636156297307")
Xs = [Y0]
for j in range(1, 12):
    v = it(Y0, 27 * j)
    Xs.append((v - 1) // 3 if (v - 1) % 3 == 0 else None)
ok = (len(str(Y0)) == 100 and Y0 % M == 91
      and all(v is not None and traveler(v) for v in Xs)
      and all(Xs[j + 1] < Xs[j] for j in range(11))
      and Xs[11] % M == 2715 and all(Xs[j] % M == 327679
                                     for j in range(1, 11)))
check("a 100-digit Y in padre 91: T^(27j) Y = 3 X_j + 1 for j = 1..11, "
      "X_1..X_10 in padre 327679, X_11 in padre 2715", ok)
o = orbit(Y0, 298)
check("first descent of that Y at date 298 exactly",
      all(v > Y0 for v in o[1:298]) and o[298] < Y0)

# ----------------------------------------------------------------- [W] 7
print("== [W] Wall 7: copies of a finite group")
x0, z0 = 129238183968859, 186523498709083
h, Wx, Wm = 2, 18, 9
aa = 23 * (h + 2) // 2
D = M * 2**28 * 3**aa
m0 = (it(3 * x0 + 1, 14) - 1) // 3
ok = (aa == 46 and traveler(x0) and traveler(z0) and traveler(m0)
      and x0 % M == 91 and m0 % M == 244479 and z0 % M == 91
      and it(3 * x0 + 1, 28) == 3 * z0 + 1
      and it(3 * m0 + 1, 14) == 3 * z0 + 1
      and weight(3 * x0 + 1, 28) == Wx and weight(3 * m0 + 1, 14) == Wm)
check("129238183968859 -> (padre 244479) -> 186523498709083 by V's in "
      "28 and 14 steps, weights 18 and 9", ok)
ok = True
for k in range(6):
    zk = z0 + D * k
    xk = x0 + M * 2**56 * 3**(aa - Wx) * k
    mk = m0 + M * 2**42 * 3**(aa - Wm) * k
    ok &= (it(3 * xk + 1, 28) == 3 * zk + 1
           and it(3 * mk + 1, 14) == 3 * zk + 1
           and xk < mk < zk if x0 < m0 < z0 else True)
    ok &= traveler(xk) and traveler(mk) and traveler(zk)
check("the same three arrows in copies k = 0..5", ok)
check("terminal of copy 3 is 4209798320128979482516538609209835611",
      z0 + 3 * D == 4209798320128979482516538609209835611)

# ----------------------------------------------------------------- [F] 3
print("== [F] Floor 3: the map")
check("447, 511, 111 are padres",
      all(r in PADRES for r in (447, 511, 111)))
check("T^23(447) = T(511) = 767; T^35(511) = T^39(111) = 20; "
      "T^57(447) = 20",
      it(447, 23) == T(511) == 767 and it(511, 35) == 20
      == it(111, 39) and it(447, 57) == 20)
u1 = tuple(p - q for p, q in zip(mark(447, 23), mark(511, 1)))
u2 = tuple(p - q for p, q in zip(mark(511, 35), mark(111, 39)))
u = tuple(p - q for p, q in zip(mark(447, 57), mark(111, 39)))
print("      offsets 447-511 %s, 511-111 %s, 447-111 %s" % (u1, u2, u))
check("offsets add along the bridge",
      (u1[0] + u2[0], u1[1] + u2[1]) == u)
check("447 and 111 have no common point within 45 steps of each",
      not direct_link(447, 111, 45))
check("35655, 33951, 5247 are padres",
      all(r in PADRES for r in (35655, 33951, 5247)))
o = orbit(35655, 169)
check("35655 first drops below itself at date 135, to 29405",
      o[135] == 29405 and all(v >= 35655 for v in o[:135]))
check("T^158(35655) = 1865 = T^66(33951); "
      "T^169(35655) = 665 = T^22(5247)",
      o[158] == 1865 == it(33951, 66) and o[169] == 665
      == it(5247, 22))
check("loop (2,1) at 1: T^2(1) = 1 with one odd step",
      it(1, 2) == 1 and mark(1, 2) == (2, 1))


def bridge(zz):
    return 2**25 * ((zz + 1) // 3**12) - 65


ok = True
for mm in range(1, 400):
    zz = 3**26 * mm - 1
    w = bridge(zz)
    ok &= (w % M == 589759 and traveler(w) and it(w, 25) == zz
           and weight(w, 25) == 12)
check("layer 25: for z+1 = 3^26 m (m < 400) the start 2^25 (z+1)/3^12 "
      "- 65 lies in padre 589759 and reaches z in 25 steps, 12 odd", ok)


def preimages(v):
    out = [2 * v]
    if (2 * v - 1) % 3 == 0 and ((2 * v - 1) // 3) % 2 == 1:
        out.append((2 * v - 1) // 3)
    return out


zz = 3**26 - 1
check("z = 3^26 - 1 = 2541865828328: start 2^25 3^14 - 65 = "
      "160489808068543 = P_589759(272097791)",
      zz == 2541865828328 and bridge(zz) == 2**25 * 3**14 - 65
      == 160489808068543 == P(589759, 272097791))
level, early = [3**26 - 1], False
for depth in range(1, 25):
    level = [p for v in level for p in preimages(v)]
    early |= any(traveler(p) for p in level)
check("no traveler reaches 3^26 - 1 in 1..24 steps (inverse tree)",
      not early and not traveler(3**26 - 1))

print()
if FAILURES:
    print("%d check(s) FAILED" % len(FAILURES))
    sys.exit(1)
print("all checks passed")
