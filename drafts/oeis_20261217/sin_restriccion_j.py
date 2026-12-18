# Same sequence without the restriction j <= i: least i>=1 with T^i(n) on the orbit of some m<n.
import sys
N = int(sys.argv[1])
T = lambda x: x//2 if x % 2 == 0 else (3*x+1)//2
first = {1: 0, 2: 0}
a = {}; b = {}
for n in range(2, N+1):
    x, i = n, 0
    ra = rb = None
    while ra is None:
        x = T(x); i += 1
        f = first.get(x)
        if f is not None:
            if rb is None: rb = i
            if f <= i: ra = i
    a[n], b[n] = ra, rb
    x, j = n, 0
    while True:
        if first.get(x, 10**9) > j: first[x] = j
        if x == 1: break
        x = T(x); j += 1
diff = [n for n in range(2, N+1) if a[n] != b[n]]
print('n with different value (j<=i vs any j):', len(diff), 'first:', [(n, a[n], b[n]) for n in diff[:8]])
