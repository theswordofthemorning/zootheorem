<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# Sala 2 · La granja

[English](../en/rooms/2-the-farm.md)

*Dos vecinos salen a caminar. ¿Se juntan?*

Aquí se estudian parejas de números vecinos, n y n+1, que caminan a la vez. La pregunta es si algún día pisan el mismo número en el mismo paso.

Esta sala está junto al árbol de padres, no dentro. Sus ramas son **clases de restos** módulo 2^k: cada bit nuevo es una generación.

## El corral de la fusión

Encuentros que se pueden escribir y contar a mano.

| Animal | Qué cuenta | Estado |
|---|---|---|
| [🦌 Ciervas](../fichas/ciervas.md) | Dos caminos distintos sólo se juntan pasando por {b, 3b+1}. | ✅ 🔢 |
| [🐇 Conejas](../fichas/conejas.md) | Una familia infinita de vecinos que siempre se juntan. | ✅ ✍️ |
| [🐎 Yeguas](../fichas/yeguas.md) | Una sola clase nueva por nivel con dos pasos mixtos. | ✍️ |
| [🦡 Comadrejas](../fichas/comadrejas.md) | Dos medidas de cuánto le falta a una pareja para juntarse. | ✍️ |
| [🐕 Perras](../fichas/perras.md) | Justo la mitad de los pares se junta por la vía rápida. | ✍️ ✅ |
| [🐈 Gatas](../fichas/gatas.md) | Dos pasos convierten vecinos en otros vecinos. | ✅ ✍️ |
| [🦒 Jirafas](../fichas/jirafas.md) | Cuándo un encuentro vale para toda la clase. | ✍️ ✅ |
| [🐷 3 Chanchitos](../fichas/chanchitos.md) | Dos fórmulas exactas para los encuentros de cuatro pasos mixtos. | ✍️ 🔢 |
| [🦎 Komodo 3](../fichas/komodo.md) | Tras un paso, el mayor nunca es múltiplo de 3. | ✅ |
| [🐆 Panteras](../fichas/panteras.md) | Las clases nuevas suben de dos en dos niveles. | ✅ 🔢 |
| [🐄 Vacas](../fichas/vacas.md) | La cuenta exacta de quién se junta en cada nivel. | 🔢 ✍️ |
| [🐻 Osas](../fichas/osas.md) | La probabilidad total, repartida en dos pisos más pequeños. | ✍️ 📏 |
| [🐿️ Ardillas](../fichas/ardillas.md) | El término que faltaba en la serie de retornos. | 🔢 |
| [🦦 Nutrias](../fichas/nutrias.md) | Tres canales según los dos primeros bits. | 🔢 |
| [🪿 Garzas](../fichas/garzas.md) | A qué números se llega por dos caminos. | ✍️ 📏 |
| [🪰 Libélulas](../fichas/libelulas.md) | En un encuentro equilibrado, los pasos mixtos son siempre pares. | ✍️ 🔢 |

## La cadena

Las Leonas resumen a cualquier pareja en un estado (k, c). Los demás animales de este patio estudian cómo se mueve ese estado.

| Animal | Qué cuenta | Estado |
|---|---|---|
| [🦁 Leonas](../fichas/leonas.md) | Seis reglas mueven a cualquier pareja. | ✅ 🔢 |
| [🐯 Tigresas](../fichas/tigresas.md) | Factores 1/2 y 3/2 con media exactamente 1. | ✍️ |
| [🕷️ Arañas](../fichas/aranas.md) | La sombra de la cadena son dos hilos y un error pequeño. | ✍️ |
| [🪰 Moscas](../fichas/moscas.md) | La coordenada reescalada no se dispara. | ✍️ |
| [🕊️ Palomas](../fichas/palomas.md) | Las clases nuevas son las palabras posadas en (1, 1). | ✍️ 🔢 |
| [🐜 Hormigas](../fichas/hormigas.md) | Desde todo estado hay un camino finito a la fusión. | ✅ |
| [🐝 Abejas](../fichas/abejas.md) | Las visitas a un conjunto finito tienen tope. | ✍️ |
| [🦅 Halconas](../fichas/halconas.md) | El peso vivo en cada franja de alturas se apaga. | ✍️ |
| [🪽 Golondrinas](../fichas/golondrinas.md) | La cadena modificada vuelve siempre al fondo. | ✍️ ✅ |
| [🦅 Águilas](../fichas/aguilas.md) | Entre los mapas qx+r, sólo q=3 queda justo en el filo. | ✍️ |
| [🦉 Lechuzas](../fichas/lechuzas.md) | En algunos mapas primos, los vecinos nunca se juntan equilibrados. | ✍️ 🔢 |
| [🐇 Liebres](../fichas/liebres.md) | Fusionar casi siempre equivale a visitar una madriguera infinitas veces. | ✍️ |
| [🐦‍⬛ Urracas](../fichas/urracas.md) | Un libro de cuentas que cuadra en cada palabra. | ✅ |
| [🐐 Cabras](../fichas/cabras.md) | Por encima del suelo, c nunca es múltiplo de 3. | ✅ |
| [🐀 Ratas](../fichas/ratas.md) | La altura sube y baja con una moneda justa. | 🔢 📏 |
| [🦊 Zorras](../fichas/zorras.md) | Quien espera en (1, 2) puede fusionar en dos pasos. | ✍️ 📏 |
| [🐺 Lobas](../fichas/lobas.md) | Ninguna caja finita puede probar que el crecimiento sea menor que 2. | ✍️ |
| [🐈‍⬛ Pumas](../fichas/pumas.md) | Un suelo certificado para el crecimiento: 1,989042. | 🔢 |
| [🦞 Langostas](../fichas/langostas.md) | Dos pinzas exactas alrededor de cada caja. | 🔢 |
| [🐑 Ovejas](../fichas/ovejas.md) | Primeros regresos, y un error corregido en una tabla de 2007. | 🔢 |

## Los puentes

Herramientas de la ruta antigua, la que intentaba pasar de un modelo sencillo a la cadena real. Siguen siendo válidas en lo que dicen. Su programa principal se llamó **Lurrus** y reunía a Truchas y Grullas.

| Animal | Qué cuenta | Estado |
|---|---|---|
| [🕊️ Tórtolas](../fichas/tortolas.md) | Dos futuros de una moneda viajan juntos un número exacto de pasos. | ✅ 📏 |
| [🐝 Avispas](../fichas/avispas.md) | En altura impar, el paso escribe un bit nuevo. | ✅ |
| [🐍 Víboras](../fichas/viboras.md) | Los ceros del hijo ya están en las cifras del padre. | ✅ |
| [🦜 Loras](../fichas/loras.md) | Una palabra repetida viene de una sola clase. | ✅ |
| [🔭 Suricatas](../fichas/suricatas.md) | Dos movimientos bastan para conectar todos los restos. | ✅ |
| [🕊️ Gaviotas](../fichas/gaviotas.md) | El sesgo de una moneda condicionada tiene tope. | ✍️ 🔢 |
| [🐟 Truchas](../fichas/truchas.md) | Un teorema completo para un modelo simplificado. | ✍️ |
| [🦩 Grullas](../fichas/grullas.md) | Se sale de lejos y se llega casi al mismo sitio. | 📏 |
| [🪰 Efímeras](../fichas/efimeras.md) | Un efecto de 7 sigmas que duró un día. | 📏 |

Los signos de estado se explican en el [índice](../README.md#los-sellos).

Para repetir los ejemplos de esta sala:

```text
python3 zoo/ejemplos.py --sala 2
```

← [Sala 1 · El árbol](1-el-arbol.md) · [Índice](../README.md) · [Sala 3 · Los vecinos famosos](3-los-vecinos-famosos.md) →
