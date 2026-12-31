<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐈‍⬛ Pumas

[English](../en/cards/pumas.md)

*Pumas. Certified lower bounds for the growth rate, in larger and larger boxes.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** 🔢 Conteo exacto

## Qué dice

Acorralan el ritmo de crecimiento con cajas cada vez mayores. Cada caja da un suelo seguro, y el suelo sube hacia 2.

## Dicho con precisión

Sea λ el ritmo de crecimiento de las clases nuevas b(t), es decir, el límite de b(t)^(1/t). Limitada la cadena a k ≤ K y |c| ≤ C, su ritmo es una cota inferior de λ. Con K = 19 y 22 536 304 estados da λ ≥ 1,989042.

## Un ejemplo

```text
caja                estados   el crecimiento es al menos
k ≤ 2, |c| ≤ 12          19   1,73996
k ≤ 3, |c| ≤ 48         120   1,86666
k ≤ 5, |c| ≤ 192        728   1,93359
Registro del laboratorio con k ≤ 19 y 22 536 304 estados: 1,989042. No se repite aquí.
```

## Su lugar en el árbol

Cada caja es un trozo finito de estados, seguido por todas las generaciones.

## Cómo se sabe

- 🔢 **Conteo exacto.** Diez cajas con certificado de enteros ([`certificadocw.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/certificadocw.py)).

## Qué no dice

> Es una cota por debajo. No demuestra que λ sea menor que 2 ni resuelve Collatz.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py pumas`
- Fuentes: [`certificadocw.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/certificadocw.py)
- Afirmaciones 177, 187 y 193 del registro del laboratorio (3 demostradas).

## Vecinas

[🦞 Langostas](langostas.md) · [🐺 Lobas](lobas.md) · [🦊 Zorras](zorras.md)

---

← [🐺 Lobas](lobas.md) · [Recorrido completo](../recorridos/completo.md), parada 34 de 78 · [🦞 Langostas](langostas.md) →
