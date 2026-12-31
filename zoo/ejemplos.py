"""Un ejemplo calculado por cada animal del zoo.

    python3 zoo/ejemplos.py              todos
    python3 zoo/ejemplos.py conejas      uno o varios
    python3 zoo/ejemplos.py --sala 5     los de una sala
    python3 zoo/ejemplos.py --en conejas en inglés

Cada función calcula sus números, exige que cumplan lo que dice la ficha y
devuelve las líneas que se copian en ella. Son comprobaciones finitas: ilustran
el resultado, no lo demuestran.
"""

import json
import math
import random
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

sys.dont_write_bytecode = True

from nucleo import (T, C, camino, hasta_uno, flecha, dec, exige, v2, fusion, transicion,
                    transicion_mod, capas, acumuladas, palabra_corta, serie_publicada, REPO)
from ingles import ejemplo as en_ingles

EJEMPLOS = {}


def animal(f):
    EJEMPLOS[f.__name__] = f
    return f


# ───────────────────────── La granja · los encuentros ─────────────────────────

@animal
def ciervas():
    r = ["nivel  estrena  pareja antes de juntarse   se juntan en"]
    for N in range(3, 10):
        nuevas = 0
        for n in range(2 ** N):
            f = fusion(n, n + 1, N)
            estrena = f is not None and f[0] == N and f[1] == f[2]
            a, b = camino(n, N - 1)[-1], camino(n + 1, N - 1)[-1]
            sa = sum(v % 2 for v in camino(n, N - 2))
            sb = sum(v % 2 for v in camino(n + 1, N - 2))
            chico, grande = min(a, b), max(a, b)
            dif = (sb - sa) if a == chico else (sa - sb)
            vortice = grande == 3 * chico + 1 and chico % 2 == 1 and dif == 1
            exige(estrena == (vortice and (f is None or f[0] == N)), f"Ciervas {N} {n}")
            if estrena:
                nuevas += 1
                if nuevas == 1:
                    r.append(f"{N:4}   n={n:<5} {{{chico}, {grande}}} = {{b, 3b+1}} con b={chico:<6} {T(chico)}")
    r.append("Revisados todos los restos módulo 2^N hasta N=9: estrenarse y pasar por {b, 3b+1} coinciden.")
    return r


@animal
def conejas():
    r = [f"14: {flecha(camino(14, 6))}", f"15: {flecha(camino(15, 6))}",
         "Con j=4: se encuentran en 6 = j+2 pasos y en 20 = (3^4−1)/4."]
    for j in range(2, 41, 2):
        f = fusion(2 ** j - 2, 2 ** j - 1, j + 2)
        exige(f is not None and f[0] == j + 2 and f[1] == f[2], f"Conejas {j}")
        exige(camino(2 ** j - 2, j + 2)[-1] == (3 ** j - 1) // 4, f"Conejas valor {j}")
    r.append("Comprobado para j = 2, 4, 6, …, 40: siempre es la primera vez y siempre en j+2 pasos.")
    return r


@animal
def yeguas():
    r = ["nivel   único resto con dos pasos mixtos"]
    for N in range(4, 14):
        k = N - 1
        hay = [n for n in range(2 ** N)
               if (f := fusion(n, n + 1, N)) and f[0] == N and f[1] == f[2] and f[3] == 2]
        formula = 2 ** (k - 1) - 2 if k % 2 else 3 * 2 ** (k - 1) - 2
        exige(hay == [formula], f"Yeguas {N}")
        r.append(f"{N:4}    {formula:5} = {'2' if k % 2 else '3·2'}^{k-1} − 2")
    return r


@animal
def comadrejas():
    r = ["paso   chico s   grande s+g   D = g − 2s − 1"]
    x, y = 14, 15
    for t in range(6):
        s, g = min(x, y), abs(x - y)
        D = g - 2 * s - 1
        r.append(f"{t:3}    {s:5}     {s+g:5}        {D}")
        if t < 5:
            x, y = T(x), T(y)
    exige(D == 0 and s % 2 == 1 and T(x) == T(y), "Comadrejas")
    r.append(f"D=0 con s impar: es el vórtice. En el paso siguiente los dos valen {T(x)}.")
    return r


@animal
def perras():
    def patron(s):
        while s % 2:
            s = T(s)
        return T(s) % 2 == 1

    r = ["m    números s en [1, 2^m) que cumplen   2^(m−1)"]
    for m in range(2, 12):
        cuenta = 0
        for s in range(1, 2 ** m):
            f = fusion(2 * s, 2 * s + 1, m + 12)
            rapido = f is not None and f[1] == f[2] and f[3] == 2
            exige(rapido == patron(s), f"Perras {s}")
            cuenta += rapido
        exige(cuenta == 2 ** (m - 1), f"Perras m={m}")
        if m in (2, 3, 4, 8, 11):
            r.append(f"{m:<4} {cuenta:<37}{2 ** (m - 1)}")
    r.append(f"Ejemplo s=7: {flecha(camino(7, 5))}. Impares, el primer par es 26 y después viene 13, impar.")
    r.append("Por eso (14, 15) se junta con sólo dos pasos mixtos.")
    return r


@animal
def gatas():
    for t in range(20000):
        exige(camino(4 * t + 1, 2)[-1] == 3 * t + 1 and camino(4 * t + 2, 2)[-1] == 3 * t + 2, "Gatas")
    return ["Con t=6 la pareja es (25, 26):",
            f"  25: {flecha(camino(25, 2))}", f"  26: {flecha(camino(26, 2))}",
            "Dos pasos después vuelven a ser vecinos: (19, 20) = (3t+1, 3t+2).",
            "Comprobado para t = 0, …, 19999."]


@animal
def jirafas():
    a = fusion(4, 5, 3)
    exige(a[0] == 3 and a[1] == a[2], "Jirafas equilibrada")
    for u in range(500):
        exige(camino(4 + 8 * u, 3)[-1] == camino(5 + 8 * u, 3)[-1], "Jirafas clase")
    b = fusion(7, 8, 30)
    exige(b[1] != b[2], "Jirafas suelta")
    lejos = 7 + 2 ** b[0]
    exige(camino(lejos, b[0])[-1] != camino(lejos + 1, b[0])[-1], "Jirafas suelta clase")
    eq = des = 0
    for n in range(1, 4096):
        f = fusion(n, n + 1, 12)
        if f and f[1] == f[2]:
            eq += 1
        elif f:
            des += 1
    exige(eq == acumuladas((0, 1), 12)[12], "Jirafas cuenta")
    return [f"Equilibrada: (4, 5) se junta en {a[0]} pasos, con {a[1]} impar cada uno.",
            "  Lo mismo hacen (4+8u, 5+8u) para u = 0, …, 499: vale para toda la clase.",
            f"Suelta: (7, 8) se junta en {b[0]} pasos, con {b[1]} impares contra {b[2]}.",
            f"  Pero ({lejos}, {lejos+1}), que es la misma pareja más 2^{b[0]}, no se junta en ese paso.",
            f"Módulo 2^12 hay {eq} clases que se juntan enteras, y {des} coincidencias sueltas entre los representantes."]


@animal
def chanchitos():
    r = ["m     forma {w, 9w+2}   7·2^(m−7)−m+4     forma {w, 9w−1}   6·2^(m−7)−m+4"]
    for m in range(7, 14):
        cuenta = []
        for d in (2, -1):
            n = 0
            for w in range(2 ** m, 2 ** (m + 1)):
                f = fusion(w, 9 * w + d, m)
                n += f is not None and f[1] - f[2] == 2 and f[3] == 4
            cuenta.append(n)
        fb, fc = 7 * 2 ** (m - 7) - m + 4, 6 * 2 ** (m - 7) - m + 4
        exige(cuenta == [fb, fc], f"Chanchitos {m} {cuenta} {fb} {fc}")
        r.append(f"{m:<5} {cuenta[0]:<19}{fb:<18}{cuenta[1]:<19}{fc}")
    return r


@animal
def komodo():
    for n in range(1, 4000):
        x, y = T(n), T(n + 1)
        exige(max(x, y) % 3 == 2, "Komodo base")
        for _ in range(30):
            exige(max(x, y) % 3 != 0, "Komodo invariante")
            if x == y:
                break
            x, y = T(x), T(y)
    x, y, r = 9, 10, ["paso   pareja      resto del mayor módulo 3"]
    for t in range(6):
        r.append(f"{t:3}    {x:3}, {y:<5}  {max(x, y) % 3}{'   (antes de empezar)' if t == 0 else ''}")
        x, y = T(x), T(y)
    r.append("Comprobado en los 30 primeros pasos de las parejas (n, n+1) con n < 4000: el mayor nunca es múltiplo de 3.")
    return r


def _estratos(N, filtro=lambda n: True):
    cuenta = Counter()
    for n in range(2 ** N):
        if filtro(n):
            f = fusion(n, n + 1, N)
            if f and f[0] == N and f[1] == f[2]:
                cuenta[f[3]] += 1
    return cuenta


@animal
def panteras():
    r = ["nivel N   con 8 mixtos y n≡1 mod 4   con 6 mixtos en el nivel N−2"]
    for N in range(11, 16):
        izq = _estratos(N, lambda n: n % 4 == 1)
        der = _estratos(N - 2)
        for s in range(4, N + 1, 2):
            exige(izq[s] == der[s - 2], f"Panteras {N} {s}")
        r.append(f"{N:5}     {izq[8]:<29}{der[6]}")
    return r


@animal
def vacas():
    a = acumuladas((0, 1), 13)
    r = ["k    a(k+2)  =  a(k)  + (2^k−1) +  G(k) +  H(k)"]
    for k in range(3, 12):
        ramas = [0, 0, 0, 0]
        for n in range(2 ** (k + 2)):
            f = fusion(n, n + 1, k + 2)
            if f and f[1] == f[2]:
                ramas[0 if n % 4 == 1 else 3 if n % 4 == 3 else 1 if f[3] == 2 else 2] += 1
        exige(ramas[0] == a[k] and ramas[1] == 2 ** k - 1 and sum(ramas) == a[k + 2], f"Vacas {k}")
        r.append(f"{k:<4} {a[k+2]:5}   = {ramas[0]:5}  + {ramas[1]:5}   + {ramas[2]:4}  + {ramas[3]:4}")
    r.append("Cada sumando se contó aparte, mirando todos los restos módulo 2^(k+2).")
    return r


@animal
def osas():
    k = 20
    a = acumuladas((0, 1), k + 2)
    b, c = acumuladas((2, 2), k), acumuladas((2, -1), k)
    G, H = sum(b[:k]), c[k]
    exige(a[k + 2] == a[k] + 2 ** k - 1 + G + H, "Osas identidad")
    return [f"Con k={k}: a({k+2}) = {a[k+2]} = {a[k]} + {2**k-1} + {G} + {H}.",
            "Dividiendo por 2^(k+2) y dejando crecer k sale φ = (1 + β + γ)/3.",
            f"Las proporciones a los {k} pasos son {dec(a[k]/2**k)} para φ, {dec(b[k]/2**k)} para β y {dec(c[k]/2**k)} para γ.",
            "Ninguna de las tres puede pasar de 1. Por eso φ=1 sólo si β=1 y γ=1."]


@animal
def ardillas():
    P = 18
    a, c = acumuladas((0, 1), P), acumuladas((2, -1), P)
    F, D, total = [0] * (P + 1), [0] * (P + 1), 0
    estados = Counter({(2, -1): 1})
    for t in range(1, P + 1):
        otra, nuevas = Counter(), 0
        for (k, x), n in estados.items():
            for bit in (0, 1):
                s = transicion(k, x, bit)
                if s is None:
                    nuevas += n
                elif s == (0, 1):
                    F[t] += n
                else:
                    otra[s] += n
        estados, total = otra, 2 * total + nuevas
        D[t] = total
    r = ["m     c(m)   suma de retornos   término directo D(m)"]
    for m in range(3, P + 1):
        s = sum(F[j] * a[m - j] for j in range(1, m + 1))
        exige(c[m] == s + D[m], f"Ardillas {m}")
        if m in (6, 9, 12, 13, 14, 16, 18):
            r.append(f"{m:<4} {c[m]:6}   {s:<18} {D[m]}")
    r.append(f"Retornos F(3), F(4), … = {', '.join(map(str, F[3:14]))}.")
    return r


@animal
def nutrias():
    def absorbidas(inicio, prof, m0):
        estados, fuera = Counter({inicio + (m0,): 1}), defaultdict(Counter)
        for t in range(1, prof + 1):
            otra = Counter()
            for (k, c, m), n in estados.items():
                for bit in (0, 1):
                    s = transicion(k, c, bit)
                    m2 = m + c % 2
                    if s is None:
                        fuera[t][m2] += n
                    else:
                        otra[s + (m2,)] += n
            estados = otra
        return fuera

    N0 = 17
    todo, piso, par = absorbidas((0, 1), N0, 0), absorbidas((2, -1), N0, 2), absorbidas((1, 2), N0, 1)
    r = ["nivel   con 8 mixtos  =  n≡1 mod 4  +  n≡3 mod 4  +  n par"]
    for N in range(4, N0 + 1):
        for s in range(4, 13, 2):
            exige(todo[N][s] == todo[N - 2][s - 2] + piso[N - 2][s] + par[N - 1][s], f"Nutrias {N} {s}")
        if N >= 10:
            r.append(f"{N:4}     {todo[N][8]:6}        = {todo[N-2][6]:6}      + {piso[N-2][8]:6}      + {par[N-1][8]:5}")
    return r


@animal
def garzas():
    for m in range(1, 20001):
        previos = [2 * m] + ([(2 * m - 1) // 3] if (2 * m - 1) % 3 == 0 and ((2 * m - 1) // 3) % 2 == 1 else [])
        exige((len(previos) == 2) == (m % 3 == 2) and all(T(p) == m for p in previos), "Garzas")
    return ["A 20 se llega desde 40 y desde 13, y 20 = 3·6+2.",
            "A 21 y a 22 sólo se llega desde su doble, 42 y 44.",
            "Comprobado hasta 20000: hay dos caminos de entrada justo cuando el resto módulo 3 es 2."]


@animal
def libelulas():
    cuenta = Counter()
    for N in range(3, 14):
        cuenta.update(_estratos(N))
    exige(all(j % 2 == 0 and j >= 2 for j in cuenta), "Libélulas")
    return ["pasos mixtos   clases que se estrenan hasta el nivel 13"] + \
        [f"{j:7}        {cuenta[j]}" for j in range(1, max(cuenta) + 1)]


# ───────────────────────── La granja · la cadena ─────────────────────────

def _cadena_real(n, pasos):
    """Sigue la pareja (n, n+1) con su ancla y su estado (k, c)."""
    a, b, k, c = n, n + 1, 0, 1
    r = [(a, b, k, c)]
    for _ in range(pasos):
        s = transicion(k, c, a % 2)
        x, y = T(a), T(b)
        if s is None:
            exige(x == y, "fusión")
            r.append((x, y, None, None))
            break
        k, c = s
        a, b = (x, y) if y == 3 ** k * x + c else (y, x)
        exige(b == 3 ** k * a + c, "estado de la cadena")
        r.append((a, b, k, c))
    return r


@animal
def leonas():
    r = []
    for n in (25, 14):
        r.append(f"Pareja ({n}, {n+1})")
        for t, (a, b, k, c) in enumerate(_cadena_real(n, 3 if n == 25 else 6)):
            r.append(f"  paso {t}: ancla {a:3}, otro {b:3}  " +
                     (f"= 3^{k}·{a} {'+' if c >= 0 else '−'} {abs(c)}   estado ({k}, {c})" if k is not None else "  se juntaron"))
    for n in range(1, 3000):
        _cadena_real(n, 14)
    r.append("Las reglas acertaron los 14 primeros pasos de todas las parejas (n, n+1) con n < 3000.")
    return r


@animal
def tigresas():
    for k in range(1, 7):
        for c in range(-60, 61):
            for bit in (0, 1):
                s, z = transicion(k, c, bit), transicion(k, c + 200, bit)
                if s and z and s[0] == z[0] and s[0]:
                    exige(Fraction(z[1] - s[1], 200) in (Fraction(1, 2), Fraction(3, 2)), "Tigresas")
    return ["En el estado (2, 40): con bit 0 pasa a (2, 20) y con bit 1 a (2, 56).",
            "En el estado (2, 240): con bit 0 pasa a (2, 120) y con bit 1 a (2, 356).",
            "Al sumar 200 en la entrada, la salida suma 100 = 200·1/2 o 300 = 200·3/2.",
            f"Media de los factores: (1/2 + 3/2)/2 = 1. Media de sus logaritmos en base 2: {dec((math.log2(.5)+math.log2(1.5))/2)}, negativa."]


@animal
def aranas():
    r = ["k    mayor corrección encontrada   3^(−k)/2"]
    for k in range(1, 7):
        peor = Fraction(0)
        for c in range(-300, 301):
            u = Fraction(c, 3 ** k)
            for bit in (0, 1):
                s = transicion(k, c, bit)
                if s and s[0] >= 1:
                    d = Fraction(s[1], 3 ** s[0]) - (u / 2 if bit == 0 else (3 * u - 1) / 2)
                    peor = max(peor, abs(d))
        exige(peor == Fraction(1, 2 * 3 ** k), f"Arañas {k}")
        r.append(f"{k:<4} {str(peor):<29} 1/{2*3**k}")
    return r


@animal
def moscas():
    r05 = (math.sqrt(.5) + math.sqrt(1.5)) / 2
    tope = 1 + math.sqrt(.5) / (1 - r05)
    r, peor = [f"Techo para θ=1/2: {dec(tope, 2)}", "t     suma de |u|^(1/2) sobre las palabras vivas, con peso 2^(−t)"], 0
    for t, estados, _ in capas((0, 1), 22):
        s = sum(n * math.sqrt(abs(c) / 3 ** k) for (k, c), n in estados.items()) / 2 ** t
        peor = max(peor, s)
        if t % 4 == 0 or t == 22:
            r.append(f"{t:<5} {dec(s)}")
    exige(peor <= tope, "Moscas")
    return r


@animal
def palomas():
    a = acumuladas((0, 1), 21)
    r = ["t     clases que se estrenan en t+1   palabras paradas en (1, 1) al paso t"]
    for t, estados, _ in capas((0, 1), 20):
        exige(estados[(1, 1)] == a[t + 1] - 2 * a[t], f"Palomas {t}")
        if t in (3, 5, 8, 12, 16, 20):
            r.append(f"{t:<5} {a[t+1]-2*a[t]:<31} {estados[(1, 1)]}")
    return r


@animal
def hormigas():
    r = ["estado        palabra más corta que fusiona"]
    for k, c in ((1, 1), (0, 1), (1, 27), (3, -5), (5, 1000)):
        w = palabra_corta(k, c)
        r.append(f"({k}, {c}){'':<{10-len(str(c))}} {w}   ({len(w)} {'paso' if len(w) == 1 else 'pasos'})")
    peor = max((len(palabra_corta(1, c)), c) for c in range(-300, 301))
    techo = 16 * (math.ceil(math.log2(2 + abs(peor[1]))) + 1) ** 2
    exige(all(len(palabra_corta(1, c)) <= 16 * (math.ceil(math.log2(2 + abs(c))) + 1) ** 2
              for c in range(-300, 301)), "Hormigas")
    r.append(f"Entre los (1, c) con |c| ≤ 300 el peor es c={peor[1]}, con {peor[0]} pasos. El teorema garantiza {techo}.")
    return r


@animal
def abejas():
    G = [(0, 1), (0, 2), (1, 1), (1, 2)]
    TG = max(len(palabra_corta(*s)) for s in G)
    suma = sum((Fraction(sum(e[s] for s in G), 2 ** t) for t, e, _ in capas((0, 1), 24) if t % TG == 0), Fraction(0))
    exige(suma <= 2 ** TG, "Abejas")
    return [f"Colmena G = {G}. Desde cualquiera de sus celdas se fusiona en {TG} pasos o menos.",
            f"Ocupación sumada en los pasos 0, {TG}, {2*TG}, …, 24: {dec(float(suma))}.",
            f"Techo del lema: 2^{TG} = {2**TG}."]


@animal
def halconas():
    r, previo = ["t     peso de las palabras vivas con k ≤ 2"], None
    for t, e, _ in capas((0, 1), 24):
        if t and t % 4 == 0:
            m = sum(n for (k, _), n in e.items() if k <= 2) / 2 ** t
            exige(previo is None or m < previo, "Halconas")
            previo = m
            r.append(f"{t:<5} {dec(m)}")
    return r


@animal
def golondrinas():
    for k in range(0, 7):
        for c in range(1 if k == 0 else -200, 201):
            media = Fraction(sum(transicion_mod(k, c, b)[0] for b in (0, 1)), 2) - k
            exige(media == (1 if (k == 0 and c % 2) or (k, c) == (1, 1) else 0), f"Golondrinas {k} {c}")
    r = ["La altura k no tiende a subir ni a bajar, salvo en k=0 con c impar y en (1, 1), donde sube 1.",
         "Probabilidad de no haber vuelto todavía a k ≤ 1 saliendo de (3, 1):"]
    e, previo = Counter({(3, 1): 1}), 1.0
    for t in range(1, 23):
        otra = Counter()
        for (k, c), n in e.items():
            for b in (0, 1):
                s = transicion_mod(k, c, b)
                if s[0] >= 2:
                    otra[s] += n
        e = otra
        if t in (4, 10, 16, 22):
            p = sum(e.values()) / 2 ** t
            exige(p < previo, "Golondrinas regreso")
            previo = p
            r.append(f"  a los {t:2} pasos: {dec(p)}")
    return r


@animal
def aguilas():
    r = ["q    factores     media (1+q)/4"]
    for q in (1, 3, 5, 7):
        f = lambda n: n // 2 if n % 2 == 0 else (q * n + 1) // 2
        for n in range(1, 400):
            exige(Fraction(f(n + 200) - f(n), 200) == Fraction(q if n % 2 else 1, 2), "Águilas")
        r.append(f"{q:<4} 1/2 y {q}/2    {Fraction(1 + q, 4)}{'   ← Collatz, justo 1' if q == 3 else ''}")
    return r


@animal
def lechuzas():
    r = []
    for q, s, p in ((3, 5, 5), (5, 3, 3), (7, 3, 3)):
        f = lambda n: n // 2 if n % 2 == 0 else (q * n + s) // 2
        cuenta = 0
        for n in range(1, 2 ** 13):
            x, y, a, b = n, n + 1, 0, 0
            for _ in range(13):
                a, b, x, y = a + x % 2, b + y % 2, f(x), f(y)
                if x == y and a == b:
                    cuenta += 1
                    break
        exige(cuenta == 0, f"Lechuzas {q} {s}")
        r.append(f"({q}x+{s})/2, con el primo {p}: 0 encuentros equilibrados entre vecinos hasta 2^13, en 13 pasos.")
    r.append(f"Con (3x+1)/2, en las mismas condiciones, ya se juntan {acumuladas((0, 1), 13)[13]} clases módulo 2^13.")
    return r


@animal
def liebres():
    madriguera, suma, r, previo = [(1, 1), (0, 1), (1, 2)], 0.0, [], 0
    for t, e, _ in capas((0, 1), 24, transicion_mod):
        suma += sum(e[s] for s in madriguera) / 2 ** t
        if t and t % 6 == 0:
            exige(suma > previo, "Liebres")
            previo = suma
            r.append(f"  hasta el paso {t:2}: {dec(suma)}")
    return [f"Madriguera C = {madriguera}. Visitas esperadas acumuladas en la cadena modificada:"] + r + \
        ["El criterio pregunta si esta suma crece sin tope. Una tabla finita no lo decide."]


def _libro(k0, c0, bits):
    k, c, saldo, V, monedas = k0, c0, 0, 0, 0
    for b in bits:
        if k == 0 and c % 2:
            saldo -= 1
        else:
            saldo += 1 if b else -1
        if c % 2 == 0:
            monedas += 1 if b else -1
        if (k, c, b) == (1, 1, 1):
            V += 1
        k, c = transicion_mod(k, c, b)
    return saldo, V, monedas, k


@animal
def urracas():
    casos = 0
    for k0, c0 in ((0, 1), (0, 9), (1, -3), (2, 5), (3, -7)):
        for bits in product((0, 1), repeat=11):
            saldo, V, m, k = _libro(k0, c0, bits)
            exige(saldo == 2 * V + m + k0 - k, "Urracas")
            casos += 1
    bits = (0, 0, 1, 1, 1, 0, 1, 1)
    saldo, V, m, k = _libro(0, 1, bits)
    return [f"Palabra {''.join(map(str, bits))} desde (0, 1):",
            f"  crecidas − encogidas = {saldo}",
            f"  2·rebotes + monedas + altura inicial − altura final = 2·{V} + ({m}) + 0 − {k} = {2*V+m-k}",
            f"La cuenta cuadró en las {casos} palabras de 11 bits desde cinco estados distintos."]


@animal
def cabras():
    vistos, frontera = set(), {(0, g) for g in range(1, 40)}
    for _ in range(13):
        otra = set()
        for k, c in frontera:
            for b in (0, 1):
                s = transicion(k, c, b)
                if s and s not in vistos:
                    vistos.add(s)
                    otra.add(s)
        frontera = otra
    arriba = [(k, c) for k, c in vistos if k >= 1]
    exige(all(c % 3 for _, c in arriba), "Cabras")
    restos = Counter(c % 3 for _, c in arriba)
    return [f"Estados con k ≥ 1 alcanzados en 13 pasos desde las distancias 1 a 39: {len(arriba)}.",
            f"Resto de c módulo 3: {restos[1]} dan 1, {restos[2]} dan 2 y {restos[0]} dan 0.",
            "Desde la distancia 5 las dos puertas dan c=(15+1)/2=8 y c=(1−15)/2=−7. Las dos dejan resto 2."]


@animal
def ratas():
    r = []
    for n in (27, 31):
        alturas = [k for _, _, k, _ in _cadena_real(n, 24) if k is not None]
        r.append(f"Pareja ({n}, {n+1}), altura en cada paso: {' '.join(map(str, alturas))}")
    e = Counter({(8, 1): 1})
    for t in range(6):
        otra = Counter()
        for (k, c), m in e.items():
            for b in (0, 1):
                otra[transicion(k, c, b)] += m
        e = otra
    alt = Counter()
    for (k, _), m in e.items():
        alt[k - 8] += m
    exige(sum(d * m for d, m in alt.items()) == 0 and sum(alt.values()) == 64, "Ratas")
    r.append("Las 64 palabras de 6 bits desde (8, 1), según cuánto cambió la altura:")
    r.append("  " + ", ".join(f"{'+' if d > 0 else '−' if d < 0 else ''}{abs(d)}: {alt[d]}" for d in sorted(alt)))
    r.append("El cambio medio es exactamente 0, aunque la tabla no sea simétrica.")
    return r


@animal
def zorras():
    a = acumuladas((0, 1), 24)
    r = ["t     estrenos en t+3   palabras en (1, 2) al paso t   parte de las vivas"]
    for t, e, _ in capas((0, 1), 21):
        b = a[t + 3] - 2 * a[t + 2]
        exige(b >= e[(1, 2)], f"Zorras {t}")
        if t in (3, 6, 9, 12, 15, 18, 21):
            r.append(f"{t:<5} {b:<17} {e[(1, 2)]:<29} {dec(e[(1, 2)]/sum(e.values()))}")
    exige(transicion(1, 2, 0) == (1, 1) and transicion(1, 1, 1) is None, "Zorras palabra")
    return r


@animal
def lobas():
    r = ["torre k   pasos   palabras vivas"]
    for k in range(2, 12):
        for c in (-7, 0, 1, 10):
            for t, e, nuevas in capas((k, c), k - 1):
                exige(nuevas == 0 and sum(e.values()) == 2 ** t, f"Lobas {k}")
        if k in (2, 4, 6, 8, 11):
            r.append(f"{k:<9} {k-1:<7} {2**(k-1)} de {2**(k-1)}")
    return r


def _pinza(K, tope, vueltas=400):
    """Cota inferior y superior exactas del crecimiento dentro de una caja."""
    def dentro(s):
        return s is not None and s[0] <= K and abs(s[1]) <= tope
    sig, pila = {}, [(0, 1)]
    while pila:
        s = pila.pop()
        if s not in sig:
            sig[s] = [z for b in (0, 1) if dentro(z := transicion(*s, b))]
            pila += sig[s]
    previo = defaultdict(list)
    for s, zs in sig.items():
        for z in zs:
            previo[z].append(s)
    vuelve, pila = set(), [(0, 1)]
    while pila:
        s = pila.pop()
        if s not in vuelve:
            vuelve.add(s)
            pila += previo[s]
    ind = {s: i for i, s in enumerate(vuelve)}
    red = [[ind[z] for z in sig[s] if z in ind] for s in ind]
    v = [1.0] * len(red)
    for _ in range(vueltas):
        w = [v[i] + sum(v[j] for j in zs) for i, zs in enumerate(red)]
        m = max(w)
        v = [x / m for x in w]
    e = [max(1, round(x * 10 ** 12)) for x in v]
    q = [Fraction(sum(e[j] for j in zs), e[i]) for i, zs in enumerate(red)]
    return len(red), min(q), max(q)


@animal
def pumas():
    r, previo = ["caja                estados   el crecimiento es al menos"], 0
    for K, tope, publicado in ((2, 12, 1.7400), (3, 48, 1.8667), (5, 192, 1.9336)):
        n, bajo, _ = _pinza(K, tope)
        exige(abs(float(bajo) - publicado) < 1e-3 and bajo > previo, f"Pumas {K} {float(bajo)}")
        previo = bajo
        r.append(f"k ≤ {K}, |c| ≤ {tope:<6} {n:7}   {dec(float(bajo), 5)}")
    r.append("Registro del laboratorio con k ≤ 19 y 22 536 304 estados: 1,989042. No se repite aquí.")
    return r


@animal
def langostas():
    r = ["caja                una tenaza    otra tenaza"]
    for K, tope in ((2, 12), (3, 48), (5, 192)):
        _, bajo, alto = _pinza(K, tope, 1500)
        exige(bajo <= alto and float(alto - bajo) < 1e-5, f"Langostas {K} {float(alto-bajo)}")
        r.append(f"k ≤ {K}, |c| ≤ {tope:<6} {dec(float(bajo), 7)}     {dec(float(alto), 7)}")
    r.append("Las dos cuentas usan fracciones exactas. El valor verdadero de la caja queda en medio.")
    return r


@animal
def ovejas():
    P, e, cuenta = 16, Counter({(0, 1): 1}), []
    for t in range(1, P + 1):
        otra, vuelven = Counter(), 0
        for (k, c), n in e.items():
            for b in (0, 1):
                s = transicion(k, c, b)
                if s == (0, 1):
                    vuelven += n
                elif s:
                    otra[s] += n
        e = otra
        cuenta.append(vuelven)
    exige(cuenta[1:] == [1, 0, 0, 1, 1, 3, 5, 6, 11, 19, 31, 55, 98, 176, 313], "Ovejas")
    return ["largo   2  3  4  5  6  7  8  9  10  11  12  13  14   15   16",
            "vuelven " + "  ".join(map(str, cuenta[1:])),
            "La tesis de 2007 anotaba 9 + 11 = 20 de largo 11. La cuenta da 19.",
            "La palabra sobrante ya había vuelto en el paso 9, así que no era un primer retorno."]


# ───────────────────────── La granja · los puentes ─────────────────────────

@animal
def tortolas():
    k, c, palabra = 2, 36, (0, 1, 1, 0, 1)
    a, b = transicion(k, c, 0), transicion(k, c, 1)
    d = c + (1 - 3 ** k) // 2
    r = [f"Desde ({k}, {c}) nacen {a} y {b}. Su diferencia es {b[1]-a[1]} = 2^{v2(d)}."]
    exige(b[1] - a[1] == d, "Tórtolas")
    for i, bit in enumerate(palabra, 1):
        exige(a[0] == b[0] and a[1] % 2 == b[1] % 2, "Tórtolas paridad")
        a, b = transicion(*a, bit), transicion(*b, bit)
        exige(v2(b[1] - a[1]) == v2(d) - i, "Tórtolas ritmo")
        r.append(f"  bit {bit}: {a} y {b}, diferencia {b[1]-a[1]} = 2^{v2(b[1]-a[1])} · {(b[1]-a[1]) >> v2(b[1]-a[1])}")
    exige(a[1] % 2 != b[1] % 2, "Tórtolas separación")
    r.append(f"Se acabaron los doses: tras {len(palabra)} pasos uno es par y el otro impar, y ahí se separan.")
    return r


@animal
def avispas():
    r = ["k    c    los dos hijos    ¿distinta paridad?"]
    for k in range(1, 9):
        for c in range(-200, 201, 2):
            a, b = transicion(k, c, 0)[1], transicion(k, c, 1)[1]
            exige(((a - b) % 2 == 1) == (k % 2 == 1), "Avispas")
        if k <= 4:
            a, b = transicion(k, 20, 0)[1], transicion(k, 20, 1)[1]
            r.append(f"{k:<4} 20   {a:3} y {b:<10} {'sí' if (a-b) % 2 else 'no'}")
    r.append("Comprobado hasta k=8 con todos los c pares entre −200 y 200.")
    return r


@animal
def viboras():
    c = 1398101
    exige(3 * c + 1 == 2 ** 22 and transicion(2, c, 0) == (3, 2 ** 21), "Víboras")
    exige(transicion(3, 2 ** 21, 1)[1] == 3145715, "Víboras recarga")
    for k in range(3, 7):
        for x in range(-501, 502, 2):
            for j in range(1, 8):
                h0, h1 = transicion(k, x, 0)[1], transicion(k, x, 1)[1]
                exige((h0 % 2 ** j == 0) == ((3 * x + 1) % 2 ** (j + 1) == 0), "Víboras 0")
                exige((h1 % 2 ** j == 0) == ((x - 3 ** (k - 1)) % 2 ** (j + 1) == 0), "Víboras 1")
    return [f"c = {c}: 3c+1 = {3*c+1} = 2^22. Su hijo con bit 0 es 2^21 = {2**21}.",
            "Los ceros del hijo ya estaban escritos en las últimas cifras de c.",
            f"Pero basta un bit compartido 1 para que el valor siguiente sea {transicion(3, 2**21, 1)[1]}, impar.",
            "Por eso muchos ceros no obligan a una racha larga."]


@animal
def loras():
    r = ["largo j   palabras   restos que siguen vivos por palabra"]
    for j in range(1, 8):
        por = Counter()
        for c in range(1, 2 ** (j + 1), 2):
            for w in product((0, 1), repeat=j):
                h, vive = (3 * c + 1) // 2, True
                for b in w:
                    if h % 2:
                        vive = False
                        break
                    h = h // 2 if b == 0 else (3 * h + 1 - 27) // 2
                por[w] += vive
        exige(set(por.values()) == {1} and len(por) == 2 ** j, f"Loras {j}")
        r.append(f"{j:<9} {2**j:<10} exactamente 1 de los {2**j} restos impares módulo 2^{j+1}")
    return r


@animal
def suricatas():
    r = ["módulo   grupos que quedan conectados"]
    for m in range(1, 13):
        M, padre = 2 ** m, list(range(2 ** m))

        def raiz(x):
            while padre[x] != x:
                padre[x] = padre[padre[x]]
                x = padre[x]
            return x
        for x in range(M):
            padre[raiz((3 * x - 4) % M)] = raiz(x)
            padre[raiz((3 * x - 13) % M)] = raiz(x)
        grupos = len({raiz(x) for x in range(M)})
        exige(grupos == 1, f"Suricatas {m}")
        if m == 3:
            exige(((3 * 0 - 4) % 8, (3 * 0 - 13) % 8) == (4, 3), "Suricatas módulo 8")
        if m in (1, 3, 6, 9, 12):
            r.append(f"2^{m:<6} {grupos}")
    r.append("Módulo 8, desde 0: con 3x−4 se va a 4, y con 3x−13 se va a 3. Combinando las dos se conectan los ocho restos.")
    return r


@animal
def gaviotas():
    r = ["T     lo que se quiere acotar   la cota"]
    for largo in (6, 10, 14):
        suma = monedas = fondo = 0
        for bits in product((0, 1), repeat=largo):
            k, c, s = 0, 1, 0
            for b in bits:
                if c % 2 == 0:
                    s += 1 if b else -1
                    monedas += 1
                k, c = transicion_mod(k, c, b)
            if k <= 1:
                fondo += 1
                suma += s
        W = 2 ** largo
        p = fondo / W
        cota = math.sqrt(monedas / W * p * (1 - p))
        exige(abs(suma / W) <= cota, "Gaviotas")
        r.append(f"{largo:<5} {dec(abs(suma/W)):<25} {dec(cota)}")
    return r


@animal
def truchas():
    r = ["Subir de k a k+1 al leer la excursión desde el final (peso k−1):"]
    for k in (2, 3, 5, 10, 50):
        sube = Fraction(k, 2 * (k - 1))
        exige(sube + Fraction(k - 2, 2 * (k - 1)) == 1, "Truchas")
        r.append(f"  desde {k:2}: probabilidad {sube} = {dec(float(sube))}")
    e, N = {2: 1.0}, 900
    for t in range(1, N + 1):
        otra = defaultdict(float)
        for k, p in e.items():
            otra[k] += p / 2
            otra[k + 1] += p / 4
            if k > 2:
                otra[k - 1] += p / 4
        e = otra
        if t in (100, 400, 900):
            q = sum(e.values()) * math.sqrt(t)
            exige(abs(q - 2 / math.sqrt(math.pi)) < .02, "Truchas balota")
            r.append(f"Seguir vivo a los {t} pasos, por √{t}: {dec(q)}")
    r.append(f"El límite de esa columna es 2/√π = {dec(2/math.sqrt(math.pi))}.")
    return r


@animal
def grullas():
    azar, muestras = random.Random(20261231), []
    for _ in range(4000):
        k, P, W = 2, 1.5, -.5
        for _ in range(1500):
            if azar.random() < .5:
                sube = azar.random() < .5
            else:
                sube = azar.random() < k / (2 * (k - 1))
                k += 1 if sube else -1
            if sube:
                W -= P / 2
                P *= 1.5
            else:
                P /= 2
            if P < 1e-9:
                break
        muestras.append(abs(W))
    med = sorted(muestras)[2000]
    exige(14 < med < 22, f"Grullas {med}")
    return [f"4000 excursiones simuladas al revés en el modelo V2, semilla fija: mediana {dec(med, 2)}.",
            "Registro del laboratorio con 20 000: mediana 17,50.",
            "En la cadena real, registro del laboratorio, mediana de log10|u| al volver:",
            "  desde c0 = 997:          +1,195", "  desde c0 = 999983:       +1,213", "  desde c0 = 999999937:    +1,263"]


@animal
def efimeras():
    r = ["arranque c0     tras bit 0       tras bit 1"]
    for c0 in (999983, 999999937):
        partes = []
        for bit in (0, 1):
            k, c = (3, (3 * c0 + 1) // 2) if bit == 0 else (1, (c0 - 3) // 2)
            A = v2(3 ** k - 1)
            z = v2(c)
            partes.append(f"racha {z} fija" if z < A else f"racha {A} o más")
        r.append(f"{c0:<15} {partes[0]:<16} {partes[1]}")
    return r + ["La primera racha está escrita en las cifras de c0, y cambia de un arranque a otro.",
                "Registro del laboratorio, 260 000 excursiones: la diferencia entre bits de apertura era de 7 sigmas",
                "con c0 = 999983. En las rachas que cierran después del paso 100 se anuló (z = −0,2 y −0,4)."]


# ───────────────────────── El foso ─────────────────────────

@animal
def cebras():
    u = math.log(2) / math.log(3)
    r = [f"Umbral log 2 / log 3 = {dec(u, 6)}", "parte de factores 3/2   exponente medio"]
    for q in (.5, .6, .63, .64):
        e = q * math.log(1.5) + (1 - q) * math.log(.5)
        exige((e < 0) == (q < u), "Cebras")
        r.append(f"{dec(q, 2):<23} {'−' if e < 0 else '+'}{dec(abs(e))}")
    minimo = min(Fraction(abs(c), 3) for c in range(-50, 51) if c)
    r.append(f"Lo que se cayó: en el fondo (k ≤ 1) con c ≠ 0 se tiene |u| ≥ {minimo}. Ahí la parte sumada manda,")
    r.append("y la deriva medida fue de +0,02 por paso (en logaritmo natural), no de −0,13 como daba la fórmula.")
    return r


@animal
def queltehues():
    grupos = defaultdict(list)
    for w in product((0, 1), repeat=12):
        k, c, alturas = 3, 2, [3]
        for b in w:
            k, c = transicion_mod(k, c, b)
            alturas.append(k)
        grupos[tuple(alturas)].append(w)
    atados = compartidas = fijas = 0
    for alt, ws in grupos.items():
        malo = False
        for i in range(12):
            if alt[i] == alt[i + 1]:
                compartidas += 1
                f = sum(w[i] for w in ws) / len(ws)
                fijas += f in (0, 1)
                malo |= f != .5
        atados += malo
    exige(atados > .9 * len(grupos), "Queltehues")
    return [f"Desde (3, 2), las 4096 palabras de 12 bits hacen {len(grupos)} caminos de alturas distintos.",
            f"En {atados} de ellos el camino ya sesga algún bit compartido.",
            f"De {compartidas} posiciones compartidas, {fijas} quedan decididas del todo por el camino.",
            "Una moneda libre no podría hacer eso."]


@animal
def castoras():
    def exceso(ley, N):
        V = sum(map(sum, ley.values()))
        return sum((Fraction(N * sum(x * x for x in f), sum(f)) - sum(f) for f in ley.values()), Fraction(0)) / V

    madre = {2: [4, 3, 0, 3, 0, 3, 0, 3]}
    hija = {2: [0] * 4, 3: [0] * 4}
    for c, n in enumerate(madre[2]):
        if c % 2 == 0:
            hija[2][c // 2 % 4] += n
            hija[2][(3 * c - 8) // 2 % 4] += n
        else:
            hija[3][(3 * c + 1) // 2 % 4] += n
    e, f = exceso(madre, 8), exceso(hija, 4)
    exige(hija == {2: [8, 0, 0, 0], 3: [3] * 4} and f / e == Fraction(48, 25), "Castoras")
    return [f"Reparto inventado en k=2 sobre los restos 0…7: {madre[2]}",
            f"Un paso después: k=2 → {hija[2]}, k=3 → {hija[3]}",
            f"Exceso antes: {e}. Exceso después: {f}. Razón: {f/e}, mayor que 1.",
            "Bastó un ejemplo para saber que el balance, solo, no hace encoger el exceso."]


@animal
def erizas():
    r, previo = ["pasos t     cifras binarias de la caja   por paso"], 9
    for t in (100, 10 ** 4, 10 ** 6, 10 ** 8):
        h = math.ceil((4 * (t + 1) ** 2 * (3 * t + 1)) ** .25)
        bits = math.log2(h) + 1 + math.log2(4 * (t + 1) * (t + 2)) + (h + 1) * math.log2(3)
        exige(bits / t < previo, "Erizas")
        previo = bits / t
        r.append(f"10^{round(math.log10(t)):<8} {bits:<28.0f} {dec(bits/t)}")
    r.append("La mitad de las excursiones vivas cabe en una caja con 2^(esas cifras) lugares.")
    r.append("Como las cifras por paso tienden a 0, los choques no pueden bajar a un ritmo geométrico fijo.")
    return r


def _choques(c0, M, pasos, m):
    e = Counter({(2, c0 % 2 ** M): 1})
    for t in range(pasos + 1):
        V, N = sum(e.values()), 2 ** m
        marg, fibra, masa = Counter(), Counter(), Counter()
        for (k, c), n in e.items():
            marg[c % N] += n
            fibra[k, c % N] += n
            masa[k] += n
        por = Counter()
        for (k, _), n in fibra.items():
            por[k] += n * n
        yield t, N * sum(n * n for n in marg.values()) / V ** 2 - 1, sum(N * por[k] / masa[k] for k in masa) / V - 1
        Q, otra = 2 ** (M - t), Counter()
        for (k, c), n in e.items():
            if c % 2 == 0:
                otra[k, c // 2 % (Q // 2)] += n
                otra[k, (3 * c + 1 - 3 ** k) % Q // 2] += n
            else:
                otra[k + 1, (3 * c + 1) % Q // 2] += n
                if k >= 3:
                    otra[k - 1, (c - 3 ** (k - 1)) % Q // 2] += n
        e = otra


@animal
def piranas():
    filas = {t: e for t, e, _ in _choques(999983, 25, 17, 8)}
    exige(filas[0] == 255 and filas[17] < filas[8] < filas[0], "Pirañas")
    return ["t     exceso de choques módulo 2^8, desde c0 = 999983"] + \
        [f"{t:<5} {dec(filas[t])}" for t in (0, 4, 8, 11, 14, 17)] + \
        [f"Ritmo medio entre t=8 y t=17: {dec((filas[17]/filas[8])**(1/9), 3)} por paso.",
         "Registro del laboratorio hasta t=26: exceso 0,025 y ritmo medio cercano a 0,7."]


@animal
def ballenas():
    r = ["t     exceso mezclando alturas   exceso separado por altura"]
    for t, junto, aparte in _choques(999983, 25, 17, 8):
        exige(junto <= aparte + 1e-9, "Ballenas")
        if t in (0, 4, 8, 11, 14, 17):
            r.append(f"{t:<5} {dec(junto):<26} {dec(aparte)}")
    r.append("La segunda columna nunca queda por debajo de la primera.")
    return r


@animal
def tortugas():
    c = 2 / math.sqrt(math.pi)
    s = lambda p, n: c * sum(i ** -p for i in range(1, n + 1))
    r = ["excursiones   plazo i^2,5    plazo i^2"]
    for n in (10, 1000, 100000):
        r.append(f"{n:<13} {dec(s(1.25, n), 2):<14} {dec(s(1, n), 2)}")
    r.append("Son las excursiones que se esperan fuera de plazo si durar más de T tiene probabilidad cercana a 1,128/√T.")
    r.append("Con i^2,5 la suma se queda por debajo de " + dec(c * 5, 2) + ". Con i^2 crece sin tope.")
    exige(s(1.25, 100000) < c * 5, "Tortugas")
    return r


# ───────────────────────── Los vecinos famosos ─────────────────────────

@animal
def mangostas():
    def ley(k, c, n):
        e, r = Counter({c: 1}), []
        for t in range(n):
            r.append(Fraction(sum(m for x, m in e.items() if x % 2), 2 ** t))
            otra = Counter()
            for x, m in e.items():
                if x % 2 == 0:
                    otra[x // 2] += m
                    otra[(3 * x + 1 - 3 ** k) // 2] += m
            e = otra
        return r
    for k in range(2, 8):
        A = v2(3 ** k - 1)
        for c in range(-128, 129):
            z = A if c == 0 else min(v2(c), A)
            esp = [Fraction(int(t == z)) if z < A else (Fraction(1, 2 ** (t - A + 1)) if t >= A else Fraction(0)) for t in range(11)]
            exige(ley(k, c, 11) == esp, f"Mangostas {k} {c}")
    r = ["Con k=4 se tiene 3^4−1 = 80 = 2^4·5, así que A=4."]
    for c in (8, 16):
        r.append(f"  c={c:2}: " + ", ".join(f"racha {t} con prob. {p}" for t, p in enumerate(ley(4, c, 8)) if p) + (" …" if c == 16 else ""))
    r.append("Comprobado para k = 2, …, 7 y |c| ≤ 128.")
    return r


@animal
def gacelas():
    r = ["t     probabilidad de seguir fuera   1/(t+1)"]
    e = Counter({(2, 5): 1})
    for t in range(1, 23):
        otra = Counter()
        for (k, c), n in e.items():
            for b in (0, 1):
                s = transicion(k, c, b)
                if s[0] >= 2:
                    otra[s] += n
        e = otra
        p = Fraction(sum(e.values()), 2 ** t)
        exige(p >= Fraction(1, t + 1), "Gacelas")
        if t in (1, 2, 5, 10, 16, 22):
            r.append(f"{t:<5} {dec(float(p)):<30} {dec(1/(t+1))}")
    return ["Excursión desde (2, 5), hasta llegar a k=1:"] + r


@animal
def lagartijas():
    r = ["m      N = 2^m     cota 3/N + 66/h + 1/(4h³), con h = N^6"]
    for m in (10, 12, 16, 20):
        N = 2 ** m
        h = N ** 6
        cota = Fraction(3, N) + Fraction(66, h) + Fraction(1, 4 * h ** 3)
        exige(cota < Fraction(301, 100 * N), "Lagartijas")
        r.append(f"{m:<6} {N:<11} {float(cota):.3e}".replace(".", ","))
    r.append("Con m=10, la probabilidad de no haber tenido 1024 oportunidades es menor que 0,3 %.")
    return r


@animal
def martas():
    a = serie_publicada("bfile_merging_classes_3x1.txt")
    mia = acumuladas((0, 1), 20)
    exige(all(a[k] == mia[k] for k in range(3, 21)), "Martas serie")
    r, previo = ["pasos h   parejas que aún no se juntan   esa parte por √h"], 1
    for h in (5, 10, 15, 20, 25, 30, max(a)):
        p = 1 - a[h] / 2 ** h
        exige(p < previo, "Martas")
        previo = p
        r.append(f"{h:<9} {dec(p):<30} {dec(p*math.sqrt(h), 3)}")
    r.append(f"Hasta h=20 se recalculó aquí. Los demás valores son de A398792 (seqs/), hasta h={max(a)}.")
    return r


@animal
def tejonas():
    for t in (6, 9, 12):
        reales = Counter()
        for n in range(1, 2 ** t + 1):
            _, _, k, c = _cadena_real(n, t)[-1]
            reales["juntos" if k is None else (k, c)] += 1
        teoria = Counter()
        fusionadas = acumuladas((0, 1), t)[t]
        for s, estados, _ in capas((0, 1), t):
            teoria = Counter(estados)
        teoria["juntos"] = fusionadas
        exige(reales == teoria, f"Tejonas {t}")
    r = ["estado a los 12 pasos   parejas (n, n+1), n=1…4096   palabras de 12 bits"]
    for s in ["juntos", (0, 1), (1, 1), (1, 2), (2, -1)]:
        r.append(f"{str(s):<23} {reales[s]:<28} {teoria[s]}")
    r.append(f"Coinciden en los {len(reales)} estados distintos, sin excepción.")
    return r


def _gao(n, tope):
    x, y, a, b = n, n + 1, 0, 0
    for t in range(1, tope + 1):
        if x == 1 or y == 1:
            return None
        a, b, x, y = a + (x % 2 == 0), b + (y % 2 == 0), C(x), C(y)
        if x == y:
            return t if a == b and x != 1 else None
    return None


@animal
def hienas():
    r, juntas = ["números hasta x   parte con n y n+1 juntos (mapa clásico)"], 0
    primeros, cortes = [], {100: 0, 1000: 0, 10000: 0, 30000: 0}
    for n in range(1, 30000):
        if _gao(n, 400):
            juntas += 1
            if len(primeros) < 6:
                primeros.append(n)
        if n + 1 in cortes:
            r.append(f"{n+1:<17} {dec(juntas/(n+1))}")
    t = _gao(primeros[0], 400)
    r.append(f"Primeros n: {', '.join(map(str, primeros))}.")
    r.append(f"Con n={primeros[0]}, a los {t} pasos: {flecha(camino(primeros[0], t, C))}")
    r.append(f"Con n={primeros[0]+1}, a los {t} pasos: {flecha(camino(primeros[0]+1, t, C))}")
    return r


def _altura(n):
    h = m = 0
    while n != 1:
        m += n % 2 == 0
        n = C(n)
        h += 1
    return h, m


@animal
def alpacas():
    r = []
    for a, b in ((943, 949), (7083, 7099), (57346, 57370)):
        v = {_altura(n) for n in range(a, b + 1)}
        exige(len(v) == 1, f"Alpacas {a}")
        h, m = v.pop()
        r.append(f"{a} … {b}: {b-a+1} números seguidos, todos con {h} pasos clásicos y {m} divisiones.")
    return r


@animal
def condoras():
    M = 2 ** 10
    alt = [None] + [_altura(n)[0] for n in range(1, M + 1)]
    K = sum(1 for n in range(1, M) if (n > 1 and alt[n] == alt[n - 1]) or (n < M - 1 and alt[n] == alt[n + 1]))
    exige(K == 620, f"Cóndoras {K}")
    v = {_altura(n)[0] for n in range(722067240, 722067240 + 176)}
    exige(v == {190}, "Cóndoras racha")
    return [f"Entre 1 y 1023, {K} números tienen un vecino con su misma altura: {dec(K/1023)} del total.",
            "Los 176 números seguidos desde 722067240 tienen todos altura 190."]


def _residuo(n):
    r = Fraction(1)
    while n != 1:
        if n % 2:
            r *= 1 + Fraction(1, 3 * n)
        n = T(n)
    return r


@animal
def pandas():
    exige(_residuo(993) == Fraction(2 ** 61, 1840049047529878113), "Pandas 993")
    alt, iguales, peor = {}, 0, (0, 0)
    for n in range(1, 20001):
        alt[n] = _altura(n)
        h, m = alt[n]
        peor = max(peor, (2 ** m / (3 ** (h - m) * n), -n))
        if n > 1 and alt[n][0] == alt[n - 1][0]:
            exige(alt[n][1] == alt[n - 1][1], "Pandas igualdad")
            iguales += 1
    exige(-peor[1] in [993 * 2 ** i for i in range(5)], f"Pandas récord {peor}")
    h, m = alt[27]
    return [f"27 llega a 1 con {m} divisiones y {h-m} pasos impares: residuo {dec(float(_residuo(27)))}.",
            f"El mayor residuo hasta 20000 es {dec(float(_residuo(993)), 6)}, en 993 y sus dobles.",
            f"Hasta 20000 hay {iguales} parejas vecinas con la misma altura. En todas coinciden también las divisiones."]


@animal
def marmotas():
    B, x = 2 ** 20, 2 ** 21 - 1
    y, S, tramo = x, 0, Fraction(1)
    while y >= B:
        if y % 2:
            tramo *= 1 + Fraction(1, 3 * y)
            S += 1
        y = C(y)
    total, base = _residuo(x), _residuo(y)
    exige(total == tramo * base and tramo <= (1 + Fraction(1, 3 * B)) ** S, "Marmotas")
    return [f"x = 2^21 − 1 = {x} baja por primera vez de 2^20 en {y}, tras {S} pasos impares.",
            f"  residuo arriba  {dec(float(tramo), 9)}   (techo {dec(float((1+Fraction(1, 3*B))**S), 9)})",
            f"  residuo abajo   {dec(float(base), 9)}",
            f"  residuo total   {dec(float(total), 9)} = producto de los dos"]


@animal
def cigarras():
    a = serie_publicada("bfile_merging_classes_3x1.txt")
    r, previo = ["paso h   parejas sin juntarse   multiplicado por √h"], (1, 0)
    for h in (8, 12, 16, 20, 24, 28, 32, 36):
        p = 1 - a[h] / 2 ** h
        exige(p < previo[0] and p * math.sqrt(h) > previo[1], "Cigarras")
        previo = p, p * math.sqrt(h)
        r.append(f"{h:<8} {dec(p):<22} {dec(p*math.sqrt(h), 3)}")
    r.append("Hasta h=36 la última columna aún crece. El teorema dice que nunca pasa de cierto tope")
    r.append("ni se acerca a cero: ése es el sentido de «la cola tiene orden 1/√h».")
    return r


def _cargas(tope):
    """E (divisiones) y O (impares) hasta la primera llegada a 1, para n < tope."""
    E, O = [0] * tope, [0] * tope
    for n in range(2, tope):
        x, e, o = n, 0, 0
        while x >= n:
            o += x % 2
            e += 1
            x = T(x)
        E[n], O[n] = E[x] + e, O[x] + o
    return E, O


@animal
def pinguinas():
    E, O = _cargas(200000)
    exige((E[27], O[27]) == (70, 41), "Pingüinas 27")
    r, menor = [f"27: E={E[27]} divisiones, O={O[27]} impares, carga 70 − 82 = −12.", "Cada vez más al sur (primer n con esa carga):"], 0
    hitos = []
    for n in range(1, 200000):
        if E[n] - 2 * O[n] < menor:
            menor = E[n] - 2 * O[n]
            hitos.append(f"{n} ({menor})".replace("-", "−"))
    exige(menor < -12, "Pingüinas")
    return r + ["  " + ", ".join(hitos[-8:])]


@animal
def flamencas():
    E, O = _cargas(110000)
    r, cuentas = ["ventana               cuántos con carga −12   el primero"], []
    for Y in (2000, 5000, 10000, 20000, 50000, 100000):
        fin = Y * 1065 // 1000
        hay = [n for n in range(Y, fin) if E[n] - 2 * O[n] == -12]
        for n in hay[:3]:
            h, m = _altura(n)
            exige(m - 2 * (h - m) == -12, f"Flamencas {n}")
        cuentas.append(len(hay))
        r.append(f"{f'[{Y}, {fin})':<21} {len(hay):<23} {hay[0] if hay else 'ninguno'}")
    exige(cuentas == [11, 0, 0, 83, 15, 5], f"Flamencas {cuentas}")
    r.append("Abajo hay ventanas vacías. El teorema promete visitas en las suficientemente altas, y no dice desde dónde.")
    return r


@animal
def luciernagas():
    a, b = (Fraction(12629, 1000), Fraction(13139, 1000)), (Fraction(12874, 1000), Fraction(13235, 1000))
    bajo, alto = (a[0] + b[0]) / 4, (a[1] + b[1]) / 4
    exige((bajo, alto) == (Fraction("6.37575"), Fraction("6.5935")), "Luciérnagas")
    return ["Salidas futuras medias, intervalos conjuntos del 99 % (registro del laboratorio):",
            "  desde (0, 1):    9,925 a 10,053   con 20 000 000 de cadenas de Ladin",
            "  desde (2, +1):  12,629 a 13,139   con 141 106",
            "  desde (2, −1):  12,874 a 13,235   con 372 803",
            f"La identidad 4·g(1,1) = g(2,1) + g(2,−1) regala otro intervalo: {dec(float(bajo), 5)} a {dec(float(alto), 5)}."]


# ───────────────────────── La Casa ─────────────────────────

@animal
def ocelotas():
    def tiempos(n):
        x, y, z, rachas, antes, baja = n, 1, 1, 0, 0, None
        for t in range(1, 2000):
            if x % 2:
                y *= 3
                rachas += not antes
            antes = x % 2
            z *= 2
            x = T(x)
            if baja is None and x < n:
                baja = t
            if y < z:
                return t, baja, rachas
    peor = (0, 0)
    for n in range(2, 30000):
        cruce, baja, rachas = tiempos(n)
        exige(cruce == baja, f"Ocelotas {n}")
        peor = max(peor, (rachas, -n))
    c, b, q = tiempos(27)
    return [f"27: el pronóstico 3^impares/2^pasos baja de 1 en el paso {c}, tras {q} rachas de impares.",
            f"  El número baja de 27 en el paso {b}: el mismo.",
            f"De 2 a 29999 coincidieron siempre. El que más rachas usó fue {-peor[1]}, con {peor[0]}."]


@animal
def corzas():
    r = ["pasos K   restos sin bajar nunca de 1   de 2^K"]
    for K in (3, 6, 10, 14):
        d = 0
        for n in range(2 ** K):
            x, p, vivo = n, 1, True
            for t in range(1, K + 1):
                p *= 3 if x % 2 else 1
                x = T(x)
                if p < 2 ** t:
                    vivo = False
                    break
            if vivo:
                exige(n % 4 == 3, "Corzas residuo")
                d += 1
        if K == 10:
            exige(d == 64, "Corzas K=10")
        r.append(f"{K:<9} {d:<29} {dec(100*d/2**K, 2)} %")
    exige(3 ** 63 < 2 ** 100, "Corzas 63")
    r.append("Todos los que aguantan dejan resto 3 módulo 4.")
    r.append("Como 3^63 < 2^100, un fugitivo tendría que subir en más de 63 de cada 100 pasos.")
    return r


@animal
def chinchillas():
    exige(3 ** 5 < 4 ** 4, "Chinchillas")
    v = sorted(math.log(camino(n, 20)[-1]) / math.log(n) for n in range(2 ** 19, 2 ** 20, 53))
    med = v[len(v) // 2]
    exige(abs(med - .788) < .01, f"Chinchillas {med}")
    return [f"3^5 = {3**5} y 4^4 = {4**4}. Como 243 < 256, vale el exponente 4/5:",
            "  casi todo número n baja en algún momento de n^0,8.",
            f"El límite del método es log 3/log 4 = {dec(math.log(3)/math.log(4), 5)}.",
            f"En {len(v)} números entre 2^19 y 2^20, tras 20 pasos, el exponente mediano fue {dec(med, 3)}."]


@animal
def perdices():
    def sigue(x, w, M):
        for b in w:
            x = (3 * x + 1 if b else x) * pow(2, -1, M) % M
        return x
    for m in (1, 2, 3):
        M = 3 ** m
        for w in product((0, 1), repeat=7):
            f = pow(3, sum(w)) * pow(pow(2, -1, M), 7, M)
            for x in range(M):
                exige((sigue(x, w, M) - sigue(0, w, M) - f * x) % M == 0, "Perdices")
    r = ["Restos módulo 9 tras leer una palabra, saliendo de 0, 1, …, 8:"]
    for w in ((0, 0, 0, 0), (0, 1, 0, 0), (0, 1, 1, 0)):
        r.append(f"  {''.join(map(str, w))} ({sum(w)} impares): {' '.join(str(sigue(x, w, 9)) for x in range(9))}")
    r.append("Con dos impares ya da igual dónde se empezó: 9 = 3^2.")
    r.append(f"Tres pasos sin bajar de 1 dejan a 3 y a 7: {flecha(camino(3, 3))} y {flecha(camino(7, 3))}.")
    return r


@animal
def jinetas():
    r, margen = ["palabra    semilla   aditivo   final   margen   ¿paradoja?"], []
    for w in ("00111101", "01011101", "10011101"):
        u = next(n for n in range(3, 3 + 256) if "".join(str(x % 2) for x in camino(n, 7)) == w)
        fin = camino(u, 8)[-1]
        B = 256 * fin - 243 * u
        margen.append(13 * u - B)
        r.append(f"{w}   {u:<9} {B:<9} {fin:<7} {str(margen[-1]).replace('-', '−'):<8} {'sí' if fin >= u else 'no'}")
    exige(margen == [1536, -512, 1792], "Jinetas")
    r.append("Cada palabra sale de la anterior cambiando un 01 por 10. El margen baja y luego sube.")
    return r


@animal
def vicunas():
    for k in range(5000):
        exige(camino(64 * k + 15, 6)[-1] == T(54 * k + 13) == 81 * k + 20, "Vicuñas")
        exige(min(camino(64 * k + 15, 6)) == 64 * k + 15, "Vicuñas arriba")
    return [f"15: {flecha(camino(15, 7))}", f"13: {flecha(camino(13, 1))}",
            "El 13, que es menor, ya estaba en 20 antes de que el 15 bajara a 10.",
            "Lo mismo pasa con 64k+15 y 54k+13, que se ven en 81k+20. Comprobado para k < 5000."]


# ───────────────────────── El Ratón y el Zorro ─────────────────────────

def _socio(n, tope):
    """Encuentro con un menor que minimiza el mayor de los dos relojes."""
    mio = {}
    for i, v in enumerate(camino(n, tope)):
        mio.setdefault(v, i)
    mejor = None
    for m in range(1, n):
        x = m
        for j in range(tope + 1):
            if x in mio:
                q = (max(mio[x], j), mio[x], j, m, x)
                if mejor is None or q < mejor:
                    mejor = q
                break
            x = T(x)
    return mejor


@animal
def raton():
    exige(_socio(15, 12) == (6, 6, 1, 13, 20), "Ratón 15")
    exige(_socio(27, 58) is None and _socio(27, 60) == (59, 59, 0, 23, 23), "Ratón 27")
    a, b = 57788187, 28892475
    exige(camino(a, 159)[-1] == camino(b, 74)[-1] == 692, "Ratón relojes")
    total = 9 * 2 ** 16
    exige(total == 589824, "Ratón módulo")
    return ["15 se encuentra con el menor 13 en 20: 15 llega en 6 pasos y 13 en 1.",
            "27 es más terco: con 58 pasos por lado no encuentra a ningún menor. En el paso 59 cae justo sobre 23.",
            f"{a} y {b} se encuentran en 692, a los 159 y a los 74 pasos.",
            f"De {total} familias, el certificado da un gemelo menor en {total-6815}: el {dec(100*(total-6815)/total, 5)} %.",
            "Quedaron 6815 sin regla."]


@animal
def zorro():
    padres = [int(x) for x in (REPO / "zenodo/fase5_20261222/suplemento/padres.txt").read_text().split()]
    exige(len(padres) == len(set(padres)) == 6800 and 212383 in padres, "Zorro padres")
    for r0, l, d in ((39423, lambda t: 59049 * t + 35521, 9855), (52223, lambda t: 34992 * t + 27883, 13055),
                     (59135, lambda t: 39366 * t + 35521, 14783)):
        for t in range(300):
            n = 65536 * t + r0
            suyo = set(camino(n, 60))
            exige(l(t) < n and 16384 * t + d < n, "Zorro menor")
            exige(suyo & set(camino(l(t), 60)) or suyo & set(camino(16384 * t + d, 60)), "Zorro quince")
    r = ["Padre P(t) = 212383 + 589824t. Primer paso en que cada miembro baja de sí mismo:"]
    fechas = []
    for t in range(8):
        n = 212383 + 589824 * t
        x, i = n, 0
        while x >= n:
            x, i = T(x), i + 1
        fechas.append(i)
        r.append(f"  t={t}: {n:<8} baja en el paso {i}")
    exige(len(set(fechas)) > 2, "Zorro fechas")
    r.append("Cada uno baja, pero cada uno a su hora. Falta una regla que sirva para todos los t a la vez.")
    r.append(f"Lista publicada: {len(padres)} padres, del {padres[0]} al {padres[-1]}.")
    return r


@animal
def camaleonas():
    fases = []
    for a in (-1, -5, -17):
        x = a
        while True:
            fases.append(x)
            x = T(x)
            if x == a:
                break
    exige(len(fases) == 15, "Camaleonas fases")
    viaje, i, tramos = hasta_uno(27)[:-1], 0, []
    exige(len(viaje) == 70, "Camaleonas largo")
    while i < 70:
        largo, quien = 0, None
        for f in fases:
            x, j = f, i
            while j < 70 and x % 2 == viaje[j] % 2:
                x, j = T(x), j + 1
            if j - i > largo:
                largo, quien = j - i, f
        tramos.append((largo, quien))
        i += largo
    exige(len(tramos) == 17, f"Camaleonas {len(tramos)}")
    r = ["Los 70 pasos del 27, cortados en copias de los fantasmas:"]
    textos = [f"{n} de {str(q).replace('-', '−')}" for n, q in tramos]
    for i in range(0, 17, 6):
        r.append("  " + ", ".join(textos[i:i + 6]))
    r.append("Son 17 tramos. Tomar siempre la copia más larga da el mínimo.")
    return r


@animal
def tritonas():
    for k in range(3000):
        n = 12 * k + 7
        m = (2 * n + 1) // 3
        exige(camino(n, 2)[-1] == camino(9 * m, 3)[-1] and m < n, "Tritonas")
    r = ["n     3n     se encuentran en   pasos de n   pasos de 3n"]
    for n in (7, 9, 27, 85):
        a = camino(n, 120)
        fa = {}
        for i, v in enumerate(a):
            fa.setdefault(v, i)
        j, x = next((j, v) for j, v in enumerate(camino(3 * n, 200)) if v in fa)
        r.append(f"{n:<5} {3*n:<6} {x:<18} {fa[x]:<12} {j}")
    r.append(f"Pieza clave con n=7 y m=(2·7+1)/3=5: {flecha(camino(7, 2))} y {flecha(camino(45, 3))}.")
    return r


@animal
def murcielagas():
    for b in range(1, 60):
        U = (9 ** b - 1) // 8
        for e in (2 * b - 1, 2 * b):
            exige(camino(2 ** e - 1, e + 3)[-1] == U, f"Murciélagas {b}")
    x, pasos = 3 ** 7093 - 1, 0
    while x != 470:
        x, pasos = T(x), pasos + 1
    exige(pasos == 54349, f"Murciélagas {pasos}")
    antes = [e for e in range(1, 60) if 470 in hasta_uno(2 ** e - 1)]
    exige(antes[:2] == [23, 24], "Murciélagas 470")
    return [f"M(3)=7:  {flecha(camino(7, 6))}", f"M(4)=15: {flecha(camino(15, 7))}",
            "Los dos llegan a U(2) = (9^2−1)/8 = 10 tres pasos después de su cima, 26 y 80.",
            f"2^7093 − 1 sube 7093 pasos y después tarda {pasos} en llegar a 470.",
            "Ahí también pasan 2^23 − 1 y 2^24 − 1."]


# ───────────────────────── La cartografía ─────────────────────────

def _esquinas(n, tope):
    llega = {}
    for x in range(1, n):
        for k, v in enumerate(camino(x, tope)):
            if k < llega.get(v, tope + 1):
                llega[v] = k
    r, mejor = [], tope + 1
    for d, v in enumerate(camino(n, tope)):
        k = llega.get(v, tope + 1)
        if k < mejor:
            r.append((d, k))
            mejor = k
    return r


@animal
def avocetas():
    exige(_esquinas(5, 40) == [(0, 1), (2, 0)], "Avocetas 5")
    r = ["origen   esquinas (pasos del origen, pasos del rival menor)"]
    for n in (5, 15, 27, 31):
        e = _esquinas(n, 120)
        exige(e[-1][1] == 0 and all(a[0] < b[0] and a[1] > b[1] for a, b in zip(e, e[1:])), "Avocetas")
        r.append(f"{n:<8} {', '.join(map(str, e))}")
    r.append("Se miraron 120 pasos por lado. Bajar a un menor sin que éste se mueva es la última esquina.")
    return r


def de_la_sala(numero):
    datos = json.loads((REPO / "zoo" / "animales.json").read_text(encoding="utf-8"))
    ids = {str(s["num"]): s["id"] for s in datos["salas"]}
    r = [a["id"] for a in datos["animales"] if a["sala"] == ids.get(numero)]
    if not r:
        con = sorted({str(s["num"]) for s in datos["salas"] for a in datos["animales"] if a["sala"] == s["id"]})
        raise SystemExit(f"La sala {numero} no tiene ejemplos. Los hay en las salas {', '.join(con)}.")
    return r


def main():
    en, pedidos = "--en" in sys.argv, [a for a in sys.argv[1:] if a != "--en"] or list(EJEMPLOS)
    if pedidos[0] == "--sala":
        pedidos = de_la_sala(pedidos[1] if len(pedidos) > 1 else "")
    for nombre in pedidos:
        if nombre not in EJEMPLOS:
            aviso = f"I do not know “{nombre}”. Names are in Spanish, without accents" if en else f"No conozco a «{nombre}». Los nombres van sin tildes"
            raise SystemExit(f"{aviso}: {', '.join(sorted(EJEMPLOS))}")
        print(f"── {nombre}")
        print("\n".join(en_ingles(nombre, EJEMPLOS[nombre]()) if en else EJEMPLOS[nombre]()))
        print()
    if en:
        print("1 example checked." if len(pedidos) == 1 else f"{len(pedidos)} examples checked.")
    else:
        print("1 ejemplo comprobado." if len(pedidos) == 1 else f"{len(pedidos)} ejemplos comprobados.")


if __name__ == "__main__":
    main()
