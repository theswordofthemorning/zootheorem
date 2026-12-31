<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦌 Ciervas

[English](../en/cards/ciervas.md)

*Does. Two different numbers can only meet through the pair {b, 3b+1}.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 🔢 Conteo exacto

## Qué dice

Cuando dos caminos distintos se juntan, un paso antes estaban siempre en la misma postura: {b, 3b+1}, con b impar. A esa pareja la llamamos **vórtice**.

## Dicho con precisión

Mapa T. Si a ≠ b y T(a) = T(b), entonces {a, b} = {b, 3b+1} con b impar. Una clase módulo 2^(k+1) se estrena en el nivel k+1 justo cuando n y n+1 se encuentran por primera vez en el paso k+1, por un vórtice y con igual número de pasos impares.

## Un ejemplo

```text
nivel  estrena  pareja antes de juntarse   se juntan en
   3   n=4     {1, 4} = {b, 3b+1} con b=1      2
   4   n=2     {1, 4} = {b, 3b+1} con b=1      2
   5   n=5     {1, 4} = {b, 3b+1} con b=1      2
   6   n=14    {13, 40} = {b, 3b+1} con b=13     20
   7   n=29    {13, 40} = {b, 3b+1} con b=13     20
   8   n=62    {121, 364} = {b, 3b+1} con b=121    182
   9   n=65    {7, 22} = {b, 3b+1} con b=7      11
Revisados todos los restos módulo 2^N hasta N=9: estrenarse y pasar por {b, 3b+1} coinciden.
```

## Su lugar en el árbol

Clases de restos módulo 2^(k+1), fuera del árbol de padres. Dice en qué generación binaria nace cada encuentro.

## Cómo se sabe

- ✅ **Demostrado en Lean.** El lema del vórtice, en [`lemasdeperras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/lemasdeperras.lean).
- 🔢 **Conteo exacto.** La equivalencia completa con las clases nuevas, para k = 3, …, 15.

## Qué no dice

> La equivalencia con las clases nuevas se cotejó en ese rango. Fuera de él, lo demostrado es el lema del vórtice.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py ciervas`
- Fuentes: [`nuevasfusion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/nuevasfusion.py)
- Afirmaciones 94 y 145 del registro del laboratorio (1 demostrada y 1 medida).

## En los pabellones

- Secuencias: [A398793](../pabellones/secuencias.md#a398793--los-que-se-estrenan)
- Constantes: [La escalera 1 : 2 : 3](../pabellones/constantes.md#la-escalera-1--2--3)
- Errores que enseñaron algo: [La constante del otro mapa](../pabellones/metodo.md#la-constante-del-otro-mapa)

## Vecinas

[🕊️ Palomas](palomas.md) · [🐇 Conejas](conejas.md) · [🐕 Perras](perras.md)

---

[Recorrido completo](../recorridos/completo.md), parada 1 de 78 · [🐇 Conejas](conejas.md) →
