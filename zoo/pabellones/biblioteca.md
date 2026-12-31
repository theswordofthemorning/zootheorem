<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 📚 La biblioteca

[English](../en/pavilions/library.md)

*The library. The 24 publications, each in plain words.*

**Las 24 publicaciones, contadas en sencillo.**

Todo lo publicado, del primero al último. Son 23 preprints y un archivo de pruebas en Lean, todos en Zenodo y de acceso abierto. Ninguno ha pasado revisión por pares.

Si sólo vas a leer uno, que sea el último: [The Same Integer](#the-same-integer) cuenta toda la historia.

Para repetir los ejemplos de esta página:

```text
python3 zoo/vitrinas.py biblioteca
```

| Fecha | Trabajo | Estado |
|---|---|---|
| 2026-09-27 | [Casi todos los vecinos se juntan](biblioteca.md#casi-todos-los-vecinos-se-juntan) | ✅ |
| 2026-09-27 | [Filas de la misma altura, tan largas como quieras](biblioteca.md#filas-de-la-misma-altura-tan-largas-como-quieras) | ✅ |
| 2026-09-27 | [Las dos preguntas de Wu](biblioteca.md#las-dos-preguntas-de-wu) | ✅ 🚪 |
| 2026-12-09 | [El pronóstico de bajada](biblioteca.md#el-pronóstico-de-bajada) | 🔗 |
| 2026-12-09 | [El archivo de pruebas en Lean](biblioteca.md#el-archivo-de-pruebas-en-lean) | ✅ |
| 2026-12-10 | [¿Misma altura, mismas divisiones?](biblioteca.md#misma-altura-mismas-divisiones) | ✅ |
| 2026-12-10 | [Cambiar el 3 por otro número](biblioteca.md#cambiar-el-3-por-otro-número) | ✍️ 🔢 |
| 2026-12-10 | [El retrato de quien no repite](biblioteca.md#el-retrato-de-quien-no-repite) | ✅ |
| 2026-12-11 | [Los tres vecinos de abajo](biblioteca.md#los-tres-vecinos-de-abajo) | ✍️ ✅ 🔢 |
| 2026-12-11 | [Un visitante que no cueste mucho](biblioteca.md#un-visitante-que-no-cueste-mucho) | 🔢 ✍️ |
| 2026-12-11 | [Cuántas etiquetas distintas hay](biblioteca.md#cuántas-etiquetas-distintas-hay) | ✍️ 🔢 |
| 2026-12-11 | [La mejor ventana](biblioteca.md#la-mejor-ventana) | ✍️ 🔢 |
| 2026-12-13 | [Basta con encontrar a uno menor](biblioteca.md#basta-con-encontrar-a-uno-menor) | ✅ ✍️ |
| 2026-12-15 | [Cuatro pasos antes](biblioteca.md#cuatro-pasos-antes) | ✅ ✍️ |
| 2026-12-17 | [¿Qué altura hay que subir?](biblioteca.md#qué-altura-hay-que-subir) | ✍️ ✅ 🔢 |
| 2026-12-21 | [Dieciséis pasos o ningún plazo](biblioteca.md#dieciséis-pasos-o-ningún-plazo) | ✍️ ✅ 🔢 |
| 2026-12-21 | [Llegar a tiempo y con la cuenta exacta](biblioteca.md#llegar-a-tiempo-y-con-la-cuenta-exacta) | ✅ |
| 2026-12-21 | [La hora de la primera cita](biblioteca.md#la-hora-de-la-primera-cita) | ✍️ ✅ 🔢 |
| 2026-12-21 | [Cuánto se puede haber crecido](biblioteca.md#cuánto-se-puede-haber-crecido) | ✍️ 🔢 ✅ |
| 2026-12-21 | [Un vecino en la mitad del camino](biblioteca.md#un-vecino-en-la-mitad-del-camino) | ✍️ ✅ |
| 2026-12-21 | [¿A qué hora se llega?](biblioteca.md#a-qué-hora-se-llega) | ✍️ 🔗 🔢 |
| 2026-12-22 | [Donde se detienen los métodos](biblioteca.md#donde-se-detienen-los-métodos) | ✅ ✍️ |
| 2026-12-22 | [La casa de los tres pisos](biblioteca.md#la-casa-de-los-tres-pisos) | ✅ 🔢 |
| 2026-12-25 | [The Same Integer](biblioteca.md#the-same-integer) | ✅ ✍️ |

Los signos de estado se explican en el [índice](../README.md#los-sellos).

## Casi todos los vecinos se juntan

*Almost every n meets n+1 at the same step, within log₂ n steps. This is Gao's 1993 conjecture.*

Toma un número y el siguiente y ponlos a caminar a la vez. Casi siempre pisan el mismo sitio en el mismo paso, y lo hacen pronto: en no más de log₂ n pasos de C. Gao lo conjeturó en 1993.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. La conjetura en sus dos formas, la que recogió Lagarias y la literal de Gao.

> **Qué no dice.** «Casi todos» es densidad 1 y deja excepciones. Que dos vecinos se junten no dice que lleguen a 1.

**Original:** *Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao*, 2026-09-27, [10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524)

**Para seguir:** [🐺 Hienas](../fichas/hienas.md) · [🐾 Martas](../fichas/martas.md) · [🦡 Mangostas](../fichas/mangostas.md) · [🦌 Gacelas](../fichas/gacelas.md) · [🦎 Lagartijas](../fichas/lagartijas.md) · [🦡 Tejonas](../fichas/tejonas.md) · [🐜 Hormigas](../fichas/hormigas.md)

## Filas de la misma altura, tan largas como quieras

*There are arbitrarily long runs of consecutive integers with the same height, as Garner conjectured in 1985.*

La altura de un número es lo que tarda en llegar a 1. Hay filas de números seguidos con la misma altura, y las hay de cualquier longitud. Garner lo conjeturó en 1985.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. La conjetura de Garner completa.

> **Qué no dice.** La prueba dice que las filas existen. No dice que tu número esté en una.

**Original:** *Arbitrarily long runs of consecutive integers with the same Collatz height*, 2026-09-27, [10.5281/zenodo.23003526](https://doi.org/10.5281/zenodo.23003526)

**Para seguir:** [🦙 Alpacas](../fichas/alpacas.md)

## Las dos preguntas de Wu

*Wu's second conjecture (longest runs grow without bound) is proved; the first is shown equivalent to 'almost all integers reach 1'.*

Wu dejó dos conjeturas en 1992. La segunda, que la fila más larga de altura constante crece sin límite, queda demostrada. La primera, que casi todos los números viven en una de esas filas, resulta equivalente a otra: que casi todos llegan a 1.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. La segunda conjetura y la equivalencia de la primera.
- 🚪 **Abierto**. La primera conjetura.

> **Qué no dice.** No demuestra que casi todos los números lleguen a 1. Eso sigue abierto.

**Original:** *On two conjectures of Wu on consecutive integers of the same height in the Collatz problem*, 2026-09-27, [10.5281/zenodo.23003528](https://doi.org/10.5281/zenodo.23003528)

**Para seguir:** [🦅 Cóndoras](../fichas/condoras.md)

## El pronóstico de bajada

*Terras's coefficient stopping time conjecture holds for orbits with at most 24 runs of odd steps under an external bound, and 81 with an external computation.*

Contando pares e impares se puede pronosticar en qué paso debería bajar un número. Terras conjeturó en 1976 que el pronóstico siempre acierta. Aquí se prueba cuando hubo pocas rachas de subida: hasta 24 con una cota externa, y hasta 81 si se añade el cálculo de Rozier y Terracol.

**Cómo se sabe**

- 🔗 **Condicional**. En Lean, con la cota de Laurent, Mignotte y Nesterenko y los cálculos como hipótesis a la vista.

> **Qué no dice.** Supone que el momento pronosticado existe. No prueba que todo número baje.

**Original:** *On Terras's coefficient stopping time conjecture for Collatz sequences with few local maxima*, 2026-12-09, [10.5281/zenodo.25028197](https://doi.org/10.5281/zenodo.25028197) · [copia en este repositorio](../../zenodo/ocelotas/said-duran-2026-ocelotas-cst-few-local-maxima.pdf)

**Para seguir:** [🐆 Ocelotas](../fichas/ocelotas.md)

## El archivo de pruebas en Lean

*Not a paper: a snapshot of every Lean file in the laboratory as of 23 November 2026, with notes and build records.*

No es un artículo. Es la foto de todos los archivos Lean del laboratorio al 23 de noviembre de 2026, con sus notas y registros de compilación. Sirve para revisar las pruebas aunque el repositorio cambie.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. Los resultados que enumera su guía, cada uno con sus hipótesis.

> **Qué no dice.** También guarda material a medias. Sólo cuenta como resultado lo que enumera su guía.

**Original:** *Lean 4 formalization of partial results on the Collatz problem (snapshot of 23 November 2026)*, 2026-12-09, [10.5281/zenodo.25028395](https://doi.org/10.5281/zenodo.25028395) · [copia en este repositorio](../../zenodo/lean-2.0.0/README_archivo.md)

**Para seguir:** [🐺 Hienas](../fichas/hienas.md) · [🦙 Alpacas](../fichas/alpacas.md) · [🦅 Cóndoras](../fichas/condoras.md) · [🐆 Ocelotas](../fichas/ocelotas.md) · [🐼 Pandas](../fichas/pandas.md)

## ¿Misma altura, mismas divisiones?

*Do neighbours of equal height halve equally often? Leen answered yes; this note records an earlier machine-checked balance criterion.*

Gao preguntó si dos vecinos con la misma altura hacen siempre el mismo número de divisiones. La respuesta es sí y es de D. Leen, de octubre de 2026. Esta nota guarda un criterio que el laboratorio había probado antes: si los residuos son pequeños, coinciden.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. El criterio, y que las excepciones tendrían densidad 0.

> **Qué no dice.** La respuesta completa a la pregunta de Gao es de Leen, no de esta nota.

**Original:** *A formally verified balance criterion for Gao's question on consecutive integers of equal Collatz height*, 2026-12-10, [10.5281/zenodo.25058809](https://doi.org/10.5281/zenodo.25058809) · [copia en este repositorio](../../zenodo/pandas/said-duran-2026-gao-balance-criterion.pdf)

**Para seguir:** [🐼 Pandas](../fichas/pandas.md) · [🐹 Marmotas](../fichas/marmotas.md)

## Cambiar el 3 por otro número

*What happens to neighbours under (qx+r)/2? The paper gives the merging equation and exact counts through n = 40 for q = 5 and 7.*

¿Qué pasa con los vecinos si en vez de 3x+1 se usa 5x+1 o 7x+1? Se juntan mucho menos. El paper da la ecuación que cumple todo encuentro equilibrado y cuenta los casos exactos hasta 40 pasos.

**Cómo se sabe**

- ✍️ **Prueba escrita**. La ecuación, la obstrucción por primos y las familias de un solo paso impar.
- 🔢 **Conteo exacto**. Los conteos para q = 5 y q = 7 hasta n = 40.

> **Qué no dice.** Que la proporción se quede por debajo de 1 para q ≥ 5 es una conjetura del paper.

**Original:** *Balanced merging of consecutive integers under the maps (qx+r)/2: the merging equation, single-step families and exact counts beyond negative drift*, 2026-12-10, [10.5281/zenodo.25061681](https://doi.org/10.5281/zenodo.25061681) · [copia en este repositorio](../../zenodo/mapas/said-duran-2026-qxr-balanced-merging.pdf)

**Para seguir:** [🦅 Águilas](../fichas/aguilas.md) · [🦉 Lechuzas](../fichas/lechuzas.md) · [🐇 Conejas](../fichas/conejas.md) · [🐎 Yeguas](../fichas/yeguas.md)

## El retrato de quien no repite

*If a Collatz orbit never repeats, the sum of the reciprocals of its values converges and its multiplier tends to infinity.*

Supón que un número escapa y nunca pisa dos veces el mismo sitio. Entonces la suma de los inversos de sus valores es finita y su crecimiento multiplicativo se va a infinito. Es un retrato robot: dice cómo tendría que ser, no que exista.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. El retrato completo, sin hipótesis externas.

> **Qué no dice.** No excluye a ese número. Sólo estrecha dónde podría esconderse.

**Original:** *Injective Collatz orbits: an explicit collision count, a finite normalized limit, and a formally verified reduction to the coefficient stopping time*, 2026-12-10, [10.5281/zenodo.25071970](https://doi.org/10.5281/zenodo.25071970) · [copia en este repositorio](../../zenodo/orbitas/said-duran-2026-injective-collatz-orbits.pdf)

**Para seguir:** [🦌 Corzas](../fichas/corzas.md) · [🐦 Perdices](../fichas/perdices.md) · [🐭 Chinchillas](../fichas/chinchillas.md)

## Los tres vecinos de abajo

*For seeds with a long initial climb, the first three lower neighbours almost always visit before the first descent, and the fourth almost never does.*

Un número que sube mucho recibe visitas de los que tiene justo debajo. En ciertas poblaciones, los tres primeros vecinos de abajo casi siempre pasan por su camino antes de que baje, y el cuarto casi nunca.

**Cómo se sabe**

- ✍️ **Prueba escrita**. El teorema en densidad.
- ✅ **Demostrado en Lean**. La reducción de los tres vecinos.
- 🔢 **Conteo exacto**. Los conteos de los dos sectores.

> **Qué no dice.** Habla de una población concreta y en densidad. No de cada número.

**Original:** *Three lower neighbours before the first descent of a Collatz trajectory*, 2026-12-11, [10.5281/zenodo.25075274](https://doi.org/10.5281/zenodo.25075274) · [copia en este repositorio](../../zenodo/codex_20261210/vecinos/three-neighbours.pdf)

**Para seguir:** [🦙 Vicuñas](../fichas/vicunas.md)

## Un visitante que no cueste mucho

*Every x coprime to three meets some a ≡ 3 (mod 24) with a ≤ 64x + 35, and the bound is attained infinitely often.*

Todo número no divisible por 3 se encuentra con alguno de la lista 3, 27, 51, 75, … y ese visitante no pasa de 64 veces su tamaño más 35. La cota es justa: infinitas veces hace falta llegar a ella.

**Cómo se sabe**

- 🔢 **Conteo exacto**. Una tabla de 8384 progresiones que un programa corto verifica.
- ✍️ **Prueba escrita**. Que la cota no se puede mejorar.

> **Qué no dice.** El visitante puede ser mayor que x. Así que esto no hace bajar a nadie.

**Original:** *A sharp affine bound for Collatz visitors from the progression 3 mod 24*, 2026-12-11, [10.5281/zenodo.25075358](https://doi.org/10.5281/zenodo.25075358) · [copia en este repositorio](../../zenodo/codex_20261210/coste/sharp-visitors.pdf)

**Para seguir:** [🦙 Vicuñas](../fichas/vicunas.md)

## Cuántas etiquetas distintas hay

*Start 2^k consecutive integers from 0, take k steps and label each by endpoint and odd count. How many labels? 1, 2, 4, 7, 12, 21, 38, 69, …*

Suelta los números 0, 1, …, 2^k − 1 y deja que den k pasos. A cada uno ponle una etiqueta: dónde acabó y cuántos impares pisó. ¿Cuántas etiquetas distintas salen? Empieza 1, 2, 4, 7, 12, 21, 38, 69, y el paper da la regla para pasar de un nivel al siguiente.

```text
Tres pasos de T desde 0, 1, …, 7. De cada uno se apunta (dónde acaba, cuántos impares pisó):
0:(0, 0)  1:(2, 2)  2:(1, 1)  3:(4, 2)  4:(2, 1)  5:(2, 1)  6:(8, 2)  7:(26, 3)
El 4 y el 5 repiten etiqueta, así que hay 7 distintas y no 8.
Distintas con k = 0, 1, …, 10 pasos y 2^k salidas: 1, 2, 4, 7, 12, 21, 38, 69, 127, 235, 438.
```

**Cómo se sabe**

- ✍️ **Prueba escrita**. La regla de recurrencia y las cotas.
- 🔢 **Conteo exacto**. Los términos de k = 0 a 20.

> **Qué no dice.** Dos números con la misma etiqueta comparten el futuro. Eso no dice cuál es.

**Original:** *Counting labelled Collatz images in an initial dyadic block*, 2026-12-11, [10.5281/zenodo.25075500](https://doi.org/10.5281/zenodo.25075500) · [copia en este repositorio](../../zenodo/codex_20261210/oeis/bloque-inicial.pdf)

**Para seguir:** [🐄 Vacas](../fichas/vacas.md) · [🐇 Conejas](../fichas/conejas.md)

## La mejor ventana

*The same count, but the window may start anywhere. Moving it helps very little: at k = 20 the maximum exceeds the aligned count by 12.*

La misma cuenta, pero ahora puedes elegir dónde empieza la ventana de 2^k números. Moverla ayuda muy poco. Con k = 20 el máximo es 246924 y la ventana que empieza en 0 ya daba 246912.

```text
Ocho números seguidos y tres pasos. Etiquetas distintas según dónde empiece la ventana:
0–7: 7  1–8: 7  2–9: 7  3–10: 7  4–11: 7  5–12: 8  6–13: 7  7–14: 7
La ventana 5–12 separa al 4 del 5 y consigue las 8.
El máximo con k = 0, 1, …, 8: 1, 2, 4, 8, 13, 23, 40, 71, 130.
```

**Cómo se sabe**

- ✍️ **Prueba escrita**. La fórmula del máximo para todo k.
- 🔢 **Conteo exacto**. La tabla de k = 0 a 20.

> **Qué no dice.** La ganancia pequeña está medida hasta k = 20. No es una ley para todo k.

**Original:** *The largest labelled Collatz image of a translated dyadic interval*, 2026-12-11, [10.5281/zenodo.25075511](https://doi.org/10.5281/zenodo.25075511) · [copia en este repositorio](../../zenodo/codex_20261210/oeis/maximo-traslaciones.pdf)

**Para seguir:** [🐄 Vacas](../fichas/vacas.md)

## Basta con encontrar a uno menor

*Collatz is equivalent to every N ≥ 2 merging with a smaller integer. A finite Lean-checked table settles 583009 of 589824 residue classes.*

El centro del laboratorio. Collatz equivale a que cada número mayor que 1 se encuentre con uno menor, aunque sea a otra hora. Una tabla finita lo consigue para 583009 de 589824 familias.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. La equivalencia y la tabla.
- ✍️ **Prueba escrita**. Ninguna tabla de ese tipo cubre todas las familias (es el muro 1).

> **Qué no dice.** Las familias que faltan son infinitas por dentro. Cerrar el 98,84 % de las familias no es cerrar el 98,84 % del problema.

**Original:** *Merging with smaller numbers in the Collatz problem: a Lean-verified residue-class certificate and an obstruction from the negative cycles*, 2026-12-13, [10.5281/zenodo.25173189](https://doi.org/10.5281/zenodo.25173189) · [copia en este repositorio](../../zenodo/raton/said-duran-2026-merging-smaller-collatz.pdf)

**Para seguir:** [🐭 Ratón](../fichas/raton.md) · [🦎 Camaleonas](../fichas/camaleonas.md) · [🧜 Tritonas](../fichas/tritonas.md)

## Cuatro pasos antes

*Before n and n+1 merge, a smaller integer has already visited the path of n: at least 4 steps earlier, or 41 if the visitor may take more than three steps. Height conditions apply.*

Cuando n y n+1 van a juntarse, alguien más pequeño suele haber pasado antes por el camino de n. El paper da el plazo justo, con dos condiciones: que n no baje antes y que nadie suba de 17n/2. Si el visitante da a lo sumo 3 pasos, llega al menos 4 pasos antes del encuentro. Si puede dar más, al menos 41 antes.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. Los dos plazos y las cotas.
- ✍️ **Prueba escrita**. Que la cota del tamaño del visitante es la mejor posible.

> **Qué no dice.** Necesita que n y n+1 se junten y que se cumplan las dos condiciones de altura.

**Original:** *A four-step threshold for visits from smaller integers before balanced Collatz coalescence*, 2026-12-15, [10.5281/zenodo.25220569](https://doi.org/10.5281/zenodo.25220569) · [copia en este repositorio](../../zenodo/gatas_raton/said-duran-2026-four-steps.pdf)

**Para seguir:** [🐈 Gatas](../fichas/gatas.md) · [🐭 Ratón](../fichas/raton.md)

## ¿Qué altura hay que subir?

*How high must a path climb to connect an integer to a smaller one? In a graph of four reductions, a fraction 0.535… of terminals needs less than twice its size.*

Para conectar un número con otro menor a veces hay que pasar por números más grandes. ¿Hasta dónde? El paper estudia una red con cuatro reglas y calcula la proporción: algo más de la mitad de los casos difíciles se resuelve sin llegar al doble.

**Cómo se sabe**

- ✍️ **Prueba escrita**. Los límites y las cotas.
- ✅ **Demostrado en Lean**. Las reglas locales.
- 🔢 **Conteo exacto**. La comparación con la red completa hasta 4800000.

> **Qué no dice.** Mide una red concreta de cuatro reglas. Algunos números podrían no conectar nunca dentro de ella.

**Original:** *Two rotations and the first connection to a smaller integer in a Collatz graph*, 2026-12-17, [10.5281/zenodo.25330581](https://doi.org/10.5281/zenodo.25330581) · [copia en este repositorio](../../zenodo/zorro/said-duran-2026-two-rotations.pdf)

**Para seguir:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## Dieciséis pasos o ningún plazo

*On every class modulo 589824 either 16 steps are enough for every member, or no deadline is. The second case is exactly 6815 classes.*

Ponle a cada familia un reloj: cuántos pasos hacen falta para que todos sus miembros encuentren a uno menor. Sólo hay dos casos. O bastan 16 pasos, o no hay plazo que sirva para todos. El segundo caso son 6815 familias, y 15 de ellas se cierran con un plazo distinto para cada miembro.

**Cómo se sabe**

- ✍️ **Prueba escrita**. La clasificación en dos casos.
- ✅ **Demostrado en Lean**. Las cuentas finitas y las 15 familias.
- 🔢 **Conteo exacto**. Los conteos finos dentro de los 6800 padres.

> **Qué no dice.** No cierra ningún padre. Que no haya un plazo común no impide que cada miembro tenga el suyo.

**Original:** *A sharp dichotomy for Collatz meeting times modulo 589824*, 2026-12-21, [10.5281/zenodo.25471307](https://doi.org/10.5281/zenodo.25471307) · [copia en este repositorio](../../zenodo/fase4_20261221/CodexBPaperF4.pdf)

**Para seguir:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md) · [🐭 Ratón](../fichas/raton.md) · [🧱 Los ocho muros](muros.md)

## Llegar a tiempo y con la cuenta exacta

*Given any residue class and any target prime to three, when can some member reach it in exactly d steps with exactly w odd ones? The sharp thresholds are found.*

Otro elige una familia y un destino. Tú debes encontrar un miembro de esa familia que llegue al destino en exactamente d pasos y con exactamente w impares. ¿Con qué d se puede siempre? Para el módulo 589824 hacen falta 774840994 pasos si w = 17, y sólo 238977 si w = 18.

```text
El caso más pequeño: salir de un número par o de uno impar, a elección de otro, y llegar a y con
  2 pasos impares.
Con 7 pasos exactos siempre se puede (revisado para todo y < 400 no divisible por 3). Con 6 ya
  falla y = 4.
La fórmula del paper da ese 7:  1 + 2 · 3^1.
Para el módulo 589824 = 2^16 · 3^2 da  16 + 2 · 3^18 = 774840994.
```

**Cómo se sabe**

- ✅ **Demostrado en Lean**. Los plazos justos y la reducción a comprobaciones finitas.

> **Qué no dice.** Tú eliges quién sale dentro de la familia. No dice nada de un número ya elegido.

**Original:** *Sharp deadlines for Collatz preimages with prescribed odd counts*, 2026-12-21, [10.5281/zenodo.25499827](https://doi.org/10.5281/zenodo.25499827) · [copia en este repositorio](../../zenodo/cosecha_20261221/plazos/said-duran-2026-deadlines.pdf)

**Para seguir:** [🪿 Garzas](../fichas/garzas.md) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## La hora de la primera cita

*What fraction of integers first meets a smaller orbit exactly at step j? The paper gives its order for every large j.*

¿Qué parte de los números se encuentra por primera vez con uno menor justo en el paso j? El paper da el tamaño exacto de esa proporción cuando j es grande, salvo una constante. Es del mismo orden que la de todos los que aún esperan.

```text
15: 15 → 23 → 35 → 53 → 80 → 40 → 20 → 10
El 13 pasa por el 20 en su primer paso. Así que 15 se cita con alguien menor en el paso 6, y
  baja en el 7.
Entre 16384 y 32767, cuántos números tienen su primera cita en el paso j:
0: 7675  1: 4487  2: 2114  3: 0  4: 563  5: 525  6: 137  7: 184  8: 193  9: 80  10: 63  11: 48
  12: 31  más tarde: 284
```

**Cómo se sabe**

- ✍️ **Prueba escrita**. La estimación por arriba y por abajo.
- ✅ **Demostrado en Lean**. La comparación entre dos palabras de paridad.
- 🔢 **Conteo exacto**. Las comprobaciones finitas.

> **Qué no dice.** Cuenta proporciones. No dice que cada número tenga su cita.

**Original:** *The first meeting with a smaller Collatz orbit at each sufficiently large time*, 2026-12-21, [10.5281/zenodo.25501036](https://doi.org/10.5281/zenodo.25501036) · [copia en este repositorio](../../zenodo/cosecha_20261221/encuentros/said-duran-2026-meetings.pdf)

**Para seguir:** [🐭 Ratón](../fichas/raton.md) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## Cuánto se puede haber crecido

*Walk backwards: how much can the path have grown? The share of roots with gain above K behaves like c/K², with 0.3524 < c < 0.5404.*

Mira un número y camina hacia atrás. ¿Cuánto pudo multiplicarse para llegar hasta ahí? Las ganancias grandes son raras, y el paper mide cómo de raras: la parte que supera a K se parece a c/K², con c entre 0,3524 y 0,5404.

```text
Hacia atrás desde 8:  8 ← 5 ← 3. Son dos pasos impares, con ganancia 3^2/2^2 = 9/4.
Con dos pasos, la ganancia máxima según el resto de y módulo 9:
0: 1  1: 1  2: 3/2  3: 1  4: 1  5: 3/2  6: 1  7: 1  8: 9/4
Con diez pasos, qué parte de los restos módulo 3^10 supera a K, y K² por esa parte:
  K = 2:  0,15043   ×4   = 0,602
  K = 3:  0,05350   ×9   = 0,481
  K = 4:  0,02423   ×16  = 0,388
  K = 6:  0,00945   ×36  = 0,340
Con caminos sin límite de pasos, el paper prueba que esa última columna tiende a una constante
  entre 0,3524 y 0,5404.
```

**Cómo se sabe**

- ✍️ **Prueba escrita**. La existencia de la constante.
- 🔢 **Conteo exacto**. Las dos cotas, con enteros.
- ✅ **Demostrado en Lean**. Algunos pasos algebraicos.

> **Qué no dice.** La proporción se toma sobre los enteros 3-ádicos. Pasarla a los enteros corrientes pide otro argumento.

**Original:** *The tail constant for maximum gain in the inverse Collatz tree*, 2026-12-21, [10.5281/zenodo.25500472](https://doi.org/10.5281/zenodo.25500472) · [copia en este repositorio](../../zenodo/cosecha_20261221/ganancia/said-duran-2026-gain.pdf)

**Para seguir:** [🪿 Garzas](../fichas/garzas.md) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## Un vecino en la mitad del camino

*Near x/2, x/4, x/8, … there are blocks of integers that end where x ends, one step earlier per halving and with the same odd count, for all x outside a sparse set.*

Dado un número x, cerca de x/2, de x/4, de x/8… hay grupos de números que acaban en el mismo sitio que x, con un paso menos por cada mitad y los mismos impares. Vale para casi todos los x.

```text
15: 15 → 23 → 35 → 53 → 80 → 40 → 20   (6 pasos, 4 impares)
 7: 7 → 11 → 17 → 26 → 13 → 20        (5 pasos, 4 impares)
El 7 está junto a la mitad de 15. Llega al mismo sitio un paso antes y con los mismos impares.
No siempre sirve cualquier vecino: 8, 10 y 12 llegan a 1 en 3, 5 y 7 pasos, y 11 en 10. Nunca
  coinciden con él en hora.
```

**Cómo se sabe**

- ✍️ **Prueba escrita**. Los dos teoremas.
- ✅ **Demostrado en Lean**. La tabla de 2187 filas y la cota de las excepciones.

> **Qué no dice.** Deja un conjunto pequeño de excepciones. Y «cerca» no puede ser una distancia fija: el paper prueba que ninguna sirve siempre.

**Original:** *Synchronized Collatz blocks near dyadic fractions of a prescribed start*, 2026-12-21, [10.5281/zenodo.25501296](https://doi.org/10.5281/zenodo.25501296) · [copia en este repositorio](../../zenodo/cosecha_20261221/bloques/said-duran-2026-blocks.pdf)

**Para seguir:** [🦡 Tejonas](../fichas/tejonas.md) · [🦙 Alpacas](../fichas/alpacas.md)

## ¿A qué hora se llega?

*Among the starts that meet a given orbit, the difference of clocks is uniformly distributed modulo any fixed number.*

Entre los números que llegan a 1, mira la hora de llegada con un reloj de 6 marcas que cuenta los pasos y descuenta dos por cada impar. Las seis marcas salen igual de repartidas, y lo mismo pasa con cualquier número de marcas.

```text
Para cada número hasta N se cuenta d − 2w módulo 6, con d pasos de T y w impares hasta llegar a
  1.
    N       0      1      2      3      4      5
   256     36     34     44     48     54     40
  4096    635    669    721    746    697    628
 65536  10748  10954  10762  10973  11035  11064
Las seis columnas se van igualando. El paper prueba que en el límite son iguales.
```

**Cómo se sabe**

- ✍️ **Prueba escrita**. El teorema.
- 🔗 **Condicional**. Usa la ley de encuentro de Banthia como dato externo.
- 🔢 **Conteo exacto**. La tabla hasta 65536.

> **Qué no dice.** Reparte a los que ya llegaron. No dice cuántos llegan.

**Original:** *Relative clock residues within Collatz meeting classes*, 2026-12-21, [10.5281/zenodo.25501594](https://doi.org/10.5281/zenodo.25501594) · [copia en este repositorio](../../zenodo/cosecha_20261221/relojes/said-duran-2026-clocks.pdf)

**Para seguir:** [🐧 Pingüinas](../fichas/pinguinas.md) · [🦩 Flamencas](../fichas/flamencas.md)

## Donde se detienen los métodos

*Eight walls, each with a numerical witness. They have their own pavilion.*

Ocho muros, cada uno con un número que lo enseña. Tienen su propio pabellón.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. Los seis muros nuevos, salvo donde el paper dice otra cosa.
- ✍️ **Prueba escrita**. Los dos muros anteriores.

> **Qué no dice.** Un muro detiene un método. No prueba que el problema sea imposible.

**Original:** *Where the methods stop: eight walls of a Collatz laboratory, each with a witness*, 2026-12-22, [10.5281/zenodo.25530793](https://doi.org/10.5281/zenodo.25530793) · [copia en este repositorio](../../zenodo/fase5_20261222/muros/said-duran-2026-walls.pdf)

**Para seguir:** [🦎 Camaleonas](../fichas/camaleonas.md) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md) · [🧱 Los ocho muros](muros.md)

## La casa de los tres pisos

*Identity equality in three floors: numbers, V's and a map. It has its own pavilion.*

La igualdad identitaria contada en tres alturas: números, uves y un mapa. También tiene su pabellón.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. Los teoremas de los tres pisos.
- 🔢 **Conteo exacto**. El censo de los 6800 primeros miembros.

> **Qué no dice.** Cada piso dice la conjetura de otra manera. Ninguno la demuestra.

**Original:** *Three floors of Collatz identity: numbers, V's and a map*, 2026-12-22, [10.5281/zenodo.25530845](https://doi.org/10.5281/zenodo.25530845) · [copia en este repositorio](../../zenodo/fase5_20261222/pisos/said-duran-2026-three-floors.pdf)

**Para seguir:** [🐭 Ratón](../fichas/raton.md) · [🪶 Avocetas](../fichas/avocetas.md) · [🏠 La casa de los tres pisos](pisos.md)

## The Same Integer

*The Christmas notebook. It retraces fifteen lines of work and proves that seven kinds of certificate would all end up pointing at the same least counterexample.*

El cuaderno de Navidad. Recorre quince líneas de trabajo, de julio a la Nochebuena, y prueba algo que las une: si hubiera un contraejemplo, siete maneras distintas de buscarlo acabarían señalando el mismo entero, el menor.

**Cómo se sabe**

- ✅ **Demostrado en Lean**. La comparación de las siete pruebas y el árbol de reglas.
- ✍️ **Prueba escrita**. Partes del relato, que las distingue.

> **Qué no dice.** No dice que ese entero exista ni que no exista.

**Original:** *The Same Integer. Infinite families and finite certificates in the 3x+1 problem*, 2026-12-25, [10.5281/zenodo.25618137](https://doi.org/10.5281/zenodo.25618137) · [copia en este repositorio](../../zenodo/navidad_20261225/The_same_integer.pdf)

**Para seguir:** [🪶 Avocetas](../fichas/avocetas.md) · [🐇 Conejas](../fichas/conejas.md) · [🐭 Ratón](../fichas/raton.md) · [📅 El calendario](historia.md)

---

[Índice](../README.md#los-pabellones) · [🔢 Las ocho secuencias](secuencias.md) →
