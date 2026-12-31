<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐆 Panteras

[English](../en/cards/panteras.md)

*Panthers. Merging classes climb two levels at a time through the Gatas contraction.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 🔢 Conteo exacto

## Qué dice

Las clases que son 1 módulo 4 copian, dos niveles más arriba, a todas las clases del nivel de abajo. Suben por la tabla en diagonal.

## Dicho con precisión

Mapa T. Si e_s(N) cuenta las clases nuevas del nivel N con s pasos mixtos, las que son 1 módulo 4 son exactamente e_{s−2}(N−2).

## Un ejemplo

```text
nivel N   con 8 mixtos y n≡1 mod 4   con 6 mixtos en el nivel N−2
   11     3                            3
   12     6                            6
   13     9                            9
   14     13                           13
   15     18                           18
```

## Su lugar en el árbol

Relaciona una generación binaria con la que está dos más arriba.

## Cómo se sabe

- ✅ **Demostrado en Lean.** El motor: la pareja se junta en k+2 pasos si y sólo si la contraída se junta en k ([`recursionvertical.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/recursionvertical.lean)).
- 🔢 **Conteo exacto.** Los conteos con ocho pasos mixtos, N = 12, …, 15.

## Qué no dice

> El conteo completo usa además que t ↦ 3t+1 recorre todos los restos. Ese paso no está en ese archivo Lean.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py panteras`
- Fuentes: [`recursionvertical.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/recursionvertical.lean)
- Afirmaciones 82 y 83 del registro del laboratorio (1 demostrada y 1 medida).

## En los pabellones

- Secuencias: [A398793](../pabellones/secuencias.md#a398793--los-que-se-estrenan)
- Su texto en Lean: [Subir dos pisos](../pabellones/lean.md#subir-dos-pisos)

## Vecinas

[🐈 Gatas](gatas.md) · [🦦 Nutrias](nutrias.md) · [🐄 Vacas](vacas.md)

---

← [🦎 Komodo 3](komodo.md) · [Recorrido completo](../recorridos/completo.md), parada 10 de 78 · [🐄 Vacas](vacas.md) →
