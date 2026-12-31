<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦎 Camaleonas

[English](../en/cards/camaleonas.md)

*Chameleons. Numbers that imitate the negative cycles for a while.*

[Sala 5 · El Ratón y el Zorro](../salas/5-el-raton-y-el-zorro.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · ✍️ Prueba escrita · ❌ Refutado

## Qué dice

Se disfrazan. Durante un rato, un número positivo copia paso a paso a uno de los fantasmas: los ciclos de −1, −5 y −17. Después tiene que cambiar de disfraz.

## Dicho con precisión

Mapa T. Un tramo copia una de las 15 fases de los ciclos de −1, −5 y −17 si tiene sus mismas paridades. Si j > 0 pasos acaban en un valor no mayor que el inicial, hacen falta más de j/352 tramos.

## Un ejemplo

```text
Los 70 pasos del 27, cortados en copias de los fantasmas:
  6 de −37, 4 de −5, 6 de −10, 5 de −55, 3 de −7, 5 de −68
  6 de −10, 5 de −17, 6 de −34, 3 de −68, 2 de −10, 2 de −10
  4 de −136, 5 de −68, 3 de −136, 2 de −10, 3 de −136
Son 17 tramos. Tomar siempre la copia más larga da el mínimo.
```

## Su lugar en el árbol

Aparecen entre las familias abiertas más tercas de la tabla del Ratón.

## Cómo se sabe

- ✅ **Demostrado en Lean.** Las cotas finitas y los 17 tramos del 27.
- ✍️ **Prueba escrita.** El paso al límite.
- ❌ **Refutado.** Una cota de Rozier con constante 1, aun con una sola entrada par en el tramo: falla en j = 643 918.

## Qué no dice

> Cada cambio de disfraz tiene un coste, y falta controlar muchos cambios seguidos.

## Su historia

Es el animal con más afirmaciones del registro: 220.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py camaleonas`
- Fuentes: [`CAMALEONAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/CAMALEONAS.md), [`UNIONES_CAMALEONAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/abc/UNIONES_CAMALEONAS.md), [`ReducirUnion.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/abc/ReducirUnion.lean), [`PrecioUnion.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/abc/PrecioUnion.lean), y 361 más en [`censo.json`](../censo.json)
- 220 afirmaciones del registro del laboratorio (185 demostradas, 34 medidas y 1 refutada). La lista está en [`censo.json`](../censo.json).

## En los pabellones

- En la biblioteca: [Basta con encontrar a uno menor](../pabellones/biblioteca.md#basta-con-encontrar-a-uno-menor), [Donde se detienen los métodos](../pabellones/biblioteca.md#donde-se-detienen-los-métodos)
- Muros: [Muro 1 · Los fantasmas](../pabellones/muros.md#muro-1--los-fantasmas)
- En las fases: [Camaleonas](../pabellones/fases.md#camaleonas), [La quinta salida](../pabellones/fases.md#la-quinta-salida), [Los ocho muros](../pabellones/fases.md#los-ocho-muros)
- Puertas abiertas: [¿Son tan duros los otros fantasmas?](../pabellones/abiertas.md#son-tan-duros-los-otros-fantasmas), [¿Cuánto cuesta cambiar muchas veces de disfraz?](../pabellones/abiertas.md#cuánto-cuesta-cambiar-muchas-veces-de-disfraz)
- Con quién se cruzó: [MIMISAMA156 y 1337isnot1337](../pabellones/visitantes.md#encontrarse-con-otro-número), [O. Rozier](../pabellones/visitantes.md#casi-todos-los-números), [erichou, svenullrich y mali, en Principia](../pabellones/visitantes.md#muros-y-mapas)
- Ideas de Omar: [O26](../pabellones/ideas.md#o26--basta-con-abatir-el-núcleo-duro), [O27](../pabellones/ideas.md#o27--someter-los-siete-saltos-al-fuego), [O36](../pabellones/ideas.md#o36--las-capas-que-se-conservan)

## Vecinas

[🐭 Ratón](raton.md) · [🦊 El Zorro de 3 Collatz](zorro.md) · [🦇 Murciélagas](murcielagas.md)

---

← [🦊 El Zorro de 3 Collatz](zorro.md) · [Recorrido completo](../recorridos/completo.md), parada 68 de 78 · [🧜 Tritonas](tritonas.md) →
