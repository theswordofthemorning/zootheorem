<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐝 Abejas

[English](../en/cards/abejas.md)

*Bees. The total time spent in any finite set of states is bounded.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

Cada visita a una colmena finita gasta un poco de miel: hay una salida cercana. Como la miel es finita, las visitas también tienen tope.

## Dicho con precisión

Si desde cada estado de un conjunto finito G se puede fusionar en T pasos, la ocupación viva de G, sumada en los pasos 0, T, 2T, …, es a lo sumo 2^T.

## Un ejemplo

```text
Colmena G = [(0, 1), (0, 2), (1, 1), (1, 2)]. Desde cualquiera de sus celdas se fusiona en 4
  pasos o menos.
Ocupación sumada en los pasos 0, 4, 8, …, 24: 1,5979.
Techo del lema: 2^4 = 16.
```

## Su lugar en el árbol

Habla de un conjunto finito de estados, visto en todas las generaciones.

## Cómo se sabe

- ✍️ **Prueba escrita.** El lema de bloques.

## Qué no dice

> La cota vale siempre, sea cual sea la probabilidad de fusión. Por eso no la decide.

## Su historia

De aquí se quiso sacar un criterio para φ = 1. Una revisión mostró que era vacío, porque la suma es finita pase lo que pase.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py abejas`
- Fuentes: [`minorizacion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/minorizacion.py)
- Afirmación 165 del registro del laboratorio (1 demostrada).

## Vecinas

[🐜 Hormigas](hormigas.md) · [🦅 Halconas](halconas.md) · [🐇 Liebres](liebres.md)

---

← [🐜 Hormigas](hormigas.md) · [Recorrido completo](../recorridos/completo.md), parada 23 de 78 · [🦅 Halconas](halconas.md) →
