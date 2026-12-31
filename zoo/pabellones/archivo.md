<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🗄️ El archivo

[English](../en/pavilions/archive.md)

*The archive. The laboratory's 3342 claims, with a search tool, and its 87 corrections.*

**Las 3342 afirmaciones del laboratorio, con buscador, y sus 87 correcciones.**

El laboratorio apuntó cada cosa que afirmaba, con su estado y con el archivo que la sostiene. Aquí está el registro entero, una afirmación por línea, en [`archivo.jsonl`](../archivo.jsonl).

Son los textos originales, escritos deprisa y para uso interno. Muchos van sin acentos, y donde pone `el usuario` se habla de Omar. Las fichas del zoo cuentan lo mismo con más calma: empieza por ellas, y ven aquí a buscar el detalle.

Una línea vale lo que vale su sello. `demostrado` quiere decir que hay una prueba, en Lean o escrita. `medido` es una cuenta en un rango.

## Cómo buscar

```text
python3 zoo/archivo.py fantasma negativo
python3 zoo/archivo.py --estado refutado
python3 zoo/archivo.py --animal raton plazo
python3 zoo/archivo.py --rama gao --estado medido
python3 zoo/archivo.py --id 115
python3 zoo/archivo.py --json --alcance ciclos
```

Las palabras se buscan sin mayúsculas ni acentos, y tienen que estar todas. En la [visita interactiva](../visita.html) hay el mismo buscador sin instalar nada.

## Las nueve ramas

El laboratorio repartió sus afirmaciones en nueve ramas. Las últimas 449 entraron cuando el mapa ya estaba hecho, y no tienen rama.

| Rama | ✅ Demostradas | 📏 Medidas | 🚪 Conjeturadas | ❌ Refutadas | En total |
|---|---:|---:|---:|---:|---:|
| Raíces: mapa, restos y caminos | 14 | 9 | 1 | — | 24 |
| Encuentros y clases | 41 | 38 | 1 | — | 80 |
| Una cadena para todas las parejas | 24 | 9 | — | — | 33 |
| Excursiones, sesgo y obstáculos | 14 | 10 | 2 | — | 26 |
| Gao, Garner y Wu | 561 | 44 | 3 | 1 | 609 |
| Cuándo se baja de verdad | 36 | 1 | — | — | 37 |
| El posible fugitivo | 8 | — | — | — | 8 |
| Choques, paridades y regresos | 88 | 6 | 1 | 2 | 97 |
| Las demás exploraciones | 1450 | 517 | 5 | 7 | 1979 |
| Sin rama | 275 | 173 | — | 1 | 449 |
| **En total** | 2511 | 807 | 13 | 11 | **3342** |

- **Raíces: mapa, restos y caminos.** Cómo se transforma un número y qué se puede saber de un tramo finito. *Esas igualdades no aseguran que todo camino termine.*
- **Encuentros y clases.** Cómo se juntan dos caminos, con familias y conteos. Son los primeros animales: Perras, Gatas y Jirafas. *Juntarse es compartir el futuro. Ese futuro todavía podría no llegar a 1.*
- **Una cadena para todas las parejas.** Una descripción común, la de las Leonas, para estudiar regresos, probabilidades y crecimiento. *El azar es de las clases. Un número fijo no tiene azar.*
- **Excursiones, sesgo y obstáculos.** Los intentos de pasar de un modelo a la cadena real. Dejaron herramientas y límites. *Hay rutas sustituidas y afirmaciones retiradas. Lo que era válido se conserva.*
- **Gao, Garner y Wu.** Densidad, familias y visitas: de los ensayos finitos a Martas y Tejonas. *Densidad 1 no significa todos los números. Falta la revisión humana.*
- **Cuándo se baja de verdad.** Ocelotas: se compara la primera bajada del pronóstico con la bajada real. *Se supone que el pronóstico baja alguna vez. Los cierres llevan límites y premisas ajenas.*
- **El posible fugitivo.** Casa, Corzas y Chinchillas: cómo tendría que comportarse una excepción. *Describir las excepciones no demuestra que no existan.*
- **Choques, paridades y regresos.** Perdices y Jinetas estrechan lo que podría pasar. *La fuga y los ciclos siguen abiertos.*
- **Las demás exploraciones.** Todo lo del Ratón y del Zorro, y también Wirsching, Mahler, los espejos y las mediciones. *Un parecido, una medición o una reducción condicional no cierra Collatz.*

## Las 87 correcciones

El laboratorio guardó también lo que creyó y era falso. Doce de esas correcciones están contadas con su ejemplo en [el taller del método](metodo.md#doce-errores-que-enseñaron-algo). Aquí van las otras 75, agrupadas por el tipo de tropiezo. El reparto en grupos es del zoo.

### El número medía otra cosa

- **1.** Se dijo que la correlación de una pareja de ramas era de unos 0,5. Ese número era de otra pareja. La suya era 0,19, y negativa a partir del nivel 3.
- **5.** Una fila de una tabla parecía distinguir 3n + 1 de otras reglas. Daba 33,3 % también para 3n − 1: medía el rango elegido.
- **12.** El camino del 221 tenía 11 parejas espejo contra 1,48 esperadas. Con un azar bien calculado salen 5 y se esperan 4,53: nada especial.
- **13.** Las divisiones por multiplicación se promediaron camino a camino y daban 2,174. El cociente de las sumas da 2,014.
- **15.** Una malla que cruzaba el 221 y el 1276 parecía probar que Collatz es circular. El 1276 está en el camino del 221: el cierre estaba puesto de antemano.
- **20.** Dos números se parecían, 0,2286 y 0,225654, y se tomaron por el mismo. Uno estaba en bits y el otro en logaritmos naturales, y medían cosas distintas.
- **33.** Una tabla de constantes mezclaba dos formas de estimar y dos rangos sin decirlo.
- **35.** Se estudió una familia de parejas (w, 6w + 2) que no existe. La buena es (w, 9w + 2). La delató una suma que no cuadraba.
- **38.** El aterrizaje +16 se tuvo por accidental. Era un efecto de dos filtros: al quitarlos aparece en 7 clases por debajo de 2^16.
- **39.** Antes se había dicho que la forma 3s + 17 no se alcanza nunca. Se alcanza de sobra, y 23 veces acaba en una pareja de vecinos.
- **57.** Un conteo se asignó al paso t y era del paso t − 1. Lo vio la primera comparación automática.
- **64.** Un efecto parecía desvanecerse para arranques grandes. Era el horizonte, demasiado corto para ellos.
- **71.** Una constante parecía confirmar un mecanismo. Es 2/√π y sale en cualquier paseo justo: no decía nada de ese mecanismo.

### Una muestra, un rango o una sola escala

- **2.** Se propuso un teorema apoyado en que cierta correlación era negativa. El signo cambia con la escala: +0,127 en una y −0,259 en otra.
- **3.** En el coral no se encimaban dos ramas, tras mirar 3000 semillas. Con el árbol entero chocan desde la profundidad 31.
- **17.** Se publicó una holgura mínima de 0,000002 como si fuera una constante. Depende del rango mirado: baja al mirar números más grandes.
- **23.** Se citó el ritmo de una criba a la larga, 0,050, para el tramo donde se usa. Allí es 0,108, algo más del doble.
- **27.** El 2592 de Terras se citaba como la frontera actual para excluir ciclos. Era la de 1976. Con la comprobación de Barina, el mismo argumento llega a 114208327603.
- **46.** Una constante de 2,5 era el máximo de 2000 casos al azar. Mirando todos los casos de un rango sube a unos 2,729.
- **48.** Se predijo que con 5x + 1 y 7x + 1 la fusión se iría apagando. La tabla del propio programa decía lo contrario: sube con los dos.
- **53.** Se escribió que el 99 % de los casos tenía k ≤ 3. La tabla decía 95,75 %.
- **56.** Una fórmula acertó en un punto porque tenía una constante libre. En otros dos fallaba por 2,7 y por 3 veces.
- **58.** Una fórmula leída de una tabla sólo se había mirado en los casos pares, y fallaba en los impares. Lo descubrió el intento de demostrarla.
- **62.** Se celebró un resultado que caía dentro de la banda de empate fijada antes de mirar. Era un empate.
- **63.** Se afirmó que un modelo acertaba con un margen de 0,03. En la primera fila de su tabla fallaba por 0,049.
- **75.** Se dijo que un exceso baja con razón 0,7 en cada paso. Era la razón media: en algunos pasos sube.

### Faltaba una condición

- **28.** Se escribió que k pasos de T reordenan los restos módulo 2^k. Ni siquiera está bien definido: 0 y 2 son el mismo resto módulo 2, y van a 0 y a 1. Lo que sí se corresponde es cada resto con su palabra de pares e impares.
- **29.** Un teorema de Garner se copió sin sus hipótesis, y sin ellas falla. El 3 y el 20 pasan los dos por el 10 con C, pero con distintos impares, y su encuentro no se copia a toda la familia.
- **31.** Un criterio se enunció para todos los miembros de una clase y falla en el primero: 5 y 6 tienen alturas 5 y 8. El programa nunca miraba ese caso.
- **32.** Una lista de Terras se identificó con las fracciones que mejor aproximan log₂ 3. Es sólo la mitad de ellas: las que lo aproximan por encima.
- **37.** Una fórmula para la densidad tiraba un término sin decirlo. Llevada hasta el final daba una cota, 21/23, que era falsa.
- **43.** Se enunció que toda entrada al núcleo de la cadena deja resto 2 al dividir por 3. Vale para una puerta. La otra, medida sin signo, deja resto 1.
- **50.** Se dijo que sólo hay una manera de juntarse. Vale para clases enteras. Dos números sueltos, como 7 y 8, se juntan en el paso 10 de otra manera.
- **52.** Se comparó una parte de una suma con el límite de la suma entera. Al corregirlo salió una cota mejor, para toda la suma.
- **60.** Se llamó uniforme a una cota que, en la primera visita, depende de dónde se empieza.
- **74.** Una igualdad valía para lo que está obligado a pasar y se enunció para lo que pasa. De 423299 rachas, el 9,12 % la superaba.
- **78.** Se escribió «en toda casilla» y el programa se saltaba algunas. Eran justo las delicadas.
- **79.** Se creyó que la densidad de una unión creciente es el límite de las densidades. Hay uniones que no pasan de 1/4 en ningún paso y al final cubren todos los números.
- **80.** Se creyó que, si el riesgo de cada paso tiende a 0, alguien se salva. Con riesgos de 1/(i + 1) no se salva nadie.
- **82.** Se dijo que sólo funde la puerta que da la vuelta a la pareja. También funde la directa: (0,1), (1,2), (1,1) y fusión.
- **87.** Una ley se listó sin decir que depende de dos preprints ajenos, y un W = 20 de otra fuente parecía una comprobación propia.

### Una prueba con un hueco

- **40.** Se dijo que ciertos encuentros no pesan nada porque se pueden enumerar. Enumerar no basta: en el censo pesaban cerca de 0,39.
- **45.** Se redujo una conjetura a una desigualdad que resultó imposible. Antes de reducir hay que ver que lo pedido pueda cumplirse.
- **47.** Dos teoremas eran ciertos y sus pruebas escritas, no. Se rehicieron las pruebas.
- **54.** Se supusieron libres unos bits que dependían del resto del camino. El lema que lo desmentía estaba en el propio laboratorio, demostrado ese mismo día.
- **55.** Una predicción parecía cerrar porque su constante salía de ajustar los mismos datos. Calculada de verdad, daba 3,2 veces lo medido.
- **66.** Una cota llevaba la etiqueta «ya demostrada». Ninguna prueba en Lean la decía, y el propio programa había medido casos que la superaban.
- **67.** Se anunció que quedaba un solo hueco. Eran al menos dos.
- **68.** Un paso se justificó con «sale de Stirling», y no salía. La cota era cierta y la arregló una identidad exacta.
- **69.** Una constante se copió de otro lema: 0,028 en lugar de 0,014. La conclusión se mantiene con la buena.
- **72.** Se escribió «sin letra chica», y la había: faltaba el paso del modelo recortado al completo.
- **73.** Se citaba un argumento como pendiente de rehacer. Estaba roto desde el principio. Lo sustituyó otro, con razón exacta 2^(−1/2).
- **83.** Se anunció una cota proporcional a n. Lo demostrado era n·log n.

### De quién es y dónde está

- **9.** La pareja 8k + 4 y 8k + 5 se atribuyó a Lagarias. Es de Garner, de 1985.
- **10.** Un artículo de Wu y Huang de 2001 se puso en duda porque no salía en un buscador. Existe: está en la bibliografía anotada de Lagarias.
- **11.** Se citaba «la literatura» para la longitud mínima de un ciclo. Esa cota era 5,86 veces más débil que la mejor conocida.
- **22.** Se dijo que el teorema 23 de Hercher se había reproducido sin diferencias. Había dos: una no cambia el resultado y la otra quedó anotada como sospecha sobre una tabla.
- **44.** Dos tablas de LaTourette se emparejaron con las puertas equivocadas de la cadena. La clave era si la pareja conserva el orden o se da la vuelta.
- **86.** Una ficha presentaba la existencia de una densidad sin decir que Weaver ya la había dado.

### Copiado, escrito o programado mal

- **19.** Una constante escrita a mano fallaba en la décima cifra. Ahora el programa la calcula: 2^61/(3^32·993).
- **21.** Una casilla del registro se llamaba «clase módulo 2^k» y guardaba también clases módulo 3^j. Cambió de nombre.
- **59.** Una casilla tenía el valor de otra y daba una parte de 1,70. Una parte no puede pasar de 1.
- **61.** Un programa decía repetir siempre el mismo azar, y Python lo cambiaba en cada ejecución. Se arregló y las conclusiones se mantuvieron.
- **65.** Las palabras de un ejemplo se escribieron de memoria: 011 y 1011. Eran 001 y 0101.
- **70.** Una ley llevaba constantes falsas. Una medición del mismo programa ya la había desmentido, y nadie lo vio.
- **76.** De tres números copiados a mano, el primero estaba mal: era 1,042 y no 1,038.
- **77.** Tres medias quedaron cambiadas de sitio en el mensaje de una entrega.
- **84.** Un buscador de fórmulas decía descartarlas todas hasta grado 8. Sólo descartaba las de cierta forma, y a veces le faltaban datos.
- **85.** Se confundió el encuentro con el paso de antes. Para j par, 2^j − 2 y 2^j − 1 se juntan en (3^j − 1)/4.

### Una explicación que no explicaba

- **8.** Se anunció como hallazgo que la parte de clases que se juntan crece con k. Estaba obligado a no bajar: cada clase buena da dos en el nivel siguiente.
- **18.** El +1 parecía estorbar en tres sitios distintos. Eran dos: el grosor de la lámina y el sobrante de la suma son lo mismo en otras coordenadas.
- **24.** Con un número primo de direcciones, el coral debía chocar mucho más tarde. Los dos primos vecinos del 45 chocan antes: dos ramas pueden usar los mismos trozos en otro orden.
- **36.** Una ley sobre potencias de −2 se anunció como nueva. Una mitad era la definición y la otra, una ley ya conocida módulo 3.
- **49.** Un umbral se explicó como una deriva hacia abajo. La deriva medida era hacia arriba, +0,023. El umbral se conserva con otra lectura.
- **51.** Se confió en una identidad para detectar un error de conteo, y cuadraba igual con el conteo malo. Lo vio un segundo programa, escrito aparte.

---

← [🥾 Los senderos](senderos.md) · [Índice](../README.md#los-pabellones) · [🚪 La sala de las puertas](abiertas.md) →
