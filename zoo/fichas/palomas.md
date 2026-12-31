<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🕊️ Palomas

[English](../en/cards/palomas.md)

*Doves. New merging classes are exactly the words sitting at state (1, 1).*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · 🔢 Conteo exacto

## Qué dice

Para saber cuántas clases se estrenan mañana, basta contar cuántas palomas están hoy posadas en la casilla (1, 1).

## Dicho con precisión

Las clases que se estrenan en el nivel t+1 son tantas como las palabras de t bits que dejan la cadena en (1, 1).

## Un ejemplo

```text
t     clases que se estrenan en t+1   palabras paradas en (1, 1) al paso t
3     1                               1
5     2                               2
8     6                               6
12    60                              60
16    623                             623
20    7451                            7451
```

## Su lugar en el árbol

Une una generación binaria con la siguiente.

## Cómo se sabe

- ✍️ **Prueba escrita.** La identidad.
- 🔢 **Conteo exacto.** Contraste con la serie publicada, t = 3, …, 15.

## Qué no dice

> Es una igualdad de conteos. Sola, no dice a qué ritmo crecen.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py palomas`
- Fuentes: [`minorizacion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/minorizacion.py)
- Afirmación 166 del registro del laboratorio (1 demostrada).

## En los pabellones

- Secuencias: [A398793](../pabellones/secuencias.md#a398793--los-que-se-estrenan)

## Vecinas

[🦁 Leonas](leonas.md) · [🦌 Ciervas](ciervas.md) · [🦊 Zorras](zorras.md)

---

← [🪰 Moscas](moscas.md) · [Recorrido completo](../recorridos/completo.md), parada 21 de 78 · [🐜 Hormigas](hormigas.md) →
