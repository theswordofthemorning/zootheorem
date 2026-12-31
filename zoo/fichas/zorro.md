<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦊 El Zorro de 3 Collatz

[English](../en/cards/zorro.md)

*The Fox. The hunt for one parent family out of 6800.*

[Sala 5 · El Ratón y el Zorro](../salas/5-el-raton-y-el-zorro.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean · ✍️ Prueba escrita · 🚪 Abierto

**También se llamó:** El Zorro.

## Qué dice

Fue una cacería con una meta clara: de 6800 padres pendientes, cerrar uno. No se cerró ninguno. Al buscarlo se vio que la meta más fuerte, probar que un padre entero es idéntico a su base, ya vale tanto como el problema completo.

## Dicho con precisión

Un padre es P(t) = r + 589824t, con t ≥ 0. Se cierra cuando cada uno de sus miembros se encuentra con un entero menor. Para el padre 212383, probar que todos son idénticos a su base bastaría para demostrar Collatz.

## Un ejemplo

```text
Padre P(t) = 212383 + 589824t. Primer paso en que cada miembro baja de sí mismo:
  t=0: 212383   baja en el paso 20
  t=1: 802207   baja en el paso 18
  t=2: 1392031  baja en el paso 24
  t=3: 1981855  baja en el paso 53
  t=4: 2571679  baja en el paso 21
  t=5: 3161503  baja en el paso 18
  t=6: 3751327  baja en el paso 24
  t=7: 4341151  baja en el paso 20
Cada uno baja, pero cada uno a su hora. Falta una regla que sirva para todos los t a la vez.
Lista publicada: 6800 padres, del 27 al 589807.
```

## Su lugar en el árbol

Los padres: 589824 familias → 6800 padres. Empieza en el padre 212383.

## Cómo se sabe

- ✅ **Demostrado en Lean.** Quince familias menos: de 6815 a 6800 ([`QuinceMenos.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/QuinceMenos.lean)).
- ✍️ **Prueba escrita.** El paper «Two rotations».
- 🚪 **Abierto.** Los 6800 padres siguen abiertos.

## Qué no dice

> Los miembros del ejemplo bajan, pero a horas distintas. Falta una regla que sirva para todos los t.

## Su historia

Idea y nombre de Omar, 13 de diciembre de 2026: observar a la vez la fórmula y la parte del árbol que conecta. En la fase 4 se probó que más del 99,99995 % de las subfamilias de 373 bits de cada padre están cerradas.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py zorro`
- Fuentes: [`FASE_3_EL_ZORRO_DE_3_COLLATZ.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_3_EL_ZORRO_DE_3_COLLATZ.md), [`QUINCE_MENOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/QUINCE_MENOS.md), [`FASE_4_NIVELES_DE_ABSTRACCION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_4_NIVELES_DE_ABSTRACCION.md)
- Publicado: [10.5281/zenodo.25330581](https://doi.org/10.5281/zenodo.25330581), [10.5281/zenodo.25471307](https://doi.org/10.5281/zenodo.25471307)
- Figura en el inventario como fase, no como animal.

## En los pabellones

- En la biblioteca: [¿Qué altura hay que subir?](../pabellones/biblioteca.md#qué-altura-hay-que-subir), [Dieciséis pasos o ningún plazo](../pabellones/biblioteca.md#dieciséis-pasos-o-ningún-plazo), [Llegar a tiempo y con la cuenta exacta](../pabellones/biblioteca.md#llegar-a-tiempo-y-con-la-cuenta-exacta), [La hora de la primera cita](../pabellones/biblioteca.md#la-hora-de-la-primera-cita), [Cuánto se puede haber crecido](../pabellones/biblioteca.md#cuánto-se-puede-haber-crecido), [Donde se detienen los métodos](../pabellones/biblioteca.md#donde-se-detienen-los-métodos)
- Muros: [Muro 2 · Los plazos](../pabellones/muros.md#muro-2--los-plazos), [Muro 3 · Diecisiete pasos y una tabla](../pabellones/muros.md#muro-3--diecisiete-pasos-y-una-tabla), [Muro 4 · El punto común](../pabellones/muros.md#muro-4--el-punto-común), [Muro 5 · Cuarenta y cuatro pasos](../pabellones/muros.md#muro-5--cuarenta-y-cuatro-pasos), [Muro 6 · Diez cruces](../pabellones/muros.md#muro-6--diez-cruces), [Muro 7 · Las copias](../pabellones/muros.md#muro-7--las-copias), [Muro 8 · Los relojes](../pabellones/muros.md#muro-8--los-relojes)
- Pisos: [Piso 2 · Las uves](../pabellones/pisos.md#piso-2--las-uves)
- En las fases: [El Zorro](../pabellones/fases.md#el-zorro), [Tres Cimas](../pabellones/fases.md#tres-cimas), [Quince menos](../pabellones/fases.md#quince-menos), [Una fecha por origen](../pabellones/fases.md#una-fecha-por-origen), [Volver a la base](../pabellones/fases.md#volver-a-la-base), [Casillas de cada padre](../pabellones/fases.md#casillas-de-cada-padre), [El mismo candidato](../pabellones/fases.md#el-mismo-candidato), [El primer hueco](../pabellones/fases.md#el-primer-hueco), [La espera en cada padre](../pabellones/fases.md#la-espera-en-cada-padre), [El reloj natural](../pabellones/fases.md#el-reloj-natural), [El límite del plazo](../pabellones/fases.md#el-límite-del-plazo), [Fecha doble](../pabellones/fases.md#fecha-doble), [El primer entero](../pabellones/fases.md#el-primer-entero), [El saldo de los padres](../pabellones/fases.md#el-saldo-de-los-padres), [Los ocho muros](../pabellones/fases.md#los-ocho-muros)
- Su texto en Lean: [De 6815 a 6800](../pabellones/lean.md#de-6815-a-6800), [Ningún plazo sirve para una familia entera](../pabellones/lean.md#ningún-plazo-sirve-para-una-familia-entera), [Vaciar la criba](../pabellones/lean.md#vaciar-la-criba)
- Constantes: [Los números de la casa](../pabellones/constantes.md#los-números-de-la-casa)
- Puertas abiertas: [La pregunta grande](../pabellones/abiertas.md#la-pregunta-grande)
- Ideas de Omar: [O01](../pabellones/ideas.md#o01--el-cuarto-camino), [O22](../pabellones/ideas.md#o22--un-umbral-x), [O23](../pabellones/ideas.md#o23--una-base-x-de-familias), [O25](../pabellones/ideas.md#o25--releer-los-resultados-con-otra-pregunta), [O29](../pabellones/ideas.md#o29--la-altura-de-la-copa-puede-crecer), [O30](../pabellones/ideas.md#o30--el-zorro-y-los-dos-ángulos), [O31](../pabellones/ideas.md#o31--tres-preguntas-en-cada-paso), [O32](../pabellones/ideas.md#o32--sumar-los-dos-ángulos), [O33](../pabellones/ideas.md#o33--el-salón-y-sus-tres-horas), [O34](../pabellones/ideas.md#o34--seis-niveles-de-abstracción), [O36](../pabellones/ideas.md#o36--las-capas-que-se-conservan), [O37](../pabellones/ideas.md#o37--la-carretera-de-los-nueves), [O38](../pabellones/ideas.md#o38--entre-un-nueve-y-el-siguiente), [O43](../pabellones/ideas.md#o43--tachar-como-en-una-fracción), [O44](../pabellones/ideas.md#o44--una-red-que-no-deje-a-nadie-fuera), [O46](../pabellones/ideas.md#o46--agrupar-más-allá-de-un-padre), [O47](../pabellones/ideas.md#o47--reducir-6800-calendarios), [O48](../pabellones/ideas.md#o48--imponer-el-bucle-primero), [O49](../pabellones/ideas.md#o49--mezclar-patrones), [O57](../pabellones/ideas.md#o57--quince-métodos-en-un-mismo-mapa)

## Vecinas

[🐭 Ratón](raton.md) · [🪶 Avocetas](avocetas.md) · [🦎 Camaleonas](camaleonas.md) · [🦊 Zorras](zorras.md)

---

← [🐭 Ratón](raton.md) · [Recorrido completo](../recorridos/completo.md), parada 67 de 78 · [🦎 Camaleonas](camaleonas.md) →
