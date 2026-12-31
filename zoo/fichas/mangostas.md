<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦡 Mangostas

[English](../en/cards/mangostas.md)

*Mongooses. The exact law for how long a run of shared steps lasts.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · ✅ Demostrado en Lean

## Qué dice

Se enfrentan a la víbora: dicen exactamente cuánto dura una racha de pasos compartidos.

## Dicho con precisión

En (k, c) con k ≥ 2, sean A = v₂(3^k − 1) y r el menor entre v₂(c) y A, con r = A si c = 0. Si r < A, la racha dura exactamente r. Si r = A, dura A más un número geométrico de media moneda.

## Un ejemplo

```text
Con k=4 se tiene 3^4−1 = 80 = 2^4·5, así que A=4.
  c= 8: racha 3 con prob. 1
  c=16: racha 4 con prob. 1/2, racha 5 con prob. 1/4, racha 6 con prob. 1/8, racha 7 con prob.
  1/16 …
Comprobado para k = 2, …, 7 y |c| ≤ 128.
```

## Su lugar en el árbol

Cuenta cuántas generaciones seguidas pasa la pareja sin cambiar de altura.

## Cómo se sabe

- ✍️ **Prueba escrita.** La ley de la racha.
- ✅ **Demostrado en Lean.** Los ingredientes y el reloj de la excursión ([`Reloj.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Reloj.lean)).

## Qué no dice

> v₂ cuenta los factores 2. La parte al azar supone que los bits futuros son justos.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py mangostas`
- Fuentes: [`Mangostas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/frente20260910/Mangostas.md)
- Publicado: [10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524)
- Afirmaciones 212 y 224 del registro del laboratorio (2 demostradas).

## En los pabellones

- En la biblioteca: [Casi todos los vecinos se juntan](../pabellones/biblioteca.md#casi-todos-los-vecinos-se-juntan)

## Vecinas

[🐍 Víboras](viboras.md) · [🦌 Gacelas](gacelas.md) · [🦎 Lagartijas](lagartijas.md)

---

← [🪰 Efímeras](efimeras.md) · [Recorrido completo](../recorridos/completo.md), parada 46 de 78 · [🦌 Gacelas](gacelas.md) →
