<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🕷️ Arañas

[English](../en/cards/aranas.md)

*Spiders. Rescaled, the whole chain becomes two simple maps plus a tiny error.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

Miran la sombra de la cadena. Si se divide c entre 3^k, casi todo el dibujo se reduce a dos hilos, y el error de cada paso es pequeño.

## Dicho con precisión

Con u = c/3^k y k ≥ 1, el paso es u/2 + δ con bit 0 y (3u−1)/2 + δ con bit 1, con |δ| ≤ 3^(−k)/2.

## Un ejemplo

```text
k    mayor corrección encontrada   3^(−k)/2
1    1/6                           1/6
2    1/18                          1/18
3    1/54                          1/54
4    1/162                         1/162
5    1/486                         1/486
6    1/1458                        1/1458
```

## Su lugar en el árbol

Vale en cada paso, sin importar la altura k.

## Cómo se sabe

- ✍️ **Prueba escrita.** La tabla exacta de δ.

## Qué no dice

> El error está acotado en cada paso. No se afirma que su suma sea finita a lo largo de todo camino.

## Su historia

La palabra «sumable» aparecía en la primera versión. Una revisión la hizo caer y se retiró; la identidad quedó.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py aranas`
- Fuentes: [`aranas.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/aranas.py)
- Afirmaciones 160 y 162 del registro del laboratorio (1 demostrada y 1 medida).

## En los pabellones

- Ideas de Omar: [O06](../pabellones/ideas.md#o06--de-las-ramas-al-tronco)

## Vecinas

[🦁 Leonas](leonas.md) · [🪰 Moscas](moscas.md) · [🦓 Cebras](cebras.md)

---

← [🐯 Tigresas](tigresas.md) · [Recorrido completo](../recorridos/completo.md), parada 19 de 78 · [🪰 Moscas](moscas.md) →
