<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐜 Hormigas

[English](../en/cards/hormigas.md)

*Ants. From every state there is a finite path to a merge.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Desde cualquier rincón del hormiguero hay un camino finito hasta la salida. Y se sabe cuánto mide como mucho.

## Dicho con precisión

Todo estado (k, c) de la cadena tiene una palabra finita de bits que fusiona. Desde (1, c) basta una de largo a lo sumo 16·(⌈log₂(2+|c|)⌉ + 1)².

## Un ejemplo

```text
estado        palabra más corta que fusiona
(1, 1)          1   (1 paso)
(0, 1)          001   (3 pasos)
(1, 27)         00011001   (8 pasos)
(3, -5)         111010001   (9 pasos)
(5, 1000)       011010111011   (12 pasos)
Entre los (1, c) con |c| ≤ 300 el peor es c=-244, con 14 pasos. El teorema garantiza 1296.
```

## Su lugar en el árbol

Bajo cualquier clase de restos existe alguna generación más profunda donde la pareja se junta.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La palabra y su largo ([`Hormigas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Hormigas.lean)).

## Qué no dice

> Que el camino exista no obliga a un número concreto a tomarlo.

## Su historia

La primera constante anunciada, 2,5, era sólo una muestra. Se encontró un caso que la rompe, g = 163841, que necesita 50 pasos. La cota actual es más grande y está demostrada.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py hormigas`
- Fuentes: [`accesibilidad.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/accesibilidad.py)
- Publicado: [10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524)
- Afirmaciones 164, 219 y 226 del registro del laboratorio (3 demostradas).

## En los pabellones

- En la biblioteca: [Casi todos los vecinos se juntan](../pabellones/biblioteca.md#casi-todos-los-vecinos-se-juntan)

## Vecinas

[🐝 Abejas](abejas.md) · [🦌 Gacelas](gacelas.md) · [🐾 Martas](martas.md)

---

← [🕊️ Palomas](palomas.md) · [Recorrido completo](../recorridos/completo.md), parada 22 de 78 · [🐝 Abejas](abejas.md) →
