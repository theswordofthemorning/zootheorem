<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐺 Hienas

[English](../en/cards/hienas.md)

*Hyenas. Gao’s 1993 conjecture, in its literal form.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Llegan al final y se quedan con el premio: la conjetura de Gao de 1993, escrita tal como él la escribió.

## Dicho con precisión

Mapa clásico C. Dos vecinos coalescen si llegan al mismo valor en el mismo paso, con igual número de divisiones y sin haber pasado por 1. La proporción de n que coalescen con n+1 tiende a 1.

## Un ejemplo

```text
números hasta x   parte con n y n+1 juntos (mapa clásico)
100               0,3100
1000              0,3650
10000             0,4161
30000             0,4332
Primeros n: 12, 14, 18, 20, 22, 28.
Con n=12, a los 3 pasos: 12 → 6 → 3 → 10
Con n=13, a los 3 pasos: 13 → 40 → 20 → 10
```

## Su lugar en el árbol

La raíz: casi todos los enteros positivos, en densidad.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La forma literal ([`Hienas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Hienas.lean), [`GaoLiteral.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/GaoLiteral.lean)).

## Qué no dice

> Densidad 1 no significa todos. Falta revisión humana.

## Su historia

Omar consiguió el texto original de Gao cuando no había manera de consultarlo. Con él se fijó qué significa exactamente «coalescer».

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py hienas`
- Fuentes: [`Hienas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/Hienas.md)
- Publicado: [10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524)
- Afirmación 233 del registro del laboratorio (1 demostrada).

## En los pabellones

- En la biblioteca: [Casi todos los vecinos se juntan](../pabellones/biblioteca.md#casi-todos-los-vecinos-se-juntan), [El archivo de pruebas en Lean](../pabellones/biblioteca.md#el-archivo-de-pruebas-en-lean)
- Secuencias: [A400486](../pabellones/secuencias.md#a400486--la-cuenta-de-gao), [A400983](../pabellones/secuencias.md#a400983--cuánto-tardan-en-encontrarse)
- Su texto en Lean: [Gao, tal como lo escribió](../pabellones/lean.md#gao-tal-como-lo-escribió)
- Errores que enseñaron algo: [El lema ya era de Gao](../pabellones/metodo.md#el-lema-ya-era-de-gao)
- Con quién se cruzó: [J. C. Lagarias](../pabellones/visitantes.md#los-cimientos), [Gao Guo-Gang](../pabellones/visitantes.md#vecinos-de-la-misma-altura)
- Ideas de Omar: [O08](../pabellones/ideas.md#o08--y-después-de-la-densidad-uno), [O11](../pabellones/ideas.md#o11--volver-a-la-formulación-de-gao)

## Vecinas

[🐾 Martas](martas.md) · [🦡 Tejonas](tejonas.md) · [🦙 Alpacas](alpacas.md) · [🦅 Cóndoras](condoras.md)

---

← [🦡 Tejonas](tejonas.md) · [Recorrido completo](../recorridos/completo.md), parada 51 de 78 · [🦙 Alpacas](alpacas.md) →
