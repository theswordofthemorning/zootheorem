"""Trae tu número: qué dice el zoo de un entero positivo cualquiera.

    python3 zoo/numero.py 27
    python3 zoo/numero.py 2^61-1
    python3 zoo/numero.py 27 --en              en inglés
    python3 zoo/numero.py 27 --tope 50         con otro límite de pasos

Todo se calcula en el momento, con enteros exactos. Si el camino no llega a 1 antes del tope, el
resultado es «no concluyente»: no es un contraejemplo.
"""

import argparse
import re
import sys
from fractions import Fraction

sys.dont_write_bytecode = True

from ingles import decimales
from nucleo import M, REPO, T, C, dec, exige, padres, v2

TOPE = 100000
EXACTO = 20000      # hasta aquí se recorren todos los números menores
VISITA = 16         # por encima, sólo visitantes de hasta tantos pasos
FANTASMAS = {-1: (-1,), -5: (-5, -7, -10), -17: (-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34)}


def lee_numero(texto):
    """27, 2^61-1 o 3^20+5."""
    m = re.fullmatch(r"(\d+)(?:(?:\^|\*\*)(\d+))?(?:([+-])(\d+))?", texto.replace(" ", ""))
    if not m or int(m[2] or 1) > 5000 or len(m[1]) > 1500:
        raise ValueError(texto)
    n = int(m[1]) ** int(m[2] or 1) + (int(m[4]) * (-1 if m[3] == "-" else 1) if m[3] else 0)
    if n < 1:
        raise ValueError(texto)
    return n


def recorre(n, tope):
    """El camino de n con T hasta 1, o None si no cabe en el tope."""
    r = [n]
    while r[-1] != 1:
        if len(r) > tope:
            return None
        r.append(T(r[-1]))
    return r


def altura(n, tope):
    """(multiplicaciones, divisiones) con C hasta llegar a 1."""
    v = recorre(n, tope)
    if v is None:
        return None
    i = sum(x % 2 for x in v[:-1])
    return i, len(v) - 1


def primer_menor(n, v):
    """Primer paso en que n pisa el camino de un número menor: (paso, valor, menor, pasos del menor, si es seguro)."""
    if n <= EXACTO:
        dueño = {}
        for m in range(1, n):
            x, k = m, 0
            while x not in dueño:
                dueño[x] = (m, k)
                x, k = T(x), k + 1
        paso = next(j for j, x in enumerate(v) if x in dueño)
        return paso, v[paso], *dueño[v[paso]], True
    for paso, y in enumerate(v):
        capa = [y]
        for k in range(VISITA + 1):
            menores = [m for m in capa if m < n]
            if menores:
                return paso, y, min(menores), k, False
            capa = [a for x in capa for a in [2 * x] + ([(2 * x - 1) // 3] if x % 3 == 2 else [])]
    return None


def van(n, es, ing=None):
    """1 paso, 2 pasos. En inglés, 1 step, 2 steps."""
    if ing:
        return f"{n} {ing if n == 1 else ing + 's'}"
    return f"{n} {es if n == 1 else es + ('es' if es[-1] == 'n' else 's')}".replace("iónes", "iones")


def corto(x):
    s = str(x)
    return s if len(s) <= 16 else f"{s[:6]}…{s[-4:]} ({len(s)} cifras)"


def tira(v):
    return " → ".join(map(corto, v)) if len(v) <= 14 else " → ".join(map(corto, v[:8])) + " → … → " + " → ".join(map(corto, v[-4:]))


def ficha(n, en=False, tope=TOPE):
    """Las líneas de la ficha de n."""
    def di(es, ing):
        r.append(decimales(ing).replace(" cifras)", " digits)") if en else es)

    def ve(ruta, es, ing):
        carpeta, nombre = ruta.split("/")
        otra = {"fichas": "en/cards", "pabellones": "en/pavilions"}[carpeta]
        nombre_en = {"metodo": "method", "constantes": "constants"}.get(nombre, nombre)
        enlaces.append(f"  {f'zoo/{otra}/{nombre_en}.md':<30} {ing}" if en else f"  {f'zoo/{carpeta}/{nombre}.md':<30} {es}")

    r, enlaces = [], []
    v = recorre(n, tope)
    if v is None:
        di(f"No concluyente: el {corto(n)} no llega a 1 en {tope} pasos de T.", f"Inconclusive: {corto(n)} does not reach 1 within {tope} steps of T.")
        di("Quedarse sin pasos no es un contraejemplo. Prueba con un --tope mayor.", "Running out of steps is not a counterexample. Try a larger --tope.")
        return r
    if n == 1:
        di("El 1 es la raíz del árbol. Con T da la vuelta 1 → 2 → 1, y todos los demás caminos conocidos acaban en él.",
           "1 is the root of the tree. With T it goes round 1 → 2 → 1, and every other known path ends at it.")
        return r
    i, d = sum(x % 2 for x in v[:-1]), len(v) - 1
    pico = max(v[:-1] + [3 * x + 1 for x in v[:-1] if x % 2])
    di(f"El {corto(n)}", corto(n))
    r.append("")
    di(f"Su camino con T: {tira(v)}", f"Its path with T: {tira(v)}")
    di(f"Llega a 1 en {van(i + d, 'paso')} de C: {van(i, 'multiplicación')} y {van(d, 'división')}. Con T: {van(d, 'paso')}.",
       f"It reaches 1 in {van(i + d, '', 'step')} of C: {van(i, '', 'multiplication')} and {van(d, '', 'halving')}. With T: {van(d, '', 'step')}.")
    di(f"Lo más alto que sube, con C: {corto(pico)}.", f"The highest it climbs, with C: {corto(pico)}.")
    r.append("")

    resto, t, suyos = n % M, n // M, padres()
    lista = (REPO / "zenodo/raton/verificacion/lista_abiertas_lean_eval.txt").read_text()
    antes = {int(x) for x in re.findall(r"\d+", lista[lista.index("["):lista.index("]")])}
    exige(len(antes) == 6815 and suyos < antes, "numero: la lista de familias")
    di(f"Su familia: resto {resto} módulo {M}, miembro {corto(t)}.", f"Its family: remainder {resto} modulo {M}, member {corto(t)}.")
    if resto in suyos:
        di("Es uno de los 6800 padres: nadie tiene todavía una regla que valga para toda esa familia.", "It is one of the 6800 parents: nobody has a rule yet that holds for that whole family.")
        ve("fichas/zorro", "los padres y la cacería de uno", "the parents, and the hunt for one")
    elif resto in antes:
        di("Es una de las 15 familias que se cerraron en la fase 3: cada miembro tiene un compañero menor.", "It is one of the 15 families closed in phase 3: every member has a smaller partner.")
        ve("fichas/zorro", "cómo se cerraron las quince", "how the fifteen were closed")
    else:
        di("Es una de las 583009 familias que cierra la tabla del Ratón: cada miembro mayor que 1 tiene un compañero menor.", "It is one of the 583009 families closed by the Mouse's table: every member above 1 has a smaller partner.")
        ve("fichas/raton", "la tabla que cierra esa familia", "the table that closes that family")

    baja = next(k for k, x in enumerate(v) if x < n)
    di(f"Baja de sí mismo en el paso {baja} de T, al llegar a {corto(v[baja])}.", f"It drops below itself at step {baja} of T, on reaching {corto(v[baja])}.")
    cita = primer_menor(n, v)
    paso, y, m, k, seguro = cita
    ambito = ("", "") if seguro else (f" Sólo se han mirado visitantes de hasta {VISITA} pasos.", f" Only visitors of up to {VISITA} steps were examined.")
    di(f"Primer encuentro con un número menor: en el paso {paso}, en el {corto(y)}, por donde pasa el {corto(m)} tras {van(k, 'paso')}.{ambito[0]}",
       f"First meeting with a smaller number: at step {paso}, at {corto(y)}, which {corto(m)} visits after {van(k, '', 'step')}.{ambito[1]}")
    r.append("")

    w = recorre(n + 1, tope)
    if w:
        junta = next((j for j, (a, b) in enumerate(zip(v, w)) if a == b), None)
        if junta is not None:
            di(f"Con su vecino, el {corto(n + 1)}: se juntan en el paso {junta} de T, en el {corto(v[junta])}.", f"With its neighbour, {corto(n + 1)}: they merge at step {junta} of T, at {corto(v[junta])}.")
            ve("fichas/vacas", "contar vecinos que se juntan", "counting neighbours that merge")
        else:
            di(f"Con su vecino, el {corto(n + 1)}: llega uno de los dos a 1 sin que hayan coincidido a la misma hora.", f"With its neighbour, {corto(n + 1)}: one of them reaches 1 before they ever agree at the same time.")
    suya, a, b, tramo = i + d, n, n, 500 if n.bit_length() < 1000 else 40
    while a > 1 and b - a < tramo and (h := altura(a - 1, tope)) and sum(h) == suya:
        a -= 1
    while b - a < tramo and (h := altura(b + 1, tope)) and sum(h) == suya:
        b += 1
    if b > a:
        di(f"Está en una fila de {b - a + 1}{' o más' if b - a >= tramo else ''} números seguidos con la misma altura: del {corto(a)} al {corto(b)}.", f"It is in a run of {b - a + 1}{' or more' if b - a >= tramo else ''} consecutive numbers with the same height: from {corto(a)} to {corto(b)}.")
        ve("fichas/alpacas", "filas de la misma altura", "runs of equal height")
    else:
        di("Ninguno de sus dos vecinos tiene su misma altura.", "Neither of its two neighbours has the same height.")
    res = Fraction(2 ** d, 3 ** i * n)
    di(f"Residuo, lo que pesan todos sus «+1»: {dec(float(res), 6)}. El mayor conocido es el del 993, 1,253142.", f"Residue, the weight of all its “+1”: {dec(float(res), 6)}. The largest known is that of 993, 1.253142.")
    if res > Fraction(6, 5):
        ve("fichas/pandas", "qué mide el residuo", "what the residue measures")
    copia, x = max((v2(n - x), x) for ciclo in FANTASMAS.values() for x in ciclo)
    raiz = next(c for c, ciclo in FANTASMAS.items() if x in ciclo)
    if copia >= 3:
        di(f"Imita al ciclo negativo de −{-raiz} durante {copia} pasos: hace los mismos pares e impares que el −{-x}.", f"It imitates the negative cycle of −{-raiz} for {copia} steps: it makes the same evens and odds as −{-x}.")
        ve("fichas/camaleonas", "imitar a los números negativos", "imitating the negative numbers")
    if n % 12 in (3, 7):
        ve("fichas/vicunas", f"es {n % 12} módulo 12, una de las dos clases que bastan", f"it is {n % 12} modulo 12, one of the two classes that are enough")
    if (n + 1) & n == 0:
        ve("fichas/murcielagas", "es un número de Mersenne", "it is a Mersenne number")
    e = next((p for p in (n + 1, n + 2) if p & (p - 1) == 0 and p.bit_length() % 2 == 1 and p > 4), None)
    if e:
        ve("fichas/conejas", "pertenece a la familia de las Conejas", "it belongs to the family of the Rabbits")
    r.append("")
    di("Fichas que hablan de números como él:", "Cards about numbers like this one:")
    return r + enlaces


def main():
    p = argparse.ArgumentParser(description="Qué dice el zoo de un número.")
    p.add_argument("numero", help="un entero positivo, o algo como 2^61-1")
    p.add_argument("--en", action="store_true", help="in English")
    p.add_argument("--tope", type=int, default=TOPE, help="máximo de pasos de T")
    o = p.parse_args()
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    try:
        n = lee_numero(o.numero)
    except ValueError:
        raise SystemExit("I need a positive integer, such as 27 or 2^61-1." if o.en else "Necesito un entero positivo, como 27 o 2^61-1.")
    print("\n".join(ficha(n, o.en, o.tope)))


if __name__ == "__main__":
    main()
