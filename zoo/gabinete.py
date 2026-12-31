"""Los cálculos de las constantes, de los errores y de las preguntas abiertas.

Se ejecutan desde vitrinas.py. Cada uno exige que salga lo que dice la página.
"""

from functools import cache
from math import log, log2, prod, sqrt

from nucleo import M, REPO, T, C, camino, dec, equilibradas, exige, flecha, hasta_uno, padres, serie_publicada, v2, vitrina

LOG3 = log2(3)


@cache
def cuenta_bajadas(pasos):
    """Restos módulo 2^k que cruzan por primera vez en el paso k, y los que aún no han cruzado.

    Cruzar es que 3^impares < 2^pasos. Con T, cada palabra de pares e impares es un resto distinto.
    """
    vivos, cruces, quedan = {0: 1}, {}, {0: 1}
    for k in range(1, pasos + 1):
        sigue = {}
        for w, c in vivos.items():
            for w2 in (w, w + 1):
                if 3 ** w2 < 2 ** k:
                    cruces[k] = (w2, cruces.get(k, (0, 0))[1] + c)
                else:
                    sigue[w2] = sigue.get(w2, 0) + c
        vivos = sigue
        quedan[k] = sum(vivos.values())
    return cruces, quedan


def residuo(n):
    """(impares, divisiones) del camino de n con C hasta llegar a 1. Res(n) = 2^d / (3^i · n)."""
    v = hasta_uno(n, C)
    i = sum(x % 2 for x in v[:-1])
    return i, len(v) - 1 - i


@cache
def residuos(tope):
    """Parejas (Res(n), n) de los impares 1 < n < tope, de mayor a menor. Res(2n) = Res(n), así que bastan los impares."""
    memoria, r = {1: (0, 0)}, []
    for n in range(3, tope, 2):
        pila, x = [], n
        while x not in memoria:
            pila.append(x)
            x = C(x)
        i, d = memoria[x]
        while pila:
            x = pila.pop()
            i, d = i + x % 2, d + 1 - x % 2
            if x < 4 * tope:
                memoria[x] = (i, d)
        r.append((2.0 ** (d - i * LOG3) / n, n))
    return sorted(r, reverse=True)


# ──────────────────────────────── Las constantes ────────────────────────────────


@vitrina("constantes")
def c_equilibrio():
    v = hasta_uno(7, C)[:14]
    i = sum(x % 2 for x in v[:-1])
    exige(3 ** 5 < 2 ** 8 and 3 ** 12 > 2 ** 19 and (i, len(v) - 1 - i, v[-1]) == (5, 8, 8), "c_equilibrio")
    return ["Las potencias de 3 y de 2 se acercan, pero nunca coinciden:",
            f"3^5 = {3 ** 5}      2^8 = {2 ** 8}      8/5 = {dec(8 / 5)}",
            f"3^12 = {3 ** 12}   2^19 = {2 ** 19}   19/12 = {dec(19 / 12)}",
            "El 7 con C, tras 5 multiplicaciones y 8 divisiones:", flecha(v),
            f"8/5 pasa del equilibrio, y 8 no es menor que 7."]


@vitrina("constantes")
def c_paso():
    def media(q):
        suma = 0
        for n in range(2 ** 20, 2 ** 20 + 2 ** 10):
            x = n
            for _ in range(10):
                x = x // 2 if x % 2 == 0 else (q * x + 1) // 2
            suma += log(x / n)
        return 2.718281828459045 ** (suma / 2 ** 10 / 10)
    m3, m5 = media(3), media(5)
    vuelta = [13]
    while len(vuelta) == 1 or vuelta[-1] != 13:
        vuelta.append(vuelta[-1] // 2 if vuelta[-1] % 2 == 0 else (5 * vuelta[-1] + 1) // 2)
    exige(dec(m3) == dec(sqrt(3) / 2) and dec(m5) == dec(sqrt(5) / 2), "c_paso")
    return ["Diez pasos de cada uno de los 1024 números desde 2^20. Media geométrica de lo que multiplica un paso:",
            f"3n + 1:  {dec(m3)}   y √3/2 = {dec(sqrt(3) / 2)}", f"5n + 1:  {dec(m5)}   y √5/2 = {dec(sqrt(5) / 2)}",
            "Con 5n + 1 la media sube, y aun así hay quien vuelve a su sitio:", flecha(vuelta)]


@vitrina("constantes")
def c_escalera():
    def medias(base, salto):
        ln = i = t = 0
        for j in range(6000):
            n = base + salto * j
            ln += log(n)
            while n != 1:
                i += n % 2
                t += 1
                n = T(n)
        return ln / 6000, i / 6000, t / 6000
    a, b = medias(2 ** 30, 1048583), medias(2 ** 60, 1048583 * 2 ** 30 + 1)
    ancho = b[0] - a[0]
    si, st = (b[1] - a[1]) / ancho, (b[2] - a[2]) / ancho
    teoria = 1 / log(4 / 3)
    exige(abs(si / teoria - 1) < 0.02 and abs(st / (2 * teoria) - 1) < 0.02, "c_escalera")
    return ["Se miden 6000 caminos desde 2^30 y otros 6000 desde 2^60, y se mira cuánto crece la media por unidad de ln n.",
            "              medido    la constante",
            f"impares       {dec(si, 3):>6}    {dec(teoria, 3)}", f"pasos de T    {dec(st, 3):>6}    {dec(2 * teoria, 3)}", f"pasos de C    {dec(si + st, 3):>6}   {dec(3 * teoria, 3)}",
            "Los pasos de C son los de T más los impares, porque C hace el 3n + 1 y la división por separado."]


@vitrina("constantes")
def c_wagon():
    cruces, quedan = cuenta_bajadas(1000)
    r, suma = [], 0
    for k in range(1, 1001):
        if k in cruces:
            w, c = cruces[k]
            suma += (k + w) * (c / 2 ** k)
        if k in (10, 100, 1000):
            r.append(f"hasta {k:>4} pasos de T: {dec(2 * suma - 1, 6)}   sin bajar todavía: " + ("casi ninguno" if k == 1000 else f"{dec(200 * quedan[k] / 2 ** k, 2)} %"))
    baja = next(i for i, x in enumerate(hasta_uno(27, C)) if x < 27)
    exige(dec(suma, 6) == "5,238978" and dec(2 * suma - 1, 12) == "9,477955556559" and baja == 96, "c_wagon")
    return ["Se suman los pasos de C de cada grupo de restos impares por la parte de números que le toca:"] + r + [
        f"Con los pares dentro, que bajan en 1 paso, la media de todos es {dec(suma, 3)}. El 27 tarda {baja} pasos de C en bajar de 27."]


@vitrina("constantes")
def c_dos():
    n, veces, total = 2 ** 16, {}, 0
    for x in range(1, n, 2):
        v = v2(3 * x + 1)
        veces[v] = veces.get(v, 0) + 1
        total += v
    exige([veces[i] for i in (1, 2, 3)] == [2 ** 14, 2 ** 13, 2 ** 12] and dec(total / 2 ** 15, 3) == "2,000", "c_dos")
    pares = [residuo(x) for x in range(3, 60000, 2)]
    cocientes = sum(d / i for i, d in pares) / len(pares)
    exige(dec(cocientes, 2) == "2,17", "c_dos")
    return [f"Los {2 ** 15} impares menores que 2^16, según cuántas veces se divide 3n + 1 entre 2:",
            "   ".join(f"{i}: {veces[i]}" for i in range(1, 7)) + "   …",
            f"Media: {dec(total / 2 ** 15, 3)}. Cada columna es la mitad de la anterior.",
            f"La media de los cocientes de cada camino, con los impares hasta 60000, da {dec(cocientes, 2)}."]


@vitrina("constantes")
def c_993():
    i, d = residuo(993)
    exige((i, d) == (32, 61), "c_993")
    lista = residuos(2 ** 17)[:4]
    exige([n for _, n in lista][0] == 993 and all(2 ** residuo(n)[1] * 3 ** 32 * 993 < 2 ** 61 * 3 ** residuo(n)[0] * n for _, n in lista[1:]), "c_993")
    return [f"Camino del 993 con C: {i} impares y {d} divisiones, así que Res(993) = 2^{d} / (3^{i} · 993).",
            "Los cuatro mayores residuos de impares por debajo de 2^17:"] + [f"   {n:>6}   {dec(x, 6)}" for x, n in lista]


@vitrina("constantes")
def c_everett():
    L = log(2) / log(10 / 3)
    hechas = arriba = primera = 0
    for n in range(3, 3000):
        x = n
        for k, v in enumerate(hasta_uno(n)[1:], 1):
            if k == 1:
                i, bajo = 0, False
            i += x % 2
            x = v
            if 10 ** i < 2 ** k * 3 ** i:
                hechas += 1
                exige(x < n, f"c_everett en {n}")
            elif x < n and not bajo:
                arriba += 1
                primera = primera or n
            bajo = bajo or x < n
    exige(dec(L, 5) == "0,57572", "c_everett")
    return [f"Se siguen con T los caminos de 3 a 2999 hasta llegar a 1. El listón es {dec(L, 5)}.",
            f"Momentos con menos impares que el listón: {hechas}. En todos, el número ya estaba por debajo de donde salió.",
            f"Al revés no vale: {arriba} números bajan por primera vez sin pasar aún el listón. El primero es el {primera}."]


@vitrina("constantes")
def c_mitad():
    exactos = sum(sum(x % 2 for x in camino(n, 12)[:-1]) for n in range(2 ** 12))
    exige(exactos == 2 ** 12 * 6, "c_mitad")
    i = t = 0
    for n in range(2, 2 ** 14):
        v = hasta_uno(n)[:-1]
        i, t = i + sum(x % 2 for x in v), t + len(v)
    return [f"Los {2 ** 12} restos módulo 2^12 dan 12 pasos de T cada uno: {2 ** 12 * 12} pasos, y {exactos} son impares. Justo la mitad.",
            f"Los caminos completos hasta 1 de los números menores que 2^14: {dec(100 * i / t, 1)} % de impares con T y {dec(100 * i / (i + t), 1)} % con C."]


@vitrina("constantes")
def c_43():
    a = serie_publicada("bfile_merging_classes_3x1.txt")
    exige([a[n] for n in range(1, 14)] == [len(equilibradas(3, n)) for n in range(1, 14)] and a[32] == 1871137623, "c_43")
    return ["Parejas n y n + 1 que ya se han juntado, contando n módulo 2^k:"] + [f"   k = {k:>2}   {a[k]:>10}   {dec(100 * a[k] / 2 ** k, 2):>5} %" for k in (4, 8, 13, 16, 24, 32)] + [
        "Hasta k = 13 se vuelven a contar aquí. Las demás son las publicadas en la OEIS."]


@vitrina("constantes")
def c_criba():
    p = 1 / LOG3
    h = -p * log2(p) - (1 - p) * log2(1 - p)
    quedan = cuenta_bajadas(1000)[1]
    exige(quedan[16] == 2114 and dec(h, 8) == "0,94995553", "c_criba")
    return ["Restos módulo 2^k que aún no han cruzado, escritos como 2^(x·k):"] + [f"   k = {k:>4}   x = {dec(log2(quedan[k]) / k, 4)}" for k in (16, 64, 250, 1000)] + [
        f"El límite es {dec(h, 4)}, y se tarda en llegar. Con k = 16 quedan {quedan[16]} restos de {2 ** 16}."]


@vitrina("constantes")
def c_filo():
    r = ["    q     √q/2     el 7 tras 300 pasos"]
    for q in (1, 3, 5, 7, 9):
        x = 7
        for _ in range(300):
            x = x // 2 if x % 2 == 0 else (q * x + 1) // 2
        r.append(f"    {q}   {dec(sqrt(q) / 2)}     " + (f"vale {x}" if x < 1000 else f"tiene {len(str(x))} cifras"))
    exige("vale" in r[2] and "cifras" in r[3], "c_filo")
    return r + ["La media pasa de 1 justo cuando q pasa de 4, y entre los impares eso separa el 3 del 5."]


@vitrina("constantes")
def c_familias():
    lista = (REPO / "zenodo/raton/verificacion/lista_abiertas_lean_eval.txt").read_text()
    antes = {int(x) for x in lista[lista.index("[") + 1:lista.index("]")].split(",")}
    suyos = padres()
    exige(M == 9 * 2 ** 16 and len(antes) == 6815 and suyos < antes and len(suyos) == 6800 and M - len(antes) == 583009, "c_familias")
    return [f"{M} = 9 · 2^16   {M} − {len(antes)} = {M - len(antes)}   {len(antes)} − {len(suyos)} = {len(antes) - len(suyos)}",
            "Las quince que se cerraron en la fase 3:", ", ".join(map(str, sorted(antes - suyos))),
            f"El padre más pequeño es el {min(suyos)}. Su familia: {min(suyos)}, {min(suyos) + M}, {min(suyos) + 2 * M}…"]


# ────────────────────────────────── Los errores ──────────────────────────────────


@vitrina("metodo")
def error7():
    r = ["    k    restos   patrones con T   patrones con C"]
    for k in (4, 8, 12):
        con_t = len({tuple(x % 2 for x in camino(n, k)[:-1]) for n in range(2 ** k, 2 ** (k + 1))})
        con_c = len({tuple(x % 2 for x in camino(n, k, C)[:-1]) for n in range(2 ** k, 2 ** (k + 1))})
        fib = [1, 1]
        while len(fib) < k + 2:
            fib.append(fib[-1] + fib[-2])
        exige(con_t == 2 ** k and con_c == fib[-1], "error7")
        r.append(f"{k:>5}{2 ** k:>10}{con_t:>17}{con_c:>17}")
    return r + ["Los de C son 8, 55 y 377: números de Fibonacci."]


@vitrina("metodo")
def error16():
    alto, fallan = {1: 1}, [0, 0]
    for n in range(2, 100001):
        pila, x = [], n
        while x not in alto:
            pila.append(x)
            x = C(x)
        m = alto[x]
        while pila:
            x = pila.pop()
            m = max(m, x)
            if x <= 100000:
                alto[x] = m
        racha = v2(n + 1)
        fallan[n % 2] += alto[n] * 2 ** racha < 2 * n * 3 ** racha
    exige(fallan == [28325, 0] and max(hasta_uno(10, C)) == 16, "error16")
    return [f"El 10: {flecha(hasta_uno(10, C))}. Sube hasta 16, y la fórmula pedía 20.",
            f"Hasta 100000 la fórmula falla en {fallan[0]} pares y en ningún impar mayor que 1."]


@vitrina("metodo")
def error25():
    malos = []
    for n in range(3, 20001):
        a = b = 0
        for x in hasta_uno(n, C):
            if a and x >= n and b > (log2(10 / 3) - 1) * a:
                malos.append(n)
                break
            a, b = a + x % 2, b + 1 - x % 2
    exige(len(malos) == 17433 and malos[0] == 3, "error25")
    return [f"De 3 a 20000, {len(malos)} números pasan en algún momento el listón equivocado, 0,7369, sin estar por debajo de donde salieron. El primero es el {malos[0]}:",
            f"{flecha([3, 10, 5])}: una multiplicación y una división, y 5 es mayor que 3."]


@vitrina("metodo")
def error30():
    a = lambda n: len(hasta_uno(n, C)) - 1
    for k in range(5000):
        exige(camino(8 * k + 4, 3, C)[-1] == camino(8 * k + 5, 3, C)[-1] == 6 * k + 4, "error30")
        exige(k == 0 or a(8 * k + 4) == a(8 * k + 5), "error30")
    return [f"   {x:>2} y {y:<2}   alturas {a(x)} y {a(y)}" for x, y in ((4, 5), (12, 13), (20, 21), (28, 29))] + [
        "Sólo falla la primera. De k = 1 a 4999 coinciden todas, y las dos se encuentran siempre en 6k + 4."]


@vitrina("metodo")
def error34():
    n0 = 136696632
    alturas = [len(hasta_uno(n, C)) - 1 for n in range(n0 - 1, n0 + 121)]
    exige(len(set(alturas[1:121])) == 1 and alturas[0] != alturas[1] and alturas[121] != alturas[1], "error34")
    return [f"De {n0} a {n0 + 119}: 120 números seguidos, todos con altura {alturas[1]}.",
            f"El de antes tiene altura {alturas[0]} y el de después, {alturas[121]}."]


# ───────────────────────────── Las preguntas abiertas ─────────────────────────────


@vitrina("abiertas")
def a_rachas():
    veces, mayor = {}, (0, 0)
    for n in range(2, 50001):
        x, k, i, rachas, antes, bajo = n, 0, 0, 0, 0, None
        while True:
            rachas += x % 2 and not antes
            antes, i, x, k = x % 2, i + x % 2, T(x), k + 1
            bajo = bajo or (k if x < n else None)
            if 3 ** i < 2 ** k:
                break
        exige(bajo == k, f"a_rachas en {n}")
        veces[rachas] = veces.get(rachas, 0) + 1
        mayor = max(mayor, (rachas, -n))
    return ["De 2 a 50000, todos bajan justo en el paso en que lo anuncia el pronóstico.",
            "Según las rachas de subida que llevaban:   " + "   ".join(f"{r}: {veces[r]}" for r in range(5)) + "   …",
            f"El que más rachas necesita es el {-mayor[1]}, con {mayor[0]}. El teorema que sólo usa la cota de logaritmos llega a 24."]


@vitrina("abiertas")
def a_residuo():
    lista = residuos(2 ** 17)
    exige(lista[0][1] == 993 and dec(lista[0][0], 6) == "1,253142", "a_residuo")
    return [f"Impares con residuo mayor que 1,2 por debajo de 2^17: {sum(x > 1.2 for x, _ in lista)}. El mayor es el del {lista[0][1]}, {dec(lista[0][0], 6)}.",
            "Es una comprobación hasta 131071. Las búsquedas publicadas llegan muchísimo más lejos."]


@vitrina("abiertas")
def a_q25():
    r = ["Restos módulo 2^k que se juntan con su vecino, con los mismos impares:", "    q     k = 8   k = 11   k = 14"]
    tabla = {q: [len(equilibradas(q, k)) for k in (8, 11, 14)] for q in (3, 5, 7, 25, 29)}
    exige(tabla[25] == tabla[29] == [0, 0, 0] and tabla[5][:2] == [0, 1], "a_q25")
    return r + [f"   {q:>2}{a:>10}{b:>9}{c:>9}" for q, (a, b, c) in tabla.items()] + ["Con 25 y con 29 no aparece ninguno. El paper llegó hasta k = 36."]
