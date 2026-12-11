import sys
M = 300000
def h(x):
    s = 0
    while x != 1:
        x = 3*x+1 if x & 1 else x >> 1
        s += 1
    return s
H = [0, 0] + [h(x) for x in range(2, M + 2)]
A078417 = [m for m in range(1, M + 1) if H[m] == H[m + 1]]
def meet(m):
    x, y, k = m, m + 1, 0
    while x != y:
        x = 3*x+1 if x & 1 else x >> 1
        y = 3*y+1 if y & 1 else y >> 1
        k += 1
    return k
times = [meet(m) for m in A078417]
b = [int(l.split()[1]) for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
print("A400983 b-file terms:", len(b), "agree with recomputation:", times[:len(b)] == b)
least = {}
for m, k in zip(A078417, times):
    least.setdefault(k, m)
c = {int(l.split()[0]): int(l.split()[1]) for l in open(sys.argv[2]) if l[0] != '#'}
ok = all(c[k] == m for k, m in least.items() if k in c)
print("least m found below", M, "for", len(least), "values of n; all agree with the C search:", ok)
print("n with least m <= M:", sorted(least)[:12], "...")
