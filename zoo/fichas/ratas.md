<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐀 Ratas

[English](../en/cards/ratas.md)

*Rats. The height of the tower is a fair walk up and down.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** 🔢 Conteo exacto · 📏 Medido

## Qué dice

Suben y bajan por la torre llevando una deuda. Cada paso mixto suma o resta uno, con una moneda justa.

## Dicho con precisión

En la torre, los pasos compartidos no cambian la altura k y cada paso mixto la cambia en +1 o −1 según la paridad del ancla.

## Un ejemplo

```text
Pareja (27, 28), altura en cada paso: 0 1 2 1 1 1 2 2 3 3 3 3 4 5 4 5 5 6 5 6 6 7 7 7 7
Pareja (31, 32), altura en cada paso: 0 1 2 3 4 5 4 5 4 5 5 5 5 6 6 6 6 7 7 8 7 8 7 7 7
Las 64 palabras de 6 bits desde (8, 1), según cuánto cambió la altura:
  −5: 2, −4: 1, −3: 4, −2: 6, −1: 5, 0: 23, +1: 10, +2: 7, +3: 5, +4: 1
El cambio medio es exactamente 0, aunque la tabla no sea simétrica.
```

## Su lugar en el árbol

La altura k acompaña a la pareja, generación tras generación.

## Cómo se sabe

- 🔢 **Conteo exacto.** Las tres leyes locales, en 14 000 casos.
- 📏 **Medido.** El crecimiento del canal de la torre en varios niveles.

## Qué no dice

> Que un paseo sea justo paso a paso no bastaba, solo, para probar que volvía.

## Su historia

Fue la antecesora de las Leonas. El salto de «paseo justo» a «vuelve siempre» era una intuición, y así quedó anotado.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py ratas`
- Fuentes: [`torredeladeuda.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/torredeladeuda.lean)
- Afirmaciones 92 y 93 del registro del laboratorio (2 medidas).

## Vecinas

[🦁 Leonas](leonas.md) · [🪽 Golondrinas](golondrinas.md) · [🦌 Gacelas](gacelas.md)

---

← [🐐 Cabras](cabras.md) · [Recorrido completo](../recorridos/completo.md), parada 31 de 78 · [🦊 Zorras](zorras.md) →
