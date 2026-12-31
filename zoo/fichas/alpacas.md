<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦙 Alpacas

[English](../en/cards/alpacas.md)

*Alpacas. Arbitrarily long runs of consecutive numbers with the same height.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 🔗 Condicional

## Qué dice

Caminan en fila, todas a la misma altura. Hay filas de números seguidos, tan largas como se quiera, que tardan exactamente lo mismo en llegar a 1.

## Dicho con precisión

Mapa clásico C. Para cada L y cada N hay un n ≥ N tal que n, n+1, …, n+L llegan a 1 con el mismo número de pasos y de divisiones. Es una conjetura de Garner de 1985.

## Un ejemplo

```text
943 … 949: 7 números seguidos, todos con 36 pasos clásicos y 26 divisiones.
7083 … 7099: 17 números seguidos, todos con 57 pasos clásicos y 40 divisiones.
57346 … 57370: 25 números seguidos, todos con 78 pasos clásicos y 54 divisiones.
```

## Su lugar en el árbol

Bloques de vecinos que comparten el mismo destino.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La conjetura de Garner ([`Alpacas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Alpacas.lean)).
- 🔗 **Condicional.** Los resultados sobre cargas usan teoremas de Leen y de Mazur.

## Qué no dice

> Son filas construidas. No se prueba que cada entero dado llegue a 1. Falta revisión humana.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py alpacas`
- Fuentes: [`Alpacas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/garner20260926/Alpacas.md), [`RACHAS_CARGA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/RACHAS_CARGA.md), [`PIEZAS_CARGA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/PIEZAS_CARGA.md), [`PIEZAS_DOBLADOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/PIEZAS_DOBLADOS.md), y 6 más en [`censo.json`](../censo.json)
- Publicado: [10.5281/zenodo.23003526](https://doi.org/10.5281/zenodo.23003526)
- 10 afirmaciones del registro del laboratorio (10 demostradas). La lista está en [`censo.json`](../censo.json).

## En los pabellones

- En la biblioteca: [Filas de la misma altura, tan largas como quieras](../pabellones/biblioteca.md#filas-de-la-misma-altura-tan-largas-como-quieras), [El archivo de pruebas en Lean](../pabellones/biblioteca.md#el-archivo-de-pruebas-en-lean), [Un vecino en la mitad del camino](../pabellones/biblioteca.md#un-vecino-en-la-mitad-del-camino)
- Secuencias: [A400985](../pabellones/secuencias.md#a400985--la-fila-más-larga)
- Su texto en Lean: [Filas tan largas como quieras](../pabellones/lean.md#filas-tan-largas-como-quieras)
- Errores que enseñaron algo: [Un récord con dueño](../pabellones/metodo.md#un-récord-con-dueño)
- Puertas abiertas: [¿Cómo de cerca está el buen vecino?](../pabellones/abiertas.md#cómo-de-cerca-está-el-buen-vecino)
- Con quién se cruzó: [L. E. Garner](../pabellones/visitantes.md#vecinos-de-la-misma-altura), [M. D. LaDue](../pabellones/visitantes.md#vecinos-de-la-misma-altura), [K. Frinkle y otros](../pabellones/visitantes.md#vecinos-de-la-misma-altura)
- Ideas de Omar: [O08](../pabellones/ideas.md#o08--y-después-de-la-densidad-uno)

## Vecinas

[🦅 Cóndoras](condoras.md) · [🐺 Hienas](hienas.md) · [🐧 Pingüinas](pinguinas.md)

---

← [🐺 Hienas](hienas.md) · [Recorrido completo](../recorridos/completo.md), parada 52 de 78 · [🦅 Cóndoras](condoras.md) →
