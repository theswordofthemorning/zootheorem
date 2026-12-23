"""Exact finite illustrations for Relative clock residues. Standard library only."""
from collections import Counter
from math import lcm

def first(x):
    """Return first positive-or-zero T date at 1, odd count and balance."""
    d = w = 0
    while x != 1:
        if d >= 2000:
            raise ArithmeticError("first arrival not verified within 2000 steps")
        d += 1
        if x % 2:
            x = 3*x+1
            w += 1
        x //= 2
    return d, w, d-2*w

def main():
    p, q = first(90), first(91)
    if (p,q) != ((13,4,5),(59,33,-7)):
        raise ArithmeticError((p,q))
    delta = abs(p[2]-q[2])
    clocks = [c for c in range(delta) if delta % (c+2) == 0]
    print("First arrivals (T, odds, balance)", p, q)
    print("Admissible clocks", clocks)
    if clocks != [0,1,2,4,10] or lcm(*(c+2 for c in clocks)) != 12:
        raise ArithmeticError(clocks)
    hist = Counter()
    for x in range(1,65537):
        d,w,a = first(x)
        if (d % 2, (d+w) % 3) != (a % 2,a % 3):
            raise ArithmeticError((x,d,w))
        hist[a%6] += 1
        if x in (256,4096,65536):
            print(x, *(hist[i] for i in range(6)))

if __name__ == "__main__":
    main()
