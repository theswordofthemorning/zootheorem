<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🚪 La sala de las puertas

[English](../en/pavilions/open-questions.md)

*The hall of doors. Fourteen questions left open, as the papers stated them.*

**Catorce preguntas que quedan abiertas, como las dejaron los papers.**

Ninguna de estas preguntas está contestada aquí. Cada una dice qué se sabe, qué falta y en qué paper está planteada.

Cerrar una puerta pequeña no cierra la grande. Si vas a intentarlo, lee antes [los ocho muros](muros.md): cuentan qué caminos ya se probaron y dónde se pararon.

Para repetir los ejemplos de esta página:

```text
python3 zoo/vitrinas.py abiertas
```

## La pregunta grande

¿Llegan todos los números a 1?

**Con precisión.** Para cada n > 1, ¿hay un positivo menor cuyo camino toque el de n? Basta contestar en los 6800 padres.

**Qué se sabe.** Está comprobado para todos los números menores que 2^71. Ningún padre está cerrado.

Está planteada en [Basta con encontrar a uno menor](biblioteca.md#basta-con-encontrar-a-uno-menor) · [🐭 Ratón](../fichas/raton.md) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## ¿Se cruza siempre el pronóstico?

Cuenta multiplicaciones y divisiones. ¿Llega siempre un paso en que las divisiones ganan?

**Con precisión.** ¿Es finito τ(n) para todo n? τ(n) es el primer paso de T en que 3^impares < 2^pasos.

**Qué se sabe.** Es finito para casi todos. Un número con τ infinito tendría un camino sin techo.

Está planteada en [El retrato de quien no repite](biblioteca.md#el-retrato-de-quien-no-repite) · [🦌 Corzas](../fichas/corzas.md) · [🐦 Perdices](../fichas/perdices.md)

## ¿Acierta siempre el pronóstico?

Cuando las divisiones ganan por primera vez, ¿ha bajado ya el número?

**Con precisión.** ¿Baja n de sí mismo exactamente en el paso τ(n), para todo n ≥ 2? Es la conjetura de Terras.

```text
De 2 a 50000, todos bajan justo en el paso en que lo anuncia el pronóstico.
Según las rachas de subida que llevaban:   0: 25000   1: 17844   2: 3661   3: 1313   4: 670   …
El que más rachas necesita es el 35655, con 32. El teorema que sólo usa la cota de logaritmos
  llega a 24.
```

**Qué se sabe.** Con hasta 24 rachas de subida, sólo hace falta una cota publicada de logaritmos. Con más de 24 hacen falta también comprobaciones de otros, y el caso general está abierto.

Está planteada en [El pronóstico de bajada](biblioteca.md#el-pronóstico-de-bajada) · [🐆 Ocelotas](../fichas/ocelotas.md)

## ¿Manda siempre el 993?

¿Hay algún número cuyos «+1» pesen más que los del 993?

**Con precisión.** ¿Es Res(993) el mayor residuo? Más flojo, y también abierto: ¿es siempre Res(n) < 2?

```text
Impares con residuo mayor que 1,2 por debajo de 2^17: 21281. El mayor es el del 993, 1,253142.
Es una comprobación hasta 131071. Las búsquedas publicadas llegan muchísimo más lejos.
```

**Qué se sabe.** Lo mejor demostrado es de Leen: Res(n) ≤ 2,392260. No se ha encontrado ninguno mayor hasta 3·10^19, según cuenta Luo.

Está planteada en [¿Misma altura, mismas divisiones?](biblioteca.md#misma-altura-mismas-divisiones) · [🐼 Pandas](../fichas/pandas.md) · [🐹 Marmotas](../fichas/marmotas.md)

## ¿Están casi todos en una fila?

¿Tienen casi todos los números un vecino con su misma altura?

**Con precisión.** ¿Tiende a 1 la proporción de números que comparten altura con n − 1 o con n + 1? Es la primera conjetura de Wu.

**Qué se sabe.** Equivale a que casi todos los números lleguen a 1, y eso no se sabe.

Está planteada en [Las dos preguntas de Wu](biblioteca.md#las-dos-preguntas-de-wu) · [🦅 Cóndoras](../fichas/condoras.md)

## ¿Son tan duros los otros fantasmas?

El −1 vence a cualquier tabla de reglas. ¿Lo hacen también el −5 y el −17?

**Con precisión.** Las clases x módulo 2^a que resisten para x = −5 y x = −17, ¿resisten para todo a y con cualquier número de movimientos D?

**Qué se sabe.** Está comprobado hasta a = 34 y con seis movimientos D. Para el −1 está demostrado.

Está planteada en [Basta con encontrar a uno menor](biblioteca.md#basta-con-encontrar-a-uno-menor) · [🦎 Camaleonas](../fichas/camaleonas.md) · [🐭 Ratón](../fichas/raton.md)

## ¿Cuánto cuesta cambiar muchas veces de disfraz?

El 27 imita a los fantasmas cambiando 16 veces. ¿Puede alguien cambiar siempre sin pagar?

**Con precisión.** ¿Cómo se controlan las cadenas de copias de los ciclos −1, −5 y −17 con muchos cambios de ciclo o de fase?

**Qué se sabe.** Con pocos cambios, el número tiene que ser grande. Con muchos, la cota ya no aprieta.

Está planteada en [Basta con encontrar a uno menor](biblioteca.md#basta-con-encontrar-a-uno-menor) · [🦎 Camaleonas](../fichas/camaleonas.md)

## ¿Hay un mapa sin encuentros?

Cambia el 3 por otro impar. ¿Con alguno no se juntan nunca los vecinos?

**Con precisión.** ¿Hay un impar q ≥ 5 con a(q,1) = 0 en todos los niveles? Hasta el nivel 36 los candidatos son 25 y 29.

```text
Restos módulo 2^k que se juntan con su vecino, con los mismos impares:
    q     k = 8   k = 11   k = 14
    3        82      721     6130
    5         0        1       28
    7        23      203     1694
   25         0        0        0
   29         0        0        0
Con 25 y con 29 no aparece ninguno. El paper llegó hasta k = 36.
```

**Qué se sabe.** Con 3 se juntan casi todos. Con 5, 7 y 9 hay encuentros, pero pocos.

Está planteada en [Cambiar el 3 por otro número](biblioteca.md#cambiar-el-3-por-otro-número) · [🦅 Águilas](../fichas/aguilas.md) · [🦉 Lechuzas](../fichas/lechuzas.md)

## ¿Cuántos se juntan con 7, 15, 31…?

Cuando q es una potencia de 2 menos 1, ¿la parte que se junta sigue una regla sencilla?

**Con precisión.** Para q = 2^j − 1, ¿es el límite de la proporción igual a 2^(−j−1), salvo un factor que tiende a 1?

**Qué se sabe.** Las cuentas con j = 3, 4 y 5 apuntan ahí.

Está planteada en [Cambiar el 3 por otro número](biblioteca.md#cambiar-el-3-por-otro-número) · [🦅 Águilas](../fichas/aguilas.md)

## ¿Se puede probar que con 5 no se juntan todos?

Las cuentas sugieren que en 5n + 1 muchos vecinos no se juntan nunca. Falta la prueba.

**Con precisión.** ¿Se puede demostrar L(5,1) < 1 con una función de Lyapunov para la cadena de parejas?

**Qué se sabe.** Ninguna cuenta finita lo demuestra: haría falta controlar lo que se junta después.

Está planteada en [Cambiar el 3 por otro número](biblioteca.md#cambiar-el-3-por-otro-número) · [🦅 Águilas](../fichas/aguilas.md)

## ¿Y si el techo es otro?

Los plazos exactos de «Cuatro pasos antes» se calcularon con un techo concreto. ¿Cómo cambian con otro?

**Con precisión.** ¿Cómo varían los plazos óptimos si se cambia 17/2 por otro techo?

**Qué se sabe.** Con 17/2 los plazos son exactos.

Está planteada en [Cuatro pasos antes](biblioteca.md#cuatro-pasos-antes) · [🐈 Gatas](../fichas/gatas.md)

## ¿Avisa la primera visita?

Cuando un número menor pasa por primera vez por tu camino, ¿hay ya una regla que valga para toda la familia?

**Con precisión.** En la primera visita individual, ¿tiene que cumplirse ya un certificado de la forma (cert)?

**Qué se sabe.** Los plazos en el peor caso coinciden. Punto por punto no se sabe.

Está planteada en [Cuatro pasos antes](biblioteca.md#cuatro-pasos-antes) · [🐈 Gatas](../fichas/gatas.md) · [🐭 Ratón](../fichas/raton.md)

## ¿Cómo de cerca está el buen vecino?

Para casi todos hay un vecino útil cerca de la mitad de su camino. ¿Cuál es la distancia más corta que sirve?

**Con precisión.** ¿Cuál es el menor radio creciente que basta en el teorema de los bloques?

**Qué se sabe.** Ninguna distancia fija sirve siempre.

Está planteada en [Un vecino en la mitad del camino](biblioteca.md#un-vecino-en-la-mitad-del-camino) · [🦡 Tejonas](../fichas/tejonas.md) · [🦙 Alpacas](../fichas/alpacas.md)

## ¿Se puede empaquetar la excepción?

Es la pregunta con la que termina The Same Integer: ¿se puede llevar cada excepción, sin cambiar de viajero, a una lista finita de casos o a otro caso más pequeño?

**Con precisión.** ¿Se puede transportar cada excepción, conservando lo que se afirma del viajero, a una lista finita de casos resueltos o a casos de rango natural estrictamente menor?

**Qué se sabe.** Si se construyeran esas reglas y se probara que cubren todo, bastaría con mirar el fallo más pequeño.

Está planteada en [The Same Integer](biblioteca.md#the-same-integer) · [🪶 Avocetas](../fichas/avocetas.md) · [🐭 Ratón](../fichas/raton.md)

---

← [🗄️ El archivo](archivo.md) · [Índice](../README.md#los-pabellones)
