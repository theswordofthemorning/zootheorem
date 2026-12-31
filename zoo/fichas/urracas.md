<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐦‍⬛ Urracas

[English](../en/cards/urracas.md)

*Magpies. A ledger that balances exactly for every word.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Coleccionan cada paso y lo apuntan en un libro. Crecidas, encogidas, rebotes y altura: la suma cuadra siempre.

## Dicho con precisión

En la cadena modificada, para toda palabra: crecidas − encogidas = 2V + (Ee − E0) + k₀ − k_t. V cuenta los rebotes en (1, 1), y Ee − E0 es la diferencia de bits en los pasos con c par.

## Un ejemplo

```text
Palabra 00111011 desde (0, 1):
  crecidas − encogidas = 0
  2·rebotes + monedas + altura inicial − altura final = 2·1 + (-1) + 0 − 1 = 0
La cuenta cuadró en las 10240 palabras de 11 bits desde cinco estados distintos.
```

## Su lugar en el árbol

Vale para cada camino concreto, de cualquier largo.

## Cómo se sabe

- ✅ **Demostrado en Lean.** El libro completo, con sus nueve tipos de paso ([`urracas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/urracas.lean)).

## Qué no dice

> El libro es exacto. Los umbrales que se probaron con él son mediciones aparte.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py urracas`
- Fuentes: [`urracas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/urracas.lean)
- Afirmación 173 del registro del laboratorio (1 demostrada).

## En los pabellones

- Constantes: [Dos divisiones por cada impar](../pabellones/constantes.md#dos-divisiones-por-cada-impar)

## Vecinas

[🕊️ Gaviotas](gaviotas.md) · [🦁 Leonas](leonas.md) · [🦓 Cebras](cebras.md)

---

← [🐇 Liebres](liebres.md) · [Recorrido completo](../recorridos/completo.md), parada 29 de 78 · [🐐 Cabras](cabras.md) →
