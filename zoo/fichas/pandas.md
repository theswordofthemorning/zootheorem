<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐼 Pandas

[English](../en/cards/pandas.md)

*Pandas. Same height usually means the same number of halvings.*

[Sala 4 · La Casa](../salas/4-la-casa.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Blanco y negro: si dos vecinos tardan lo mismo en llegar a 1, ¿hicieron las mismas divisiones? Si el residuo es pequeño, sí.

## Dicho con precisión

Mapa clásico C. El residuo es Res(n) = 2^divisiones/(3^impares·n). Si n y n+1 tienen igual altura y los dos residuos son menores que 3, también coinciden sus divisiones. Las excepciones a esa pregunta de Gao tienen densidad 0.

## Un ejemplo

```text
27 llega a 1 con 70 divisiones y 41 pasos impares: residuo 1,1988.
El mayor residuo hasta 20000 es 1,253142, en 993 y sus dobles.
Hasta 20000 hay 8520 parejas vecinas con la misma altura. En todas coinciden también las
  divisiones.
```

## Su lugar en el árbol

Compara vecinos que llegan juntos a la raíz.

## Cómo se sabe

- ✅ **Demostrado en Lean.** El criterio y la versión en densidad ([`Pandas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/pandas20260930/Pandas.lean)).

## Qué no dice

> No responde la pregunta de Gao para todos los números. Falta revisión humana.

## Su historia

Una versión antigua igualaba dos densidades sin justificarlo. Se corrigió y se conserva el contraejemplo.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py pandas`
- Fuentes: [`LEEME.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/pandas20260930/LEEME.md), [`PANDAS_RESIDUOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/PANDAS_RESIDUOS.md), [`PANDAS_SIN_RECORDS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/PANDAS_SIN_RECORDS.md), [`PANDAS_MINIMOS_SUFIJO.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/PANDAS_MINIMOS_SUFIJO.md), y 4 más en [`censo.json`](../censo.json)
- Publicado: [10.5281/zenodo.25058809](https://doi.org/10.5281/zenodo.25058809)
- 10 afirmaciones del registro del laboratorio (10 demostradas). La lista está en [`censo.json`](../censo.json).

## En los pabellones

- En la biblioteca: [El archivo de pruebas en Lean](../pabellones/biblioteca.md#el-archivo-de-pruebas-en-lean), [¿Misma altura, mismas divisiones?](../pabellones/biblioteca.md#misma-altura-mismas-divisiones)
- Secuencias: [A400983](../pabellones/secuencias.md#a400983--cuánto-tardan-en-encontrarse)
- En las fases: [Pandas](../pabellones/fases.md#pandas), [Relojes de Mersenne](../pabellones/fases.md#relojes-de-mersenne)
- Su texto en Lean: [Bastaría un residuo menor que 4](../pabellones/lean.md#bastaría-un-residuo-menor-que-4)
- Constantes: [El peso del 993](../pabellones/constantes.md#el-peso-del-993)
- Puertas abiertas: [¿Manda siempre el 993?](../pabellones/abiertas.md#manda-siempre-el-993)
- Con quién se cruzó: [Gao Guo-Gang](../pabellones/visitantes.md#vecinos-de-la-misma-altura), [E. Roosendaal](../pabellones/visitantes.md#cuánto-pesa-el-1), [Ş. Andrei, M. Kudlek y R. Niculescu; K. G. Monks](../pabellones/visitantes.md#cuánto-pesa-el-1), [Y. Luo](../pabellones/visitantes.md#cuánto-pesa-el-1), [D. Leen](../pabellones/visitantes.md#cuánto-pesa-el-1)

## Vecinas

[🐹 Marmotas](marmotas.md) · [🦙 Alpacas](alpacas.md) · [🐺 Hienas](hienas.md)

---

← [🐆 Ocelotas](ocelotas.md) · [Recorrido completo](../recorridos/completo.md), parada 63 de 78 · [🐹 Marmotas](marmotas.md) →
