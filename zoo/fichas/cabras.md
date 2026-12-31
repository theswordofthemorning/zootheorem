<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐐 Cabras

[English](../en/cards/cabras.md)

*Goats. Above the ground floor, c is never a multiple of 3.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Trepan toda la torre y nunca pisan un múltiplo de 3.

## Dicho con precisión

Saliendo de la frontera k = 0, todo estado alcanzado con k ≥ 1 cumple que 3 no divide a c. En particular, (k, 0) no se alcanza nunca.

## Un ejemplo

```text
Estados con k ≥ 1 alcanzados en 13 pasos desde las distancias 1 a 39: 2474.
Resto de c módulo 3: 830 dan 1, 1644 dan 2 y 0 dan 0.
Desde la distancia 5 las dos puertas dan c=(15+1)/2=8 y c=(1−15)/2=−7. Las dos dejan resto 2.
```

## Su lugar en el árbol

Una regla ternaria que se conserva en todas las generaciones binarias.

## Cómo se sabe

- ✅ **Demostrado en Lean.** El invariante a lo largo de toda la cadena ([`cabras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cabras.lean)).

## Qué no dice

> Hay que conservar el signo de c. La regla no dice por qué puerta se fusiona.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py cabras`
- Fuentes: [`cabras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cabras.lean)
- Afirmaciones 156 y 178 del registro del laboratorio (2 demostradas).

## En los pabellones

- Su texto en Lean: [Lejos del suelo no hay treses](../pabellones/lean.md#lejos-del-suelo-no-hay-treses)

## Vecinas

[🦎 Komodo 3](komodo.md) · [🦁 Leonas](leonas.md)

---

← [🐦‍⬛ Urracas](urracas.md) · [Recorrido completo](../recorridos/completo.md), parada 30 de 78 · [🐀 Ratas](ratas.md) →
