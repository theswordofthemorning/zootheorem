<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦅 Cóndoras

[English](../en/cards/condoras.md)

*Condors. One conjecture of Wu proved, the other shown equivalent to an open question.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 🔗 Condicional

## Qué dice

Planean sobre dos conjeturas de Wu de 1992. Una la demuestran. De la otra explican exactamente qué falta.

## Dicho con precisión

Mapa clásico C. Sea L la racha más larga de números seguidos con la misma altura por debajo de M. Entonces L tiende a infinito (Wu 2). Que casi todos los números estén en alguna racha (Wu 1) equivale a que casi todos lleguen a 1.

## Un ejemplo

```text
Entre 1 y 1023, 620 números tienen un vecino con su misma altura: 0,6061 del total.
Los 176 números seguidos desde 722067240 tienen todos altura 190.
```

## Su lugar en el árbol

Mira la raíz completa, hasta un tope M.

## Cómo se sabe

- ✅ **Demostrado en Lean.** Wu 2 y la equivalencia de Wu 1 ([`Condoras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Condoras.lean)).
- 🔗 **Condicional.** Un puente con las cotas de Nashida, bajo su hipótesis.

## Qué no dice

> Que casi todos los números lleguen a 1 sigue abierto. Falta revisión humana.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py condoras`
- Fuentes: [`WuEnunciado.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/WuEnunciado.lean)
- Publicado: [10.5281/zenodo.23003528](https://doi.org/10.5281/zenodo.23003528)
- Afirmaciones 235 y 236 del registro del laboratorio (2 demostradas).

## En los pabellones

- En la biblioteca: [Las dos preguntas de Wu](../pabellones/biblioteca.md#las-dos-preguntas-de-wu), [El archivo de pruebas en Lean](../pabellones/biblioteca.md#el-archivo-de-pruebas-en-lean)
- Secuencias: [A400487](../pabellones/secuencias.md#a400487--la-cuenta-de-wu), [A400985](../pabellones/secuencias.md#a400985--la-fila-más-larga)
- Su texto en Lean: [Las dos preguntas de Wu](../pabellones/lean.md#las-dos-preguntas-de-wu)
- Errores que enseñaron algo: [Un récord con dueño](../pabellones/metodo.md#un-récord-con-dueño)
- Puertas abiertas: [¿Están casi todos en una fila?](../pabellones/abiertas.md#están-casi-todos-en-una-fila)
- Con quién se cruzó: [Wu Jiabang (邬家邦)](../pabellones/visitantes.md#vecinos-de-la-misma-altura)

## Vecinas

[🦙 Alpacas](alpacas.md) · [🐺 Hienas](hienas.md)

---

← [🦙 Alpacas](alpacas.md) · [Recorrido completo](../recorridos/completo.md), parada 53 de 78 · [🦗 Cigarras](cigarras.md) →
