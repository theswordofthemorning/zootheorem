<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦁 El zoológico de Collatz

Entre julio y diciembre de 2026, Omar Said Duran y varias inteligencias artificiales trabajaron
en la conjetura de Collatz. A cada idea le pusieron un nombre de animal. Aquí están
los 78, cada uno con su ficha: qué dice, un ejemplo con números, cómo se sabe y qué **no** dice.

**La conjetura de Collatz sigue abierta.** Este zoo enseña lo que se demostró por el camino, lo que sólo
se midió y lo que resultó falso.

**[In English](en/README.md)** · [Guía para una IA](PARA_IA.md) · [Glosario](GLOSARIO.md)

![Mapa del zoo con sus ocho salas, un dibujo por cada animal y los quince pabellones](dibujos/mapa.svg)

## Visítalo en tu navegador

Abre [`visita.html`](visita.html) con doble clic (en GitHub, descárgala antes). Es el zoo entero en un solo archivo: un mapa
que se puede pulsar, un buscador y un sitio donde echar a andar tus números. Funciona sin internet y sin instalar nada.

## La regla del juego

Toma un número. Si es par, divídelo por 2. Si es impar, multiplícalo por 3, suma 1 y divide por 2.
Repite. ¿Siempre se llega a 1? A esta regla la llamamos **T**. Si ves una palabra rara, está en el
[glosario](GLOSARIO.md).

## Elige un recorrido

| Recorrido | Para quién | Paradas |
|---|---|---:|
| ⏱️ [Diez minutos](recorridos/diez-minutos.md) | Cualquiera que sepa multiplicar por 3. | 5 |
| 📐 [El matemático](recorridos/matematico.md) | Quien quiere los enunciados y sus pruebas. | 22 |
| 🎒 [Completo](recorridos/completo.md) | Quien quiere conocerlos a todos. | 78 |

¿Vienes a por otra cosa?

| Si buscas | Ve a |
|---|---|
| Los papers, contados en sencillo | [La biblioteca](pabellones/biblioteca.md) y [las secuencias](pabellones/secuencias.md) |
| Los teoremas, letra por letra | [El gabinete de Lean](pabellones/lean.md) |
| Cómo una idea llevó a otra | [Las cinco fases](pabellones/fases.md), [el calendario](pabellones/historia.md) y [las sesenta ideas de Omar](pabellones/ideas.md) |
| Una forma de trabajar que copiar | [El taller del método](pabellones/metodo.md) y [la caja de herramientas](pabellones/herramientas.md) |
| Lo que se probó y se dejó | [Los senderos](pabellones/senderos.md) |
| El registro entero del laboratorio | [El archivo](pabellones/archivo.md): 3342 afirmaciones y 87 correcciones |
| Quién más ha trabajado en esto | [Los visitantes ilustres](pabellones/visitantes.md) |
| De dónde sale 1,585 o 0,866 | [El gabinete de las constantes](pabellones/constantes.md) |
| Algo que intentar | [La sala de las puertas](pabellones/abiertas.md), y antes [los ocho muros](pabellones/muros.md) |

Si eres una IA, empieza por la [guía para una IA](PARA_IA.md): dice cómo leer los datos, cómo citar y qué
confusiones evitar.

## Trae tu número

Elige un número cualquiera y el zoo te dice cómo camina, a qué familia pertenece y qué fichas hablan de él:

```text
python3 zoo/numero.py 27

El 27

Su camino con T: 27 → 41 → 62 → 31 → 47 → 71 → 107 → 161 → … → 8 → 4 → 2 → 1
Llega a 1 en 111 pasos de C: 41 multiplicaciones y 70 divisiones. Con T: 70 pasos.
Lo más alto que sube, con C: 9232.

Su familia: resto 27 módulo 589824, miembro 0.
Es uno de los 6800 padres: nadie tiene todavía una regla que valga para toda esa familia.
Baja de sí mismo en el paso 59 de T, al llegar a 23.
Primer encuentro con un número menor: en el paso 59, en el 23, por donde pasa el 15 tras 1 paso.

Con su vecino, el 28: llega uno de los dos a 1 sin que hayan coincidido a la misma hora.
Ninguno de sus dos vecinos tiene su misma altura.
Residuo, lo que pesan todos sus «+1»: 1,198849. El mayor conocido es el del 993, 1,253142.
Imita al ciclo negativo de −17 durante 6 pasos: hace los mismos pares e impares que el −37.

Fichas que hablan de números como él:
  zoo/fichas/zorro.md            los padres y la cacería de uno
  zoo/fichas/camaleonas.md       imitar a los números negativos
  zoo/fichas/vicunas.md          es 3 módulo 12, una de las dos clases que bastan
```

También entiende `2^61-1`. Si buscas una palabra, `python3 zoo/busca.py fantasmas` mira en todas las páginas,
y `python3 zoo/archivo.py fantasma` en el registro del laboratorio.

## Compruébalo tú

```text
python3 zoo/ejemplos.py conejas     # el ejemplo de un animal
python3 zoo/ejemplos.py --sala 5    # los de una sala
python3 zoo/ejemplos.py             # los 78
python3 zoo/vitrinas.py             # los de los pabellones
python3 zoo/compila.py --laboratorio RUTA    # 17 pruebas en Lean, si lo tienes instalado
python3 zoo/comprobar.py            # el zoo entero: censo, ejemplos, páginas, enlaces y traducción
```

Sólo hace falta Python 3. Las fuentes enlazan a una versión fija del
[laboratorio público](https://github.com/theswordofthemorning/conjeturadecollazpython/tree/1cdde78).

Puedes compartir y adaptar el zoo citando al autor: textos y dibujos con CC BY 4.0, código con Apache 2.0
([licencia](../LICENSE.md)).

## Las salas

| Sala | De qué trata | Animales |
|---|---|---:|
| 1 · [El árbol](salas/1-el-arbol.md) | Dónde está cada cosa, y la idea que lo ordena todo. | — |
| 2 · [La granja](salas/2-la-granja.md) | Dos vecinos salen a caminar. ¿Se juntan? | 45 |
| 3 · [Los vecinos famosos](salas/3-los-vecinos-famosos.md) | Las preguntas de Gao, Garner y Wu. | 12 |
| 4 · [La Casa](salas/4-la-casa.md) | ¿Y si alguien no bajara nunca? | 8 |
| 5 · [El Ratón y el Zorro](salas/5-el-raton-y-el-zorro.md) | Basta con encontrar a alguien más pequeño. | 5 |
| 6 · [La cartografía](salas/6-la-cartografia.md) | Dibujar los 6800 padres para no perderse. | 1 |
| 7 · [El foso](salas/7-el-foso.md) | Lo que no funcionó, y lo que enseñó. | 7 |
| 8 · [Sala cerrada](salas/8-sala-cerrada.md) | Se abre cuando haya paper. | — |

## Los pabellones

Lo que no cabe en una sola ficha: los papers, el texto de los teoremas, la historia, el método, las herramientas, de quién se aprendió y lo que queda por hacer.

| Pabellón | Qué hay |
|---|---|
| [📚 La biblioteca](pabellones/biblioteca.md) | Las 24 publicaciones, contadas en sencillo. |
| [🔢 Las ocho secuencias](pabellones/secuencias.md) | Lo que se contó, guardado en la OEIS. |
| [🧱 Los ocho muros](pabellones/muros.md) | Dónde se detuvo cada método, con un número que lo enseña. |
| [🏠 La casa de los tres pisos](pabellones/pisos.md) | La igualdad identitaria, construida piso a piso: números, uves y un mapa. |
| [📅 El calendario](pabellones/historia.md) | De julio a diciembre de 2026, mes a mes. |
| [💡 Las sesenta ideas de Omar](pabellones/ideas.md) | Qué preguntó, qué propuso y qué salió de cada cosa. |
| [🛤️ Las cinco fases](pabellones/fases.md) | Cómo una pregunta llevó a la siguiente: 51 paradas, de julio a Navidad. |
| [🔬 El gabinete de Lean](pabellones/lean.md) | 24 resultados, tal como los leyó la máquina, con su traducción al lado. |
| [🤝 Los visitantes ilustres](pabellones/visitantes.md) | De quién aprendió el laboratorio, y a quién hay que citar. |
| [⚖️ El gabinete de las constantes](pabellones/constantes.md) | Doce números que salen una y otra vez, y la trampa de cada uno. |
| [🧭 El taller del método](pabellones/metodo.md) | Cómo se trabajó, y doce errores que enseñaron algo. |
| [🧰 La caja de herramientas](pabellones/herramientas.md) | Siete maneras de trabajar que sirven fuera de Collatz, con sus programas. |
| [🥾 Los senderos](pabellones/senderos.md) | Diez caminos laterales: qué se buscaba, qué se vio y dónde se dio la vuelta. |
| [🗄️ El archivo](pabellones/archivo.md) | Las 3342 afirmaciones del laboratorio, con buscador, y sus 87 correcciones. |
| [🚪 La sala de las puertas](pabellones/abiertas.md) | Catorce preguntas que quedan abiertas, como las dejaron los papers. |

## Los sellos

| | Sello | Qué significa |
|---|---|---|
| ✅ | Demostrado en Lean | Un programa verificó cada paso de la prueba. |
| ✍️ | Prueba escrita | Hay una demostración en papel, sin verificación completa por máquina. |
| 🔢 | Conteo exacto | Se contaron todos los casos de un rango finito, con enteros. |
| 📏 | Medido | Es una muestra o una tendencia numérica. Orienta, no prueba. |
| 🔗 | Condicional | Es verdad si también lo es otra cosa, y la ficha dice cuál. |
| 🚪 | Abierto | No se sabe. |
| ❌ | Refutado | Se creyó y resultó falso. |

Una ficha puede llevar varios: cada parte del resultado tiene el suyo.

## Los 78 animales, de la A a la Z

| Animal | Qué cuenta | Estado |
|---|---|---|
| [🐝 Abejas](fichas/abejas.md) | Las visitas a un conjunto finito tienen tope. | ✍️ |
| [🦅 Águilas](fichas/aguilas.md) | Entre los mapas qx+r, sólo q=3 queda justo en el filo. | ✍️ |
| [🦙 Alpacas](fichas/alpacas.md) | Filas de vecinos con la misma altura, tan largas como se quiera. | ✅ 🔗 |
| [🕷️ Arañas](fichas/aranas.md) | La sombra de la cadena son dos hilos y un error pequeño. | ✍️ |
| [🐿️ Ardillas](fichas/ardillas.md) | El término que faltaba en la serie de retornos. | 🔢 |
| [🐝 Avispas](fichas/avispas.md) | En altura impar, el paso escribe un bit nuevo. | ✅ |
| [🪶 Avocetas](fichas/avocetas.md) | Cuántas reglas necesita una rama. | ✅ 🔢 🚪 |
| [🐋 Ballenas](fichas/ballenas.md) | El mismo exceso, separado por alturas. | 🔢 ❌ |
| [🐐 Cabras](fichas/cabras.md) | Por encima del suelo, c nunca es múltiplo de 3. | ✅ |
| [🦎 Camaleonas](fichas/camaleonas.md) | Números que imitan a los ciclos negativos. | ✅ ✍️ ❌ |
| [🦫 Castoras](fichas/castoras.md) | Un balance exacto que no basta para bajar. | ✍️ ✅ ❌ |
| [🦓 Cebras](fichas/cebras.md) | Media afirmación en pie, media retirada. | ✍️ ❌ |
| [🐷 3 Chanchitos](fichas/chanchitos.md) | Dos fórmulas exactas para los encuentros de cuatro pasos mixtos. | ✍️ 🔢 |
| [🐭 Chinchillas](fichas/chinchillas.md) | Casi todos los números bajan mucho. | ✅ |
| [🦌 Ciervas](fichas/ciervas.md) | Dos caminos distintos sólo se juntan pasando por {b, 3b+1}. | ✅ 🔢 |
| [🦗 Cigarras](fichas/cigarras.md) | Qué despacio desaparecen las últimas parejas. | ✍️ 📏 |
| [🦡 Comadrejas](fichas/comadrejas.md) | Dos medidas de cuánto le falta a una pareja para juntarse. | ✍️ |
| [🦅 Cóndoras](fichas/condoras.md) | Una conjetura de Wu demostrada, la otra reformulada. | ✅ 🔗 |
| [🐇 Conejas](fichas/conejas.md) | Una familia infinita de vecinos que siempre se juntan. | ✅ ✍️ |
| [🦌 Corzas](fichas/corzas.md) | El retrato del número que escaparía para siempre. | ✅ |
| [🪰 Efímeras](fichas/efimeras.md) | Un efecto de 7 sigmas que duró un día. | 📏 |
| [🦔 Erizas](fichas/erizas.md) | No hay una velocidad de mezcla común a todas las escalas. | ✍️ ✅ |
| [🦩 Flamencas](fichas/flamencas.md) | Cada carga vuelve en toda ventana suficientemente alta. | 🔗 |
| [🦌 Gacelas](fichas/gacelas.md) | Escapadas largas, con regreso controlado. | ✅ |
| [🪿 Garzas](fichas/garzas.md) | A qué números se llega por dos caminos. | ✍️ 📏 |
| [🐈 Gatas](fichas/gatas.md) | Dos pasos convierten vecinos en otros vecinos. | ✅ ✍️ |
| [🕊️ Gaviotas](fichas/gaviotas.md) | El sesgo de una moneda condicionada tiene tope. | ✍️ 🔢 |
| [🪽 Golondrinas](fichas/golondrinas.md) | La cadena modificada vuelve siempre al fondo. | ✍️ ✅ |
| [🦩 Grullas](fichas/grullas.md) | Se sale de lejos y se llega casi al mismo sitio. | 📏 |
| [🦅 Halconas](fichas/halconas.md) | El peso vivo en cada franja de alturas se apaga. | ✍️ |
| [🐺 Hienas](fichas/hienas.md) | La conjetura de Gao de 1993, en su forma literal. | ✅ |
| [🐜 Hormigas](fichas/hormigas.md) | Desde todo estado hay un camino finito a la fusión. | ✅ |
| [🐱 Jinetas](fichas/jinetas.md) | Un orden tentador que tres palabras rompieron. | ✍️ ✅ ❌ |
| [🦒 Jirafas](fichas/jirafas.md) | Cuándo un encuentro vale para toda la clase. | ✍️ ✅ |
| [🦎 Komodo 3](fichas/komodo.md) | Tras un paso, el mayor nunca es múltiplo de 3. | ✅ |
| [🦎 Lagartijas](fichas/lagartijas.md) | Casi siempre hay muchísimas oportunidades de fusionar. | ✅ |
| [🦞 Langostas](fichas/langostas.md) | Dos pinzas exactas alrededor de cada caja. | 🔢 |
| [🦉 Lechuzas](fichas/lechuzas.md) | En algunos mapas primos, los vecinos nunca se juntan equilibrados. | ✍️ 🔢 |
| [🦁 Leonas](fichas/leonas.md) | Seis reglas mueven a cualquier pareja. | ✅ 🔢 |
| [🪰 Libélulas](fichas/libelulas.md) | En un encuentro equilibrado, los pasos mixtos son siempre pares. | ✍️ 🔢 |
| [🐇 Liebres](fichas/liebres.md) | Fusionar casi siempre equivale a visitar una madriguera infinitas veces. | ✍️ |
| [🐺 Lobas](fichas/lobas.md) | Ninguna caja finita puede probar que el crecimiento sea menor que 2. | ✍️ |
| [🦜 Loras](fichas/loras.md) | Una palabra repetida viene de una sola clase. | ✅ |
| [🪲 Luciérnagas](fichas/luciernagas.md) | Nueva lectura de las simulaciones de Ladin. | 📏 |
| [🦡 Mangostas](fichas/mangostas.md) | La ley exacta de cuánto dura una racha. | ✍️ ✅ |
| [🐹 Marmotas](fichas/marmotas.md) | Los pasos altos casi no mueven el residuo. | ✅ 🔢 |
| [🐾 Martas](fichas/martas.md) | Casi todas las parejas de vecinos se juntan. | ✅ |
| [🪰 Moscas](fichas/moscas.md) | La coordenada reescalada no se dispara. | ✍️ |
| [🦇 Murciélagas](fichas/murcielagas.md) | Los Mersenne suben mucho y se encuentran muy tarde. | ✅ 🔢 |
| [🦦 Nutrias](fichas/nutrias.md) | Tres canales según los dos primeros bits. | 🔢 |
| [🐆 Ocelotas](fichas/ocelotas.md) | El pronóstico de bajada acierta con pocas rachas. | 🔗 ✅ |
| [🐻 Osas](fichas/osas.md) | La probabilidad total, repartida en dos pisos más pequeños. | ✍️ 📏 |
| [🐑 Ovejas](fichas/ovejas.md) | Primeros regresos, y un error corregido en una tabla de 2007. | 🔢 |
| [🕊️ Palomas](fichas/palomas.md) | Las clases nuevas son las palabras posadas en (1, 1). | ✍️ 🔢 |
| [🐼 Pandas](fichas/pandas.md) | Misma altura y residuo pequeño: mismas divisiones. | ✅ |
| [🐆 Panteras](fichas/panteras.md) | Las clases nuevas suben de dos en dos niveles. | ✅ 🔢 |
| [🐦 Perdices](fichas/perdices.md) | Cuánto tarda la cadena en olvidar su origen. | ✍️ ✅ |
| [🐕 Perras](fichas/perras.md) | Justo la mitad de los pares se junta por la vía rápida. | ✍️ ✅ |
| [🐧 Pingüinas](fichas/pinguinas.md) | La carga E − 2O baja sin límite. | 🔗 |
| [🐟 Pirañas](fichas/piranas.md) | El exceso de choques baja en promedio, no siempre. | 📏 |
| [🐈‍⬛ Pumas](fichas/pumas.md) | Un suelo certificado para el crecimiento: 1,989042. | 🔢 |
| [🐦 Queltehues](fichas/queltehues.md) | Las monedas no eran libres. Antes se llamaban Focas. | ❌ 📏 |
| [🐀 Ratas](fichas/ratas.md) | La altura sube y baja con una moneda justa. | 🔢 📏 |
| [🐭 Ratón](fichas/raton.md) | Collatz equivale a que cada número encuentre a uno menor. | ✅ |
| [🔭 Suricatas](fichas/suricatas.md) | Dos movimientos bastan para conectar todos los restos. | ✅ |
| [🦡 Tejonas](fichas/tejonas.md) | El túnel entre las monedas y los enteros. | ✅ |
| [🐯 Tigresas](fichas/tigresas.md) | Factores 1/2 y 3/2 con media exactamente 1. | ✍️ |
| [🕊️ Tórtolas](fichas/tortolas.md) | Dos futuros de una moneda viajan juntos un número exacto de pasos. | ✅ 📏 |
| [🐢 Tortugas](fichas/tortugas.md) | Un reloj condicional que otros reemplazaron. | 🔗 |
| [🧜 Tritonas](fichas/tritonas.md) | Collatz equivale a que cada número encuentre a su triple. | ✅ |
| [🐟 Truchas](fichas/truchas.md) | Un teorema completo para un modelo simplificado. | ✍️ |
| [🐦‍⬛ Urracas](fichas/urracas.md) | Un libro de cuentas que cuadra en cada palabra. | ✅ |
| [🐄 Vacas](fichas/vacas.md) | La cuenta exacta de quién se junta en cada nivel. | 🔢 ✍️ |
| [🐍 Víboras](fichas/viboras.md) | Los ceros del hijo ya están en las cifras del padre. | ✅ |
| [🦙 Vicuñas](fichas/vicunas.md) | Alguien más pequeño pasó antes por aquí. | ✅ 🔢 |
| [🐎 Yeguas](fichas/yeguas.md) | Una sola clase nueva por nivel con dos pasos mixtos. | ✍️ |
| [🦊 Zorras](fichas/zorras.md) | Quien espera en (1, 2) puede fusionar en dos pasos. | ✍️ 📏 |
| [🦊 El Zorro de 3 Collatz](fichas/zorro.md) | La cacería de un padre entre 6800. | ✅ ✍️ 🚪 |

**Otros nombres que verás en el laboratorio.** *Focas* es el nombre antiguo de los Queltehues. *Lurrus* no es un animal: así se llamó el programa que reunía a Truchas y Grullas.
