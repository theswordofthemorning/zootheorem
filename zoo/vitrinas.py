"""Un ejemplo calculado por cada vitrina de los pabellones.

    python3 zoo/vitrinas.py              todos
    python3 zoo/vitrinas.py muros        los de un pabellón: biblioteca, secuencias, muros, pisos,
                                       constantes, metodo, abiertas, herramientas o senderos
    python3 zoo/vitrinas.py muro5        uno o varios
    python3 zoo/vitrinas.py --en muro5   en inglés

Como en ejemplos.py, cada función calcula sus números y exige que cumplan lo que dice la
página. Son comprobaciones finitas: ilustran el resultado, no lo demuestran.
"""

import sys
from collections import Counter
from fractions import Fraction

sys.dont_write_bytecode = True

import gabinete  # añade las vitrinas de constantes, método y preguntas abiertas
import rincones  # y las de la caja de herramientas y los senderos
from ingles import ejemplo as en_ingles
from nucleo import M, VITRINAS, T, C, camino, dec, equilibradas, exige, flecha, hasta_uno, padres, publicados, serie_publicada, vitrina


def salta(n, pasos, mapa=T):
    return camino(n, pasos, mapa)[-1]


def impares(n, pasos):
    return sum(v % 2 for v in camino(n, pasos)[:-1])


def anteriores(y):
    """Los números que T lleva a y en un paso."""
    return [2 * y] + ([(2 * y - 1) // 3] if y % 3 == 2 else [])


def alcanza_antes(z, dias, suyos):
    """¿Algún viajero de los 6800 padres llega a z en menos de `dias` pasos? Devuelve (respuesta, revisados)."""
    capa, vistos = [z], 0
    for _ in range(dias):
        vistos += len(capa)
        if any(v % M in suyos for v in capa):
            return True, vistos
        capa = [a for v in capa for a in anteriores(v)]
    return False, vistos


def primeras_citas(tope):
    """H(x) para 1 < x < tope: primer paso en que x pisa el camino de un número menor."""
    pisados, r = {1, 2}, {}
    for x in range(2, tope):
        n, v, nuevos = 0, x, []
        while v not in pisados:
            nuevos.append(v)
            v = T(v)
            n += 1
        r[x] = n
        pisados.update(nuevos)
    return r


# ───────────────────────────── Las ocho secuencias ─────────────────────────────

def coteja(nombre, calculados, archivo=None):
    n = len(calculados)
    exige(calculados == publicados(nombre)[:n], f"{nombre}: no coincide con la OEIS")
    if archivo:
        serie = serie_publicada(archivo)
        exige(calculados == [serie[k] for k in sorted(serie)][:n], f"{nombre}: no coincide con {archivo}")
    return ", ".join(map(str, calculados))


def con_q(q, n):
    return lambda x: x // 2 if x % 2 == 0 else (q * x + 1) // 2


@vitrina("secuencias")
def a398792():
    a = [len(equilibradas(3, n)) for n in range(1, 13)]
    exige(equilibradas(3, 3) == [4] and equilibradas(3, 4) == [2, 4, 12], "A398792")
    return [f"n = 3 cuenta un resto, el 4:   {flecha(camino(4, 3))}   y   {flecha(camino(5, 3))}",
            "n = 4 cuenta tres, el 2, el 4 y el 12. Cada resto que entra ya no sale, y se parte en dos.",
            "Contados de n = 1 a 12, iguales a los publicados:", coteja("A398792", a, "bfile_merging_classes_3x1.txt")]


@vitrina("secuencias")
def a398793():
    a = [len(equilibradas(3, n)) for n in range(1, 14)]
    b = [y - 2 * x for x, y in zip(a, a[1:])]
    return [f"De n = 4 a n = 5 los restos pasan de {a[3]} a {a[4]}. Heredados: 2 · {a[3]} = {2 * a[3]}. Nuevos: {a[4]} − {2 * a[3]} = {b[3]}.",
            "Calculados de n = 1 a 12, iguales a los publicados:", coteja("A398793", b, "bfile_new_classes_3x1.txt")]


@vitrina("secuencias")
def a398794():
    a = [len(equilibradas(5, n)) for n in range(1, 15)]
    r = equilibradas(5, 11)
    exige(len(r) == 1, "A398794")
    x, f = r[0], con_q(5, 11)
    return [f"Con 5x+1 hay que esperar a n = 11 para ver el primero, el {x}:",
            flecha(camino(x, 11, f)), flecha(camino(x + 1, 11, f)),
            "Contados de n = 1 a 14, iguales a los publicados:", coteja("A398794", a, "bfile_merging_classes_5x1.txt")]


@vitrina("secuencias")
def a398795():
    a = [len(equilibradas(7, n)) for n in range(1, 15)]
    exige(equilibradas(7, 4) == [8], "A398795")
    f = con_q(7, 4)
    return [f"Con 7x+1 el primero aparece en n = 4, el 8:   {flecha(camino(8, 4, f))}   y   {flecha(camino(9, 4, f))}",
            "Contados de n = 1 a 14, iguales a los publicados:", coteja("A398795", a, "bfile_merging_classes_7x1.txt")]


def coalescen(m, n):
    """Definición de Gao: se juntan en a lo sumo n pasos de C, con las mismas mitades y antes del 1."""
    x, y, p, q = m, m + 1, 0, 0
    for _ in range(n + 1):
        if x == 1 or y == 1:
            return False
        if x == y:
            return p == q
        p, q = p + (x % 2 == 0), q + (y % 2 == 0)
        x, y = C(x), C(y)
    return False


@vitrina("secuencias")
def a400486():
    a = [sum(coalescen(m, n) for m in range(1, 2 ** n - 1)) for n in range(1, 13)]
    exige([m for m in range(1, 15) if coalescen(m, 4)] == [12], "A400486")
    return [f"n = 4 cuenta uno, el 12:   {flecha(camino(12, 3, C))}   y   {flecha(camino(13, 3, C))}",
            "Contados de n = 1 a 12 con el mapa C, iguales a los publicados:", coteja("A400486", a)]


def alturas(tope):
    h = [None, 0]
    for n in range(2, tope):
        x, k = n, 0
        while x >= n:
            x, k = C(x), k + 1
        h.append(k + h[x])
    return h


@vitrina("secuencias")
def a400487():
    h = alturas(2 ** 13 + 2)
    a = [sum(h[k] in (h[k - 1], h[k + 1]) for k in range(1, 2 ** n)) for n in range(1, 14)]
    return [f"n = 4 cuenta cuatro. El 12 y el 13 tardan {h[12]} pasos en llegar a 1. El 14 y el 15 tardan {h[14]}.",
            "Contados de n = 1 a 13 con el mapa C, iguales a los publicados:", coteja("A400487", a)]


@vitrina("secuencias")
def a400983():
    h = alturas(2 ** 13)
    parejas = [m for m in range(1, 2 ** 13 - 1) if h[m] == h[m + 1]][:30]
    r = []
    for m in parejas:
        x, y, k = m, m + 1, 0
        while x != y:
            x, y, k = C(x), C(y), k + 1
        r.append(k)
    exige(min(r) == 3 and all((k == 3) == (m % 8 == 4) for m, k in zip(parejas, r)), "A400983")
    return [f"Parejas con la misma altura: {', '.join(f'{m}-{m + 1}' for m in parejas[:5])}, …",
            f"La primera se junta en el paso {r[0]} y la segunda en el {r[1]}. Las que tardan 3 son las de resto 4 módulo 8.",
            "Las 30 primeras, iguales a las publicadas:", coteja("A400983", r)]


@vitrina("secuencias")
def a400985():
    h = alturas(2 ** 13)
    a = []
    for n in range(1, 14):
        mejor = racha = 1
        for k in range(2, 2 ** n):
            racha = racha + 1 if h[k] == h[k - 1] else 1
            mejor = max(mejor, racha)
        a.append(mejor)
    exige(h[28] == h[29] == h[30] != h[31], "A400985")
    return [f"Por debajo de 32 la fila más larga es 28, 29, 30: los tres tardan {h[28]} pasos.",
            "Calculadas de n = 1 a 13 con el mapa C, iguales a las publicadas:", coteja("A400985", a)]


# ─────────────────────────────── Los ocho muros ───────────────────────────────

@vitrina("muros")
def muro1():
    exige(all(camino(2 ** a * s - 1, a) == [3 ** j * 2 ** (a - j) * s - 1 for j in range(a + 1)]
              for a in range(1, 25) for s in range(1, 25)), "Muro 1")
    n = 2 ** 5 - 1
    cinco, suyos = [2 ** 16 * a - 1 for a in (1, 4, 5, 7, 8)], padres()
    exige(all(r in suyos and impares(r, 16) == 16 for r in cinco) and salta(65535, 16) == 3 ** 16 - 1, "Muro 1, padres")
    return [f"{n} = 2^5 − 1 da cinco pasos impares seguidos, como el −1:   {flecha(camino(n, 5))}",
            f"65535 = 2^16 − 1 aguanta 16 y llega a 3^16 − 1 = {3 ** 16 - 1}.",
            f"Los cinco padres que copian al −1 durante 16 pasos: {', '.join(map(str, cinco))}."]


@vitrina("muros")
def muro2():
    h, suyos = primeras_citas(2 ** 17), padres()
    records, mejor = [], 0
    for x, k in h.items():
        if k > max(mejor, 16):
            mejor = k
            records.append((x, k))
    tarde = [x for x, k in h.items() if k > 16]
    quince = [x for x in tarde if x not in suyos]
    exige(all(x % 65536 in (39423, 52223, 59135) for x in quince), "Muro 2")
    exige(records == [(27, 59), (703, 81), (35655, 135)], "Muro 2, récords")
    return [f"De 2 a 131071 hay {len(tarde)} números que tardan más de 16 pasos en citarse con uno menor.",
            f"{len(tarde) - len(quince)} son de los 6800 padres. Los otros {len(quince)} son de las 15 familias que se cerraron aparte.",
            "Los récords de espera:  " + ",  ".join(f"el {x}, {k} pasos" for x, k in records) + ".",
            "Esta lista es finita. Que la espera no tenga tope lo dice el teorema."]


@vitrina("muros")
def muro3():
    suyos = padres()
    a, b = camino(27327, 9)[-1], camino(83103, 7)[-1]
    exige(a == 116731 and b == salta(116731, 17) == 473303 and {27327, 83103, 116731} <= suyos, "Muro 3")
    menor = {}
    for r in sorted(suyos):
        for v in camino(r, 17):
            menor.setdefault(v, r)
    exige(all(menor[v] == x for x in (27327, 83103) for v in camino(x, 17)), "Muro 3, socios directos")
    return [f"T^9(27327) = {a}", f"T^7(83103) = {b} = T^17(116731)",
            "27327 y 83103 se enlazan a través de 116731, que es mayor que los dos.",
            "Ninguno tiene un enlace directo de 17 pasos con un viajero menor (revisados los 6800 primeros miembros).",
            "Quien sólo mire a los vecinos directos creerá que cada uno es el menor de su grupo."]


@vitrina("muros")
def muro4():
    x, suyos = 65535, padres()
    z = salta(x, 17)
    llega, vistos = alcanza_antes(z, 17, suyos)
    exige(z == 21523360 and 2 * z + 1 == 3 ** 16 and not llega, "Muro 4")
    return [f"T^17({x}) = {z}, y 2 · {z} + 1 = 3^16.",
            f"Mirando hacia atrás desde ahí, {vistos} números llegan en 16 pasos o menos. Ninguno es viajero.",
            f"Por eso todo el grupo de 17 pasos de {x} tiene que pasar por {z}."]


@vitrina("muros")
def muro5():
    x, y, suyos = 1889806600921947, 5536542779631, padres()
    p = salta(x, 44)
    llega, vistos = alcanza_antes(p, 44, suyos)
    exige(p == 513801205 and not llega and salta(x, 45) == salta(y, 35) == 770701808, "Muro 5")
    exige(x % M == 156507 and y % M == 551151 and p not in hasta_uno(y), "Muro 5, viajeros")
    return [f"x = {x} (padre 156507)   e   y = {y} (padre 551151)",
            f"Con 45 pasos se enlazan: T^45(x) = T^35(y) = {salta(x, 45)}.",
            f"Con 44 no. El paso 44 de x es {p}, y nadie más llega ahí antes: se revisaron los {vistos}",
            "números que lo pisan en 43 pasos o menos y ninguno es viajero.",
            "Por eso todo el grupo de x pasa por ese punto. El camino de y no pasa, así que no está en el grupo."]


@vitrina("muros")
def muro6():
    y = int("8945077456483597072655611997336766317515040491697044830751289771472359265721413250656372636156297307")
    suyos, x, casas = padres(), y, []
    for _ in range(11):
        v = salta(x, 27)
        exige(v % 3 == 1 and impares(x, 27) == 18 and all(u > x for u in camino(x, 28)[1:]), "Muro 6, cruce")
        nuevo = (v - 1) // 3
        exige(0 < nuevo < x and nuevo % M in suyos, "Muro 6, padre")
        x = nuevo
        casas.append(x % M)
    c = camino(y, 298)
    exige(len(str(y)) == 100 and y % M == 91 and casas == [327679] * 10 + [2715], "Muro 6, casas")
    exige(all(v > y for v in c[1:298]) and c[298] < y, "Muro 6, bajada")
    return [f"Y = {y}", "Tiene 100 cifras y vive en el padre 91. Hace 11 cruces: diez caen en el padre 327679 y el último en el 2715.",
            "En los pasos 1 a 297 siempre está por encima de donde salió. En el 298 baja por primera vez."]


@vitrina("muros")
def muro7():
    suyos = padres()
    x, z = 129238183968859, 186523498709083
    m = (salta(3 * x + 1, 14) - 1) // 3
    D = M * 2 ** 28 * 3 ** 46
    for k in range(6):
        a, b, c = x + M * 2 ** 56 * 3 ** 28 * k, m + M * 2 ** 42 * 3 ** 37 * k, z + D * k
        exige(salta(3 * a + 1, 14) == 3 * b + 1 and salta(3 * b + 1, 14) == 3 * c + 1, "Muro 7, flechas")
        exige([v % M for v in (a, b, c)] == [91, 244479, 91] and {91, 244479} <= suyos, "Muro 7, padres")
    return [f"El original:  {x} → {m} → {z}", "              padre 91          padre 244479      padre 91",
            f"La copia 1:   {x + M * 2 ** 56 * 3 ** 28}", f"           →  {m + M * 2 ** 42 * 3 ** 37}", f"           →  {z + D}",
            "Mismos padres y mismas flechas. Se comprobaron las copias 1 a 5."]


@vitrina("muros")
def muro8():
    mu = Fraction(3, 10)
    r = ["Supón que otro grupo tuviera 3 de cada 10 números, igual de repartido en todas las clases de restos.",
         "la regla dice «sí» en    se equivoca en"]
    errores = []
    for d in (0, 1, 2, 5, 10):
        d = Fraction(d, 10)
        e = (1 - d) * mu + d * (1 - mu)
        errores.append(e)
        r.append(f"{int(100 * d):>5} % de las clases    {int(100 * e)} % de los números")
    exige(min(errores) == errores[0] == mu, "Muro 8")
    return r + ["Contestar siempre «no» es lo mejor que se puede hacer, y eso no mira ningún dato."]


# ──────────────────────────── La casa de tres pisos ────────────────────────────

@vitrina("pisos")
def piso1():
    a, b = camino(196, 3, C), camino(197, 3, C)
    exige(a[-1] == b[-1] == 148 and salta(27, 77, C) == salta(221, 80, C) == 9232, "Piso 1")
    return ["Con el mapa C:", f"196: {flecha(a)}", f"197: {flecha(b)}",
            "El 27 y el 221 se tocan más tarde y a horas distintas: 27 llega a 9232 en 77 pasos y 221 en 80."]


@vitrina("pisos")
def piso2():
    suyos = padres()
    tabla = [(327679, 45, 17257616, 33, 3443741799), (3443741799, 45, 1023830, 18, 505023), (505023, 45, 12163, 27, 113767),
             (113767, 45, 917, 21, 3615), (3615, 41, 20, 30, 159), (159, 11, 4616, 45, 27)]
    r = ["De 327679 a 27, con enlaces de a lo más 45 pasos por lado:"]
    for x, i, z, j, y in tabla:
        exige(salta(x, i) == salta(y, j) == z and i <= 45 and j <= 45 and x % M in suyos and y % M in suyos, "Piso 2")
        r.append(f"{x:>10} da {i} pasos →{z:>9} ← da {j} pasos {y}")
    menor, uno, ninguno = {}, 0, []
    for p in sorted(suyos):
        c = camino(p, 45)
        if any(v in menor for v in c):
            uno += 1
        else:
            ninguno.append(p)
        for v in c:
            menor.setdefault(v, p)
    exige(uno == 5078 and ninguno[0] == 27, "Piso 2, censo")
    r.append(f"De los 6800 primeros miembros, {uno} encuentran a un viajero menor con un solo enlace.")
    return r


@vitrina("pisos")
def piso3():
    def marca(x, i):
        return i, impares(x, i)

    def desfase(x, i, y, j):
        exige(salta(x, i) == salta(y, j), "Piso 3, encuentro")
        return tuple(p - q for p, q in zip(marca(x, i), marca(y, j)))
    u, v, w = desfase(447, 23, 511, 1), desfase(511, 35, 111, 39), desfase(447, 57, 111, 39)
    exige((u[0] + v[0], u[1] + v[1]) == w == (18, 10) and not set(camino(447, 45)) & set(camino(111, 45)), "Piso 3, suma")
    exige(desfase(1, 2, 1, 0) == (2, 1), "Piso 3, lazo")
    signo = lambda p: f"({p[0]}, {p[1]})".replace("-", "−")
    return [f"447 y 511 se tocan en {salta(511, 1)}, con desfase {signo(u)}.", f"511 y 111 se tocan en {salta(111, 39)}, con desfase {signo(v)}.",
            f"Sumando: {signo(u)} + {signo(v)} = {signo(w)}. Y 447 con 111, medido directamente, da {signo(w)}.",
            "447 y 111 no tienen ningún punto común en 45 pasos por lado: el 511 hace de puente.",
            "El lazo del 1:   1 → 2 → 1, dos pasos y uno impar. Su desfase es (2, 1)."]


# ──────────────────────────────── La biblioteca ────────────────────────────────

def etiquetas(k, desde=0, cuantos=None):
    return [(salta(x, k), impares(x, k)) for x in range(desde, desde + (cuantos or 2 ** k))]


@vitrina("biblioteca")
def p25075500():
    a = [len(set(etiquetas(k))) for k in range(11)]
    e = etiquetas(3)
    exige(a[:8] == [1, 2, 4, 7, 12, 21, 38, 69] and e[4] == e[5] and len(set(e)) == 7, "25075500")
    return ["Tres pasos de T desde 0, 1, …, 7. De cada uno se apunta (dónde acaba, cuántos impares pisó):",
            "  ".join(f"{x}:{v}" for x, v in enumerate(e)), "El 4 y el 5 repiten etiqueta, así que hay 7 distintas y no 8.",
            f"Distintas con k = 0, 1, …, 10 pasos y 2^k salidas: {', '.join(map(str, a))}."]


@vitrina("biblioteca")
def p25075511():
    f = [len(set(etiquetas(3, r, 8))) for r in range(8)]
    exige(f == [7, 7, 7, 7, 7, 8, 7, 7], "25075511")
    m = []
    for k in range(9):
        N = 2 ** k
        e = etiquetas(k, 0, 2 * N)
        m.append(max(len(set(e[r:r + N])) for r in range(N)))
    exige(m == [1, 2, 4, 8, 13, 23, 40, 71, 130], "25075511, tabla")
    return ["Ocho números seguidos y tres pasos. Etiquetas distintas según dónde empiece la ventana:",
            "  ".join(f"{r}–{r + 7}: {v}" for r, v in enumerate(f)), "La ventana 5–12 separa al 4 del 5 y consigue las 8.",
            f"El máximo con k = 0, 1, …, 8: {', '.join(map(str, m))}."]


@vitrina("biblioteca")
def p25499827():
    def falla(d):
        for y in range(1, 400):
            if y % 3:
                capa = [(y, 0)]
                for _ in range(d):
                    capa = [(a, w + a % 2) for v, w in capa for a in anteriores(v)]
                hay = {x % 2 for x, w in capa if w == 2}
                if len(hay) < 2:
                    return y
    f6, f7 = falla(6), falla(7)
    exige(f6 is not None and f7 is None and 1 + 2 * 3 == 7, "25499827")
    exige(16 + 2 * 3 ** 18 == 774840994, "25499827, módulo 589824")
    return ["El caso más pequeño: salir de un número par o de uno impar, a elección de otro, y llegar a y con 2 pasos impares.",
            f"Con 7 pasos exactos siempre se puede (revisado para todo y < 400 no divisible por 3). Con 6 ya falla y = {f6}.",
            "La fórmula del paper da ese 7:  1 + 2 · 3^1.",
            f"Para el módulo 589824 = 2^16 · 3^2 da  16 + 2 · 3^18 = {16 + 2 * 3 ** 18}."]


@vitrina("biblioteca")
def p25501036():
    h = primeras_citas(2 ** 15)
    exige(h[15] == 6 and T(13) == 20 and [i for i, v in enumerate(camino(15, 7)) if 0 < v < 15] == [7], "25501036")
    ventana = [h[x] for x in range(2 ** 14, 2 ** 15)]
    c = Counter(ventana)
    exige(sum(k > 2 for k in ventana) == sum(k > 3 for k in ventana) == 2108, "25501036, ventana")
    return [f"15: {flecha(camino(15, 7))}",
            "El 13 pasa por el 20 en su primer paso. Así que 15 se cita con alguien menor en el paso 6, y baja en el 7.",
            "Entre 16384 y 32767, cuántos números tienen su primera cita en el paso j:",
            "  ".join(f"{j}: {c[j]}" for j in range(13)) + f"  más tarde: {sum(v for j, v in c.items() if j > 12)}"]


@vitrina("biblioteca")
def p25500472():
    g = [1]
    tabla = {}
    for h in range(1, 11):
        n, previo = 3 ** h, 3 ** (h - 1)
        nuevo = []
        for y in range(n):
            mejor = max(2 ** h, g[2 * y % previo])
            if y % 3 == 2:
                mejor = max(mejor, 3 * g[(2 * y - 1) // 3 % previo])
            nuevo.append(mejor)
        g = nuevo
        tabla[h] = [Fraction(v, 2 ** h) for v in g] if h == 2 else None
    dos = tabla[2]
    exige(dos == [1, 1, Fraction(3, 2), 1, 1, Fraction(3, 2), 1, 1, Fraction(9, 4)], "25500472")
    exige(camino(3, 2) == [3, 5, 8], "25500472, camino")
    r = ["Hacia atrás desde 8:  8 ← 5 ← 3. Son dos pasos impares, con ganancia 3^2/2^2 = 9/4.",
         "Con dos pasos, la ganancia máxima según el resto de y módulo 9:",
         "  ".join(f"{y}: {v}" for y, v in enumerate(dos)),
         "Con diez pasos, qué parte de los restos módulo 3^10 supera a K, y K² por esa parte:"]
    for K in (2, 3, 4, 6):
        p = Fraction(sum(v > K * 2 ** 10 for v in g), 3 ** 10)
        r.append(f"  K = {K}:  {dec(float(p), 5)}   ×{K * K:<3} = {dec(float(p * K * K), 3)}")
    return r + ["Con caminos sin límite de pasos, el paper prueba que esa última columna tiende a una constante entre 0,3524 y 0,5404."]


@vitrina("biblioteca")
def p25501296():
    exige(salta(15, 6) == salta(7, 5) == 20 and impares(15, 6) == impares(7, 5) == 4, "25501296")
    llegan = {x: len(hasta_uno(x)) - 1 for x in (8, 10, 12, 11)}
    exige(llegan == {8: 3, 10: 5, 12: 7, 11: 10}, "25501296, llegadas")
    exige(all(a != b for x in (8, 10, 12) for a, b in zip(camino(11, 300), camino(x, 300))), "25501296, desfase")
    return [f"15: {flecha(camino(15, 6))}   (6 pasos, 4 impares)", f" 7: {flecha(camino(7, 5))}        (5 pasos, 4 impares)",
            "El 7 está junto a la mitad de 15. Llega al mismo sitio un paso antes y con los mismos impares.",
            "No siempre sirve cualquier vecino: 8, 10 y 12 llegan a 1 en 3, 5 y 7 pasos, y 11 en 10. Nunca coinciden con él en hora."]


@vitrina("biblioteca")
def p25501594():
    memoria = {1: (0, 0)}
    r = ["Para cada número hasta N se cuenta d − 2w módulo 6, con d pasos de T y w impares hasta llegar a 1.",
         "    N       0      1      2      3      4      5"]
    cuenta, tablas = Counter(), {}
    for x in range(1, 65537):
        y, d, w = x, 0, 0
        while y not in memoria:
            y, d, w = T(y), d + 1, w + y % 2
        memoria[x] = (memoria[y][0] + d, memoria[y][1] + w)
        cuenta[(memoria[x][0] - 2 * memoria[x][1]) % 6] += 1
        if x in (256, 4096, 65536):
            tablas[x] = [cuenta[i] for i in range(6)]
            r.append(f"{x:>6}" + "".join(f"{v:>7}" for v in tablas[x]))
    exige(tablas[4096] == [635, 669, 721, 746, 697, 628] and tablas[65536] == [10748, 10954, 10762, 10973, 11035, 11064], "25501594")
    return r + ["Las seis columnas se van igualando. El paper prueba que en el límite son iguales."]


GRUPOS = ("biblioteca", "secuencias", "muros", "pisos", "constantes", "metodo", "abiertas", "herramientas", "senderos")


def main():
    en, pedidos = "--en" in sys.argv, []
    for p in [a for a in sys.argv[1:] if a != "--en"] or GRUPOS:
        p = p.lower()
        nuevos = [n for n, (g, _) in VITRINAS.items() if p in (n, g)]
        if not nuevos:
            aviso, o = (f"I do not know “{p}”. Try", "or one of") if en else (f"No conozco «{p}». Prueba con", "o con uno de")
            raise SystemExit(f"{aviso} {', '.join(GRUPOS)} {o}: {', '.join(VITRINAS)}")
        pedidos += nuevos
    for nombre in pedidos:
        print(f"── {nombre}")
        print("\n".join(en_ingles(nombre, VITRINAS[nombre][1]()) if en else VITRINAS[nombre][1]()))
        print()
    if en:
        print("1 example checked." if len(pedidos) == 1 else f"{len(pedidos)} examples checked.")
    else:
        print("1 ejemplo comprobado." if len(pedidos) == 1 else f"{len(pedidos)} ejemplos comprobados.")


if __name__ == "__main__":
    main()
