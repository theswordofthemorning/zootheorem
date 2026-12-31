<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# ⚖️ El gabinete de las constantes

[English](../en/pavilions/constants.md)

*The cabinet of constants. Twelve numbers that keep turning up, and the trap in each.*

**Doce números que salen una y otra vez, y la trampa de cada uno.**

Quien juega con Collatz se topa siempre con los mismos números. Aquí se dice de dónde sale cada uno y en qué se equivoca la gente al usarlo. Más de una vez, esa gente fuimos nosotros.

**T** es el atajo, (3n + 1)/2 en los impares. **C** es el mapa clásico, 3n + 1. Cada constante dice con cuál se cuenta.

Para repetir los ejemplos de esta página:

```text
python3 zoo/vitrinas.py constantes
```

## El equilibrio

**log₂ 3 = 1,584962500721…**

Cuántas divisiones entre 2 hacen falta por cada multiplicación por 3 para quedarse igual. Un camino baja si divide más, y sube si divide menos.

```text
Las potencias de 3 y de 2 se acercan, pero nunca coinciden:
3^5 = 243      2^8 = 256      8/5 = 1,6000
3^12 = 531441   2^19 = 524288   19/12 = 1,5833
El 7 con C, tras 5 multiplicaciones y 8 divisiones:
7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5 → 16 → 8
8/5 pasa del equilibrio, y 8 no es menor que 7.
```

> **La trampa.** Pasar el equilibrio no basta para bajar: el «+1» también pesa. El 7 lo pasa y aun así acaba en 8.

🔢 **Conteo exacto**. Es una igualdad elemental.

[🦓 Cebras](../fichas/cebras.md) · [🦌 Corzas](../fichas/corzas.md)

## Lo que multiplica un paso

**√3/2 = 0,866025…**

Cada paso de T multiplica por 1/2 o por 3/2, casi a partes iguales. La media geométrica es √3/2: en promedio, los números bajan.

```text
Diez pasos de cada uno de los 1024 números desde 2^20. Media geométrica de lo que multiplica un
  paso:
3n + 1:  0,8660   y √3/2 = 0,8660
5n + 1:  1,1180   y √5/2 = 1,1180
Con 5n + 1 la media sube, y aun así hay quien vuelve a su sitio:
13 → 33 → 83 → 208 → 104 → 52 → 26 → 13
```

> **La trampa.** Un promedio no prohíbe excepciones. En 5n + 1 la media es mayor que 1 y aun así hay ciclos.

📏 **Medido**. El modelo de las monedas.

[🐯 Tigresas](../fichas/tigresas.md) · [🦅 Águilas](../fichas/aguilas.md)

## La escalera 1 : 2 : 3

**1/ln(4/3) = 3,476…, 2/ln(4/3) = 6,952… y 3/ln(4/3) = 10,428…**

Cuántos pasos se dan, de media, por cada unidad de ln n: impares, de T y de C. Son la misma constante contada de tres maneras.

```text
Se miden 6000 caminos desde 2^30 y otros 6000 desde 2^60, y se mira cuánto crece la media por
  unidad de ln n.
              medido    la constante
impares        3,483    3,476
pasos de T     6,963    6,952
pasos de C    10,446   10,428
Los pasos de C son los de T más los impares, porque C hace el 3n + 1 y la división por separado.
```

> **La trampa.** Hay que decir siempre con qué mapa se cuenta. Confundir T con C da un error del 50 %, y aquí pasó.

📏 **Medido**. Se midió como pendiente de una recta.

[🦌 Ciervas](../fichas/ciervas.md)

## La constante de Wagon

**9,477955556559…**

Cuántos pasos de C tarda de media un número impar en bajar de sí mismo. Los pares bajan siempre en un paso.

```text
Se suman los pasos de C de cada grupo de restos impares por la parte de números que le toca:
hasta   10 pasos de T: 4,851562   sin bajar todavía: 12,50 %
hasta  100 pasos de T: 9,381966   sin bajar todavía: 0,05 %
hasta 1000 pasos de T: 9,477956   sin bajar todavía: casi ninguno
Con los pares dentro, que bajan en 1 paso, la media de todos es 5,239. El 27 tarda 96 pasos de C
  en bajar de 27.
```

> **La trampa.** La media existe aunque algunos tarden muchísimo: el 27 tarda 96. Una fórmula impresa que circula trae una errata, según la OEIS.

🔢 **Conteo exacto**. La suma se calcula aquí desde la definición.

[🐆 Ocelotas](../fichas/ocelotas.md)

## Dos divisiones por cada impar

**2**

Después de un 3n + 1 se puede dividir entre 2 una vez, dos, tres… La media es 2. El equilibrio está en 1,58, así que sobra.

```text
Los 32768 impares menores que 2^16, según cuántas veces se divide 3n + 1 entre 2:
1: 16384   2: 8192   3: 4096   4: 2048   5: 1024   6: 512   …
Media: 2,000. Cada columna es la mitad de la anterior.
La media de los cocientes de cada camino, con los impares hasta 60000, da 2,17.
```

> **La trampa.** La media de los cocientes de cada camino da otra cosa, 2,17. Hay que dividir sumas, no promediar divisiones.

🔢 **Conteo exacto**. La mitad, un cuarto, un octavo… de los impares.

[🐦‍⬛ Urracas](../fichas/urracas.md)

## El peso del 993

**Res(993) = 2^61 / (3^32 · 993) = 1,253142144395…**

El residuo mide cuánto pesan juntos todos los «+1» de un camino. El del 993 es el mayor que se conoce.

```text
Camino del 993 con C: 32 impares y 61 divisiones, así que Res(993) = 2^61 / (3^32 · 993).
Los cuatro mayores residuos de impares por debajo de 2^17:
      993   1,253142
     3531   1,253024
    35271   1,252995
    12555   1,252991
```

> **La trampa.** Que nadie lo supere es una conjetura de Roosendaal. Lo demostrado es que siempre queda por debajo de 2,392260, y es de Leen.

🚪 **Abierto**. Que sea el máximo. 🔢 **Conteo exacto**. El valor.

[🐼 Pandas](../fichas/pandas.md) · [🐹 Marmotas](../fichas/marmotas.md)

## El listón de Everett

**log 2 / log(10/3) = 0,575716…**

Si la parte de pasos impares de T se queda por debajo de este listón, Everett garantiza que el número ha bajado.

```text
Se siguen con T los caminos de 3 a 2999 hasta llegar a 1. El listón es 0,57572.
Momentos con menos impares que el listón: 72256. En todos, el número ya estaba por debajo de
  donde salió.
Al revés no vale: 491 números bajan por primera vez sin pasar aún el listón. El primero es el
  11.
```

> **La trampa.** Es una garantía, no el límite exacto. Se puede bajar también por encima del listón.

✍️ **Prueba escrita**. Everett, 1977.

[🦓 Cebras](../fichas/cebras.md)

## La mitad y el tercio

**1/2 y 1/3**

La parte de pasos impares: la mitad con T y un tercio con C. Es lo mismo, porque C cuenta aparte la división que T hace de golpe.

```text
Los 4096 restos módulo 2^12 dan 12 pasos de T cada uno: 49152 pasos, y 24576 son impares. Justo
  la mitad.
Los caminos completos hasta 1 de los números menores que 2^14: 49,6 % de impares con T y 33,2 %
  con C.
```

> **La trampa.** En caminos completos sale algo menos: al final, el camino baja hacia 1.

🔢 **Conteo exacto**. Sobre todos los restos de 2^k.

[🐄 Vacas](../fichas/vacas.md) · [🦡 Tejonas](../fichas/tejonas.md)

## El 43,57 %

**1871137623 / 2^32 = 0,435658…**

La parte de las parejas de vecinos que se junta en sus primeros 32 pasos. Era la mejor cota exacta del laboratorio antes de las Martas.

```text
Parejas n y n + 1 que ya se han juntado, contando n módulo 2^k:
   k =  4            3   18,75 %
   k =  8           82   32,03 %
   k = 13         3012   36,77 %
   k = 16        25241   38,51 %
   k = 24      6966495   41,52 %
   k = 32   1871137623   43,57 %
Hasta k = 13 se vuelven a contar aquí. Las demás son las publicadas en la OEIS.
```

> **La trampa.** Parecía que la cuenta se iba a parar por la mitad. El límite resultó ser 1: el 100 %, sin ser todos.

🔢 **Conteo exacto**. La cuenta. ✅ **Demostrado en Lean**. El límite, en las Martas.

[🐄 Vacas](../fichas/vacas.md) · [🐾 Martas](../fichas/martas.md)

## La lentitud de la criba

**H(log₃ 2) = 0,949955…**

Mide cuántos restos sobreviven cuando se quitan los que ya bajaron. De 2^k restos quedan unos 2 elevado a 0,95·k. Como parte del total son cada vez menos, muy despacio.

```text
Restos módulo 2^k que aún no han cruzado, escritos como 2^(x·k):
   k =   16   x = 0,6904
   k =   64   x = 0,8533
   k =  250   x = 0,9151
   k = 1000   x = 0,9384
El límite es 0,9500, y se tarda en llegar. Con k = 16 quedan 2114 restos de 65536.
```

> **La trampa.** Es el valor en el límite. Con tamaños corrientes la cuenta va por otro lado, y se ve en el ejemplo.

✍️ **Prueba escrita**. El valor límite. 🔢 **Conteo exacto**. Los conteos.

[🦙 Vicuñas](../fichas/vicunas.md)

## Por qué el 3

**q < 4**

Cambia el 3 por otro impar q. La media por paso es √q/2. Con q = 3 los números bajan de media, y con q = 5 o más suben.

```text
    q     √q/2     el 7 tras 300 pasos
    1   0,5000     vale 1
    3   0,8660     vale 2
    5   1,1180     tiene 13 cifras
    7   1,3229     tiene 41 cifras
    9   1,5000     tiene 55 cifras
La media pasa de 1 justo cuando q pasa de 4, y entre los impares eso separa el 3 del 5.
```

> **La trampa.** Es otra forma de decir que la mitad de los pasos son impares. No es una prueba de nada nuevo.

📏 **Medido**. Es una media, no un teorema sobre cada número.

[🦅 Águilas](../fichas/aguilas.md)

## Los números de la casa

**589824, 6800 y 45**

589824 es 9 · 2^16: las familias en que se reparten los números. De ellas, 6800 siguen abiertas. Y 45 es el alcance que necesita la red para ver a todas.

```text
589824 = 9 · 2^16   589824 − 6815 = 583009   6815 − 6800 = 15
Las quince que se cerraron en la fase 3:
39423, 104959, 117759, 124671, 183295, 190207, 236031, 314367, 321279, 432639, 498175, 510975,
  517887, 576511, 583423
El padre más pequeño es el 27. Su familia: 27, 589851, 1179675…
```

> **La trampa.** Son los números de esta tabla. Con otro tamaño de familia saldrían otros.

✅ **Demostrado en Lean**.

[🐭 Ratón](../fichas/raton.md) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

---

← [🤝 Los visitantes ilustres](visitantes.md) · [Índice](../README.md#los-pabellones) · [🧭 El taller del método](metodo.md) →
