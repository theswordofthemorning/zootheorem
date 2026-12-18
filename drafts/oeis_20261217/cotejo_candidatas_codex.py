# Independent check of the two lab candidates: own implementation.
import sys
N = int(sys.argv[1]); bdir = sys.argv[2]
T = lambda x: x//2 if x % 2 == 0 else (3*x+1)//2
first = {1: 0, 2: 0}          # earliest time any m < n visits v (m=1,2 cycle)
a = {}; B = []
for n in range(2, N+1):
    if n > 2:
        pass
    x, i, low = n, 0, n
    while True:
        x = T(x); i += 1
        low = min(low, x)
        f = first.get(x)
        if f is not None and f <= i:
            a[n] = i
            if low >= n: B.append(n)
            break
        if i > 10000: raise SystemExit(f'no date for {n}')
    # record n's own orbit (time 0 = n itself) until it reaches 1
    x, j = n, 0
    while True:
        if first.get(x, 10**9) > j: first[x] = j
        if x == 1: break
        x = T(x); j += 1
ba = dict(map(int, l.split()) for l in open(bdir+'/b_primer_encuentro.txt'))
bb = [int(l.split()[1]) for l in open(bdir+'/b_antes_del_descenso.txt')]
print('A agrees n=2..%d:' % N, all(ba[n] == a[n] for n in range(2, N+1)), ' max', max(a.values()))
print('B agrees up to %d:' % N, [t for t in bb if t <= N] == B, ' count', len(B))
print('A first 40:', ','.join(str(a[n]) for n in range(2, 42)))
print('B first 32:', ','.join(map(str, B[:32])))
