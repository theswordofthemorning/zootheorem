<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🪰 Moscas

[English](../en/cards/moscas.md)

*Flies. The rescaled coordinate stays under control at every time.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

Demuestran que la coordenada reescalada no se dispara: a cualquier hora, el peso de los valores enormes está bajo un techo fijo.

## Dicho con precisión

Para 0 < θ < 1, la suma de 2^(−t)·|u|^θ sobre las palabras vivas de t bits nunca pasa de un número B(θ) que no depende de t. Por ejemplo, 21,8 para θ = 1/2 y 46,2 para θ = 0,9.

## Un ejemplo

```text
Techo para θ=1/2: 21,75
t     suma de |u|^(1/2) sobre las palabras vivas, con peso 2^(−t)
0     1,0000
4     0,4905
8     0,5254
12    0,6190
16    0,6770
20    0,7146
22    0,7288
```

## Su lugar en el árbol

Vale en todas las generaciones a la vez.

## Cómo se sabe

- ✍️ **Prueba escrita.** La cota, también en la cadena modificada.

## Qué no dice

> Es una cota bajo esa ley de probabilidad. No permite cambiar de condiciones a mitad de camino.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py moscas`
- Fuentes: [`notamoscas.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/notamoscas.txt)
- Afirmaciones 161 y 175 del registro del laboratorio (2 demostradas).

## En los pabellones

- En la caja de herramientas: [Una cota aunque la media no baje](../pabellones/herramientas.md#una-cota-aunque-la-media-no-baje)
- Ideas de Omar: [O06](../pabellones/ideas.md#o06--de-las-ramas-al-tronco)

## Vecinas

[🕷️ Arañas](aranas.md) · [🦌 Gacelas](gacelas.md) · [🐝 Abejas](abejas.md)

---

← [🕷️ Arañas](aranas.md) · [Recorrido completo](../recorridos/completo.md), parada 20 de 78 · [🕊️ Palomas](palomas.md) →
