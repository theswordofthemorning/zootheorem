<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐇 Conejas

[English](../en/cards/conejas.md)

*Rabbits. An infinite family of neighbours that always meet: new merging classes never run out.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · ✍️ Prueba escrita

## Qué dice

Los vecinos 2^j − 2 y 2^j − 1, con j par, siempre se juntan. Como hay infinitos j, siempre nacen encuentros nuevos.

## Dicho con precisión

Mapa T, j ≥ 2 par. Los caminos de 2^j − 2 y 2^j − 1 se encuentran por primera vez a los j+2 pasos, en (3^j − 1)/4, con j pasos impares cada uno.

## Un ejemplo

```text
14: 14 → 7 → 11 → 17 → 26 → 13 → 20
15: 15 → 23 → 35 → 53 → 80 → 40 → 20
Con j=4: se encuentran en 6 = j+2 pasos y en 20 = (3^4−1)/4.
Comprobado para j = 2, 4, 6, …, 40: siempre es la primera vez y siempre en j+2 pasos.
```

## Su lugar en el árbol

Una clase de restos módulo 2^(j+2) por cada j par: una descendencia sin fin, fuera del árbol de padres.

## Cómo se sabe

- ✅ **Demostrado en Lean.** Los dos caminos y el valor donde terminan ([`conejas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/conejas.lean)).
- ✍️ **Prueba escrita.** Que ese encuentro es el primero.

## Qué no dice

> Es una familia construida. No cubre a todos los números.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py conejas`
- Fuentes: [`conejas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/conejas.lean)
- Publicado: [10.5281/zenodo.25061681](https://doi.org/10.5281/zenodo.25061681)
- Afirmaciones 36 y 176 del registro del laboratorio (2 demostradas).

## En los pabellones

- En la biblioteca: [Cambiar el 3 por otro número](../pabellones/biblioteca.md#cambiar-el-3-por-otro-número), [Cuántas etiquetas distintas hay](../pabellones/biblioteca.md#cuántas-etiquetas-distintas-hay), [The Same Integer](../pabellones/biblioteca.md#the-same-integer)
- En las fases: [Conejas](../pabellones/fases.md#conejas), [La copa de Tritonas](../pabellones/fases.md#la-copa-de-tritonas), [El mismo entero](../pabellones/fases.md#el-mismo-entero)
- Su texto en Lean: [La familia de las Conejas](../pabellones/lean.md#la-familia-de-las-conejas)

## Vecinas

[🐎 Yeguas](yeguas.md) · [🦌 Ciervas](ciervas.md) · [🐕 Perras](perras.md)

---

← [🦌 Ciervas](ciervas.md) · [Recorrido completo](../recorridos/completo.md), parada 2 de 78 · [🐎 Yeguas](yeguas.md) →
