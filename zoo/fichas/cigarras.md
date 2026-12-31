<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦗 Cigarras

[English](../en/cards/cigarras.md)

*Cicadas. How slowly the last unmerged pairs disappear.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · 📏 Medido

## Qué dice

Cantan mucho después de que el resto calla. Miden lo despacio que desaparecen las últimas parejas sin juntarse.

## Dicho con precisión

Para una distancia fija distinta de cero, la probabilidad de que la pareja siga sin juntarse a los h pasos tiene orden 1/√h: queda entre dos constantes positivas divididas por √h.

## Un ejemplo

```text
paso h   parejas sin juntarse   multiplicado por √h
8        0,6797                 1,922
12       0,6396                 2,216
16       0,6149                 2,459
20       0,5979                 2,674
24       0,5848                 2,865
28       0,5738                 3,036
32       0,5643                 3,192
36       0,5559                 3,336
Hasta h=36 la última columna aún crece. El teorema dice que nunca pasa de cierto tope
ni se acerca a cero: ése es el sentido de «la cola tiene orden 1/√h».
```

## Su lugar en el árbol

La cola de la raíz: lo que queda abierto al bajar h generaciones.

## Cómo se sabe

- ✍️ **Prueba escrita.** El orden 1/√h y sus versiones para distancias que crecen.
- 📏 **Medido.** En 3 860 014 rachas reales, la ley de las rachas quedó un poco por debajo de la moneda ideal.

## Qué no dice

> El orden vale para la ley y los arranques indicados. Las rachas medidas en agosto no prueban una dominación general.

## Su historia

El nombre tuvo dos etapas: las rachas de agosto y la cola de diciembre.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py cigarras`
- Fuentes: [`Cigarras.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260924/Cigarras.md), [`rachasreales.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/rachasreales.py), [`COTAS_CAPACIDADES.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/COTAS_CAPACIDADES.md), [`BRECHA_TRIANGULOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/BRECHA_TRIANGULOS.md), y 11 más en [`censo.json`](../censo.json)
- 15 afirmaciones del registro del laboratorio (14 demostradas y 1 medida). La lista está en [`censo.json`](../censo.json).

## En los pabellones

- Con quién se cruzó: [D. Leen](../pabellones/visitantes.md#vecinos-de-la-misma-altura)

## Vecinas

[🐾 Martas](martas.md) · [🪲 Luciérnagas](luciernagas.md) · [🦡 Mangostas](mangostas.md)

---

← [🦅 Cóndoras](condoras.md) · [Recorrido completo](../recorridos/completo.md), parada 54 de 78 · [🐧 Pingüinas](pinguinas.md) →
