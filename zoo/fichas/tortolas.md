<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🕊️ Tórtolas

[English](../en/cards/tortolas.md)

*Turtle Doves. Two futures of one coin stay together for an exact number of steps.*

[Sala 2 · La granja](../salas/2-la-granja.md) · Los puentes · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 📏 Medido

## Qué dice

Dos hermanas nacen de la misma moneda, cara o cruz. Vuelan juntas un número exacto de pasos y después se separan. Se sabe cuántos desde el principio.

## Dicho con precisión

Desde (k, c) con c par, los dos hijos difieren en Δ = c + (1 − 3^k)/2. Leyendo la misma palabra, el número de factores 2 de la diferencia baja uno por paso, y las paridades se separan justo cuando se acaban.

## Un ejemplo

```text
Desde (2, 36) nacen (2, 18) y (2, 50). Su diferencia es 32 = 2^5.
  bit 0: (2, 9) y (2, 25), diferencia 16 = 2^4 · 1
  bit 1: (1, 3) y (1, 11), diferencia 8 = 2^3 · 1
  bit 1: (0, 1) y (0, 5), diferencia 4 = 2^2 · 1
  bit 0: (1, 2) y (1, 8), diferencia 6 = 2^1 · 3
  bit 1: (1, 2) y (1, 11), diferencia 9 = 2^0 · 9
Se acabaron los doses: tras 5 pasos uno es par y el otro impar, y ahí se separan.
```

## Su lugar en el árbol

Compara dos ramas hermanas, generación por generación.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La ley de la diferencia ([`tortolas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/tortolas.lean)).
- 📏 **Medido.** Cuánto pesa la separación, con aproximaciones numéricas.

## Qué no dice

> Hay dos excepciones con nombre: el vórtice y el cambio de signo. No da independencia bajo cualquier condición.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py tortolas`
- Fuentes: [`tortolas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/tortolas.lean)
- Afirmaciones 181 y 182 del registro del laboratorio (1 demostrada y 1 medida).

## Vecinas

[🐝 Avispas](avispas.md) · [🐍 Víboras](viboras.md) · [🐦 Queltehues](queltehues.md)

---

← [🐑 Ovejas](ovejas.md) · [Recorrido completo](../recorridos/completo.md), parada 37 de 78 · [🐝 Avispas](avispas.md) →
