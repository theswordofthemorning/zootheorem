#!/usr/bin/env python3
"""Compila desde cero, en orden de dependencias, los módulos Lean del laboratorio
extraídos de un commit (git archive), sin tocar el repositorio original.

Uso: python3 compilar.py RAIZ_DEPURACION SALIDA Modulo1 Modulo2 ...

Resolución de nombres (la misma regla que comprobar_cruce.py del laboratorio):
Perdices* -> perdices20261007, Casa* -> casa20261004, el resto se busca en
cst20260930, pandas20260930, gao20260920/formal, gao20260920 y luego en todo
depuracion/. Mathlib viene del proyecto Lake gao20260920/formal (lake env).
Escribe un registro por módulo en SALIDA/registro.txt.
"""
import os
import re
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(sys.argv[1]).resolve()
SALIDA = Path(sys.argv[2]).resolve()
OBJETIVOS = sys.argv[3:]
FORMAL = RAIZ / 'gao20260920' / 'formal'
LAKE = str(Path.home() / '.elan' / 'bin' / 'lake')
PRIORIDAD = ['cst20260930', 'pandas20260930', 'gao20260920/formal', 'gao20260920',
             'frente20260910']

indice = {}
for p in RAIZ.rglob('*.lean'):
    if '.lake' in p.parts or 'sesion_original' in p.parts or 'borradores' in p.parts:
        continue
    indice.setdefault(p.stem, []).append(p)


def fuente_de(nombre):
    if nombre.startswith('Perdices'):
        return RAIZ / 'perdices20261007' / (nombre + '.lean')
    if nombre.startswith('Casa'):
        return RAIZ / 'casa20261004' / (nombre + '.lean')
    for carpeta in PRIORIDAD:
        p = RAIZ / carpeta / (nombre + '.lean')
        if p.exists():
            return p
    cands = indice.get(nombre, [])
    if len(cands) == 1:
        return cands[0]
    if not cands:
        return None
    raise SystemExit(f'nombre ambiguo {nombre}: {cands}')


def imports(p):
    texto = p.read_text(encoding='utf-8')
    out = []
    for linea in re.findall(r'^import (.+)$', texto, re.MULTILINE):
        out += linea.split()
    return out


orden, visto = [], {}


def visitar(nombre):
    if nombre in visto:
        if visto[nombre] == 'gris':
            raise SystemExit(f'ciclo en {nombre}')
        return
    p = fuente_de(nombre)
    if p is None:
        if not nombre.startswith(('Mathlib', 'Init', 'Lean', 'Std', 'Batteries', 'Aesop', 'Qq', 'Plausible')):
            raise SystemExit(f'no encuentro el módulo {nombre}')
        visto[nombre] = 'externo'
        return
    visto[nombre] = 'gris'
    for d in imports(p):
        visitar(d)
    visto[nombre] = 'negro'
    orden.append((nombre, p))


for o in OBJETIVOS:
    visitar(o)

SALIDA.mkdir(parents=True, exist_ok=True)
entorno = dict(os.environ)
entorno['LEAN_PATH'] = str(SALIDA) + os.pathsep + entorno.get('LEAN_PATH', '')
registro = open(SALIDA / 'registro.txt', 'a', encoding='utf-8')
total = time.time()
TRABAJOS = int(os.environ.get('TRABAJOS', '4'))
deps = {n: [d for d in imports(p) if visto.get(d) == 'negro'] for n, p in orden}
fuente = dict(orden)
hecho, fallo = set(), []


def compilar(nombre):
    p = fuente[nombre]
    objeto = SALIDA / (nombre + '.olean')
    if objeto.exists() and (SALIDA / (nombre + '.ok')).exists():
        return nombre, 0, f'= {nombre} (ya compilado)'
    t = time.time()
    r = subprocess.run([LAKE, 'env', 'lean', '-R', str(p.parent), '-o', str(objeto),
                        '-i', str(SALIDA / (nombre + '.ilean')), str(p)],
                       cwd=FORMAL, env=entorno, capture_output=True, text=True)
    salida = r.stdout + r.stderr
    (SALIDA / (nombre + '.salida.txt')).write_text(salida, encoding='utf-8')
    sorry = "declaration uses 'sorry'" in salida
    linea = (f'{nombre}\t{p.relative_to(RAIZ)}\trc={r.returncode}\t{time.time()-t:.1f}s'
             f'\tsorry={sorry}\tsorryAx={"sorryAx" in salida}')
    if r.returncode == 0:
        (SALIDA / (nombre + '.ok')).write_text(linea + '\n')
    else:
        linea += '\n' + salida[-3000:]
    return nombre, r.returncode, linea


from concurrent.futures import ThreadPoolExecutor, FIRST_COMPLETED, wait
pendientes = [n for n, _ in orden]
en_curso = {}
with ThreadPoolExecutor(max_workers=TRABAJOS) as ex:
    while pendientes or en_curso:
        listos = [n for n in pendientes if all(d in hecho for d in deps[n])]
        for n in listos[:max(0, TRABAJOS - len(en_curso))]:
            pendientes.remove(n)
            en_curso[ex.submit(compilar, n)] = n
        if not en_curso:
            break
        terminados, _ = wait(list(en_curso), return_when=FIRST_COMPLETED)
        for f in terminados:
            del en_curso[f]
            nombre, rc, linea = f.result()
            print(linea, flush=True)
            registro.write(linea + '\n')
            registro.flush()
            if rc == 0:
                hecho.add(nombre)
            else:
                fallo.append(nombre)
        if fallo:
            pendientes = []
print(f'{len(orden)} módulos en el cierre; {len(hecho)} compilados; fallos: {fallo}; {time.time()-total:.0f}s')
sys.exit(1 if fallo else 0)
