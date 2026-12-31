<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🪶 Avocetas

[English](../en/cards/avocetas.md)

*Avocets. How many rules does one branch need? A finite decision for an infinite family.*

[Sala 6 · La cartografía](../salas/6-la-cartografia.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · 🔢 Conteo exacto · 🚪 Abierto

## Qué dice

Con su pico curvo separan lo que importa. A cada número le guardan una lista cortísima: las mejores citas posibles con uno menor. Y saben decidir cuántas reglas necesita una rama.

## Dicho con precisión

Mapa T. La lista de n guarda los pares (d, k) sin mejora posible tales que T^d(n) = T^k(x) para algún x < n. Fijado un número de reglas de fechas fijas, una cuenta finita decide si bastan para una progresión. Con a lo sumo 16 pasos del origen, en cada uno de los 6800 padres hay una subfamilia que exige exactamente tres reglas y otra que exige cinco.

## Un ejemplo

```text
origen   esquinas (pasos del origen, pasos del rival menor)
5        (0, 1), (2, 0)
15       (6, 1), (7, 0)
27       (59, 0)
31       (0, 3), (56, 0)
Se miraron 120 pasos por lado. Bajar a un menor sin que éste se mueva es la última esquina.
```

## Su lugar en el árbol

Padres → subfamilias. Trabaja dentro de los 6800 padres, fijando t módulo potencias de 3.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La decisión y los mínimos de tres y cinco reglas.
- 🔢 **Conteo exacto.** Las listas de citas en rangos finitos.
- 🚪 **Abierto.** Decidir sin fijar de antemano el número de reglas.

## Qué no dice

> No se cerró ningún padre. Collatz sigue abierto.

## Su historia

Es el último animal que entró. Codex B lo crió en la fase 5, dentro del ataque múltiple que propuso Omar, y cerró el cruce el 24 de diciembre de 2026.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py avocetas`
- Fuentes: [`README.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/README.md), [`CodexBAvocetasNumeroDeReglas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/CodexBAvocetasNumeroDeReglas.md), [`CodexBAvocetasTresReglasNecesarias.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/CodexBAvocetasTresReglasNecesarias.md), [`CodexBAvocetasCincoReglasNecesarias.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/CodexBAvocetasCincoReglasNecesarias.md)
- Publicado: [10.5281/zenodo.25618137](https://doi.org/10.5281/zenodo.25618137)
- Llegó en la fase 5, después del inventario.

## En los pabellones

- En la biblioteca: [La casa de los tres pisos](../pabellones/biblioteca.md#la-casa-de-los-tres-pisos), [The Same Integer](../pabellones/biblioteca.md#the-same-integer)
- Muros: [Muro 3 · Diecisiete pasos y una tabla](../pabellones/muros.md#muro-3--diecisiete-pasos-y-una-tabla), [Muro 7 · Las copias](../pabellones/muros.md#muro-7--las-copias)
- Pisos: [Piso 3 · El mapa](../pabellones/pisos.md#piso-3--el-mapa)
- En las fases: [La red de 45 pasos](../pabellones/fases.md#la-red-de-45-pasos), [El mapa de las uves](../pabellones/fases.md#el-mapa-de-las-uves), [Las Avocetas](../pabellones/fases.md#las-avocetas), [El mismo entero](../pabellones/fases.md#el-mismo-entero)
- Su texto en Lean: [El número 45](../pabellones/lean.md#el-número-45), [El mismo entero](../pabellones/lean.md#el-mismo-entero)
- Puertas abiertas: [¿Se puede empaquetar la excepción?](../pabellones/abiertas.md#se-puede-empaquetar-la-excepción)
- Con quién se cruzó: [A. Novgorodtsev](../pabellones/visitantes.md#muros-y-mapas)
- Ideas de Omar: [O41](../pabellones/ideas.md#o41--el-primer-nombre-que-queda), [O42](../pabellones/ideas.md#o42--comparar-todos-los-muros), [O45](../pabellones/ideas.md#o45--que-la-reducción-traiga-su-comprobación), [O51](../pabellones/ideas.md#o51--triangular-tres-ramas), [O53](../pabellones/ideas.md#o53--que-las-excepciones-se-repitan), [O54](../pabellones/ideas.md#o54--amarrar-cuatro-ramas), [O55](../pabellones/ideas.md#o55--mapas-tan-grandes-como-permitiera-el-equipo), [O56](../pabellones/ideas.md#o56--otras-maneras-de-volver-finito-el-infinito), [O59](../pabellones/ideas.md#o59--hasta-dónde-llegó-cada-ataque), [O60](../pabellones/ideas.md#o60--es-el-infinito-el-mismo-muro)

## Vecinas

[🦊 El Zorro de 3 Collatz](zorro.md) · [🐭 Ratón](raton.md) · [🦙 Vicuñas](vicunas.md)

---

← [🦇 Murciélagas](murcielagas.md) · [Recorrido completo](../recorridos/completo.md), parada 71 de 78 · [🦓 Cebras](cebras.md) →
