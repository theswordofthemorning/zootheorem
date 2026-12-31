<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦙 Vicuñas

[English](../en/cards/vicunas.md)

*Vicuñas. Before a number descends, some smaller number may already have been there.*

[Sala 4 · La Casa](../salas/4-la-casa.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 🔢 Conteo exacto

## Qué dice

Miran quién pasó antes. A veces, cuando un número todavía va subiendo, uno más pequeño ya visitó el mismo sitio. Con eso basta.

## Dicho con precisión

Mapa T. Para todo k ≥ 0, 64k+15 y el menor 54k+13 llegan a 81k+20, en 6 pasos y en 1. En esos 6 pasos el primero no ha bajado de su inicio.

## Un ejemplo

```text
15: 15 → 23 → 35 → 53 → 80 → 40 → 20 → 10
13: 13 → 20
El 13, que es menor, ya estaba en 20 antes de que el 15 bajara a 10.
Lo mismo pasa con 64k+15 y 54k+13, que se ven en 81k+20. Comprobado para k < 5000.
```

## Su lugar en el árbol

Regla de encuentro con un menor para una clase entera módulo 64.

## Cómo se sabe

- ✅ **Demostrado en Lean.** Varias familias y sus costes.
- 🔢 **Conteo exacto.** Censos de clases sin visitantes, hasta 32 pasos y nueve impares.

## Qué no dice

> La cobertura de cada número sigue abierta en 3 y 7 módulo 12. La densidad de antepasados directos tiene antecedente en Weaver.

## Su historia

Son 66 afirmaciones en el registro, el tercer animal con más. Prepararon el terreno para el Ratón.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py vicunas`
- Fuentes: [`VECINDADES_Y_TRIANGULOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/VECINDADES_Y_TRIANGULOS.md), [`TERNA_COMUN.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/TERNA_COMUN.md), [`TACHADORES.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/TACHADORES.md), [`DESTINOS_TRAS_LA_CRIBA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/DESTINOS_TRAS_LA_CRIBA.md), y 88 más en [`censo.json`](../censo.json)
- Publicado: [10.5281/zenodo.25075274](https://doi.org/10.5281/zenodo.25075274), [10.5281/zenodo.25075358](https://doi.org/10.5281/zenodo.25075358)
- 66 afirmaciones del registro del laboratorio (66 demostradas). La lista está en [`censo.json`](../censo.json).

## En los pabellones

- En la biblioteca: [Los tres vecinos de abajo](../pabellones/biblioteca.md#los-tres-vecinos-de-abajo), [Un visitante que no cueste mucho](../pabellones/biblioteca.md#un-visitante-que-no-cueste-mucho)
- En las fases: [Vicuñas](../pabellones/fases.md#vicuñas)
- Su texto en Lean: [Dos clases bastan](../pabellones/lean.md#dos-clases-bastan)
- Constantes: [La lentitud de la criba](../pabellones/constantes.md#la-lentitud-de-la-criba)
- Con quién se cruzó: [C. C. Cadogan](../pabellones/visitantes.md#los-cimientos), [I. Korec y Š. Znám](../pabellones/visitantes.md#los-cimientos), [K. M. Monks](../pabellones/visitantes.md#encontrarse-con-otro-número), [lyapunov_weaver y otros, en rStation](../pabellones/visitantes.md#encontrarse-con-otro-número)

## Vecinas

[🐭 Ratón](raton.md) · [🦊 El Zorro de 3 Collatz](zorro.md) · [🐦 Perdices](perdices.md)

---

← [🐹 Marmotas](marmotas.md) · [Recorrido completo](../recorridos/completo.md), parada 65 de 78 · [🐭 Ratón](raton.md) →
