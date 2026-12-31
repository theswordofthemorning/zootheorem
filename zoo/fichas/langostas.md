<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦞 Langostas

[English](../en/cards/langostas.md)

*Lobsters. Two exact claws trap the growth rate of each box.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** 🔢 Conteo exacto

## Qué dice

Con una pinza por abajo y otra por arriba, encierran el valor exacto de cada caja de los Pumas.

## Dicho con precisión

Para cada una de las diez cajas de Pumas, el crecimiento de la caja queda entre dos fracciones exactas. En la mayor, entre 1,989042 y 1,989176.

## Un ejemplo

```text
caja                una tenaza    otra tenaza
k ≤ 2, |c| ≤ 12     1,7399632     1,7399632
k ≤ 3, |c| ≤ 48     1,8666573     1,8666573
k ≤ 5, |c| ≤ 192    1,9335902     1,9335902
Las dos cuentas usan fracciones exactas. El valor verdadero de la caja queda en medio.
```

## Su lugar en el árbol

Las mismas cajas finitas de Pumas.

## Cómo se sabe

- 🔢 **Conteo exacto.** Las diez pinzas, en aritmética entera ([`pinzacw.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/pinzacw.py)).

## Qué no dice

> La pinza de arriba encierra a la caja, no a la cadena infinita.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py langostas`
- Fuentes: [`pinzacw.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/pinzacw.py)
- Afirmación 202 del registro del laboratorio (1 demostrada).

## Vecinas

[🐈‍⬛ Pumas](pumas.md) · [🐺 Lobas](lobas.md)

---

← [🐈‍⬛ Pumas](pumas.md) · [Recorrido completo](../recorridos/completo.md), parada 35 de 78 · [🐑 Ovejas](ovejas.md) →
