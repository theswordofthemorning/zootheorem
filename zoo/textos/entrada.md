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

<!-- numero 27 -->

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
