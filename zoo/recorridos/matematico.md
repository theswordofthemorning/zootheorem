<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 📐 Recorrido: el matemático

[English](../en/tours/mathematician.md)

*Para quien quiere los enunciados y sus pruebas.*

Un camino con orden lógico, en cuatro etapas. Cada parada dice en pocas palabras qué aporta. El enunciado exacto, la fuente en Lean y los límites están en la ficha.

Las pruebas en Lean esperan revisión humana independiente.

## Etapa 1 · De una pareja de vecinos a un teorema

### 1. 🦁 Leonas

Toda pareja viva se escribe {v, 3^k·v + c}. El estado (k, c) se mueve con seis reglas, según su valor y la paridad de v. La única fusión de clase está en (1, 1) con v impar. El resto de esta etapa habla de ese estado.

[Ver la ficha](../fichas/leonas.md) · ✅ Demostrado en Lean · 🔢 Conteo exacto

### 2. 🦒 Jirafas

Separa la coincidencia de dos números del encuentro de toda su clase módulo 2^t. La señal es tener el mismo número de pasos impares.

[Ver la ficha](../fichas/jirafas.md) · ✍️ Prueba escrita · ✅ Demostrado en Lean

### 3. 🦡 Mangostas

La ley exacta de cuánto dura una racha de pasos compartidos. Se lee en v₂(c) y en v₂(3^k − 1).

[Ver la ficha](../fichas/mangostas.md) · ✍️ Prueba escrita · ✅ Demostrado en Lean

### 4. 🦌 Gacelas

La función k − 1 se conserva en promedio. La probabilidad de seguir fuera a los t pasos es al menos 1/(t+1), y hay una ventana explícita de regreso.

[Ver la ficha](../fichas/gacelas.md) · ✅ Demostrado en Lean

### 5. 🦎 Lagartijas

Junta muchas excursiones. No haber fusionado y haber tenido pocas oportunidades a la vez tiene probabilidad pequeña, con una cota escrita.

[Ver la ficha](../fichas/lagartijas.md) · ✅ Demostrado en Lean

### 6. 🐾 Martas

Con bits justos, la probabilidad de no haber fusionado tiende a 0. Dicho de otro modo, φ = 1.

[Ver la ficha](../fichas/martas.md) · ✅ Demostrado en Lean

<details><summary>¿Es rápida esa convergencia?</summary>

La prueba garantiza algo útil sólo para alturas enormes. En los conteos, a los 36 pasos todavía queda sin juntarse el 55,6 %.

</details>

### 7. 🦡 Tejonas

El paso del azar a los enteros: los estados de las parejas (n, n+1) módulo 2^t se reparten exactamente como los de las 2^t palabras de t bits.

[Ver la ficha](../fichas/tejonas.md) · ✅ Demostrado en Lean

### 8. 🐺 Hienas

El resultado en el lenguaje de Gao: mapa clásico, mismo paso, igual número de divisiones y sin haber pasado por 1.

[Ver la ficha](../fichas/hienas.md) · ✅ Demostrado en Lean

### 9. 🦙 Alpacas

La conjetura de Garner de 1985: hay filas de números seguidos, tan largas como se quiera, con la misma altura.

[Ver la ficha](../fichas/alpacas.md) · ✅ Demostrado en Lean · 🔗 Condicional

### 10. 🦅 Cóndoras

Dos conjeturas de Wu de 1992. La segunda está demostrada. La primera equivale a que casi todos los números lleguen a 1, y eso sigue abierto.

[Ver la ficha](../fichas/condoras.md) · ✅ Demostrado en Lean · 🔗 Condicional

## Etapa 2 · ¿Y si un número no bajara nunca?

### 11. 🦌 Corzas

El retrato de un fugitivo. Su órbita no estaría acotada, no se repetiría y subiría en más de 63 de cada 100 pasos. Los fugitivos tienen densidad 0.

[Ver la ficha](../fichas/corzas.md) · ✅ Demostrado en Lean

<details><summary>¿Densidad 0 quiere decir que no hay?</summary>

No. Podría haber infinitos y seguir teniendo densidad 0.

</details>

### 12. 🐭 Chinchillas

El teorema de Korec de 1994, formalizado: casi todo n baja de n^θ para cada θ > log 3/log 4 ≈ 0,79248.

[Ver la ficha](../fichas/chinchillas.md) · ✅ Demostrado en Lean

### 13. 🐆 Ocelotas

¿Baja el número cuando lo dice el pronóstico? Sí, si hubo a lo sumo 83 rachas de pasos impares. Usa dos apoyos externos, y la ficha los nombra.

[Ver la ficha](../fichas/ocelotas.md) · 🔗 Condicional · ✅ Demostrado en Lean

## Etapa 3 · La igualdad identitaria

### 14. 🐭 Ratón

Collatz equivale a que todo n > 1 comparta algún valor de su camino con un menor, con relojes independientes. Una tabla finita módulo 589824 = 9·2^16 da ese menor en 583009 familias.

[Ver la ficha](../fichas/raton.md) · ✅ Demostrado en Lean

### 15. 🦙 Vicuñas

Un ejemplo de menor que pasó antes: 64k+15 y 54k+13 se ven en 81k+20, y el primero todavía no había bajado.

[Ver la ficha](../fichas/vicunas.md) · ✅ Demostrado en Lean · 🔢 Conteo exacto

### 16. 🧜 Tritonas

La misma pregunta de otra manera: Collatz equivale a que n y 3n se encuentren para todo n.

[Ver la ficha](../fichas/tritonas.md) · ✅ Demostrado en Lean

### 17. 🦎 Camaleonas

Cuánto puede un entero positivo imitar a los ciclos de −1, −5 y −17. Bajar en j pasos cuesta más de j/352 cambios de disfraz.

[Ver la ficha](../fichas/camaleonas.md) · ✅ Demostrado en Lean · ✍️ Prueba escrita · ❌ Refutado

### 18. 🦊 El Zorro de 3 Collatz

Los 6800 padres r + 589824t. Probar que el padre 212383 entero es idéntico a su base ya bastaría para demostrar Collatz.

[Ver la ficha](../fichas/zorro.md) · ✅ Demostrado en Lean · ✍️ Prueba escrita · 🚪 Abierto

### 19. 🪶 Avocetas

Fijado un número de reglas de fechas fijas, una cuenta finita decide si bastan para una progresión. Con a lo sumo 16 pasos del origen, en cada padre hay una subfamilia que exige tres y otra que exige cinco.

[Ver la ficha](../fichas/avocetas.md) · ✅ Demostrado en Lean · 🔢 Conteo exacto · 🚪 Abierto

## Etapa 4 · Dónde se paran los métodos

### 20. 🦔 Erizas

Ninguna velocidad geométrica de mezcla sirve a la vez para todas las escalas y todos los tiempos grandes.

[Ver la ficha](../fichas/erizas.md) · ✍️ Prueba escrita · ✅ Demostrado en Lean

### 21. 🦫 Castoras

Un balance exacto no obliga a encoger. Un reparto inventado en ocho restos hace crecer el exceso por 48/25.

[Ver la ficha](../fichas/castoras.md) · ✍️ Prueba escrita · ✅ Demostrado en Lean · ❌ Refutado

### 22. 🐦 Queltehues

Conocer el camino de alturas delata los bits: 10 648 de 10 649 grupos incumplen la independencia que se suponía.

[Ver la ficha](../fichas/queltehues.md) · ❌ Refutado · 📏 Medido

## Salida

Los artículos, uno a uno y en sencillo, están en [la biblioteca](../pabellones/biblioteca.md). Dónde se detuvo cada método, en [los ocho muros](../pabellones/muros.md). La red de 45 pasos y el mapa, en [la casa de los tres pisos](../pabellones/pisos.md).

Para leer sólo uno: [The Same Integer](https://doi.org/10.5281/zenodo.25618137) cuenta toda la historia.

[Índice](../README.md)
