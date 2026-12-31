<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐇 Liebres

[English](../en/cards/liebres.md)

*Hares. Almost sure merging is the same as visiting one burrow infinitely often.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

Cambian una pregunta enorme por otra más manejable: mirar una sola madriguera finita y preguntar si las visitas esperadas suman infinito.

## Dicho con precisión

En la cadena modificada, para cualquier conjunto finito C que contenga (1, 1): φ = 1 si y sólo si la suma de P(X_t ∈ C) es infinita.

## Un ejemplo

```text
Madriguera C = [(1, 1), (0, 1), (1, 2)]. Visitas esperadas acumuladas en la cadena modificada:
  hasta el paso  6: 3,2812
  hasta el paso 12: 3,9819
  hasta el paso 18: 4,4180
  hasta el paso 24: 4,7417
El criterio pregunta si esta suma crece sin tope. Una tabla finita no lo decide.
```

## Su lugar en el árbol

Reduce una pregunta sobre todas las generaciones a un conjunto finito de estados.

## Cómo se sabe

- ✍️ **Prueba escrita.** El criterio. Usa una constante de mezcla exacta, 17887/131072.

## Qué no dice

> Es una equivalencia. Hay que comprobar la condición por otro lado.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py liebres`
- Fuentes: [`liebres.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/liebres.py)
- Afirmación 171 del registro del laboratorio (1 demostrada).

## Vecinas

[🪽 Golondrinas](golondrinas.md) · [🦅 Halconas](halconas.md) · [🐾 Martas](martas.md)

---

← [🦉 Lechuzas](lechuzas.md) · [Recorrido completo](../recorridos/completo.md), parada 28 de 78 · [🐦‍⬛ Urracas](urracas.md) →
