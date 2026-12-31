<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦜 Loras

[English](../en/cards/loras.md)

*Parrots. A fixed word that survives a run comes from at most one residue class.*

[Sala 2 · La granja](../salas/2-la-granja.md) · Los puentes · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Repiten la palabra entera. Si dos arranques recitan la misma palabra durante j pasos, empezaron en la misma clase de restos.

## Dicho con precisión

Tras un paso mixto, los arranques impares c que siguen una misma palabra de j pasos compartidos ocupan a lo sumo una clase módulo 2^(j+1).

## Un ejemplo

```text
largo j   palabras   restos que siguen vivos por palabra
1         2          exactamente 1 de los 2 restos impares módulo 2^2
2         4          exactamente 1 de los 4 restos impares módulo 2^3
3         8          exactamente 1 de los 8 restos impares módulo 2^4
4         16         exactamente 1 de los 16 restos impares módulo 2^5
5         32         exactamente 1 de los 32 restos impares módulo 2^6
6         64         exactamente 1 de los 64 restos impares módulo 2^7
7         128        exactamente 1 de los 128 restos impares módulo 2^8
```

## Su lugar en el árbol

A cada palabra de j generaciones le toca como mucho una clase de restos.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La unicidad ([`unionpalabras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/unionpalabras.lean)).

## Qué no dice

> Saber que la clase es única no dice cuánto peso tiene. Ese control faltaba en la ruta antigua.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py loras`
- Fuentes: [`unionpalabras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/unionpalabras.lean)
- Sin afirmación propia en el registro. Su apoyo está en el mapa y en los documentos enlazados.

## Vecinas

[🐍 Víboras](viboras.md) · [🐜 Hormigas](hormigas.md) · [🐟 Pirañas](piranas.md)

---

← [🐍 Víboras](viboras.md) · [Recorrido completo](../recorridos/completo.md), parada 40 de 78 · [🔭 Suricatas](suricatas.md) →
