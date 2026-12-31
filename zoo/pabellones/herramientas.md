<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🧰 La caja de herramientas

[English](../en/pavilions/toolbox.md)

*The toolbox. Seven ways of working that are useful outside Collatz, with their programs.*

**Siete maneras de trabajar que sirven fuera de Collatz, con sus programas.**

El laboratorio no resolvió Collatz, pero construyó herramientas. Aquí están las que puedes llevarte a otro problema: qué hace cada una, un ejemplo que se calcula solo y dónde se queda corta.

La lista sale de una nota del 9 de agosto, [maquinaria.txt](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/maquinaria.txt), que cuenta el método sin mencionar el 3n + 1.

Para repetir los ejemplos de esta página:

```text
python3 zoo/vitrinas.py herramientas
```

## Dos viajeros, un solo estado

**Para qué.** Seguir dos caminos a la vez sin guardar los dos números.

Se escribe la pareja como *v* y *q^k·v + c*. En cada paso basta un bit nuevo, la paridad de *v*, para saber los nuevos *k* y *c*. Son seis reglas, y sirven para cualquier regla (*qn + r*)/2 con *q* y *r* impares. Si una pareja de cantidades cambia con reglas parecidas, prueba a escribir una en función de la otra.

```text
La misma cadena sirve para 5n + 1. La pareja 6 y 7, con el atajo (5n + 1)/2 en los impares:
paso      la pareja     v    k       c
0             6 y 7     6    0       1
1            3 y 18     3    1       3
2             8 y 9     8    0       1
3            4 y 23     4    1       3
4            2 y 58     2    2       8
5            1 y 29     1    2       4
6            3 y 73     3    2      -2
En la última fila, 5^2·3 − 2 = 73, que es el otro número de la pareja.
Comprobado con 3n + 1, 5n + 1 y 7n + 1 en 1999 parejas de vecinos y 40 pasos de cada una.
```

> **Hasta dónde llega.** Describe parejas. No dice si un número concreto llega a 1.

✅ **Demostrado en Lean**. Las seis reglas para 3n + 1, y la versión con un coeficiente impar cualquiera. 🔢 **Conteo exacto**. Para otras reglas, comprobado en 53400 casos por mapa.

[🦁 Leonas](../fichas/leonas.md) · [🦅 Águilas](../fichas/aguilas.md) · Fuente: [`cadenaqnr.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cadenaqnr.py), [`maquinaria.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/maquinaria.txt)

## Una cota aunque la media no baje

**Para qué.** Controlar un proceso que multiplica por 1/2 o por 3/2 al azar.

Si en promedio se multiplica por 1, la media no ayuda: puede crecer sin fin. Pero la media de una potencia menor que 1, como la raíz cuadrada, sí queda acotada. Basta la desigualdad (*a + b*)^θ ≤ *a*^θ + *b*^θ y que la media de *m*^θ sea menor que 1.

```text
Se empieza en 0. En cada paso se lanza una moneda, se multiplica por 1/2 o por 3/2 y se suma
  1/2.
Con todas las tiradas posibles:
pasos    la mayor   la media    media de la raíz
1             0,5        0,5               0,707
4             4,1        2,0               1,375
8            24,6        4,0               1,865
12          128,7        6,0               2,193
16          655,8        8,0               2,434
La media crece sin parar. La media de la raíz cuadrada nunca pasa de 20,75, por muchos pasos que
  se den.
```

> **Hasta dónde llega.** Habla de un azar de verdad. Un número concreto no lanza monedas.

✍️ **Prueba escrita**. Tres líneas, para cualquier potencia entre 0 y 1. El laboratorio anotó que faltaba buscar quién lo había escrito antes.

[🪰 Moscas](../fichas/moscas.md) · [🐯 Tigresas](../fichas/tigresas.md) · Fuente: [`maquinaria.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/maquinaria.txt), [`moscas.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/moscas.py)

## La tabla de las distancias

**Para qué.** Saber cuándo dos entradas distintas acaban igual y en el mismo tiempo.

En criptografía se pregunta con qué frecuencia dos entradas separadas por *d* dan la misma salida. En seguridad se pregunta si dos entradas tardan lo mismo, para que el tiempo no delate nada. La cadena contesta las dos preguntas para esta regla, y contesta con enteros.

```text
Restos módulo 2^14 en los que x y x + d acaban igual en 14 pasos o menos, con los mismos
  impares:
d     restos    de cada 100
1       6130           37,4
2       3918           23,9
3       1981           12,1
4       2470           15,1
5       2270           13,9
6       1334            8,1
Las distancias pares salen de las impares. Para d = 2: 3012 + 906 = 3918, con las cuentas de d =
  1 y d = 3 en un paso menos.
```

> **Hasta dónde llega.** El parecido con esos campos es una idea del laboratorio. Sus artículos se localizaron y no se leyeron.

🔢 **Conteo exacto**. Distancias del 1 al 12 y el 16, hasta 20 pasos.

[🦁 Leonas](../fichas/leonas.md) · [🦒 Jirafas](../fichas/jirafas.md) · Fuente: [`diferenciales.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/diferenciales.py), [`maquinaria.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/maquinaria.txt)

## Contar todos en vez de sortear

**Para qué.** Cambiar una estimación por un número exacto.

Los primeros *k* pasos de un número dependen sólo de su resto módulo 2^k. Así que no hace falta sortear: se recorren todos los restos y el resultado vale para todos los números. Mira si en tu problema también hay un número finito de casos que lo deciden todo.

```text
¿Qué parte de los vecinos se junta en 14 pasos?
Tres sorteos de 1000 parejas: 0,364   0,388   0,363
Contándolas todas: 6130 de 16384, que es 0,374146, sin margen de error.
```

> **Hasta dónde llega.** El trabajo se dobla con cada paso más. Y es exacto sólo para ese número de pasos.

🔢 **Conteo exacto**. Con enteros, sin decimales.

[🐄 Vacas](../fichas/vacas.md) · Fuente: [`clasesfusion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/clasesfusion.py), [`mallaresiduos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/mallaresiduos.py)

## El control del espejo

**Para qué.** Descubrir si una prueba habla de lo que crees.

La regla 3*n* − 1 es casi igual que 3*n* + 1, pero tiene varias vueltas. Si una cuenta da lo mismo con las dos, esa cuenta no puede demostrar que todos lleguen a 1. Antes de confiar en un método, dáselo a un gemelo del que ya sabes que falla.

```text
Restos módulo 2^k que se juntan con su vecino:
k      3n + 1    3n − 1
4           3         3
8          82        82
12       1476      1476
Las mismas cuentas. Pero mira dónde acaban los números del 1 al 1000:
3n + 1: todos en el 1.
3n − 1: 349 en la vuelta del 1, 306 en la vuelta del 5, 345 en la vuelta del 17.
```

> **Hasta dónde llega.** Que el control distinga las dos reglas no prueba nada por sí solo.

✅ **Demostrado en Lean**. Las cuentas de vecinos son iguales con los dos signos, en todos los niveles. 🔢 **Conteo exacto**. Los destinos de los números del 1 al 1000.

[🦅 Águilas](../fichas/aguilas.md) · Fuente: [`maquinaria.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/maquinaria.txt), [`espejoak.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/espejoak.py)

## La cuenta que tiene que cuadrar

**Para qué.** Cazar un error que ningún repaso ve.

Se cuenta lo mismo de dos maneras: de una vez, y por montones. Si no coincide, hay una premisa falsa en alguna parte. Así apareció una familia de parejas que no existía. Los repasos anteriores la habían dado por buena, porque la medían a ella.

```text
Los vecinos que se juntan en 12 pasos se reparten en cuatro montones, y cada uno se cuenta por
  su lado:
351 + 1023 + 44 + 58 = 1476, y contados de una vez son 1476. Cuadra.
El tercer montón son parejas (w, 9w + 2). Con la familia equivocada, (w, 6w + 2):
351 + 1023 + 0 + 58 = 1432. No cuadra. Una cuenta como ésta descubrió el error.
```

> **Hasta dónde llega.** Que cuadre no lo prueba todo: dos errores pueden compensarse. Pasó con la corrección 51.

✍️ **Prueba escrita**. El reparto en montones vale en todos los niveles. 🔢 **Conteo exacto**. Aquí, de 4 a 14 pasos.

[🐈 Gatas](../fichas/gatas.md) · [🐻 Osas](../fichas/osas.md) · Fuente: [`nuevasfusion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/nuevasfusion.py), [`identidadexacta.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/identidadexacta.py), [`maquinaria.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/maquinaria.txt)

## El rango forma parte del número

**Para qué.** No tomar por constante lo que depende de hasta dónde miraste.

Un mínimo o un máximo sacado de un barrido se publica con su rango. Antes de llamarlo constante, repite la cuenta con un rango cuatro veces mayor, y dieciséis. Si se mueve, busca la fórmula.

```text
Si n empieza con r impares seguidos, con C sube al menos hasta 2·(3/2)^r·n. ¿Por cuánto lo pasa,
  como poco? En logaritmos de base 2:
hasta      el más justo       holgura
1000                997    0,00048226
10000              9989    0,00004814
100000            99997    0,00000481
No es una constante: si el rango se multiplica por 10, la holgura se divide por 10, más o menos.
La fórmula lo dice de una vez: log₂(1 + 1/(3n)), para los n que sólo suben un paso.
```

> **Hasta dónde llega.** Que no se mueva en tres rangos tampoco prueba que sea constante.

✍️ **Prueba escrita**. La fórmula de la holgura sale en una línea.

Fuente: [`pisoaltitud.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/pisoaltitud.py), [`maquinaria.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/maquinaria.txt)

## Los programas del laboratorio

Estos son los que más se dejan usar por separado. Casi todos paran con un error si algo no cuadra, y explican lo que hacen en sus primeras líneas.

| Programa | Qué hace |
|---|---|
| [`collatz.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/collatz.py) | El motor: caminos, alturas y máximos. |
| [`mallaresiduos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/mallaresiduos.py) | Lo que decide el resto de un número módulo 2^k, con los dos mapas. |
| [`clasesfusion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/clasesfusion.py) | Contar las clases de vecinos que se juntan siempre. |
| [`cadenaqnr.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cadenaqnr.py) | La cadena para cualquier regla (qn + r)/2. |
| [`diferenciales.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/diferenciales.py) | Las parejas a distancia d que acaban igual. |
| [`descensoresto.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/descensoresto.py) | Cuánto tarda un número en bajar de sí mismo, según su resto. |
| [`pisoaltitud.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/pisoaltitud.py) | Hasta dónde sube un número, como poco. |
| [`elmasuno.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/elmasuno.py) | Lo que pesan todos los «+1» de un camino, con fracciones exactas. |
| [`pinzaciclos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/pinzaciclos.py) | Descartar ciclos: un candidato por cada resto. |
| [`certificadocw.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/certificadocw.py) | Certificar con enteros un ritmo de crecimiento. |
| [`coralprimos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/coralprimos.py) | Saber si dos sumas de giros caen en el mismo punto, sin decimales. |
| [`mallascerradas.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/mallascerradas.py) | Ruedas de restos que se cierran solas. |
| [`verificar_terras.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/verificar_terras.py) | Rehacer desde cero el artículo de Terras de 1976. |
| [`verificar_everett.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/verificar_everett.py) | Lo mismo con el de Everett de 1977. |
| [`verificar_fusiones.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/verificar_fusiones.py) | Lo mismo con Garner, de 1985, y Gao, de 1993. |
| [`verificar_ciclos.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/verificar_ciclos.py) | Rehacer las cotas sobre la longitud de los ciclos. |
| [`registroafirmaciones.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/registroafirmaciones.py) | Guardar afirmaciones y correcciones en una base de datos. |

El que comprueba este zoo, [`comprobar.py`](../comprobar.py), también sirve de modelo: vuelve a calcular los ejemplos, compara los dos idiomas y sigue los enlaces.

---

← [🧭 El taller del método](metodo.md) · [Índice](../README.md#los-pabellones) · [🥾 Los senderos](senderos.md) →
