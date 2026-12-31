<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦁 Leonas

[English](../en/cards/leonas.md)

*Lionesses. Six exact rules move any pair of travellers, driven by one coin.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 🔢 Conteo exacto

## Qué dice

Son las reinas de la granja. Cualquier pareja de viajeros se resume en dos números, (k, c), y se mueve con seis reglas. Una moneda, la paridad de uno de los dos, decide cuál toca.

## Dicho con precisión

Mapa T. Toda pareja viva se escribe {v, 3^k·v + c}. El estado (k, c) cambia según su valor y la paridad del ancla v. La única fusión de clase ocurre en (1, 1) con v impar.

## Un ejemplo

```text
Pareja (25, 26)
  paso 0: ancla  25, otro  26  = 3^0·25 + 1   estado (0, 1)
  paso 1: ancla  13, otro  38  = 3^1·13 − 1   estado (1, -1)
  paso 2: ancla  19, otro  20  = 3^0·19 + 1   estado (0, 1)
  paso 3: ancla  10, otro  29  = 3^1·10 − 1   estado (1, -1)
Pareja (14, 15)
  paso 0: ancla  14, otro  15  = 3^0·14 + 1   estado (0, 1)
  paso 1: ancla   7, otro  23  = 3^1·7 + 2   estado (1, 2)
  paso 2: ancla  11, otro  35  = 3^1·11 + 2   estado (1, 2)
  paso 3: ancla  17, otro  53  = 3^1·17 + 2   estado (1, 2)
  paso 4: ancla  26, otro  80  = 3^1·26 + 2   estado (1, 2)
  paso 5: ancla  13, otro  40  = 3^1·13 + 1   estado (1, 1)
  paso 6: ancla  20, otro  20    se juntaron
Las reglas acertaron los 14 primeros pasos de todas las parejas (n, n+1) con n < 3000.
```

## Su lugar en el árbol

Desde (0, 1), la pareja de vecinos, salen todas las clases de restos: cada bit es una generación binaria.

## Cómo se sabe

- ✅ **Demostrado en Lean.** Las seis reglas, con cualquier coeficiente impar en lugar de 3^k ([`cadenakc.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cadenakc.lean)).
- 🔢 **Conteo exacto.** La cadena reproduce los conteos a(k) publicados, y los extiende hasta a(34) = 7 558 807 251.

## Qué no dice

> La moneda es la paridad del ancla, no la del menor. Dos números sueltos también pueden coincidir en el ciclo final 1 → 2 → 1 sin pasar por (1, 1).

## Su historia

Las Leonas reunieron en una sola tabla a Gatas, Perras y los pisos de los Chanchitos. Una revisión precisó después que «la única fusión es el vórtice» vale para clases, no para cada pareja suelta.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py leonas`
- Fuentes: [`cadenakc.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cadenakc.lean), [`QUINCE_MENOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/QUINCE_MENOS.md), [`ENLACES_POSTERIORES.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/ENLACES_POSTERIORES.md), [`COCIENTE_VIVAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/COCIENTE_VIVAS.md)
- Afirmaciones 148, 149, 158 y 174 del registro del laboratorio (2 demostradas y 2 medidas).

## En los pabellones

- En las fases: [Leonas](../pabellones/fases.md#leonas)
- Su texto en Lean: [El atajo de las Leonas](../pabellones/lean.md#el-atajo-de-las-leonas)
- En la caja de herramientas: [Dos viajeros, un solo estado](../pabellones/herramientas.md#dos-viajeros-un-solo-estado), [La tabla de las distancias](../pabellones/herramientas.md#la-tabla-de-las-distancias)
- Ideas de Omar: [O06](../pabellones/ideas.md#o06--de-las-ramas-al-tronco)

## Vecinas

[🐯 Tigresas](tigresas.md) · [🕷️ Arañas](aranas.md) · [🕊️ Palomas](palomas.md) · [🦡 Tejonas](tejonas.md)

---

← [🪰 Libélulas](libelulas.md) · [Recorrido completo](../recorridos/completo.md), parada 17 de 78 · [🐯 Tigresas](tigresas.md) →
