"""Reuse modules already compiled in another commit when the sources match.

Usage: python3 reutilizar.py RAIZ_NUEVA SALIDA_NUEVA RAIZ_VIEJA SALIDA_VIEJA Mod1 Mod2...

A module is reused only if its source is byte-identical (SHA-256) in both
trees, it compiled cleanly in the old output (.ok), and every module it
imports is also reused. The reused part is therefore a sub-DAG compiled in
one consistent build, with the same toolchain and Mathlib. Copies its
.olean/.ilean, writes a .ok that says it was reused, and removes the .ok of
the modules of the closure that cannot be reused, so compilar.py compiles
them against the reused oleans.
"""
import hashlib
import pathlib
import re
import shutil
import sys

PRIORIDAD = ['cst20260930', 'pandas20260930', 'gao20260920/formal', 'gao20260920', 'frente20260910']


def indice(raiz):
    idx = {}
    for d in PRIORIDAD:
        for p in sorted((raiz / d).glob('*.lean')):
            idx.setdefault(p.stem, p)
    return idx


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


nueva, sal_n, vieja, sal_v = map(pathlib.Path, sys.argv[1:5])
raices = sys.argv[5:]
A, B = indice(nueva), indice(vieja)
importa, visto, pila = {}, set(), list(raices)
while pila:
    n = pila.pop()
    if n in visto or n not in A:
        continue
    visto.add(n)
    importa[n] = [m for m in re.findall(r'^import\s+(\S+)', A[n].read_text(encoding='utf-8'), re.M) if m in A]
    pila += importa[n]

memo = {}


def reutilizable(n):
    if n not in memo:
        memo[n] = False
        memo[n] = (n in B and sha(A[n]) == sha(B[n]) and (sal_v / (n + '.ok')).exists()
                   and all(reutilizable(d) for d in importa[n]))
    return memo[n]


sal_n.mkdir(exist_ok=True)
reu = sorted(n for n in visto if reutilizable(n))
for n in reu:
    for ext in ('.olean', '.ilean'):
        shutil.copy2(sal_v / (n + ext), sal_n / (n + ext))
    (sal_n / (n + '.ok')).write_text(f'{n}\treutilizado de {sal_v.name}\tsha256={sha(A[n])}\n')
quitar = [n for n in visto if n not in reu and (sal_n / (n + '.ok')).exists()]
for n in quitar:
    (sal_n / (n + '.ok')).unlink()
with open(sal_n / 'reutilizados.txt', 'w') as f:
    for n in reu:
        f.write(f'{n}\t{A[n].relative_to(nueva)}\tsha256={sha(A[n])}\n')
print(f'cierre {len(visto)}; reutilizados {len(reu)}; por compilar {len(visto) - len(reu)}; '
      f'.ok retirados {len(quitar)}')
