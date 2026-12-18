#!/usr/bin/env python3
"""Independent recount of the merging certificate (zootheorem, 13-12-2026).

Written from the mathematical description in the manuscript, without reusing
the laboratory code. Shortcut map: T(n) = n/2 for even n, (3n+1)/2 for odd n.

A class is N = M t + r (t >= 0) with M = 9 * 2^a.  For 0 <= j <= a the first j
steps have the same parities on the whole class, so T^j(N) = A_j t + B_j.

Backward moves from a point x = alpha t + beta:
  D: x -> 2x                      (at most MAX_D per chain),
  I: x -> (2x - 1)/3              (only if 3 | alpha and beta = 2 mod 3,
                                   so that x = 2 mod 3 for every t).
Candidates for a smaller partner m = alpha t + beta:
  descent  the point T^j(N) itself, j >= 1;
  visit    at least one move from T^j(N), j >= 1, the first move leaving the
           orbit of N (no D after an even step, no I after an odd step);
  ancestor at least one move from N itself (j = 0).
Strict rule (as in the Lean certificate): alpha <= M and beta < r, so m < N for
every t >= 0.  Late rule (laboratory count at depth 22): alpha < M, so m < N from
some t0 on; the members with t < t0 are then checked one by one (their orbit
must drop below N).

Usage: python3 -I recuento_independiente.py DEPTH [late] [descent] [open=FILE]
"""
import sys
import time
from fractions import Fraction
from multiprocessing import Pool

MAX_D = 3


def v3(x):
    k = 0
    while x % 3 == 0:
        x //= 3
        k += 1
    return k


def chain_endpoints(alpha, beta, M, forbid):
    """All points reachable by >= 1 backward moves (D at most MAX_D times).

    A branch is cut when even using every remaining factor 3 in I-moves the
    coefficient cannot come down to M (D only makes it larger)."""
    stack = [(alpha, beta, MAX_D, forbid)]
    while stack:
        al, be, d, fb = stack.pop()
        nxt = []
        if fb != "I" and al % 3 == 0 and be % 3 == 2:
            nxt.append((2 * al // 3, (2 * be - 1) // 3, d))
        if fb != "D" and d > 0:
            nxt.append((2 * al, 2 * be, d - 1))
        for na, nb, nd in nxt:
            yield na, nb
            k = v3(na)
            if na * 2 ** k <= M * 3 ** k:
                stack.append((na, nb, nd, None))


def start_time(al, be, M, r, late):
    if al > M:
        return None
    if be < r:
        return 0
    if not late or al == M:
        return None
    return (be - r) // (M - al) + 1


def classify(args):
    """Return (t0, kind) of the earliest rule found, or None.  kind: 0 descent,
    1 visit, 2 ancestor.  Search order: j = 0..a, descent before chains."""
    M, a, r, late, descent_only = args
    A, B = M, r
    last_even = None
    best = None
    for j in range(a + 1):
        cands = []
        if j >= 1:
            cands.append(((A, B), 0))
        if not descent_only:
            forbid = None if j == 0 else ("D" if last_even else "I")
            kind = 2 if j == 0 else 1
            cands.extend((p, kind) for p in chain_endpoints(A, B, M, forbid))
        for (al, be), kind in cands:
            t0 = start_time(al, be, M, r, late)
            if t0 is None:
                continue
            if t0 == 0:
                return (0, kind)
            if best is None or t0 < best[0]:
                best = (t0, kind)
        if j < a:
            if B % 2 == 0:
                A //= 2
                B //= 2
                last_even = True
            else:
                A = 3 * A // 2
                B = (3 * B + 1) // 2
                last_even = False
    return best


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def drops_below(N, cap=10 ** 6):
    v = N
    for _ in range(cap):
        v = T(v)
        if v < N:
            return True
    return False


def main():
    depth = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    late = "late" in sys.argv[2:]
    descent_only = "descent" in sys.argv[2:]
    out = None
    for arg in sys.argv[2:]:
        if arg.startswith("open="):
            out = arg[5:]
    t_start = time.time()
    M = 36
    classes = [r for r in range(1, M + 1) if r % 12 in (3, 7)]
    kinds = [0, 0, 0]
    dens = [Fraction(0)] * 3
    exceptions = []
    print("depth %d | rules: %s | %s" % (depth, "late" if late else "strict",
          "descent only" if descent_only else "descent, visits, ancestors; D <= %d" % MAX_D))
    with Pool() as pool:
        for a in range(2, depth + 1):
            res = pool.map(classify, [(M, a, r, late, descent_only) for r in classes],
                           chunksize=256)
            still = []
            for r, x in zip(classes, res):
                if x is None:
                    still.append(r)
                else:
                    kinds[x[1]] += 1
                    dens[x[1]] += Fraction(1, M)
                    exceptions.extend(r + M * t for t in range(x[0]))
            print("a=%2d M=%9d open=%7d  %.4f %% of integers  %.3f %% of rebels"
                  % (a, M, len(still), 100 * len(still) / M, 600 * len(still) / M))
            if a < depth:
                classes = [s for r in still for s in (r, r + M)]
                M *= 2
            else:
                classes = still
    print("conquered classes: %d (descent %d, visit %d, ancestor %d)"
          % (sum(kinds), kinds[0], kinds[1], kinds[2]))
    print("density conquered, in percent of all integers: descent %.6f %%, visit %.6f %%, ancestor %.6f %%"
          % tuple(100 * float(d) for d in dens))
    if late:
        bad = [N for N in exceptions if not drops_below(N)]
        print("members checked one by one: %d | without descent: %s" % (len(exceptions), bad))
    print("final modulus %d, open residues %d, smallest: %s"
          % (M, len(classes), sorted(classes)[:12]))
    print("time %.1f s" % (time.time() - t_start))
    if out:
        with open(out, "w") as f:
            f.write("\n".join(str(r) for r in sorted(classes)) + "\n")


if __name__ == "__main__":
    main()
