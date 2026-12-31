<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦦 Nutrias

[English](../en/cards/nutrias.md)

*Otters. Splitting merging classes into three channels by their first two bits.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** 🔢 Conteo exacto

## Qué dice

Separan el agua en tres canales según los dos primeros bits de n. En cada canal corre un conteo más pequeño del mismo río.

## Dicho con precisión

Mapa T. Con e_s(N) como en Panteras, e_s(N) = e_{s−2}(N−2) + e^h_s(N−2) + e^par_s(N−1): los canales son n ≡ 1 módulo 4, n ≡ 3 módulo 4 y n par.

## Un ejemplo

```text
nivel   con 8 mixtos  =  n≡1 mod 4  +  n≡3 mod 4  +  n par
  10          3        =      2      +      1      +     0
  11          7        =      3      +      3      +     1
  12         15        =      6      +      5      +     4
  13         27        =      9      +      9      +     9
  14         45        =     13      +     15      +    17
  15         73        =     18      +     24      +    31
  16        111        =     24      +     34      +    53
  17        166        =     31      +     48      +    87
```

## Su lugar en el árbol

Las dos primeras generaciones binarias bajo la raíz de las parejas.

## Cómo se sabe

- 🔢 **Conteo exacto.** Todos los niveles y estratos con s ≤ 12 y N ≤ 29.

## Qué no dice

> La lectura está cotejada en esos rangos.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py nutrias`
- Fuentes: [`estratoscadena.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/estratoscadena.py)
- Afirmaciones 84, 85 y 152 del registro del laboratorio (3 medidas).

## Vecinas

[🐆 Panteras](panteras.md) · [🐎 Yeguas](yeguas.md) · [🐄 Vacas](vacas.md)

---

← [🐿️ Ardillas](ardillas.md) · [Recorrido completo](../recorridos/completo.md), parada 14 de 78 · [🪿 Garzas](garzas.md) →
