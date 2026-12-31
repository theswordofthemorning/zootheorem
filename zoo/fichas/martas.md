<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐾 Martas

[English](../en/cards/martas.md)

*Martens. Almost every pair of neighbours merges.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Aquí se cerró la puerta grande de septiembre: la probabilidad de que dos vecinos sigan sin juntarse tiende a cero.

## Dicho con precisión

En la cadena que sale de (0, 1) con bits justos, para todo ε > 0 hay un h₀ tal que la probabilidad de no haber fusionado a los h pasos es menor que ε para todo h ≥ h₀.

## Un ejemplo

```text
pasos h   parejas que aún no se juntan   esa parte por √h
5         0,7500                         1,677
10        0,6572                         2,078
15        0,6201                         2,401
20        0,5979                         2,674
25        0,5819                         2,909
30        0,5689                         3,116
36        0,5559                         3,336
Hasta h=20 se recalculó aquí. Los demás valores son de A398792 (seqs/), hasta h=36.
```

## Su lugar en el árbol

La raíz de las parejas: casi todas las clases acaban fusionadas al bajar generaciones.

## Cómo se sabe

- ✅ **Demostrado en Lean.** φ = 1 ([`Martas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Martas.lean)).

## Qué no dice

> «Casi todas» deja sitio para excepciones, y juntarse no es llegar a 1. Falta revisión humana.

## Su historia

La prueba es correcta pero lentísima: garantiza algo útil sólo para alturas enormes. Los números reales van mucho más rápido.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py martas`
- Fuentes: [`Martas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/Martas.md)
- Publicado: [10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524)
- Afirmación 230 del registro del laboratorio (1 demostrada).

## En los pabellones

- En la biblioteca: [Casi todos los vecinos se juntan](../pabellones/biblioteca.md#casi-todos-los-vecinos-se-juntan)
- Secuencias: [A398792](../pabellones/secuencias.md#a398792--los-vecinos-que-ya-se-juntaron)
- Su texto en Lean: [La probabilidad se agota](../pabellones/lean.md#la-probabilidad-se-agota), [Casi todos los vecinos se juntan](../pabellones/lean.md#casi-todos-los-vecinos-se-juntan)
- Constantes: [El 43,57 %](../pabellones/constantes.md#el-4357-)
- Errores que enseñaron algo: [El límite que se movía](../pabellones/metodo.md#el-límite-que-se-movía)
- Con quién se cruzó: [D. Leen](../pabellones/visitantes.md#vecinos-de-la-misma-altura)

## Vecinas

[🦎 Lagartijas](lagartijas.md) · [🦡 Tejonas](tejonas.md) · [🐺 Hienas](hienas.md)

---

← [🦎 Lagartijas](lagartijas.md) · [Recorrido completo](../recorridos/completo.md), parada 49 de 78 · [🦡 Tejonas](tejonas.md) →
