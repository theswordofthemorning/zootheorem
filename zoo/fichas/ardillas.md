<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐿️ Ardillas

[English](../en/cards/ardillas.md)

*Squirrels. They found the missing term in the series of returns.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** 🔢 Conteo exacto

## Qué dice

Guardaban nueces en dos sitios y una parte no aparecía en el inventario. Al sumar el término olvidado, la cuenta cerró número por número.

## Dicho con precisión

Sea c(m) el número de palabras de m bits fusionadas al salir del estado (2, −1). Entonces c(m) = Σ F(j)·a(m−j) + D(m), donde F(j) cuenta las primeras llegadas a (0, 1) y D(m) las fusiones que nunca pasan por ahí.

## Un ejemplo

```text
m     c(m)   suma de retornos   término directo D(m)
6         1   1                  0
9        24   24                 0
12      300   300                0
13      659   658                1
14     1426   1422               4
16     6487   6447               40
18    28720   28439              281
Retornos F(3), F(4), … = 1, 0, 1, 3, 2, 4, 9, 13, 24, 45, 81.
```

## Su lugar en el árbol

Descompone uno de los pisos reducidos según cuándo vuelve a la raíz de las parejas.

## Cómo se sabe

- 🔢 **Conteo exacto.** La igualdad entera, m = 3, …, 26.

## Qué no dice

> Se comprobó en esa ventana. No conviene extenderla mirando sólo la tabla.

## Su historia

La serie antigua, llamada R, daba 14, 25, 47, 89 a partir de j = 10. Le faltaba D. Los valores corregidos son 13, 24, 45, 81.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py ardillas`
- Fuentes: [`flecosr.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/flecosr.py)
- Afirmación 151 del registro del laboratorio (1 medida).

## Vecinas

[🐄 Vacas](vacas.md) · [🐻 Osas](osas.md) · [🐑 Ovejas](ovejas.md)

---

← [🐻 Osas](osas.md) · [Recorrido completo](../recorridos/completo.md), parada 13 de 78 · [🦦 Nutrias](nutrias.md) →
