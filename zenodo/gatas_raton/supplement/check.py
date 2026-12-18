"""Exact independent checks of the two witnesses and the rotation construction."""
from fractions import Fraction as F
from math import gcd

U = '1101101101011011010'
D = '111010110101101101011011010'
V = '111011100'
Z = '10110110110110110011101101101101101001101'
A = 3**12 / F(2**19)
B = 3**17 / F(2**27)
R = F(17, 16)
L = 1 / B
n1 = 92006672007496341095360177033268757444582395
n2 = 365138383717900571848337056793066691032163395722455104258073058299


def paso(x):
    return (3*x+1)//2 if x % 2 else x//2


def inversas(x, pasos):
    nivel = [(x, 0)]
    for _ in range(pasos+1):
        yield nivel
        nivel = ([(2*y, a) for y, a in nivel]
                 + [((2*y-1)//3, a+1) for y, a in nivel if y % 3 == 2])


def menor(x, n, k):
    # Prune when 2^h (x+1) >= 3^h n, by T(v)+1 <= 3(v+1)/2.
    if x < n:
        return True
    if k == 0 or x % 3 == 0 or (x+1)*2**k >= n*3**k:
        return False
    # Jump over the run of reverse even steps before the next odd inverse.
    for h in range(1, k+1):
        t = 2**h*x-1
        if t % 3 == 0 and menor(t//3, n, k-h):
            return True
    return False


def testigo(n, H, corto, largo):
    x, y, p, q = n, n+1, 0, 0
    tiempos = {}
    for i in range(H+1):
        assert n <= x and 2*max(x, y) <= 17*n
        assert (x == y) == (i == H)
        if i == H:
            assert p == q
        if n == n2 and i < 66:
            assert not menor(x, n, i)
        for J in (1, 2, 3, 4):
            if J in tiempos:
                continue
            minimo = min(u for nivel in inversas(x, min(i, J)) for u, _ in nivel)
            if minimo < n:
                tiempos[J] = i
                print('H', H, 'J', J, 'i', i, 'u', minimo)
        p += x % 2
        q += y % 2
        x, y = paso(x), paso(y)
    assert tiempos == {1: corto, 2: corto, 3: corto, 4: largo}


def comprobar_bloque(nombre, bits, inicio, final, hasta, extremos):
    # Independent representation y = a*x + b, allowing rational coefficients.
    a, b, t = inicio
    d = F(1)
    bajo, alto = F(0), F(100)
    for i, letra in enumerate(bits, 1):
        assert b > 0
        u = int(letra)
        v = ((a*u+b).numerator % 2)
        assert (a*u+b).denominator % 2
        a *= F(3**v, 3**u)
        b = (3**v*b + v - a*u) / 2
        t = (3**u*t + u) * pow(2, -1, 243) % 243
        d *= F(3**u, 2)
        alto = min(alto, F(17, 2) / (d * max(1, a)))
        ganar = F(1)
        if i <= hasta:
            ganar = max(F(3**e, 2**j) for j, nivel in enumerate(inversas(t, 5))
                        for _, e in nivel)
        bajo = max(bajo, ganar/d)
    assert (a, b, t) == final and (bajo, alto) == extremos
    print(nombre, 'factor', d, 'limits', bajo, alto)
    return d


def bloques():
    inicio = F(1), F(1), 0
    comun = F(3), F(7), 118
    marca = F(3), F(11), 209
    fin = F(1), F(0), 101
    assert comprobar_bloque('initial U', U, inicio, comun, 0, (1/A, R/A)) == A
    assert comprobar_bloque('U', U, comun, comun, len(U), (1, R/A)) == A
    assert comprobar_bloque('D', D, comun, comun, len(D), (L, R/B)) == B
    assert comprobar_bloque('V', V, comun, marca, 8, (1, F(1088, 729))) == F(729, 512)
    bajo = F(262144, 177147)
    alto = F(146028888064, 94143178827)
    assert comprobar_bloque('F', Z, marca, fin, 0, (bajo, alto)) == F(3**26, 2**41)
    assert 1 < B*R/A < A < L < R/A < R
    assert L < F(256, 243) < R and R*729/512 < alto and L*729/512 == bajo
    assert 12*27 - 17*19 == 1 and R*F(27, 32) == F(459, 512)
    assert gcd(2, 3) == 1
    for bits in (U+V, D+V):
        t = 0
        assert bits.count('1') >= 15
        for bit in map(int, bits):
            t = (3**bit*t+bit)*pow(2, -1, 3**15) % 3**15
        assert t == 7355576
    pesos = [max(e for _, e in nivel) for nivel in inversas(t, 15)]
    assert pesos == [0, 1, 1, 2, 3, 3, 3, 4, 5, 6, 6, 7, 7, 8, 9, 9]
    for J in range(1, 16):
        assert max(F(3**e, 2**j) for j, e in enumerate(pesos[:J+1])) == (
            F(3, 2) if J < 4 else F(27, 16))
    print('terminal residue', t, 'weights', pesos)


def familia(bits, J):
    # Solve the binary congruence one digit at a time without orbit search.
    n, x, potencia = 0, 0, 1
    for i, bit in enumerate(map(int, bits)):
        if x % 2 != bit:
            n += 2**i
            x += potencia
        x = paso(x)
        potencia *= 3**bit
    n += 2**(len(bits)+32)
    x, y, p, q = n, n+1, 0, 0
    visita = None
    for i, bit in enumerate(map(int, bits)):
        assert x % 2 == bit and x != y and n <= x and 2*max(x, y) <= 17*n
        if visita is None:
            u = min(s for nivel in inversas(x, min(i, J)) for s, _ in nivel)
            if u < n:
                visita = i, u
        p += x % 2
        q += y % 2
        x, y = paso(x), paso(y)
    assert x == y and p == q and n <= x and 2*x <= 17*n
    assert visita is not None and visita[0] == len(bits)-41
    return F(visita[1], n)


def muestras():
    palabra, w = U, A
    pendientes = {3, 15}
    for k in range(501):
        for J in sorted(pendientes):
            c = F(256, 243) if J == 3 else R
            if L < w < c and w > c-F(1, 1000):
                razon = familia(palabra+V+Z, J)
                techo = F(1) if J == 3 else F(459, 512)
                assert techo-F(1, 1000) < razon < techo
                print('sample J', J, 'H', len(palabra+V+Z), 'floor(10^6 u/n)', int(10**6*razon))
                pendientes.remove(J)
        if not pendientes:
            return
        if w < R/A:
            palabra += U
            w *= A
        else:
            palabra += D
            w *= B
    raise ValueError('sample missing')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    testigo(n1, 145, 141, 85)
    testigo(n2, 107, 66, 66)
    bloques()
    muestras()
