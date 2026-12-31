<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦇 Murciélagas

[English](../en/cards/murcielagas.md)

*Bats. Mersenne numbers climb for a long time, then meet in the dark.*

[Sala 5 · El Ratón y el Zorro](../salas/5-el-raton-y-el-zorro.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 🔢 Conteo exacto

## Qué dice

Salen de noche y vuelan alto. Los números 2^e − 1 suben e pasos seguidos. Van por parejas, y a veces encuentran a los anteriores muy tarde.

## Dicho con precisión

Mapa T, M(e) = 2^e − 1. Para cada b ≥ 1, M(2b−1) y M(2b) llegan a (9^b − 1)/8 tres pasos después de sus cimas. Todos los M(e) llegan a 1 si y sólo si cada índice principal mayor que 1 se encuentra con uno anterior.

## Un ejemplo

```text
M(3)=7:  7 → 11 → 17 → 26 → 13 → 20 → 10
M(4)=15: 15 → 23 → 35 → 53 → 80 → 40 → 20 → 10
Los dos llegan a U(2) = (9^2−1)/8 = 10 tres pasos después de su cima, 26 y 80.
2^7093 − 1 sube 7093 pasos y después tarda 54349 en llegar a 470.
Ahí también pasan 2^23 − 1 y 2^24 − 1.
```

## Su lugar en el árbol

Una familia muy delgada: un número por cada exponente.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La equivalencia para los Mersenne ([`Representantes.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/Representantes.lean)).
- 🔢 **Conteo exacto.** El encuentro de 7093 y 7094 con los anteriores en 470.

## Qué no dice

> Sólo habla de los números de Mersenne, y las citas generales faltan.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py murcielagas`
- Fuentes: [`MURCIELAGAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/MURCIELAGAS.md), [`PRUEBA_MERSENNE.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/PRUEBA_MERSENNE.md), [`PruebaMersenne.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/PruebaMersenne.lean), [`BarreraMersenne.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/BarreraMersenne.lean), y 94 más en [`censo.json`](../censo.json)
- 55 afirmaciones del registro del laboratorio (53 demostradas y 2 medidas). La lista está en [`censo.json`](../censo.json).

## En los pabellones

- En las fases: [Murciélagas](../pabellones/fases.md#murciélagas), [Relojes de Mersenne](../pabellones/fases.md#relojes-de-mersenne)
- Ideas de Omar: [O28](../pabellones/ideas.md#o28--la-prueba-de-mersenne)

## Vecinas

[🐭 Ratón](raton.md) · [🦎 Camaleonas](camaleonas.md) · [🐇 Conejas](conejas.md)

---

← [🧜 Tritonas](tritonas.md) · [Recorrido completo](../recorridos/completo.md), parada 70 de 78 · [🪶 Avocetas](avocetas.md) →
