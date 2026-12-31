"""Los cálculos de la caja de herramientas y de los senderos.

Se ejecutan desde vitrinas.py. Cada uno exige que salga lo que dice la página.
"""

import random
from math import log2

from nucleo import T, C, acumuladas, camino, capas, dec, exige, flecha, hasta_uno, vitrina


def cuentas(x, pasos, mapa=T):
    """(valor, impares) después de tantos pasos."""
    w = 0
    for _ in range(pasos):
        w += x % 2
        x = mapa(x)
    return x, w


def tabla(cabeza, filas, anchos):
    """Filas alineadas a la derecha, menos la primera columna."""
    return ["".join(f"{str(c):<{a}}" if i == 0 else f"{str(c):>{a}}" for i, (c, a) in enumerate(zip(f, anchos))).rstrip() for f in [cabeza, *filas]]


# ──────────────────────────────── Las herramientas ────────────────────────────────


def un_paso(q, k, c, ancla):
    """Las seis leyes de la cadena para (qx+1)/2. Devuelve (k, c, ancla), o None si la pareja se junta."""
    impar = ancla % 2
    sigue = (q * ancla + 1) // 2 if impar else ancla // 2
    if k == 0:
        if c % 2 == 0:
            return 0, (q * c // 2 if impar else c // 2), sigue
        return (1, (1 - q * c) // 2, (ancla + c) // 2) if impar else (1, (q * c + 1) // 2, sigue)
    if c % 2 == 0:
        return k, ((q * c + 1 - q ** k) // 2 if impar else c // 2), sigue
    if not impar:
        return k + 1, (q * c + 1) // 2, sigue
    if k >= 2:
        return k - 1, (c - q ** (k - 1)) // 2, sigue
    g = (c - 1) // 2
    return None if g == 0 else (0, abs(g), min(sigue, sigue + g))


@vitrina("herramientas")
def h_estado():
    def sigue(q, v, pasos):
        k, c, a, x, y = 0, 1, v, v, v + 1
        filas = [(0, f"{x} y {y}", a, k, c)]
        for t in range(1, pasos + 1):
            x, y = ((q * z + 1) // 2 if z % 2 else z // 2 for z in (x, y))
            s = un_paso(q, k, c, a)
            if s is None or x == y:
                exige(x == y, "h_estado, encuentro")
                return filas
            k, c, a = s
            exige({x, y} == {a, q ** k * a + c}, "h_estado, estado")
            filas.append((t, f"{x} y {y}", a, k, c))
        return filas
    for q in (3, 5, 7):
        for v in range(1, 2000):
            sigue(q, v, 40)
    f = sigue(5, 6, 6)
    return ["La misma cadena sirve para 5n + 1. La pareja 6 y 7, con el atajo (5n + 1)/2 en los impares:"] + tabla(("paso", "la pareja", "v", "k", "c"), f, (6, 13, 6, 5, 8)) + [
        f"En la última fila, 5^{f[-1][3]}·{f[-1][2]} {'+' if f[-1][4] >= 0 else '−'} {abs(f[-1][4])} = {5 ** f[-1][3] * f[-1][2] + f[-1][4]}, que es el otro número de la pareja.",
        "Comprobado con 3n + 1, 5n + 1 y 7n + 1 en 1999 parejas de vecinos y 40 pasos de cada una."]


@vitrina("herramientas")
def h_momentos():
    r = (0.5 ** 0.5 + 1.5 ** 0.5) / 2
    techo = 0.5 ** 0.5 / (1 - r)
    valores, filas = [0.0], []
    for t in range(1, 17):
        valores = [m * u + 0.5 for u in valores for m in (0.5, 1.5)]
        media, raiz = sum(valores) / len(valores), sum(u ** 0.5 for u in valores) / len(valores)
        exige(abs(media - t / 2) < 1e-9 and raiz < techo, "h_momentos")
        if t in (1, 4, 8, 12, 16):
            filas.append((t, dec(max(valores), 1), dec(media, 1), dec(raiz, 3)))
    return ["Se empieza en 0. En cada paso se lanza una moneda, se multiplica por 1/2 o por 3/2 y se suma 1/2.", "Con todas las tiradas posibles:"] + tabla(
        ("pasos", "la mayor", "la media", "media de la raíz"), filas, (6, 11, 11, 20)) + [
        f"La media crece sin parar. La media de la raíz cuadrada nunca pasa de {dec(techo, 2)}, por muchos pasos que se den."]


@vitrina("herramientas")
def h_diferencias():
    a = {d: acumuladas((0, d), 14) for d in (1, 2, 3, 4, 5, 6)}
    for d in a:
        f = [cuentas(r, 10) for r in range(2 ** 10 + d)]
        exige(sum(f[r] == cuentas(r + d, 10) for r in range(2 ** 10)) == a[d][10], "h_diferencias, cuenta directa")
    exige(all(a[2 * m][k] == a[m][k - 1] + a[3 * m][k - 1] for m in (1, 2) for k in range(2, 15)), "h_diferencias, pares")
    return ["Restos módulo 2^14 en los que x y x + d acaban igual en 14 pasos o menos, con los mismos impares:"] + tabla(
        ("d", "restos", "de cada 100"), [(d, a[d][14], dec(100 * a[d][14] / 2 ** 14, 1)) for d in a], (4, 8, 15)) + [
        f"Las distancias pares salen de las impares. Para d = 2: {a[1][13]} + {a[3][13]} = {a[2][14]}, con las cuentas de d = 1 y d = 3 en un paso menos."]


@vitrina("herramientas")
def h_contar():
    exacto = acumuladas((0, 1), 14)[14]
    r = []
    for semilla in (1, 2, 3):
        azar = random.Random(semilla)
        r.append(sum(cuentas(x, 14) == cuentas(x + 1, 14) for x in (azar.randrange(2 ** 14) for _ in range(1000))) / 1000)
    exige(exacto == 6130 and all(abs(x - exacto / 2 ** 14) < 0.05 for x in r), "h_contar")
    return ["¿Qué parte de los vecinos se junta en 14 pasos?",
            "Tres sorteos de 1000 parejas: " + "   ".join(dec(x, 3) for x in r),
            f"Contándolas todas: {exacto} de {2 ** 14}, que es {dec(exacto / 2 ** 14, 6)}, sin margen de error."]


@vitrina("herramientas")
def h_espejo():
    def Tm(n):
        return n // 2 if n % 2 == 0 else (3 * n - 1) // 2

    def juntas(mapa, k):
        f = [cuentas(x, k, mapa) for x in range(2 ** k, 2 ** (k + 1) + 1)]
        return sum(a == b for a, b in zip(f, f[1:]))

    def final(mapa, n):
        vistos = set()
        while n not in vistos:
            vistos.add(n)
            n = mapa(n)
        return min(camino(n, len(vistos), mapa))
    filas = [(k, juntas(T, k), juntas(Tm, k)) for k in (4, 8, 12)]
    exige(all(a == b for _, a, b in filas), "h_espejo, cuentas")
    destinos = {n: sum(final(Tm, x) == n for x in range(1, 1001)) for n in (1, 5, 17)}
    exige(sum(destinos.values()) == 1000 and all(final(T, x) == 1 for x in range(1, 1001)), "h_espejo, destinos")
    return ["Restos módulo 2^k que se juntan con su vecino:"] + tabla(("k", "3n + 1", "3n − 1"), filas, (4, 9, 10)) + [
        "Las mismas cuentas. Pero mira dónde acaban los números del 1 al 1000:",
        "3n + 1: todos en el 1.", "3n − 1: " + ", ".join(f"{v} en la vuelta del {n}" for n, v in destinos.items()) + "."]


@vitrina("herramientas")
def h_cuadre():
    a, g, h = (acumuladas(s, 14) for s in ((0, 1), (2, 2), (2, -1)))

    def partes(k):
        return a[k], 2 ** k - 1, sum(g[:k]), h[k]
    exige(all(sum(partes(k)) == a[k + 2] for k in range(2, 13)), "h_cuadre")

    def fantasma(k):
        return sum(cuentas(w, j) == (x := cuentas(6 * w + 2, j)) or (cuentas(w, j)[0], cuentas(w, j)[1] - 1) == x for j in range(k) for w in range(2 ** j, 2 ** (j + 1)))
    malas = fantasma(10)
    p = partes(10)
    exige(malas == 0 and p == (351, 1023, 44, 58), "h_cuadre, familia equivocada")
    return ["Los vecinos que se juntan en 12 pasos se reparten en cuatro montones, y cada uno se cuenta por su lado:",
            f"{' + '.join(map(str, p))} = {sum(p)}, y contados de una vez son {a[12]}. Cuadra.",
            "El tercer montón son parejas (w, 9w + 2). Con la familia equivocada, (w, 6w + 2):",
            f"{p[0]} + {p[1]} + {malas} + {p[3]} = {p[0] + p[1] + malas + p[3]}. No cuadra. Una cuenta como ésta descubrió el error."]


@vitrina("herramientas")
def h_rango():
    def holgura(n):
        """Cuánto pasa el punto más alto de n, con C, de 2·(3/2)^r·n, en logaritmos de base 2."""
        r, x, alto = 0, n, n
        while x % 2:
            r, x = r + 1, T(x)
        x = n
        while x >= n and x > 1:
            x = C(x)
            alto = max(alto, x)
        return log2(alto / n) - r * log2(1.5) - 1
    # con r impares seguidos la holgura es al menos log2(1 + 1/(3n)), así que el más justo está al final del rango
    filas = []
    for tope in (10 ** 3, 10 ** 4, 10 ** 5):
        orden = sorted((holgura(n), n) for n in range(tope - 400, tope) if n % 2)
        h, n = next((h, n) for h, n in orden if max(hasta_uno(n, C)) == 3 * n + 1)
        exige(n % 4 == 1 and abs(h - log2(1 + 1 / (3 * n))) < 1e-9, "h_rango, fórmula")
        if tope == 10 ** 3:
            entero = min((log2(max(hasta_uno(m, C)) / m) - next(r for r in range(20) if camino(m, r)[-1] % 2 == 0) * log2(1.5) - 1, m) for m in range(3, tope, 2))
            exige(entero[1] == n and abs(entero[0] - h) < 1e-9, "h_rango, rango entero")
        filas.append((tope, n, dec(h, 8)))
    return ["Si n empieza con r impares seguidos, con C sube al menos hasta 2·(3/2)^r·n. ¿Por cuánto lo pasa, como poco? En logaritmos de base 2:"] + tabla(
        ("hasta", "el más justo", "holgura"), filas, (9, 14, 14)) + [
        "No es una constante: si el rango se multiplica por 10, la holgura se divide por 10, más o menos.",
        "La fórmula lo dice de una vez: log₂(1 + 1/(3n)), para los n que sólo suben un paso."]


# ──────────────────────────────── Los senderos ────────────────────────────────


@vitrina("senderos")
def s_coral():
    def rumbo(n):
        v = hasta_uno(n, C)
        a = sum(x % 2 for x in v[:-1])
        b = len(v) - 1 - a
        return n, a, b, (16 * b - 8 * a) % 360
    filas = [rumbo(n) for n in (7, 12, 13, 27)]
    exige(filas[1][1:] == filas[2][1:], "s_coral")
    return ["Cada división gira 16 grados a un lado y cada multiplicación, 8 al otro. Con el camino entero hasta 1:"] + tabla(
        ("n", "impares", "divisiones", "rumbo"), [(n, a, b, f"{g}°") for n, a, b, g in filas], (4, 9, 13, 9)) + [
        "El 12 y el 13 llevan las mismas cuentas, así que sus ramas acaban mirando al mismo lado, aunque giren en otro orden."]


@vitrina("senderos")
def s_espejo():
    exige(all(C(2 ** k - n) == (2 ** (k - 1) - C(n) if n % 2 == 0 else 3 * 2 ** k + 2 - C(n)) for k in range(3, 13) for n in range(1, 2 ** k)), "s_espejo")
    return ["El espejo de n en 128 es 128 − n. Con C:",
            f"28 → {C(28)}     su espejo, {128 - 28} → {C(100)}     {C(28)} + {C(100)} = {C(28) + C(100)}, la mitad de 128",
            f"27 → {C(27)}     su espejo, {128 - 27} → {C(101)}    {C(27)} + {C(101)} = {C(27) + C(101)}, que es 3·128 + 2",
            "En los pares, el reflejo sigue siendo un reflejo. En los impares sobra un 2, y el espejo se rompe.",
            "Comprobado con todos los números menores que 4096."]


@vitrina("senderos")
def s_red():
    def acierto(paso, bits):
        """La mejor apuesta posible sobre la paridad de ese paso, viendo sólo n módulo 2^bits."""
        bien = 0
        for r in range(2 ** bits):
            impares = sum(camino(r + 2 ** bits * j, paso)[-1] % 2 for j in range(2 ** (paso + 1 - bits)))
            bien += max(impares, 2 ** (paso + 1 - bits) - impares)
        return 100 * bien // 2 ** (paso + 1)
    filas = [(b, f"{acierto(8, b)} %") for b in (1, 4, 7, 8, 9)]
    exige([f[1] for f in filas] == ["50 %"] * 4 + ["100 %"], "s_red")
    return ["¿Será par o impar el número después de 8 pasos? La mejor apuesta posible, si sólo se ven las últimas cifras binarias de n:"] + tabla(
        ("cifras vistas", "aciertos"), filas, (15, 10)) + ["Con 8 cifras se acierta lo mismo que con una moneda. Con 9 se acierta siempre. No hay término medio."]


@vitrina("senderos")
def s_ciclos():
    hallados = {}
    for k in range(1, 15):
        for r in range(2 ** k):
            x, w = cuentas(r, k)
            if (x - r) % (2 ** k - 3 ** w) == 0:
                hallados.setdefault(2 ** k * ((x - r) // (2 ** k - 3 ** w)) + r, k)
    vueltas = {}
    for n, k in hallados.items():
        vueltas.setdefault(max(camino(n, k), key=lambda x: (-abs(x), x)), sorted(set(camino(n, k)), key=abs))
    exige(sorted(vueltas) == [-17, -5, -1, 0, 1] and len(hallados) == 18, "s_ciclos")
    return ["Si n vuelve a sí mismo en k pasos, n sale de una división exacta, y hay a lo sumo un candidato por cada resto módulo 2^k.",
            "Se prueban todos los restos hasta k = 14. Éstos son todos los que vuelven, positivos, negativos y el 0:"] + [
            f"{'vuelta del ' + str(m).replace('-', '−') + ':':<16} {', '.join(map(str, v)).replace('-', '−')}" for m, v in sorted(vueltas.items(), reverse=True)] + [
            "Entre los positivos sólo sale la vuelta del 1."]


@vitrina("senderos")
def s_antepasados():
    def cuestan(a, tope):
        """Cuántos pasos pares de T, como poco, tiene un camino que llega a `a` con 1, 2, 3… impares."""
        capa, r = {a: 0}, []
        for _ in range(tope):
            otra = {}
            for v, c in capa.items():
                for e in range(tope + 8 - c):
                    y = 2 * (v << e) - 1
                    if y % 3 == 0 and otra.get(y // 3, 99) > c + e:
                        otra[y // 3] = c + e
            capa = otra
            r.append(min(capa.values()))
        return r
    v = {a: cuestan(a, 9) for a in (1, 5, 34)}
    exige(v[34] == [1, 4, 5, 7, 7, 8, 8, 10, 11] and all(c > i for i, c in enumerate(v[34][1:], 2)), "s_antepasados")
    return ["Caminos que llegan a un número con tantos impares. ¿Cuántos pasos pares de T llevan, como poco?"] + tabla(
        ("impares", *range(1, 10)), [(f"hasta el {a}", *c) for a, c in v.items()], (14, *[4] * 9)) + [
        "Para llegar al 34 con entre 2 y 9 impares, los pasos pares son siempre más que los impares. La idea pedía que a veces bastara con los mismos."]


@vitrina("senderos")
def s_mahler():
    def aguanta(x):
        r = [x]
        while r[-1] % 4 != 3:
            r.append((3 * r[-1] + 1) // 2)
        return r
    marcas, mejor = [], -1
    for x in range(1, 2 ** 17):
        if len(aguanta(x)) - 1 > mejor:
            mejor = len(aguanta(x)) - 1
            marcas.append((x, mejor))
    v = aguanta(13)
    exige(v[-1] == 67251 and len(v) == 22 and marcas[-1] == (88528, 56), "s_mahler")
    return ["La máquina: multiplicar por 3/2 y redondear hacia arriba. Se pierde al pisar un número que deja resto 3 al dividir por 4.",
            f"El 13: {flecha(v[:9])} → … → {v[-1]}. Pierde en el paso {len(v) - 1}.",
            "Los que más aguantan de los primeros 131071:"] + tabla(("empieza en", "pasos"), marcas[-4:], (12, 7))


@vitrina("senderos")
def s_judas():
    def anda(z):
        r = [z]
        while True:
            z = r[-1]
            if z % 2 == 0:
                r.append(3 * z // 2)
            elif z % 8 == 7:
                r.append((9 * z + 1) // 8)
            else:
                return r
    marcas, mejor = [], -1
    for z in range(1, 2 ** 17):
        if len(anda(z)) - 1 > mejor:
            mejor = len(anda(z)) - 1
            marcas.append((z, mejor))
    v = anda(7)
    exige(v == [7, 8, 12, 18, 27] and marcas[-1] == (39872, 27), "s_judas")
    return ["La máquina: si z es par, 3z/2. Si z deja resto 7 al dividir por 8, (9z + 1)/8. En los demás casos, se para.",
            f"El 7: {flecha(v)}, y se para, porque 27 deja resto 3.",
            "Los que más tardan en pararse de los primeros 131071:"] + tabla(("empieza en", "pasos"), marcas[-4:], (12, 7)) + [
            "Todos se paran. La pregunta es si se paran siempre."]


@vitrina("senderos")
def s_llevadas():
    def F(f):
        return f // 2 if f % 2 == 0 else (f ^ (2 * f)) ^ 1

    def G(f):
        return f // 2 if f % 2 == 0 else (f ^ (2 * f) ^ (4 * f)) ^ 1
    for f in range(1, 2 ** 12):
        g = f.bit_length() - 1
        x, pasos = f, 0
        while x != 1:
            x, pasos = F(x), pasos + 1
        exige(pasos <= g * g + 2 * g, "s_llevadas")
    v, w = hasta_uno(27, F), hasta_uno(27, C)
    vuelta = [5]
    while len(vuelta) == 1 or vuelta[-1] != 5:
        vuelta.append(G(vuelta[-1]))
    exige(len(v) < len(w) and 1 not in vuelta, "s_llevadas, ejemplos")
    return ["En binario, 3n + 1 es sumar n, su doble y 1. Si al sumar no se lleva nada (1 + 1 = 0), sale otra regla.",
            f"El 27 sin llevadas: {flecha(v)}", f"Llega en {len(v) - 1} pasos y no pasa de {max(v)}. Con llevadas tarda {len(w) - 1} pasos y sube a {max(w)}.",
            "Sin llevadas llegan a 1 los 4095 primeros, y está demostrado que llegan todos.",
            f"Con 7n + 1 sin llevadas ya no: {flecha(vuelta)}"]


@vitrina("senderos")
def s_destinos():
    def quedan(desde):
        return len({cuentas(n, 16) for n in range(desde, desde + 2 ** 16)})
    filas = [(d, quedan(d)) for d in (0, 10 ** 6, 123456789, 10 ** 12)]
    exige(all(18000 < n <= 19283 for _, n in filas), "s_destinos")
    return ["Se toman 65536 números seguidos y se dan 16 pasos. ¿Cuántos finales distintos quedan, contando también los impares gastados?"] + tabla(
        ("desde", "finales distintos"), filas, (15, 19)) + ["Da igual dónde se empiece: el laboratorio probó que nunca pasan de 19283."]
