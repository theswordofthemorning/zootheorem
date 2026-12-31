<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦎 Komodo 3

[English](../en/cards/komodo.md)

*Komodo Dragon. After one step, the larger number of the pair is never a multiple of 3.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

**También se llamó:** Komodo.

## Qué dice

Da un paso con dos vecinos cualesquiera. Desde ahí, el mayor de los dos nunca vuelve a ser múltiplo de 3.

## Dicho con precisión

Mapa T. Tras el primer paso de (n, n+1) el mayor deja resto 2 módulo 3. Después su resto puede ser 1 o 2, pero nunca 0.

## Un ejemplo

```text
paso   pareja      resto del mayor módulo 3
  0      9, 10     1   (antes de empezar)
  1     14, 5      2
  2      7, 8      2
  3     11, 4      2
  4     17, 2      2
  5     26, 1      2
Comprobado en los 30 primeros pasos de las parejas (n, n+1) con n < 4000: el mayor nunca es
  múltiplo de 3.
```

## Su lugar en el árbol

Es una regla de generaciones ternarias que vale en todas las clases binarias a la vez.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La base y la invariancia ([`teoremadekomodo3.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremadekomodo3.lean)).

## Qué no dice

> Prohíbe algunos restos. No obliga a la pareja a juntarse.

## Su historia

Una revisión externa encontró que el encabezado decía «siempre resto 2». Es falso: al dividir por 2 alterna entre 2 y 1. El teorema correcto es «nunca 0».

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py komodo`
- Fuentes: [`teoremadekomodo3.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremadekomodo3.lean)
- Afirmaciones 78 y 79 del registro del laboratorio (2 demostradas).

## En los pabellones

- Su texto en Lean: [El 3 no vuelve](../pabellones/lean.md#el-3-no-vuelve)

## Vecinas

[🐐 Cabras](cabras.md) · [🪿 Garzas](garzas.md) · [🦡 Comadrejas](comadrejas.md)

---

← [🐷 3 Chanchitos](chanchitos.md) · [Recorrido completo](../recorridos/completo.md), parada 9 de 78 · [🐆 Panteras](panteras.md) →
