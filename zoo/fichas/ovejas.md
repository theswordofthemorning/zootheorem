<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐑 Ovejas

[English](../en/cards/ovejas.md)

*Sheep. Counting first returns, and correcting one entry in a 2007 table.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** 🔢 Conteo exacto

## Qué dice

Cuentan cuándo una pareja vuelve a ser de vecinos por primera vez. Al comparar con una tesis de 2007, apareció una oveja contada de más.

## Dicho con precisión

Los primeros regresos de la cadena al estado (0, 1), por largo desde 2, son 1, 0, 0, 1, 1, 3, 5, 6, 11, 19, 31, … Corresponden a los bloques y cadenas de la tesis de LaTourette (2007).

## Un ejemplo

```text
largo   2  3  4  5  6  7  8  9  10  11  12  13  14   15   16
vuelven 1  0  0  1  1  3  5  6  11  19  31  55  98  176  313
La tesis de 2007 anotaba 9 + 11 = 20 de largo 11. La cuenta da 19.
La palabra sobrante ya había vuelto en el paso 9, así que no era un primer retorno.
```

## Su lugar en el árbol

Vuelve a la raíz de las parejas después de varias generaciones.

## Cómo se sabe

- 🔢 **Conteo exacto.** 47 de 48 entradas de la tesis coinciden. La restante, de largo 11, es un error de la tabla.

## Qué no dice

> Es un catálogo hasta un largo finito.

## Su historia

La entrada sobrante, (00011100101, 10110100010), ya había vuelto en el paso 9. Se verificó de tres maneras distintas.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py ovejas`
- Fuentes: [`retornoslambda.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/retornoslambda.py)
- Afirmación 154 del registro del laboratorio (1 medida).

## Vecinas

[🐿️ Ardillas](ardillas.md) · [🐈 Gatas](gatas.md)

---

← [🦞 Langostas](langostas.md) · [Recorrido completo](../recorridos/completo.md), parada 36 de 78 · [🕊️ Tórtolas](tortolas.md) →
