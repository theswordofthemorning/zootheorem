<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# ⏱️ Recorrido: diez minutos

[English](../en/tours/ten-minutes.md)

*Para cualquiera que sepa multiplicar por 3.*

Cinco paradas: una familia, un teorema, una idea, una pared y un error. En cada una hay una pregunta. Piénsala antes de abrir la respuesta.

La regla es siempre la misma, **T**: si el número es par, se divide por 2; si es impar, se multiplica por 3, se suma 1 y se divide por 2.

![Los caminos del 14 y del 15 se encuentran en el 20 en el paso 6](../dibujos/encuentro.svg)

## 1. 🐇 Conejas

El 14 y el 15 salen a caminar. El 15 sube hasta 80 y el 14 no pasa de 26, pero en el paso 6 los dos pisan el 20. Desde ahí hacen el mismo camino.

[Ver la ficha](../fichas/conejas.md) · ✅ Demostrado en Lean · ✍️ Prueba escrita

<details><summary>¿Ya sabemos que el 14 y el 15 llegan a 1?</summary>

Por el encuentro solo, no. Sabemos que les pasará lo mismo: si uno llega, el otro también.

</details>

## 2. 🐺 Hienas

Lo que les pasó al 14 y al 15 les pasa a casi todos los vecinos. Gao lo conjeturó en 1993 y las Hienas lo tienen demostrado en Lean. Falta la revisión humana.

[Ver la ficha](../fichas/hienas.md) · ✅ Demostrado en Lean

<details><summary>Si casi todos los vecinos se juntan, ¿está demostrado Collatz?</summary>

No. «Casi todos» deja sitio para excepciones, y juntarse no es llegar a 1. Además va despacio: entre los primeros 30000 números sólo se ha juntado con su vecino el 43 %.

</details>

## 3. 🐭 Ratón

Omar cambió la pregunta. No hace falta seguir a un número hasta el 1: basta con que **se encuentre con uno más pequeño**, aunque lleguen a distinta hora. Una tabla finita lo consigue para 583009 de 589824 familias.

[Ver la ficha](../fichas/raton.md) · ✅ Demostrado en Lean

<details><summary>¿Por qué basta con uno más pequeño?</summary>

Porque se repite. Ese menor se encuentra con otro menor, y así sucesivamente. Entre enteros positivos no se puede bajar para siempre, así que se acaba en 1.

</details>

## 4. 🦊 El Zorro de 3 Collatz

Con otras 15 familias cerradas quedaron 6800 pendientes, los **padres**. El Zorro salió a cerrar una sola, la del 212383. Sus ocho primeros miembros bajan todos, pero cada uno a su hora.

[Ver la ficha](../fichas/zorro.md) · ✅ Demostrado en Lean · ✍️ Prueba escrita · 🚪 Abierto

<details><summary>¿Cuántos padres se cerraron?</summary>

Ninguno. Haría falta una regla que sirva para los infinitos miembros a la vez. Ésa es la pared.

</details>

## 5. 🦓 Cebras

El zoo guarda también sus errores. Las Cebras tenían una cuenta correcta para una parte de la fórmula y la leyeron como si valiera para toda. La cuenta daba −0,13 por paso y la medición dio +0,02.

[Ver la ficha](../fichas/cebras.md) · ✍️ Prueba escrita · ❌ Refutado

<details><summary>¿Para qué guardar un error?</summary>

Para no repetirlo. En el foso viven siete animales y cada ficha cuenta qué enseñó el suyo.

</details>

## Salida

Eso es el zoo en pequeño. La conjetura de Collatz sigue abierta.

¿Te quedaste con ganas? Sigue con el [recorrido matemático](matematico.md), pasea por las [salas](../README.md#las-salas) o mira [de dónde salió cada idea](../pabellones/ideas.md).

[Índice](../README.md)
