<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐎 Yeguas

[English](../en/cards/yeguas.md)

*Mares. Exactly one new class per level merges with only two mixed steps.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

Un paso es **mixto** si uno de los dos viajeros está en un par y el otro en un impar. En cada nivel nace una sola clase que se junta con sólo dos pasos mixtos, y tiene fórmula.

## Dicho con precisión

Mapa T, k ≥ 3. En el nivel k+1 la única clase nueva con dos pasos mixtos es 2^(k−1) − 2 si k es impar, y 3·2^(k−1) − 2 si k es par.

## Un ejemplo

```text
nivel   único resto con dos pasos mixtos
   4        2 = 2^2 − 2
   5       22 = 3·2^3 − 2
   6       14 = 2^4 − 2
   7       94 = 3·2^5 − 2
   8       62 = 2^6 − 2
   9      382 = 3·2^7 − 2
  10      254 = 2^8 − 2
  11     1534 = 3·2^9 − 2
  12     1022 = 2^10 − 2
  13     6142 = 3·2^11 − 2
```

## Su lugar en el árbol

Una clase de restos por generación binaria, siempre par.

## Cómo se sabe

- ✍️ **Prueba escrita.** La unicidad con dos pasos mixtos, y la de cuatro pasos mixtos cuando n es impar.

## Qué no dice

> Con cuatro pasos mixtos y n par la unicidad quedó aparte y abierta.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py yeguas`
- Fuentes: [`nuevasfusion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/nuevasfusion.py)
- Publicado: [10.5281/zenodo.25061681](https://doi.org/10.5281/zenodo.25061681)
- Afirmaciones 37, 39 y 40 del registro del laboratorio (3 demostradas).

## En los pabellones

- En la biblioteca: [Cambiar el 3 por otro número](../pabellones/biblioteca.md#cambiar-el-3-por-otro-número)

## Vecinas

[🐇 Conejas](conejas.md) · [🐕 Perras](perras.md) · [🦦 Nutrias](nutrias.md)

---

← [🐇 Conejas](conejas.md) · [Recorrido completo](../recorridos/completo.md), parada 3 de 78 · [🦡 Comadrejas](comadrejas.md) →
