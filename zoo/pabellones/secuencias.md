<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🔢 Las ocho secuencias

[English](../en/pavilions/sequences.md)

*The eight sequences. What was counted, kept in the OEIS.*

**Lo que se contó, guardado en la OEIS.**

La [OEIS](https://oeis.org) es la enciclopedia de sucesiones de enteros. Ocho llevan la firma de Omar Said. Cinco cuentan vecinos que se juntan y tres miran la altura, que es el número de pasos de C hasta llegar a 1.

Cada ejemplo vuelve a contar los primeros términos desde la definición y los compara con los publicados.

Para repetir los ejemplos de esta página:

```text
python3 zoo/vitrinas.py secuencias
```

## A398792 · Los vecinos que ya se juntaron

*Residues r mod 2^n whose path agrees with that of r+1 at step n, with equal odd counts.*

Mapa T. Para cada n, cuántos restos r módulo 2^n cumplen que r y r+1 están en el mismo sitio en el paso n, con el mismo número de impares. Cada resto representa a infinitas parejas.

```text
n = 3 cuenta un resto, el 4:   4 → 2 → 1 → 2   y   5 → 8 → 4 → 2
n = 4 cuenta tres, el 2, el 4 y el 12. Cada resto que entra ya no sale, y se parte en dos.
Contados de n = 1 a 12, iguales a los publicados:
0, 0, 1, 3, 8, 18, 39, 82, 170, 351, 721, 1476
```

Que la proporción tiende a 1 es el teorema de las [Martas](../fichas/martas.md). El primer término que no es cero es la pareja de Garner, 8k+4 y 8k+5.

> **Qué no dice.** Nada de una pareja concreta. Y la proporción sube muy despacio: con n = 36 va por el 44,4 %.

**En la OEIS:** [A398792](https://oeis.org/A398792) · [tabla de datos](../../seqs/bfile_merging_classes_3x1.txt)

**Para seguir:** [🐾 Martas](../fichas/martas.md) · [🐄 Vacas](../fichas/vacas.md) · [🦒 Jirafas](../fichas/jirafas.md)

## A398793 · Los que se estrenan

*The new ones at each level: A398792(n+1) − 2·A398792(n).*

Mapa T. De los que cuenta la anterior, los nuevos: los que se juntan en el nivel n+1 y no venían de antes. Es a(n) = A398792(n+1) − 2·A398792(n).

```text
De n = 4 a n = 5 los restos pasan de 3 a 8. Heredados: 2 · 3 = 6. Nuevos: 8 − 6 = 2.
Calculados de n = 1 a 12, iguales a los publicados:
0, 1, 1, 2, 2, 3, 4, 6, 11, 19, 34, 60
```

> **Qué no dice.** La razón entre términos seguidos se acerca a 2 en los datos. De ahí no se deduce que casi todas las parejas se junten.

**En la OEIS:** [A398793](https://oeis.org/A398793) · [tabla de datos](../../seqs/bfile_new_classes_3x1.txt)

**Para seguir:** [🦌 Ciervas](../fichas/ciervas.md) · [🕊️ Palomas](../fichas/palomas.md) · [🐆 Panteras](../fichas/panteras.md)

## A398794 · Lo mismo con 5x+1

*The same count for the map (5x+1)/2. Meetings come late and are rare.*

La misma cuenta con el mapa que lleva x a x/2 o a (5x+1)/2. Los encuentros tardan en aparecer y son pocos.

```text
Con 5x+1 hay que esperar a n = 11 para ver el primero, el 909:
909 → 2273 → 5683 → 14208 → 7104 → 3552 → 1776 → 888 → 444 → 222 → 111 → 278
910 → 455 → 1138 → 569 → 1423 → 3558 → 1779 → 4448 → 2224 → 1112 → 556 → 278
Contados de n = 1 a 14, iguales a los publicados:
0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 11, 28
```

> **Qué no dice.** La cuenta tiene sentido aunque los caminos de 5x+1 no lleguen a ningún sitio. Por eso no dice nada de su destino.

**En la OEIS:** [A398794](https://oeis.org/A398794) · [tabla de datos](../../seqs/bfile_merging_classes_5x1.txt)

**Para seguir:** [🦅 Águilas](../fichas/aguilas.md)

## A398795 · Lo mismo con 7x+1

*The same count for (7x+1)/2: more than 5x+1, fewer than 3x+1.*

La misma cuenta con (7x+1)/2. Se juntan más que con 5x+1 y menos que con 3x+1.

```text
Con 7x+1 el primero aparece en n = 4, el 8:   8 → 4 → 2 → 1 → 4   y   9 → 32 → 16 → 8 → 4
Contados de n = 1 a 14, iguales a los publicados:
0, 0, 0, 1, 2, 5, 11, 23, 48, 99, 203, 413, 838, 1694
```

> **Qué no dice.** El orden no sigue a q: 7 junta más que 5.

**En la OEIS:** [A398795](https://oeis.org/A398795) · [tabla de datos](../../seqs/bfile_merging_classes_7x1.txt)

**Para seguir:** [🦅 Águilas](../fichas/aguilas.md) · [🦉 Lechuzas](../fichas/lechuzas.md)

## A400486 · La cuenta de Gao

*Gao's 1993 count of coalescing pairs, with exact integers.*

Mapa C. Cuántos m por debajo de 2^n − 1 se juntan con m+1 en a lo sumo n pasos, con las mismas divisiones y antes de que ninguno llegue a 1. Es la tabla de Gao de 1993, con enteros y más larga.

```text
n = 4 cuenta uno, el 12:   12 → 6 → 3 → 10   y   13 → 40 → 20 → 10
Contados de n = 1 a 12 con el mapa C, iguales a los publicados:
0, 0, 0, 1, 4, 11, 29, 65, 145, 305, 641, 1317
```

> **Qué no dice.** La proporción crece muy despacio: 0,389 con n = 24. Que tiende a 1 lo dice el teorema, no la tabla.

**En la OEIS:** [A400486](https://oeis.org/A400486)

**Para seguir:** [🐺 Hienas](../fichas/hienas.md) · [🦡 Tejonas](../fichas/tejonas.md)

## A400487 · La cuenta de Wu

*Integers below 2^n with the same height as a neighbour; Wu computed this in 1992.*

Mapa C. Cuántos k por debajo de 2^n tardan en llegar a 1 lo mismo que alguno de sus dos vecinos.

```text
n = 4 cuenta cuatro. El 12 y el 13 tardan 9 pasos en llegar a 1. El 14 y el 15 tardan 17.
Contados de n = 1 a 13 con el mapa C, iguales a los publicados:
0, 0, 0, 4, 13, 32, 69, 147, 303, 620, 1270, 2618, 5340
```

> **Qué no dice.** Que la proporción tienda a 1 es la primera conjetura de Wu. Implicaría que casi todos los números llegan a 1, así que sigue abierta.

**En la OEIS:** [A400487](https://oeis.org/A400487)

**Para seguir:** [🦅 Cóndoras](../fichas/condoras.md)

## A400983 · Cuánto tardan en encontrarse

*For consecutive integers of equal height, the step at which their paths first coincide.*

Mapa C. Se toman en orden las parejas de vecinos con la misma altura y se anota en qué paso se juntan.

```text
Parejas con la misma altura: 12-13, 14-15, 18-19, 20-21, 22-23, …
La primera se junta en el paso 3 y la segunda en el 9. Las que tardan 3 son las de resto 4
  módulo 8.
Las 30 primeras, iguales a las publicadas:
3, 9, 5, 3, 7, 3, 10, 5, 3, 6, 3, 8, 9, 5, 3, 7, 3, 13, 12, 5, 3, 6, 3, 9, 5, 3, 7, 3, 11, 5
```

> **Qué no dice.** El 4 no sale nunca, y tiene explicación: las parejas que coinciden en el paso 4 ya lo habían hecho en el 3.

**En la OEIS:** [A400983](https://oeis.org/A400983)

**Para seguir:** [🐺 Hienas](../fichas/hienas.md) · [🐼 Pandas](../fichas/pandas.md)

## A400985 · La fila más larga

*The longest run of consecutive integers of equal height below 2^n.*

Mapa C. La fila más larga de números seguidos con la misma altura, por debajo de 2^n.

```text
Por debajo de 32 la fila más larga es 28, 29, 30: los tres tardan 18 pasos.
Calculadas de n = 1 a 13 con el mapa C, iguales a las publicadas:
1, 1, 1, 2, 3, 3, 5, 5, 6, 7, 9, 14, 17
```

> **Qué no dice.** Que crece sin límite está demostrado. A qué velocidad, no.

**En la OEIS:** [A400985](https://oeis.org/A400985)

**Para seguir:** [🦙 Alpacas](../fichas/alpacas.md) · [🦅 Cóndoras](../fichas/condoras.md)

## Dos que no entraron

A403797 y A403798 se propusieron el 17 de diciembre y la OEIS las rechazó el 20. Para sucesiones de tipo Collatz pide ahora una referencia revisada por pares, y los trabajos del laboratorio son preprints.

En la carpeta `seqs/` hay más tablas de trabajo. Sólo las ocho de esta página están publicadas en la OEIS.

---

← [📚 La biblioteca](biblioteca.md) · [Índice](../README.md#los-pabellones) · [🧱 Los ocho muros](muros.md) →
