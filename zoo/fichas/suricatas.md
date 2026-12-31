<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🔭 Suricatas

[English](../en/cards/suricatas.md)

*Meerkats. No nontrivial pattern mod 2^m survives two simple maps.*

[Sala 2 · La granja](../salas/2-la-granja.md) · Los puentes · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Se ponen de pie y miran alrededor: con sólo dos movimientos se comunican todos los restos. No queda ningún rincón escondido.

## Dicho con precisión

Si una función periódica módulo 2^m no cambia al aplicar x ↦ 3x − 4 ni x ↦ 3x − 13, entonces es constante. Vale para todo m.

## Un ejemplo

```text
módulo   grupos que quedan conectados
2^1      1
2^3      1
2^6      1
2^9      1
2^12     1
Módulo 8, desde 0: con 3x−4 se va a 4, y con 3x−13 se va a 3. Combinando las dos se conectan los
  ocho restos.
```

## Su lugar en el árbol

Recorre todas las clases de restos de una misma generación binaria.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La rigidez para todo m ([`invariantes.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/frente20260910/invariantes.lean)).

## Qué no dice

> Que todo esté conectado en cada escala no da una velocidad común para todas.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py suricatas`
- Fuentes: [`LEEME.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/frente20260910/LEEME.md)
- Afirmación 209 del registro del laboratorio (1 demostrada).

## Vecinas

[🦔 Erizas](erizas.md) · [🦫 Castoras](castoras.md) · [🦉 Lechuzas](lechuzas.md)

---

← [🦜 Loras](loras.md) · [Recorrido completo](../recorridos/completo.md), parada 41 de 78 · [🕊️ Gaviotas](gaviotas.md) →
