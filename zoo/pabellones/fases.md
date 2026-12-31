<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🛤️ Las cinco fases

[English](../en/pavilions/phases.md)

*The five phases. How each question led to the next: 51 stops, from July to Christmas.*

**Cómo una pregunta llevó a la siguiente: 51 paradas, de julio a Navidad.**

El laboratorio dibujó el árbol de sus preguntas: dónde se bifurcó el trabajo y dónde volvió una idea. Aquí está ese árbol, fase por fase, con lo que aportó cada parada y lo que dejó sin resolver.

En los dibujos, una flecha continua dice que una parada **usa** otra, la **retoma** o **nace** de ella. Una flecha de puntos dice sólo que Omar o el laboratorio la **leyeron** a su lado: es un parecido, no una dependencia.

Los nombres y las flechas de las fases 1 a 4 son los del [mapa de aportaciones](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/MapaDeAportacionesEInvestigaciones.md). Las paradas de la fase 5 son las que llegaron a publicarse.

![El camino de las cinco fases](../dibujos/fases.svg)

## Fase 1 · El cuarto camino

*Del 29 de julio al 10 de diciembre*

**¿Cómo saber a dónde va una familia entera sin seguir a cada número?**

Aquí nació casi todo el zoo: la granja de los vecinos, los teoremas de Gao, Garner y Wu y la Casa. El mapa del laboratorio recoge las ocho piezas que se volvieron a usar después.

```mermaid
flowchart LR
  camino["El cuarto camino"]
  leonas["Leonas"]
  conejas["Conejas"]
  casa["La Casa"]
  perdices["Perdices"]
  jinetas["Jinetas"]
  pandas["Pandas"]
  vicunas["Vicuñas"]
  camino --> leonas
  camino --> conejas
  camino --> casa
  casa --> perdices
  casa --> jinetas
  camino -.-> pandas
  camino --> vicunas
  classDef antes fill:#f6f1e6,stroke:#b8ad92,color:#191919
```

### El cuarto camino

Omar propuso buscar reglas cortas que expliquen lo que pasa en familias enteras, sin recorrer cada número.

> **Hasta dónde llega.** Queda por demostrar que todos llegan a 1. Esa era la meta.

- ❓ **Pregunta**.
- **A dónde lleva:** vuelve en [Leonas](#leonas), [Conejas](#conejas), [La Casa](#la-casa), [Vicuñas](#vicuñas) y [El Zorro](#el-zorro); se leyó junto a [Pandas](#pandas) y [La copa y las uves](#la-copa-y-las-uves).
- **En el laboratorio:** [`PREMISA_DE_INVESTIGACION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/PREMISA_DE_INVESTIGACION.md)

### Leonas

Una regla local dice cuándo dos números distintos caen en el mismo sitio en el paso siguiente.

> **Hasta dónde llega.** Reconoce la unión. No dice cuál de los dos salió de más abajo.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** retoma [El cuarto camino](#el-cuarto-camino).
- **A dónde lleva:** sirve en [Quince menos](#quince-menos).
- **En el zoo:** [🦁 Leonas](../fichas/leonas.md)
- **En el laboratorio:** [`cadenakc.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cadenakc.lean)

### Conejas

Una sola fórmula junta al 14 con el 15, al 62 con el 63 y a toda su familia infinita.

> **Hasta dónde llega.** Vale para esa familia, y el plazo crece con ella.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** retoma [El cuarto camino](#el-cuarto-camino).
- **A dónde lleva:** sirve en [La copa de Tritonas](#la-copa-de-tritonas) y [Tres Cimas](#tres-cimas).
- **En el zoo:** [🐇 Conejas](../fichas/conejas.md)
- **En el laboratorio:** [`conejas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/conejas.lean)

### La Casa

Reparte el problema en habitaciones: los que bajan, los que dan vueltas en otro ciclo y los que nunca repiten.

> **Hasta dónde llega.** Que el pronóstico diga «bajará» no basta. Falta controlar lo que se suma por el camino.

- 🧭 **Método**.
- **De dónde viene:** retoma [El cuarto camino](#el-cuarto-camino).
- **A dónde lleva:** vuelve en [Perdices](#perdices), [Jinetas](#jinetas) y [Camaleonas](#camaleonas).
- **En el zoo:** [🦌 Corzas](../fichas/corzas.md) · [🐭 Chinchillas](../fichas/chinchillas.md)
- **En el laboratorio:** [`LEEME.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/casa20261004/LEEME.md), [`MINIMOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/perdices20261007/MINIMOS.md)

### Perdices

Si un número nunca repitiera, la suma de los inversos de sus valores sería finita. Volvería muy pocas veces a sitios pequeños.

> **Hasta dónde llega.** No prohíbe que ese número exista.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** retoma [La Casa](#la-casa).
- **A dónde lleva:** vuelve en [Regresos bajo un techo](#regresos-bajo-un-techo); sirve en [El permanente](#el-permanente).
- **En el zoo:** [🐦 Perdices](../fichas/perdices.md)
- **En el laboratorio:** [`COLISIONES.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/perdices20261007/COLISIONES.md), [`PerdicesColisiones.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/perdices20261007/PerdicesColisiones.lean)

### Jinetas

Cambiar 01 por 10 en una palabra parecía mover la cuenta siempre hacia el mismo lado. Unos contraejemplos lo desmienten.

> **Hasta dónde llega.** Al cambiar la palabra cambia también el número que la recorre.

- ❌ **Refutado**. El orden que se esperaba.
- **De dónde viene:** retoma [La Casa](#la-casa).
- **A dónde lleva:** se leyó junto a [Camaleonas](#camaleonas).
- **En el zoo:** [🐱 Jinetas](../fichas/jinetas.md)
- **En el laboratorio:** [`LEEME.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/jinetas20261010/LEEME.md), [`PREFIJOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/jinetas20261010/PREFIJOS.md)

### Pandas

Pone techo a lo que acumulan los «+1» de los pasos impares en un tramo sin repeticiones.

> **Hasta dónde llega.** El techo sólo vale con las hipótesis de ese tramo.

- ✍️ **Prueba escrita**. 🔢 **Conteo exacto**. El cómputo que la acompaña.
- **De dónde viene:** se leyó junto a [El cuarto camino](#el-cuarto-camino).
- **A dónde lleva:** sirve en [Relojes de Mersenne](#relojes-de-mersenne).
- **En el zoo:** [🐼 Pandas](../fichas/pandas.md) · [🐹 Marmotas](../fichas/marmotas.md)
- **En el laboratorio:** [`PANDAS_ENTRADAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/PANDAS_ENTRADAS.md)

### Vicuñas

Basta con que cada número de las familias 3 y 7 módulo 12 reciba la visita de uno menor.

> **Hasta dónde llega.** Hay que probarlo para todos sus miembros. Si el visitante es mayor, no sirve.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** retoma [El cuarto camino](#el-cuarto-camino).
- **A dónde lleva:** vuelve en [Igualdad identitaria](#igualdad-identitaria) y [Volver a la base](#volver-a-la-base).
- **En el zoo:** [🦙 Vicuñas](../fichas/vicunas.md)
- **En el laboratorio:** [`COBERTURA_DE_VISITAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261210/COBERTURA_DE_VISITAS.md), [`VicunasCoberturaUniversal.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261210/VicunasCoberturaUniversal.lean)

## Fase 2 · Ratón con Collatz

*Del 11 al 13 de diciembre*

**¿Dónde se encuentran los caminos y qué cambia después?**

Omar propone la igualdad identitaria: dos números son iguales si sus caminos se tocan. De una sola pregunta salen tres frentes y una tabla.

```mermaid
flowchart LR
  camino(["El cuarto camino · 1"]):::antes
  vicunas(["Vicuñas · 1"]):::antes
  casa(["La Casa · 1"]):::antes
  jinetas(["Jinetas · 1"]):::antes
  pandas(["Pandas · 1"]):::antes
  conejas(["Conejas · 1"]):::antes
  copa["La copa y las uves"]
  identidad["Igualdad identitaria"]
  raton["Los frentes de Ratón"]
  certificado["El certificado de Ratón"]
  camaleonas["Camaleonas"]
  tritonas["Tritonas"]
  murcielagas["Murciélagas"]
  desfases["Relojes de Mersenne"]
  copatritonas["La copa de Tritonas"]
  camino -.-> copa
  vicunas --> identidad
  copa --> identidad
  identidad --> raton
  identidad --> certificado
  raton --> camaleonas
  casa --> camaleonas
  jinetas -.-> camaleonas
  raton --> tritonas
  raton --> murcielagas
  pandas --> desfases
  murcielagas --> desfases
  conejas --> copatritonas
  tritonas --> copatritonas
  classDef antes fill:#f6f1e6,stroke:#b8ad92,color:#191919
```

### La copa y las uves

Omar propuso mirar los puntos donde se unen dos ramas, las uves, y la línea que los une.

> **Hasta dónde llega.** Que dos ramas se unan no dice que lleguen a 1.

- ❓ **Pregunta**.
- **De dónde viene:** se leyó junto a [El cuarto camino](#el-cuarto-camino).
- **A dónde lleva:** vuelve en [Igualdad identitaria](#igualdad-identitaria), [El Zorro](#el-zorro) y [El mapa de las uves](#el-mapa-de-las-uves).
- **En el laboratorio:** [`MENSAJES_DE_OMAR.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/MENSAJES_DE_OMAR.md)

### Igualdad identitaria

Dos números son iguales si sus caminos se tocan. Que cada número mayor que 1 sea igual a uno menor es lo mismo que Collatz.

> **Hasta dónde llega.** Dice qué hay que demostrar. No lo demuestra.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** retoma [Vicuñas](#vicuñas) y [La copa y las uves](#la-copa-y-las-uves).
- **A dónde lleva:** vuelve en [Los frentes de Ratón](#los-frentes-de-ratón); sirve en [El certificado de Ratón](#el-certificado-de-ratón), [Bandas completas](#bandas-completas), [La red de 45 pasos](#la-red-de-45-pasos) y [El mismo entero](#el-mismo-entero).
- **En el zoo:** [🐭 Ratón](../fichas/raton.md)
- **En el laboratorio:** [`FASE_2_RATON_CON_COLLATZ.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_2_RATON_CON_COLLATZ.md), [`IgualdadIdentitaria.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/IgualdadIdentitaria.lean)

### Los frentes de Ratón

La misma pregunta mirada desde tres sitios: las paridades, el triple y los números de Mersenne.

> **Hasta dónde llega.** Cada frente llega a un sitio distinto. No todos hablan de Collatz entero.

- ❓ **Pregunta**.
- **De dónde viene:** retoma [Igualdad identitaria](#igualdad-identitaria).
- **A dónde lleva:** abre [Camaleonas](#camaleonas), [Tritonas](#tritonas) y [Murciélagas](#murciélagas).
- **En el zoo:** [🐭 Ratón](../fichas/raton.md)
- **En el laboratorio:** [`RATON.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/RATON.md)

### El certificado de Ratón

Una tabla de reglas da un compañero menor a 583009 de las 589824 familias. Quedan 6815.

> **Hasta dónde llega.** Que una familia quede fuera no dice que esconda un contraejemplo.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** usa [Igualdad identitaria](#igualdad-identitaria).
- **A dónde lleva:** sirve en [Quince menos](#quince-menos).
- **En el zoo:** [🐭 Ratón](../fichas/raton.md)
- **En el laboratorio:** [`FASE_2_RATON_CON_COLLATZ.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_2_RATON_CON_COLLATZ.md), [`Contraofensiva.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/Contraofensiva.lean)

### Camaleonas

Un número positivo puede imitar por tramos a los ciclos negativos. Aquí se cuenta cuántos tramos hacen falta.

> **Hasta dónde llega.** Tramos de números distintos no forman un solo camino.

- ✅ **Demostrado en Lean**. Un caso y varias cotas finitas.
- **De dónde viene:** nace de [Los frentes de Ratón](#los-frentes-de-ratón); retoma [La Casa](#la-casa); se leyó junto a [Jinetas](#jinetas).
- **A dónde lleva:** vuelve en [La quinta salida](#la-quinta-salida); sirve en [Los ocho muros](#los-ocho-muros).
- **En el zoo:** [🦎 Camaleonas](../fichas/camaleonas.md)
- **En el laboratorio:** [`CAMALEONAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/CAMALEONAS.md), [`ESPECTRO_CAMALEONAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/ESPECTRO_CAMALEONAS.md), [`EspectroCamaleonas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/EspectroCamaleonas.lean)

### Tritonas

Que cada número se encuentre con su triple equivale a Collatz.

> **Hasta dónde llega.** Ese encuentro para todos sigue sin probarse.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** nace de [Los frentes de Ratón](#los-frentes-de-ratón).
- **A dónde lleva:** vuelve en [El vecino derecho](#el-vecino-derecho); sirve en [La copa de Tritonas](#la-copa-de-tritonas).
- **En el zoo:** [🧜 Tritonas](../fichas/tritonas.md)
- **En el laboratorio:** [`TRITONAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/TRITONAS.md), [`NUCLEO_POSITIVO.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/NUCLEO_POSITIVO.md), [`EscalaTres.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/EscalaTres.lean)

### Murciélagas

Para los números de Mersenne, 2^b − 1, basta conectar cada índice principal con uno anterior.

> **Hasta dónde llega.** Habla sólo de los Mersenne.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** nace de [Los frentes de Ratón](#los-frentes-de-ratón).
- **A dónde lleva:** sirve en [Relojes de Mersenne](#relojes-de-mersenne).
- **En el zoo:** [🦇 Murciélagas](../fichas/murcielagas.md)
- **En el laboratorio:** [`MURCIELAGAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/MURCIELAGAS.md), [`CLASES_DE_MARCA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/CLASES_DE_MARCA.md), [`Representantes.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/Representantes.lean)

### Relojes de Mersenne

Con un bloque y una diferencia de relojes ya fijados, los índices posibles caben en una sola clase.

> **Hasta dónde llega.** No dice qué diferencia de relojes habrá.

- ✍️ **Prueba escrita**. ✅ **Demostrado en Lean**.
- **De dónde viene:** usa [Pandas](#pandas) y [Murciélagas](#murciélagas).
- **En el zoo:** [🦇 Murciélagas](../fichas/murcielagas.md) · [🐼 Pandas](../fichas/pandas.md)
- **En el laboratorio:** [`DESFASES_DE_MARCA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/DESFASES_DE_MARCA.md), [`DesfaseMarca.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/DesfaseMarca.lean)

### La copa de Tritonas

Al cruzar las tablas de Tritonas y Conejas aparecieron encuentros que ya estaban garantizados.

> **Hasta dónde llega.** Un extremo puede ser menor y el otro quedar fuera de lo ya probado.

- ✍️ **Prueba escrita**. Es un resultado local.
- **De dónde viene:** usa [Conejas](#conejas) y [Tritonas](#tritonas).
- **En el zoo:** [🧜 Tritonas](../fichas/tritonas.md) · [🐇 Conejas](../fichas/conejas.md)
- **En el laboratorio:** [`COPA_TRITONAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/COPA_TRITONAS.md), [`CopaTritonas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/CopaTritonas.lean)

## Fase 3 · El Zorro de 3 Collatz

*Del 13 al 18 de diciembre*

**¿Qué pasa con la copa del árbol cuando cambia una regla?**

La cacería de un padre. Se cierran quince familias y ningún padre, y se separan tres cosas que parecían una: que el encuentro exista, con quién es y cuándo llega.

```mermaid
flowchart LR
  camino(["El cuarto camino · 1"]):::antes
  copa(["La copa y las uves · 2"]):::antes
  camaleonas(["Camaleonas · 2"]):::antes
  conejas(["Conejas · 1"]):::antes
  certificado(["El certificado de Ratón · 2"]):::antes
  leonas(["Leonas · 1"]):::antes
  tritonas(["Tritonas · 2"]):::antes
  vicunas(["Vicuñas · 1"]):::antes
  perdices(["Perdices · 1"]):::antes
  identidad(["Igualdad identitaria · 2"]):::antes
  zorro["El Zorro"]
  quinta["La quinta salida"]
  tres["Tres Cimas"]
  quince["Quince menos"]
  intercambios["El vecino derecho"]
  fechas["Una fecha por origen"]
  base["Volver a la base"]
  subfamilias["Casillas de cada padre"]
  permanente["El permanente"]
  ley["La ley de los mínimos"]
  bandas["Bandas completas"]
  fallos["Fallos simultáneos"]
  camino --> zorro
  copa --> zorro
  zorro --> quinta
  camaleonas --> quinta
  quinta --> tres
  conejas --> tres
  certificado --> quince
  tres --> quince
  leonas --> quince
  tritonas --> intercambios
  quince --> intercambios
  quince --> fechas
  quince --> base
  vicunas --> base
  quince --> subfamilias
  perdices --> permanente
  quince --> permanente
  quince --> ley
  identidad --> bandas
  bandas --> fallos
  classDef antes fill:#f6f1e6,stroke:#b8ad92,color:#191919
```

### El Zorro

Comparar dos cosas a la vez: qué cambia en la fórmula y qué ramas conecta ese cambio.

> **Hasta dónde llega.** Mejorar en una pregunta puede dejar las otras como estaban.

- 🧭 **Método**.
- **De dónde viene:** retoma [El cuarto camino](#el-cuarto-camino) y [La copa y las uves](#la-copa-y-las-uves).
- **A dónde lleva:** vuelve en [La quinta salida](#la-quinta-salida) y [El cambio de nivel](#el-cambio-de-nivel).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`FASE_3_EL_ZORRO_DE_3_COLLATZ.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_3_EL_ZORRO_DE_3_COLLATZ.md)

### La quinta salida

En una familia que imita al ciclo de −5, dos visitantes juntos cubren el ensayo, aunque cambie cuál de los dos sirve.

> **Hasta dónde llega.** La familia y los relojes están fijados de antemano.

- ✅ **Demostrado en Lean**. Con un control numérico aparte.
- **De dónde viene:** retoma [El Zorro](#el-zorro) y [Camaleonas](#camaleonas).
- **A dónde lleva:** vuelve en [Tres Cimas](#tres-cimas).
- **En el zoo:** [🦎 Camaleonas](../fichas/camaleonas.md)
- **En el laboratorio:** [`QUINTA_SALIDA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/QUINTA_SALIDA.md), [`DosSalidas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/DosSalidas.lean)

### Tres Cimas

Elegir entre dos vecinos según la salida da un compañero menor a toda una progresión, aunque el plazo crezca sin tope.

> **Hasta dónde llega.** Pide un resto concreto y una imitación bastante larga.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** retoma [La quinta salida](#la-quinta-salida); usa [Conejas](#conejas).
- **A dónde lleva:** sirve en [Quince menos](#quince-menos).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`TRES_CIMAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/TRES_CIMAS.md), [`TresCimas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/TresCimas.lean)

### Quince menos

De 6815 familias pendientes a 6800. Cada una de las quince queda cerrada para todos sus miembros.

> **Hasta dónde llega.** Cada una de las 6800 que quedan tiene infinitos miembros.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** usa [El certificado de Ratón](#el-certificado-de-ratón), [Tres Cimas](#tres-cimas) y [Leonas](#leonas).
- **A dónde lleva:** vuelve en [Volver a la base](#volver-a-la-base), [Casillas de cada padre](#casillas-de-cada-padre) y [La espera en cada padre](#la-espera-en-cada-padre); sirve en [El vecino derecho](#el-vecino-derecho), [Una fecha por origen](#una-fecha-por-origen), [El permanente](#el-permanente), [La ley de los mínimos](#la-ley-de-los-mínimos), [La red de 45 pasos](#la-red-de-45-pasos), [Las Avocetas](#las-avocetas) y [El mismo entero](#el-mismo-entero).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`QUINCE_MENOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/QUINCE_MENOS.md), [`QuinceMenos.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/QuinceMenos.lean)

### El vecino derecho

Dos familias de parejas repiten la misma pregunta con los lados cambiados.

> **Hasta dónde llega.** Repetir la pregunta no la hace más pequeña.

- ✅ **Demostrado en Lean**. Con un control numérico aparte.
- **De dónde viene:** retoma [Tritonas](#tritonas); usa [Quince menos](#quince-menos).
- **En el laboratorio:** [`INTERCAMBIOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/INTERCAMBIOS.md), [`Intercambios.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/Intercambios.lean)

### Una fecha por origen

Dar una fecha de encuentro certificada a cada número pendiente equivale a Collatz. La fecha puede ser distinta para cada uno.

> **Hasta dónde llega.** En cada padre, y con ese tipo de certificado, hay números que superan cualquier plazo común.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** usa [Quince menos](#quince-menos).
- **A dónde lleva:** se leyó junto a [El reloj natural](#el-reloj-natural).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`CIERRE_FECHAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/CIERRE_FECHAS.md), [`CierreFechas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/CierreFechas.lean)

### Volver a la base

Juntar a todos los miembros del padre 212383 con su base equivaldría a Collatz.

> **Hasta dónde llega.** Conseguirlo para una parte del padre no basta.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** retoma [Quince menos](#quince-menos) y [Vicuñas](#vicuñas).
- **A dónde lleva:** vuelve en [El cambio de nivel](#el-cambio-de-nivel).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`IDENTIDAD_BASE.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/IDENTIDAD_BASE.md), [`IdentidadBase.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/IdentidadBase.lean)

### Casillas de cada padre

Fijar más cifras del parámetro da subfamilias en las que todos tienen un compañero menor.

> **Hasta dónde llega.** Medir cuánto se cubre no es cubrirlo todo.

- ✅ **Demostrado en Lean**. 🔢 **Conteo exacto**.
- **De dónde viene:** retoma [Quince menos](#quince-menos).
- **A dónde lleva:** vuelve en [El mismo candidato](#el-mismo-candidato).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`SUBFAMILIAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/cruce20261218/SUBFAMILIAS.md), [`Uniformes.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/cruce20261218/lean/Uniformes.lean)

### El permanente

Un grupo de números que nunca repitieran tendría un único representante, y estaría en la lista de padres.

> **Hasta dónde llega.** No dice que ese grupo exista. Los ciclos ajenos quedan aparte.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** usa [Perdices](#perdices) y [Quince menos](#quince-menos).
- **A dónde lleva:** sirve en [Cimas de precio](#cimas-de-precio).
- **En el zoo:** [🐦 Perdices](../fichas/perdices.md)
- **En el laboratorio:** [`PERMANENCIA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/victus3_20261218/PERMANENCIA.md), [`PesoPadres.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/victus3_20261218/lean/PesoPadres.lean)

### La ley de los mínimos

Cada grupo de números que se tocan ocupa la misma proporción en todas las progresiones.

> **Hasta dónde llega.** Cuánto le toca a cada padre sigue sin saberse.

- 🔗 **Condicional**. Usa resultados de otros.
- **De dónde viene:** usa [Quince menos](#quince-menos).
- **A dónde lleva:** sirve en [La clase y el reloj](#la-clase-y-el-reloj).
- **En el zoo:** [🦡 Tejonas](../fichas/tejonas.md)
- **En el laboratorio:** [`LEY.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/cruce20261218/LEY.md), [`CIERRE.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/cruce20261218/CIERRE.md)

### Bandas completas

En una progresión concreta bastaría con encontrar intervalos enteros, cada vez más lejanos, donde todas las parejas se reúnan.

> **Hasta dónde llega.** Hace falta la banda entera. Casi toda no vale.

- ✍️ **Prueba escrita**.
- **De dónde viene:** usa [Igualdad identitaria](#igualdad-identitaria).
- **A dónde lleva:** vuelve en [Fallos simultáneos](#fallos-simultáneos).
- **En el laboratorio:** [`BANDA_ONCE.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/BANDA_ONCE.md)

### Fallos simultáneos

Si un solo número no llegara a 1, faltarían cada vez más reuniones en las bandas lejanas.

> **Hasta dónde llega.** Que una búsqueda se agote no prueba que la pareja no se reúna nunca.

- ✍️ **Prueba escrita**. Una variante usa una cota externa.
- **De dónde viene:** retoma [Bandas completas](#bandas-completas).
- **En el laboratorio:** [`MULTIPLICIDAD_BANDA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/MULTIPLICIDAD_BANDA.md)

## Fase 4 · Niveles de abstracción

*Del 18 al 21 de diciembre*

**¿Qué cambia al mirar una pareja, una familia o todos los padres?**

La cobertura mejora cada vez menos. A cambio se entiende por qué: cubrir mucho, tener un plazo y seguir al mismo número son tres problemas distintos.

```mermaid
flowchart LR
  zorro(["El Zorro · 3"]):::antes
  base(["Volver a la base · 3"]):::antes
  perdices(["Perdices · 1"]):::antes
  subfamilias(["Casillas de cada padre · 3"]):::antes
  quince(["Quince menos · 3"]):::antes
  fechas(["Una fecha por origen · 3"]):::antes
  permanente(["El permanente · 3"]):::antes
  ley(["La ley de los mínimos · 3"]):::antes
  niveles["El cambio de nivel"]
  regresos["Regresos bajo un techo"]
  criba["El mismo candidato"]
  hueco["El primer hueco"]
  espera["La espera en cada padre"]
  reloj["El reloj natural"]
  tope["El límite del plazo"]
  doble["Fecha doble"]
  cimas["Cimas de precio"]
  flechas["Cambiar las flechas"]
  primero["El primer entero"]
  clase["La clase y el reloj"]
  puente["El cambio de escala"]
  gemelos["Intervalos gemelos"]
  precio["El primer precio"]
  saldo["El saldo de los padres"]
  zorro --> niveles
  base --> niveles
  perdices --> regresos
  subfamilias --> criba
  criba --> hueco
  quince --> espera
  espera --> reloj
  fechas -.-> reloj
  reloj --> tope
  hueco --> doble
  reloj --> doble
  permanente --> cimas
  regresos --> cimas
  reloj --> cimas
  reloj --> flechas
  tope --> flechas
  doble --> primero
  cimas --> primero
  ley --> clase
  reloj --> clase
  clase --> puente
  clase --> gemelos
  puente --> gemelos
  primero --> precio
  reloj --> precio
  doble --> saldo
  tope --> saldo
  classDef antes fill:#f6f1e6,stroke:#b8ad92,color:#191919
```

### El cambio de nivel

El método de Omar: mirar la misma pregunta desde una pareja, una familia, todos los padres u otros mapas.

> **Hasta dónde llega.** Al volver hay que seguir hablando del mismo número.

- 🧭 **Método**.
- **De dónde viene:** retoma [El Zorro](#el-zorro) y [Volver a la base](#volver-a-la-base).
- **En el laboratorio:** [`FASE_4_NIVELES_DE_ABSTRACCION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_4_NIVELES_DE_ABSTRACCION.md), [`PILOTO.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/PILOTO.md)

### Regresos bajo un techo

Acota cuántas veces puede volver bajo un techo un número que nunca repite.

> **Hasta dónde llega.** Deja pasar visitas cada vez más separadas.

- ✍️ **Prueba escrita**. ✅ **Demostrado en Lean**. Una regla finita.
- **De dónde viene:** retoma [Perdices](#perdices).
- **A dónde lleva:** sirve en [Cimas de precio](#cimas-de-precio).
- **En el zoo:** [🐦 Perdices](../fichas/perdices.md)
- **En el laboratorio:** [`REGRESOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/REGRESOS.md)

### El mismo candidato

Collatz equivale a que cada candidato de cada padre acabe descartado por la criba. Lo descartado no vuelve.

> **Hasta dónde llega.** Lo pendiente puede tender a cero y contener siempre al mismo número.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** retoma [Casillas de cada padre](#casillas-de-cada-padre).
- **A dónde lleva:** vuelve en [La carretera de los nueves](#la-carretera-de-los-nueves); sirve en [El primer hueco](#el-primer-hueco).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`CEROS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/CEROS.md), [`ColaCeros.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/lean/ColaCeros.lean)

### El primer hueco

Busca, en cada precisión, el primer número que ninguna regla cubre.

> **Hasta dónde llega.** Resistir esas reglas no impide un encuentro por otro camino.

- 🔢 **Conteo exacto**. ✍️ **Prueba escrita**.
- **De dónde viene:** usa [El mismo candidato](#el-mismo-candidato).
- **A dónde lleva:** sirve en [Fecha doble](#fecha-doble).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`MINIMOS_ABIERTOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/MINIMOS_ABIERTOS.md), [`SALDO_MINIMOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/SALDO_MINIMOS.md)

### La espera en cada padre

Mide, padre a padre, qué proporción sigue esperando después de un plazo.

> **Hasta dónde llega.** Es una proporción con el plazo fijo.

- ✍️ **Prueba escrita**. Usa un lema externo.
- **De dónde viene:** retoma [Quince menos](#quince-menos).
- **A dónde lleva:** sirve en [El reloj natural](#el-reloj-natural).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`ESPERA_LIBRE.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/ESPERA_LIBRE.md)

### El reloj natural

Lleva esa proporción a intervalos de números de verdad.

> **Hasta dónde llega.** Una proporción no decide la historia de cada uno.

- ✍️ **Prueba escrita**.
- **De dónde viene:** usa [La espera en cada padre](#la-espera-en-cada-padre); se leyó junto a [Una fecha por origen](#una-fecha-por-origen).
- **A dónde lleva:** sirve en [El límite del plazo](#el-límite-del-plazo), [Fecha doble](#fecha-doble), [Cimas de precio](#cimas-de-precio), [Cambiar las flechas](#cambiar-las-flechas), [La clase y el reloj](#la-clase-y-el-reloj) y [El primer precio](#el-primer-precio).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`RELOJ_NATURAL.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/RELOJ_NATURAL.md)

### El límite del plazo

En los cinco padres más duros hay demasiadas casillas donde la espera no tiene tope. Con un plazo por casilla no se alcanza la meta de la fase.

> **Hasta dónde llega.** El que sigue esperando puede cambiar con el plazo.

- ✍️ **Prueba escrita**. 🔢 **Conteo exacto**.
- **De dónde viene:** usa [El reloj natural](#el-reloj-natural).
- **A dónde lleva:** vuelve en [El saldo de los padres](#el-saldo-de-los-padres) y [La carretera de los nueves](#la-carretera-de-los-nueves); sirve en [Cambiar las flechas](#cambiar-las-flechas).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`LIMITE_RELOJ.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/LIMITE_RELOJ.md)

### Fecha doble

Hay familias ya resueltas en las que todos encuentran compañero y, aun así, la espera no tiene máximo.

> **Hasta dónde llega.** Que siempre haya alguien esperando no dice que alguien espere para siempre.

- ✍️ **Prueba escrita**. 🔢 **Conteo exacto**.
- **De dónde viene:** usa [El primer hueco](#el-primer-hueco) y [El reloj natural](#el-reloj-natural).
- **A dónde lleva:** vuelve en [El primer entero](#el-primer-entero), [El saldo de los padres](#el-saldo-de-los-padres) y [La carretera de los nueves](#la-carretera-de-los-nueves).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`FECHA_DOBLE.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/FECHA_DOBLE.md)

### Cimas de precio

Hay un número que nunca repite si y sólo si hay un centro fijo rodeado, a toda precisión, de esperas tan largas como se quiera.

> **Hasta dónde llega.** No se sabe si ese centro existe. Los ciclos ajenos quedan aparte.

- ✍️ **Prueba escrita**.
- **De dónde viene:** usa [El permanente](#el-permanente), [Regresos bajo un techo](#regresos-bajo-un-techo) y [El reloj natural](#el-reloj-natural).
- **A dónde lleva:** sirve en [El primer entero](#el-primer-entero).
- **En el zoo:** [🐦 Perdices](../fichas/perdices.md)
- **En el laboratorio:** [`CIMAS_PRECIO.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/CIMAS_PRECIO.md)

### Cambiar las flechas

Construye otros mapas con las mismas estadísticas de espera y con grupos nuevos.

> **Hasta dónde llega.** Son mapas distintos de Collatz. Enseñan lo que la estadística no ve.

- ✍️ **Prueba escrita**.
- **De dónde viene:** usa [El reloj natural](#el-reloj-natural) y [El límite del plazo](#el-límite-del-plazo).
- **En el laboratorio:** [`CAMBIO_FLECHAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/CAMBIO_FLECHAS.md)

### El primer entero

Encuentra el menor número que aún esperaba en el corte estudiado, y dónde se encontró después.

> **Hasta dónde llega.** Es el primero para un plazo concreto.

- 🔢 **Conteo exacto**. ✅ **Demostrado en Lean**. En parte.
- **De dónde viene:** retoma [Fecha doble](#fecha-doble); usa [Cimas de precio](#cimas-de-precio).
- **A dónde lleva:** sirve en [El primer precio](#el-primer-precio).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`PRIMER_GLOBAL.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/PRIMER_GLOBAL.md)

### La clase y el reloj

Saber cuánto espera un número no dice nada, en proporción, sobre a qué grupo pertenece.

> **Hasta dónde llega.** Es una independencia en densidad y admite excepciones.

- ✍️ **Prueba escrita**.
- **De dónde viene:** usa [La ley de los mínimos](#la-ley-de-los-mínimos) y [El reloj natural](#el-reloj-natural).
- **A dónde lleva:** sirve en [El cambio de escala](#el-cambio-de-escala) y [Intervalos gemelos](#intervalos-gemelos).
- **En el zoo:** [🦡 Tejonas](../fichas/tejonas.md)
- **En el laboratorio:** [`CLASE_Y_RELOJ.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/CLASE_Y_RELOJ.md)

### El cambio de escala

Dos progresiones contienen subfamilias paralelas que se juntan con un paso de diferencia.

> **Hasta dónde llega.** Elige subfamilias. No cubre todas las parejas.

- ✍️ **Prueba escrita**. ✅ **Demostrado en Lean**. En parte.
- **De dónde viene:** usa [La clase y el reloj](#la-clase-y-el-reloj).
- **A dónde lleva:** sirve en [Intervalos gemelos](#intervalos-gemelos).
- **En el laboratorio:** [`PUENTE_ESCALA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/PUENTE_ESCALA.md), [`PuenteEscala.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/lean/PuenteEscala.lean)

### Intervalos gemelos

Si hubiera un segundo grupo, habría intervalos larguísimos con los mismos relojes y con grupos distintos.

> **Hasta dónde llega.** Parte de una suposición: que ese grupo existe.

- 🔗 **Condicional**.
- **De dónde viene:** usa [La clase y el reloj](#la-clase-y-el-reloj) y [El cambio de escala](#el-cambio-de-escala).
- **En el laboratorio:** [`INTERVALOS_GEMELOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/INTERVALOS_GEMELOS.md)

### El primer precio

Compara dos relojes: el primer encuentro con un número menor y la primera derrota al comparar pendientes.

> **Hasta dónde llega.** Coinciden en el tramo revisado. Que coincidan siempre no está probado.

- ✍️ **Prueba escrita**. 🔢 **Conteo exacto**. En un tramo finito.
- **De dónde viene:** usa [El primer entero](#el-primer-entero) y [El reloj natural](#el-reloj-natural).
- **En el laboratorio:** [`PRIMER_PRECIO.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/PRIMER_PRECIO.md)

### El saldo de los padres

El recuento final de la fase: 446 padres seguían por debajo de la meta de cobertura.

> **Hasta dónde llega.** Superar la meta no cierra a un padre. Los 6800 siguen abiertos.

- 🔢 **Conteo exacto**. ✅ **Demostrado en Lean**. En parte.
- **De dónde viene:** retoma [Fecha doble](#fecha-doble) y [El límite del plazo](#el-límite-del-plazo).
- **En el zoo:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)
- **En el laboratorio:** [`RECIBO_16.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/RECIBO_16.md), [`ESTADO.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/ESTADO.md)

## Fase 5 · Highway to Hell

*Desde el 21 de diciembre*

**Si Collatz fuera falsa, ¿qué aspecto tendría la carretera para respetar todo lo ya demostrado?**

Se para la reducción de padres y se mira la carretera entera. Aquí sólo está lo que llegó a publicarse. Termina el 25 de diciembre con The Same Integer.

```mermaid
flowchart LR
  criba(["El mismo candidato · 4"]):::antes
  tope(["El límite del plazo · 4"]):::antes
  doble(["Fecha doble · 4"]):::antes
  identidad(["Igualdad identitaria · 2"]):::antes
  quince(["Quince menos · 3"]):::antes
  copa(["La copa y las uves · 2"]):::antes
  camaleonas(["Camaleonas · 2"]):::antes
  nueves["La carretera de los nueves"]
  red45["La red de 45 pasos"]
  mapauves["El mapa de las uves"]
  murosf5["Los ocho muros"]
  avocetas["Las Avocetas"]
  cuaderno["El mismo entero"]
  criba --> nueves
  tope --> nueves
  doble --> nueves
  identidad --> red45
  quince --> red45
  copa --> mapauves
  red45 --> mapauves
  camaleonas --> murosf5
  red45 --> murosf5
  quince --> avocetas
  identidad --> cuaderno
  quince --> cuaderno
  avocetas --> cuaderno
  classDef antes fill:#f6f1e6,stroke:#b8ad92,color:#191919
```

### La carretera de los nueves

Omar pidió dejar de mover tierra y mirar la carretera entera, desde la primera fase hasta la última.

> **Hasta dónde llega.** Ordena el trabajo. No demuestra nada por sí sola.

- 🧭 **Método**.
- **De dónde viene:** retoma [El mismo candidato](#el-mismo-candidato), [El límite del plazo](#el-límite-del-plazo) y [Fecha doble](#fecha-doble).
- **En el laboratorio:** [`fase5.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/fase5.md)

### La red de 45 pasos

Con enlaces de hasta 45 pasos por lado se recupera toda la igualdad entre los miembros de los 6800 padres. Con 44 no.

> **Hasta dónde llega.** Que esa red tenga un solo grupo equivale a Collatz.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** usa [Igualdad identitaria](#igualdad-identitaria) y [Quince menos](#quince-menos).
- **A dónde lleva:** sirve en [El mapa de las uves](#el-mapa-de-las-uves) y [Los ocho muros](#los-ocho-muros).
- **En el zoo:** [🪶 Avocetas](../fichas/avocetas.md) · [🐭 Ratón](../fichas/raton.md) · [🏠 La casa de los tres pisos](pisos.md)
- **En el laboratorio:** [`CodexBUmbralExacto.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/cruces/CodexBUmbralExacto.lean)

### El mapa de las uves

A cada encuentro se le ponen dos coordenadas: la diferencia de pasos y la de impares. Así se comparan dos rutas distintas.

> **Hasta dónde llega.** El mapa copia los encuentros que ya existen. No inventa otros.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** retoma [La copa y las uves](#la-copa-y-las-uves); usa [La red de 45 pasos](#la-red-de-45-pasos).
- **En el zoo:** [🪶 Avocetas](../fichas/avocetas.md) · [🐭 Ratón](../fichas/raton.md) · [🏠 La casa de los tres pisos](pisos.md)
- **En el laboratorio:** [`CodexBRelaciones.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/CodexBRelaciones.md)

### Los ocho muros

Reúne dónde se detuvo cada método, con un número que lo enseña.

> **Hasta dónde llega.** Un muro detiene un método. No prueba que el problema sea imposible.

- ✅ **Demostrado en Lean**. ✍️ **Prueba escrita**.
- **De dónde viene:** usa [Camaleonas](#camaleonas) y [La red de 45 pasos](#la-red-de-45-pasos).
- **En el zoo:** [🦎 Camaleonas](../fichas/camaleonas.md) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md) · [🧱 Los ocho muros](muros.md)
- **En el laboratorio:** [`CodexBBalanceDeLosAtaques.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/CodexBBalanceDeLosAtaques.md)

### Las Avocetas

Guarda la lista de citas de cada número y decide cuántas reglas de fecha fija necesita una rama.

> **Hasta dónde llega.** No se cerró ningún padre.

- ✅ **Demostrado en Lean**.
- **De dónde viene:** usa [Quince menos](#quince-menos).
- **A dónde lleva:** sirve en [El mismo entero](#el-mismo-entero).
- **En el zoo:** [🪶 Avocetas](../fichas/avocetas.md)
- **En el laboratorio:** [`CodexBAvocetasIndice.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/CodexBAvocetasIndice.md)

### El mismo entero

Siete procedimientos distintos comparten el primer fallo. Si hubiera un contraejemplo mínimo, todos se pararían en ese mismo entero.

> **Hasta dónde llega.** No dice que ese entero exista ni que no exista.

- ✅ **Demostrado en Lean**. ✍️ **Prueba escrita**.
- **De dónde viene:** usa [Igualdad identitaria](#igualdad-identitaria), [Quince menos](#quince-menos) y [Las Avocetas](#las-avocetas).
- **En el zoo:** [🪶 Avocetas](../fichas/avocetas.md) · [🐇 Conejas](../fichas/conejas.md) · [🐭 Ratón](../fichas/raton.md) · [📚 La biblioteca](biblioteca.md)
- **En el laboratorio:** [`ElMismoEntero.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/papers/navidad_20261225/ElMismoEntero.lean), [`SietePruebas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/papers/navidad_20261225/SietePruebas.lean)

---

← [💡 Las sesenta ideas de Omar](ideas.md) · [Índice](../README.md#los-pabellones) · [🔬 El gabinete de Lean](lean.md) →
