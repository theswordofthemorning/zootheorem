<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐈 Gatas

[English](../en/cards/gatas.md)

*Cats. Two steps turn a pair of neighbours into another pair of neighbours.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · ✍️ Prueba escrita

## Qué dice

Hay parejas de vecinos que en dos pasos vuelven a ser vecinos. El problema se reinicia y se puede escribir una ecuación sobre sí mismo.

## Dicho con precisión

Mapa T. Para todo t ≥ 0, dos pasos llevan (4t+1, 4t+2) a (3t+1, 3t+2). Si f, g y h son las probabilidades de fusión de una pareja de vecinos, de {w, 9w+2} y de {w, 9w−1}, entonces f = 1/4 + f/4 + g/4 + h/4.

## Un ejemplo

```text
Con t=6 la pareja es (25, 26):
  25: 25 → 38 → 19
  26: 26 → 13 → 20
Dos pasos después vuelven a ser vecinos: (19, 20) = (3t+1, 3t+2).
Comprobado para t = 0, …, 19999.
```

## Su lugar en el árbol

La clase 1 módulo 4 vuelve entera a la raíz de las parejas, dos generaciones más abajo.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La contracción en dos pasos ([`contracciondegatas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/contracciondegatas.lean)).
- ✍️ **Prueba escrita.** La ecuación de renovación y la cota f ≥ 1/3.

## Qué no dice

> La ecuación, sola, no determina el valor de f.

## Su historia

El nombre es de Omar. En la fase 3 las Gatas volvieron a trabajar junto al Ratón.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py gatas`
- Fuentes: [`teoremadegatas.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremadegatas.txt), [`CONTINUACIONES.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/CONTINUACIONES.md), [`TERMINAL.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/TERMINAL.md)
- Publicado: [10.5281/zenodo.25220569](https://doi.org/10.5281/zenodo.25220569)
- Afirmaciones 81 y 98 del registro del laboratorio (2 demostradas).

## En los pabellones

- En la biblioteca: [Cuatro pasos antes](../pabellones/biblioteca.md#cuatro-pasos-antes)
- En la caja de herramientas: [La cuenta que tiene que cuadrar](../pabellones/herramientas.md#la-cuenta-que-tiene-que-cuadrar)
- Puertas abiertas: [¿Y si el techo es otro?](../pabellones/abiertas.md#y-si-el-techo-es-otro), [¿Avisa la primera visita?](../pabellones/abiertas.md#avisa-la-primera-visita)

## Vecinas

[🐆 Panteras](panteras.md) · [🐄 Vacas](vacas.md) · [🐻 Osas](osas.md) · [🐭 Ratón](raton.md)

---

← [🐕 Perras](perras.md) · [Recorrido completo](../recorridos/completo.md), parada 6 de 78 · [🦒 Jirafas](jirafas.md) →
