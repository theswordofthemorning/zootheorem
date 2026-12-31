<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐷 3 Chanchitos

[English](../en/cards/chanchitos.md)

*Three Little Pigs. Exact formulas for two families of pairs that merge in four mixed steps.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · 🔢 Conteo exacto

**También se llamó:** Tres Chanchitos.

## Qué dice

Al reducir el problema aparecen dos casitas: las parejas {w, 9w+2} y {w, 9w−1}. En cada una se puede contar exactamente cuántas clases se juntan de la manera más corta.

## Dicho con precisión

Mapa T, m ≥ 7. Entre las clases w módulo 2^m que se juntan en a lo sumo m pasos con cuatro mixtos, y con dos pasos impares más en el primero, hay 7·2^(m−7) − m + 4 de la forma {w, 9w+2} y 6·2^(m−7) − m + 4 de la forma {w, 9w−1}.

## Un ejemplo

```text
m     forma {w, 9w+2}   7·2^(m−7)−m+4     forma {w, 9w−1}   6·2^(m−7)−m+4
7     4                  4                 3                  3
8     10                 10                8                  8
9     23                 23                19                 19
10    50                 50                42                 42
11    105                105               89                 89
12    216                216               184                184
13    439                439               375                375
```

## Su lugar en el árbol

Son los dos pisos reducidos que cuelgan de Gatas, contados por generación binaria.

## Cómo se sabe

- ✍️ **Prueba escrita.** Las dos fórmulas para todo m ≥ 7 ([`teoremadelos3chanchitos.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremadelos3chanchitos.txt)).
- 🔢 **Conteo exacto.** Los conteos de m = 7, …, 14.

## Qué no dice

> Sólo cuenta el estrato de cuatro pasos mixtos. Los estratos siguientes van aparte.

## Su historia

La segunda fórmula coincide con la sucesión A079583 de la OEIS. Coinciden los números; esa entrada no habla de Collatz.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py chanchitos`
- Fuentes: [`teoremadelos3chanchitos.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremadelos3chanchitos.txt)
- 22 afirmaciones del registro del laboratorio (11 demostradas y 11 medidas). La lista está en [`censo.json`](../censo.json).

## Vecinas

[🐈 Gatas](gatas.md) · [🐻 Osas](osas.md) · [🐕 Perras](perras.md)

---

← [🦒 Jirafas](jirafas.md) · [Recorrido completo](../recorridos/completo.md), parada 8 de 78 · [🦎 Komodo 3](komodo.md) →
