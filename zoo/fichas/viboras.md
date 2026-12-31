<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐍 Víboras

[English](../en/cards/viboras.md)

*Vipers. The trailing zeros of the child are already written in the parent.*

[Sala 2 · La granja](../salas/2-la-granja.md) · Los puentes · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Leen el futuro cercano en las últimas cifras: cuántos ceros tendrá el hijo ya está escrito en el estado actual.

## Dicho con precisión

Sea h el hijo de un paso mixto desde (k, c), con c impar. Con bit 0, 2^j divide a h si y sólo si 2^(j+1) divide a 3c+1. Con bit 1 y k ≥ 3, si y sólo si 2^(j+1) divide a c − 3^(k−1).

## Un ejemplo

```text
c = 1398101: 3c+1 = 4194304 = 2^22. Su hijo con bit 0 es 2^21 = 2097152.
Los ceros del hijo ya estaban escritos en las últimas cifras de c.
Pero basta un bit compartido 1 para que el valor siguiente sea 3145715, impar.
Por eso muchos ceros no obligan a una racha larga.
```

## Su lugar en el árbol

Convierte una condición sobre el hijo en una clase de restos del estado actual.

## Cómo se sabe

- ✅ **Demostrado en Lean.** Las dos congruencias ([`lecturaracha.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/lecturaracha.lean)).

## Qué no dice

> Muchos ceros no aseguran una racha larga: un solo bit compartido 1 puede romperla. La duración la resuelven las Mangostas.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py viboras`
- Fuentes: [`lecturaracha.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/lecturaracha.lean)
- Afirmación 197 del registro del laboratorio (1 demostrada).

## Vecinas

[🦡 Mangostas](mangostas.md) · [🐝 Avispas](avispas.md) · [🦜 Loras](loras.md)

---

← [🐝 Avispas](avispas.md) · [Recorrido completo](../recorridos/completo.md), parada 39 de 78 · [🦜 Loras](loras.md) →
