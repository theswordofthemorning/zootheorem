<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🧜 Tritonas

[English](../en/cards/tritonas.md)

*Mermaids. Collatz is the same as: every n meets its triple.*

[Sala 5 · El Ratón y el Zorro](../salas/5-el-raton-y-el-zorro.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Cantan en pareja. Collatz equivale a que cada número se encuentre con su triple.

## Dicho con precisión

Collatz equivale a que n y 3n compartan algún valor para todo n ≥ 1, con relojes independientes. Basta pedir que t se encuentre con 729t para t = 18k + 4, k ≥ 0.

## Un ejemplo

```text
n     3n     se encuentran en   pasos de n   pasos de 3n
7     21     8                  8            3
9     27     20                 7            64
27    81     122                55           1
85    255    8                  5            29
Pieza clave con n=7 y m=(2·7+1)/3=5: 7 → 11 → 17 y 45 → 68 → 34 → 17.
```

## Su lugar en el árbol

Une cada número con otro que está fuera de su familia.

## Cómo se sabe

- ✅ **Demostrado en Lean.** Las dos equivalencias ([`EscalaTres.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/EscalaTres.lean), [`CopaTritonas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/CopaTritonas.lean)).

## Qué no dice

> Es otra manera de decir lo mismo. Los encuentros en toda la progresión siguen sin probarse.

## Su historia

Roy Burson propuso antes una pregunta cercana: que n se encuentre con 3n + 2 para todo n impar (arXiv:1906.10566).

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py tritonas`
- Fuentes: [`TRITONAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/TRITONAS.md), [`COPA_TRITONAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/COPA_TRITONAS.md), [`CopaTritonas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/CopaTritonas.lean), [`control_copa_tritonas.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/control_copa_tritonas.py), y 62 más en [`censo.json`](../censo.json)
- 48 afirmaciones del registro del laboratorio (45 demostradas y 3 medidas). La lista está en [`censo.json`](../censo.json).

## En los pabellones

- En la biblioteca: [Basta con encontrar a uno menor](../pabellones/biblioteca.md#basta-con-encontrar-a-uno-menor)
- Pisos: [Piso 1 · Los números](../pabellones/pisos.md#piso-1--los-números)
- En las fases: [Tritonas](../pabellones/fases.md#tritonas), [La copa de Tritonas](../pabellones/fases.md#la-copa-de-tritonas)
- Su texto en Lean: [Cada uno con su triple](../pabellones/lean.md#cada-uno-con-su-triple)
- Con quién se cruzó: [R. Burson](../pabellones/visitantes.md#encontrarse-con-otro-número)

## Vecinas

[🐭 Ratón](raton.md) · [🦊 El Zorro de 3 Collatz](zorro.md)

---

← [🦎 Camaleonas](camaleonas.md) · [Recorrido completo](../recorridos/completo.md), parada 69 de 78 · [🦇 Murciélagas](murcielagas.md) →
