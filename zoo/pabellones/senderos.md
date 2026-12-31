<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🥾 Los senderos

[English](../en/pavilions/trails.md)

*The trails. Ten side roads: what was sought, what was seen and where we turned back.*

**Diez caminos laterales: qué se buscaba, qué se vio y dónde se dio la vuelta.**

No todo cabe en el camino principal. Estos paseos se probaron, dejaron algo y se cerraron. Casi todos caben en una tarde.

Sirven para no repetirlos a ciegas. Si vuelves a entrar en uno, empieza donde se paró.

Para repetir los ejemplos de esta página:

```text
python3 zoo/vitrinas.py senderos
```

## El coral

*29 y 30 jul.*

**¿Se ve algo si se dibujan los caminos?**

Fue lo primero que hubo: dibujar cada camino como una rama que gira un poco a un lado al dividir y a otro al multiplicar. Es el coral de Harriss. Sus ramas parecían preferir unas direcciones.

```text
Cada división gira 16 grados a un lado y cada multiplicación, 8 al otro. Con el camino entero
  hasta 1:
n     impares   divisiones    rumbo
7           5           11     136°
12          2            7      96°
13          2            7      96°
27         41           70      72°
El 12 y el 13 llevan las mismas cuentas, así que sus ramas acaban mirando al mismo lado, aunque
  giren en otro orden.
```

**Cómo acabó.** La dirección final depende sólo de cuántas veces se multiplica y cuántas se divide. Es bonito, pero no trae nada que no esté en esas dos cuentas. Dos ramas distintas chocan por primera vez en la profundidad 31 del árbol.

> **Hasta dónde llega.** Un dibujo sugiere preguntas. No contesta ninguna.

✍️ **Prueba escrita**. La dirección, a partir de las dos cuentas. 🔢 **Conteo exacto**. El primer choque, con enteros.

Fuente: [`coralprimos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/coralprimos.py)

## El espejo

*29 jul. a 9 ago.*

**¿Tiene Collatz una simetría escondida?**

Se probó a reflejar los números: cambiar *n* por 2^k − *n*. En los pares, el reflejo de un paso es el paso del reflejo. Si pasara siempre, cada camino traería otro gratis.

```text
El espejo de n en 128 es 128 − n. Con C:
28 → 14     su espejo, 100 → 50     14 + 50 = 64, la mitad de 128
27 → 82     su espejo, 101 → 304    82 + 304 = 386, que es 3·128 + 2
En los pares, el reflejo sigue siendo un reflejo. En los impares sobra un 2, y el espejo se
  rompe.
Comprobado con todos los números menores que 4096.
```

**Cómo acabó.** En los impares sobra un 2 y la simetría se pierde al primer impar. El espejo de los signos, 3*n* − 1 frente a 3*n* + 1, sí dio un teorema: tienen las mismas cuentas de vecinos.

> **Hasta dónde llega.** Un reflejo que se rompe en un paso no sirve para un camino entero.

✍️ **Prueba escrita**. Las dos igualdades, en una línea cada una. ❌ **Refutado**. Que el reflejo llegue más allá de un paso.

[🦅 Águilas](../fichas/aguilas.md) · Fuente: [`mallaresiduos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/mallaresiduos.py), [`espejoak.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/espejoak.py)

## Una red neuronal

*30 jul.*

**¿Puede una máquina aprender el siguiente paso?**

Se escribió a mano una red pequeña y se le dieron 40000 ejemplos. Tenía que adivinar si el siguiente número sería par o impar mirando los anteriores.

```text
¿Será par o impar el número después de 8 pasos? La mejor apuesta posible, si sólo se ven las
  últimas cifras binarias de n:
cifras vistas    aciertos
1                    50 %
4                    50 %
7                    50 %
8                    50 %
9                   100 %
Con 8 cifras se acierta lo mismo que con una moneda. Con 9 se acierta siempre. No hay término
  medio.
```

**Cómo acabó.** No pasó del 50,5 %, como lanzar una moneda. Era lo que predecía Terras: con *k* cifras binarias se saben los primeros *k* pasos, y del siguiente no se sabe nada.

> **Hasta dónde llega.** Que no se pueda predecir así no quiere decir que haya azar. Cada camino está fijado desde el principio.

📏 **Medido**. La red, entre 49,3 % y 50,5 %. ✍️ **Prueba escrita**. El corte en seco entre saberlo todo y no saber nada.

Fuente: [`redhilos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/redhilos.py)

## ¿Hay otra vuelta?

*30 jul. a 12 oct.*

**¿Puede un número volver a sí mismo sin pasar por el 1?**

Un ciclo se puede buscar con una división, sin caminar. También se rehicieron desde cero las cotas de otros autores. Con la comprobación de Barina hasta 2^71, un ciclo nuevo tendría al menos 114208327604 pasos de T.

```text
Si n vuelve a sí mismo en k pasos, n sale de una división exacta, y hay a lo sumo un candidato
  por cada resto módulo 2^k.
Se prueban todos los restos hasta k = 14. Éstos son todos los que vuelven, positivos, negativos
  y el 0:
vuelta del 1:    1, 2
vuelta del 0:    0
vuelta del −1:   −1
vuelta del −5:   −5, −7, −10
vuelta del −17:  −17, −25, −34, −37, −41, −55, −61, −68, −82, −91, −136
Entre los positivos sólo sale la vuelta del 1.
```

**Cómo acabó.** Las Ocelotas dieron un camino propio: si el pronóstico acierta para todos los caminos con hasta *R* rachas de impares, todo ciclo tiene más de *R* rachas. Bajo sus hipótesis llega a 81. Hercher ya había llegado a 91 por otro camino, así que sirve para ver que el método es coherente.

> **Hasta dónde llega.** No descarta que haya otro ciclo. Dice que sería larguísimo.

✅ **Demostrado en Lean**. Más de *R* rachas, si el pronóstico acierta hasta *R*. 🔗 **Condicional**. Los casos 24, 42, 46 y 81 usan una cota ajena. El 42 y el 46, además, un censo propio, y el 81, una comprobación de Rozier y Terracol. 🔢 **Conteo exacto**. La longitud mínima, a partir de la comprobación de Barina.

[🐆 Ocelotas](../fichas/ocelotas.md) · Fuente: [`pinzaciclos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/pinzaciclos.py), [`verificar_ciclos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/verificar_ciclos.py), [`CICLOS_CALIBRACION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/cst20260930/CICLOS_CALIBRACION.md), [`OcelotasCiclos.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/cst20260930/OcelotasCiclos.lean)

## Los antepasados

*30 sep.*

**¿Tiene cada número suficientes antepasados?**

Wirsching propuso en 2003 una cadena de condiciones que, si se cumplieran, darían a cada número una parte fija de antepasados entre todos los números. Se leyó su programa y se calculó la primera condición, nivel a nivel.

```text
Caminos que llegan a un número con tantos impares. ¿Cuántos pasos pares de T llevan, como poco?
impares          1   2   3   4   5   6   7   8   9
hasta el 1       1   2   3   4   5   6   7   8   9
hasta el 5       0   3   3   3   4   6   7   8   9
hasta el 34      1   4   5   7   7   8   8  10  11
Para llegar al 34 con entre 2 y 9 impares, los pasos pares son siempre más que los impares. La
  idea pedía que a veces bastara con los mismos.
```

**Cómo acabó.** La condición, tal como está escrita, falla en todos los niveles calculados. El 34 es un ejemplo: ningún camino llega a él con *ℓ* impares y *ℓ* pares, para *ℓ* entre 2 y 16. Los restos que fallan pasan del 37 % al 6,8 %, pero cada vez son más. Se cerró el sendero en dos sesiones.

> **Hasta dónde llega.** No refuta la conjetura de Wirsching. Para eso haría falta un mismo caso que fallara en infinitos niveles.

🔢 **Conteo exacto**. Todos los restos, en los niveles 2 a 16. 🚪 **Abierto**. Si hay uno que falle siempre.

Fuente: [`LEEME.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/wirsching20260930/LEEME.md), [`predecesores_34.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/wirsching20260930/predecesores_34.py)

## Los números de Mahler

*7 oct.*

**¿Hay un problema hermano del que copiar?**

En 1968, Mahler preguntó si existe un número real cuyas partes decimales se queden siempre por debajo de 1/2 al multiplicarlo una y otra vez por 3/2. Su parte entera andaría por una máquina muy parecida a la de Collatz, esquivando siempre un resto.

```text
La máquina: multiplicar por 3/2 y redondear hacia arriba. Se pierde al pisar un número que deja
  resto 3 al dividir por 4.
El 13: 13 → 20 → 30 → 45 → 68 → 102 → 153 → 230 → 345 → … → 67251. Pierde en el paso 21.
Los que más aguantan de los primeros 131071:
empieza en    pasos
37421            43
51877            47
59341            49
88528            56
```

**Cómo acabó.** Se leyeron los originales. Lo mejor que se conoce allí usa que la parte decimal vive encerrada en un pasillo estrecho, y un fugitivo de Collatz no vive en ninguno. Parte de lo que se iba a proponer ya lo había escrito Mahler, y así se anotó.

> **Hasta dónde llega.** Es un parecido, no una equivalencia. Y esquivar el resto es necesario, no suficiente. La pregunta de Mahler sigue abierta.

✍️ **Prueba escrita**. Las igualdades del diccionario entre los dos problemas. 🚪 **Abierto**. Las dos preguntas.

[🦌 Corzas](../fichas/corzas.md) · [🐦 Perdices](../fichas/perdices.md) · Fuente: [`LEEME.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/mahler20261007/LEEME.md)

## La ruta de Judas

*16 a 19 oct.*

**¿Puede un programa demostrar solo que una máquina se para?**

Omar le puso el nombre «por la traición entre IA»: en este sendero, una inteligencia artificial discrepaba de la otra. Se tomó un trozo de Collatz, los caminos hechos con las piezas 1 y 110, y se tradujo a reglas de cambiar letras. Hay programas que demuestran que esas reglas se acaban.

```text
La máquina: si z es par, 3z/2. Si z deja resto 7 al dividir por 8, (9z + 1)/8. En los demás
  casos, se para.
El 7: 7 → 8 → 12 → 18 → 27, y se para, porque 27 deja resto 3.
Los que más tardan en pararse de los primeros 131071:
empieza en    pasos
218              11
1148             19
16327            22
39872            27
Todos se paran. La pregunta es si se paran siempre.
```

**Cómo acabó.** Cada pieza por separado se demuestra en segundos. Con las dos mezcladas, los programas se quedaron sin tiempo o sin respuesta, incluso en la versión más estrecha. Que se paren siempre sería consecuencia de una conjetura de Yolcu, Aaronson y Heule que sigue abierta.

> **Hasta dónde llega.** Que un programa no encuentre prueba con un tiempo y unas formas dadas no significa que no la haya.

✅ **Demostrado en Lean**. Quedarse para siempre en esos caminos equivale a que la máquina del ejemplo no se pare. 📏 **Medido**. Lo que probaron los programas, con sus topes. 🚪 **Abierto**. Si la máquina se para siempre.

[🐦 Perdices](../fichas/perdices.md) · Fuente: [`RutaDeJudasIscariote.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/RutaDeJudasIscariote.md), [`J2_MECANISMOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/judas20261016/J2_MECANISMOS.md), [`INFORME_YAH.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/judas20261016/escalera/yah/INFORME_YAH.md)

## Leer a otros

*16 oct.*

**¿Hay una idea en pruebas de otros campos?**

OpenAI había publicado un catálogo con 719 manuscritos de matemáticas, en 372 familias. Se miraron todos los títulos y se leyeron partes técnicas de 11 familias, buscando mecanismos y no resultados.

**Cómo acabó.** La búsqueda no encontró a Collatz en ninguno. Quedaron dos ideas para probar y ningún lema. De paso salió un filtro para aceptar un camino nuevo: decir qué probaría, cómo evita los muros conocidos y qué falta.

> **Hasta dónde llega.** No se revisó si esos manuscritos son correctos.

🧭 **Método**. Una lectura, sin resultado propio.

Fuente: [`EXPLORACION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/exploracionmath20261016/EXPLORACION.md)

## Collatz sin llevadas

*22 nov.*

**¿Qué parte de Collatz es la difícil?**

En noviembre se leyó una nota sobre la prueba de Riemann anunciada ese mes, buscando maneras de mirar. De ahí salió un juguete: el mismo juego, sumando en binario sin llevar nada. Lo habían estudiado Hicks, Mullen, Yucas y Zavislak en 2008.

```text
En binario, 3n + 1 es sumar n, su doble y 1. Si al sumar no se lleva nada (1 + 1 = 0), sale otra
  regla.
El 27 sin llevadas: 27 → 44 → 22 → 11 → 28 → 14 → 7 → 8 → 4 → 2 → 1
Llega en 10 pasos y no pasa de 44. Con llevadas tarda 111 pasos y sube a 9232.
Sin llevadas llegan a 1 los 4095 primeros, y está demostrado que llegan todos.
Con 7n + 1 sin llevadas ya no: 5 → 26 → 13 → 34 → 17 → 118 → 59 → 160 → 80 → 40 → 20 → 10 → 5
```

**Cómo acabó.** En el juguete todos llegan a 1, y el laboratorio lo demostró en Lean. La prueba usa dos cosas. Una vale también en el Collatz de verdad. La otra es que sin llevadas nada crece, y ésa no vale. Toda la dificultad está en las llevadas.

> **Hasta dónde llega.** Señala dónde está la dificultad. No dice cómo quitarla. De la nota sobre Riemann no se adoptó ningún resultado.

✅ **Demostrado en Lean**. El juguete llega a 1 en a lo sumo *d*² + 2*d* pasos, donde *d* + 1 son sus cifras binarias.

Fuente: [`EXPLORACION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/exploracionriemann20261122/EXPLORACION.md), [`JugueteF2x.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/exploracionriemann20261122/JugueteF2x.lean), [`juguete_f2x.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/exploracionriemann20261122/juguete_f2x.py)

## ¿Cuántos destinos quedan?

*10 dic.*

**Si salen muchos números seguidos, ¿a cuántos sitios llegan?**

Los caminos se van juntando, así que cada vez quedan menos finales distintos. La pregunta es cuántos, como mucho, empieces donde empieces.

```text
Se toman 65536 números seguidos y se dan 16 pasos. ¿Cuántos finales distintos quedan, contando
  también los impares gastados?
desde            finales distintos
0                            19275
1000000                      19279
123456789                    19280
1000000000000                19277
Da igual dónde se empiece: el laboratorio probó que nunca pasan de 19283.
```

**Cómo acabó.** Para 65536 números seguidos y 16 pasos, la respuesta exacta es 19283. Y hay una cota para cualquier cantidad *m* de números seguidos: tras 24·*k* pasos, con *k* = log₂ *m* redondeado hacia arriba, quedan como mucho 12·*m*^(97/100). García y Tal, Leen y Weaver tenían resultados anteriores de este tipo.

> **Hasta dónde llega.** Que queden pocos finales no dice que uno de ellos sea el 1.

✍️ **Prueba escrita**. La cota para cualquier cantidad. 🔢 **Conteo exacto**. El máximo de 19283, que vale en cualquier sitio de la recta.

[🐦 Perdices](../fichas/perdices.md) · Fuente: [`COMPRESION_POR_ESCALAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/exploracionriemann20261122/COMPRESION_POR_ESCALAS.md)

---

← [🧰 La caja de herramientas](herramientas.md) · [Índice](../README.md#los-pabellones) · [🗄️ El archivo](archivo.md) →
