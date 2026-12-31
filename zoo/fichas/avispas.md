<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐝 Avispas

[English](../en/cards/avispas.md)

*Wasps. At odd heights, a shared step injects a fresh random bit.*

[Sala 2 · La granja](../salas/2-la-granja.md) · Los puentes · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Su aguijón mete un bit nuevo. En las alturas impares, la moneda del paso queda escrita en la última cifra del resultado.

## Dicho con precisión

Desde (k, c) con c par, los dos hijos tienen distinta paridad si y sólo si k es impar.

## Un ejemplo

```text
k    c    los dos hijos    ¿distinta paridad?
1    20    10 y 29         sí
2    20    10 y 26         no
3    20    10 y 17         sí
4    20    10 y -10        no
Comprobado hasta k=8 con todos los c pares entre −200 y 200.
```

## Su lugar en el árbol

Dice en qué alturas una generación añade información nueva.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La inyección del bit ([`lecturaracha.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/lecturaracha.lean)).

## Qué no dice

> Necesita altura impar y un paso compartido. En altura par no hay aguijón inmediato.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py avispas`
- Fuentes: [`lecturaracha.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/lecturaracha.lean)
- Afirmación 198 del registro del laboratorio (1 demostrada).

## Vecinas

[🐍 Víboras](viboras.md) · [🕊️ Tórtolas](tortolas.md) · [🦡 Mangostas](mangostas.md)

---

← [🕊️ Tórtolas](tortolas.md) · [Recorrido completo](../recorridos/completo.md), parada 38 de 78 · [🐍 Víboras](viboras.md) →
