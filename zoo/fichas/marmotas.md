<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐹 Marmotas

[English](../en/cards/marmotas.md)

*Marmots. High steps barely change the residue.*

[Sala 4 · La Casa](../salas/4-la-casa.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 🔢 Conteo exacto

## Qué dice

Duermen tranquilas allá arriba: mientras el camino va por números grandes, el residuo casi no se mueve.

## Dicho con precisión

Mapa clásico C. Si en un tramo todos los pasos impares ocurren en valores de al menos B, ese tramo multiplica el residuo por a lo sumo (1 + 1/(3B))^S, con S el número de pasos impares.

## Un ejemplo

```text
x = 2^21 − 1 = 2097151 baja por primera vez de 2^20 en 583102, tras 43 pasos impares.
  residuo arriba  1,000001319   (techo 1,000013669)
  residuo abajo   1,180244866
  residuo total   1,180246422 = producto de los dos
```

## Su lugar en el árbol

Parte un camino en dos: lo que pasa arriba y lo que pasa abajo.

## Cómo se sabe

- ✅ **Demostrado en Lean.** El transporte entre escalas ([`Pandas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/pandas20260930/Pandas.lean)).
- 🔢 **Conteo exacto.** La base finita por debajo de 2^20.

## Qué no dice

> Con esa base, un contraejemplo a la pregunta de Gao necesitaría más de 2^21 pasos impares por encima de 2^20. No lo excluye.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py marmotas`
- Fuentes: [`Pandas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/pandas20260930/Pandas.lean)
- Publicado: [10.5281/zenodo.25058809](https://doi.org/10.5281/zenodo.25058809)
- Afirmación 239 del registro del laboratorio (1 demostrada).

## En los pabellones

- En la biblioteca: [¿Misma altura, mismas divisiones?](../pabellones/biblioteca.md#misma-altura-mismas-divisiones)
- En las fases: [Pandas](../pabellones/fases.md#pandas)
- Constantes: [El peso del 993](../pabellones/constantes.md#el-peso-del-993)
- Puertas abiertas: [¿Manda siempre el 993?](../pabellones/abiertas.md#manda-siempre-el-993)
- Con quién se cruzó: [E. Roosendaal](../pabellones/visitantes.md#cuánto-pesa-el-1)

## Vecinas

[🐼 Pandas](pandas.md) · [🐆 Ocelotas](ocelotas.md)

---

← [🐼 Pandas](pandas.md) · [Recorrido completo](../recorridos/completo.md), parada 64 de 78 · [🦙 Vicuñas](vicunas.md) →
