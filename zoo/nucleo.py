"""Piezas comunes de los ejemplos del zoo. Sólo biblioteca estándar.

T  atajo:    n/2 si n es par, (3n+1)/2 si es impar.
C  clásico:  n/2 si n es par, 3n+1 si es impar.
La cadena (k, c) describe a dos viajeros {v, 3^k v + c}. El ancla es v.
"""

import json
import re
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent
M = 589824
VITRINAS = {}


def vitrina(grupo):
    def guarda(f):
        VITRINAS[f.__name__] = (grupo, f)
        return f
    return guarda


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def camino(n, pasos, mapa=T):
    r = [n]
    for _ in range(pasos):
        n = mapa(n)
        r.append(n)
    return r


def hasta_uno(n, mapa=T):
    r = [n]
    while n != 1:
        n = mapa(n)
        r.append(n)
    return r


def flecha(valores):
    return " → ".join(str(v) for v in valores)


def dec(x, cifras=4):
    return f"{x:.{cifras}f}".replace(".", ",").replace("-", "−")


def exige(condicion, texto):
    """Un ejemplo que no se cumple debe detener el programa."""
    if not condicion:
        raise SystemExit("FALLA: " + texto)


def v2(n):
    exige(n != 0, "v2 de cero")
    return (n & -n).bit_length() - 1


def fusion(x, y, tope):
    """Primera coincidencia a tiempo común: (paso, impares x, impares y, mixtos)."""
    a = b = mixtos = 0
    for t in range(1, tope + 1):
        mixtos += (x - y) % 2
        a += x % 2
        b += y % 2
        x, y = T(x), T(y)
        if x == y:
            return t, a, b, mixtos
    return None


def transicion(k, c, bit):
    """Un paso de la cadena de Leonas. None significa fusión."""
    if k == 0:
        if c % 2 == 0:
            return (0, c // 2) if bit == 0 else (0, 3 * c // 2)
        return (1, (3 * c + 1) // 2) if bit == 0 else (1, (1 - 3 * c) // 2)
    if c % 2 == 0:
        return (k, c // 2) if bit == 0 else (k, (3 * c + 1 - 3 ** k) // 2)
    if bit == 0:
        return (k + 1, (3 * c + 1) // 2)
    if k >= 2:
        return (k - 1, (c - 3 ** (k - 1)) // 2)
    if c == 1:
        return None
    return (0, abs((c - 1) // 2))


def transicion_mod(k, c, bit):
    """La cadena modificada: en (1,1) siempre rebota a (2,2)."""
    if (k, c) == (1, 1):
        return (2, 2)
    return transicion(k, c, bit)


def capas(inicio, pasos, regla=transicion):
    """Capa t: cuántas palabras de t bits dejan vivo cada estado, y las fusiones nuevas."""
    estados = Counter({inicio: 1})
    yield 0, estados, 0
    for t in range(1, pasos + 1):
        otra, nuevas = Counter(), 0
        for (k, c), n in estados.items():
            for bit in (0, 1):
                s = regla(k, c, bit)
                if s is None:
                    nuevas += n
                else:
                    otra[s] += n
        estados = otra
        yield t, estados, nuevas


def acumuladas(inicio, pasos):
    """Clases módulo 2^t ya fusionadas a los t pasos."""
    total, r = 0, [0]
    for t, _, nuevas in capas(inicio, pasos):
        if t:
            total = 2 * total + nuevas
            r.append(total)
    return r


def palabra_corta(k, c, tope=40):
    """La palabra más corta que fusiona desde (k, c), por anchura."""
    frontera, vistos = {(k, c): ""}, {(k, c)}
    for _ in range(tope):
        otra = {}
        for (a, b), w in frontera.items():
            for bit in (0, 1):
                s = transicion(a, b, bit)
                if s is None:
                    return w + str(bit)
                if s not in vistos:
                    vistos.add(s)
                    otra[s] = w + str(bit)
        frontera = otra
    raise SystemExit("sin palabra en el tope")


def serie_publicada(nombre):
    """Lee un b-file de seqs/."""
    r = {}
    for linea in (REPO / "seqs" / nombre).read_text().splitlines():
        if linea and not linea.startswith("#"):
            n, a = linea.split()[:2]
            r[int(n)] = int(a)
    return r


def ancla(titulo):
    """El identificador que GitHub da a un título."""
    return re.sub(r"[^\w\- ]", "", titulo.strip().lower()).replace(" ", "-")


def padres():
    """Los 6800 restos módulo M que siguen abiertos."""
    return {int(x) for x in (REPO / "zenodo/fase5_20261222/suplemento/padres.txt").read_text().split()}


def publicados(nombre):
    """Los términos de una secuencia, tal como están en la OEIS."""
    datos = json.loads((AQUI / "pabellones.json").read_text(encoding="utf-8"))
    return next(s["terminos"] for s in datos["secuencias"] if s["id"] == nombre)


def equilibradas(q, n):
    """Restos r mod 2^n cuyo camino coincide con el de r+1 en el paso n, con los mismos impares."""
    def final(x):
        w = 0
        for _ in range(n):
            if x % 2:
                x, w = (q * x + 1) // 2, w + 1
            else:
                x //= 2
        return x, w
    f = [final(r) for r in range(2 ** n + 1)]
    return [r for r in range(2 ** n) if f[r] == f[r + 1]]
