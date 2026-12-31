<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐕 Perras

[English](../en/cards/perras.md)

*Dogs. Exactly half of the even starts merge with their neighbour in the fastest way.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · ✅ Demostrado en Lean

## Qué dice

Entre los números pares, justo la mitad se junta con su vecino de la manera más rápida: con sólo dos pasos mixtos. Se reconocen mirando el primer par que aparece en su camino.

## Dicho con precisión

Mapa T. Con n = 2s, la pareja (n, n+1) se junta con dos pasos mixtos si y sólo si, en el camino de s, el primer valor par va seguido de un impar. Entre s = 1, …, 2^m − 1 cumplen exactamente 2^(m−1), para todo m ≥ 2.

## Un ejemplo

```text
m    números s en [1, 2^m) que cumplen   2^(m−1)
2    2                                    2
3    4                                    4
4    8                                    8
8    128                                  128
11   1024                                 1024
Ejemplo s=7: 7 → 11 → 17 → 26 → 13 → 20. Impares, el primer par es 26 y después viene 13, impar.
Por eso (14, 15) se junta con sólo dos pasos mixtos.
```

## Su lugar en el árbol

Clases de restos pares. Es la mitad exacta de una generación, no una aproximación.

## Cómo se sabe

- ✍️ **Prueba escrita.** El teorema y su conteo.
- ✅ **Demostrado en Lean.** El lema del vórtice y los pasos del tramo ([`lemasdeperras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/lemasdeperras.lean)).

## Qué no dice

> Juntarse con el vecino no demuestra que ninguno de los dos llegue a 1.

## Su historia

El nombre se lo puso Omar, casi en honor a Terras.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py perras`
- Fuentes: [`teoremadeperras.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremadeperras.txt)
- Afirmaciones 47, 53 y 80 del registro del laboratorio (2 demostradas y 1 medida).

## Vecinas

[🐈 Gatas](gatas.md) · [🐎 Yeguas](yeguas.md) · [🐄 Vacas](vacas.md)

---

← [🦡 Comadrejas](comadrejas.md) · [Recorrido completo](../recorridos/completo.md), parada 5 de 78 · [🐈 Gatas](gatas.md) →
