# La igualdad identitaria convierte lo infinito en finito

22 de diciembre de 2026 · la tesis de Omar, con la evidencia de la Fase 5 ·
documentado por Claude

**Estados usados en esta nota.**
- *Lean*: teorema verificado en Lean. El 22-12 se revisaron sus dependencias
  y solo usa los axiomas estándar.
- *Conteo exacto*: cálculo finito hecho por programas.
- *Tesis*: lectura de Omar sobre el conjunto de los resultados. No es un
  teorema.

## La tesis, en palabras de Omar

Mensaje del 22-12-2026, con la ortografía corregida:

> «Este es nuestro último intento (y espero que sea el último en verdad). Me
> voy con la satisfacción de que hice mi mejor intento. Como está
> demostrado, a Collatz se llega de "cualquier forma X" y siempre aparece el
> muro "Y" (condicionado al infinito). La red de 45 es un buen método; no
> digo que el mejor a la fecha, pero está bien currado como cualquier otro.
> Aquí lo importante es la igualdad identitaria, que hace básicamente una
> cosa: convierte lo infinito en finito. Si logra hacer eso, Collatz no se
> resuelve, pero queda drásticamente reducido. Dentro de esa reducción, y a
> la vez que surge la reducción, surge también como consecuencia la
> respuesta: la comprobación, el contraejemplo o la resolución que sea.»

En tres puntos:

1. **Cualquier forma X lleva a un muro Y.** Cada reformulación de Collatz
   avanza hasta que aparece un muro, y el muro siempre depende de algo
   infinito.
2. **La red de 45 es un método más.** Está bien trabajada, pero no es la
   idea central.
3. **La idea central es la igualdad identitaria.** Dos números son iguales
   si sus órbitas se encuentran. Esa igualdad convierte lo infinito en
   finito. La respuesta aparece dentro de la reducción misma.

Los papers del 22-12 no lo dicen así: *Where the methods stop*
([10.5281/zenodo.25530793](https://doi.org/10.5281/zenodo.25530793)) y
*Three floors of Collatz identity*
([10.5281/zenodo.25530845](https://doi.org/10.5281/zenodo.25530845)). Por
eso queda registrado aquí.

## Dónde la igualdad ya convirtió lo infinito en finito

Posiciones en el árbol: raíz (todos los enteros positivos) → 589824
familias → 6800 padres P_r(t) = r + 589824t → subfamilias (t fijo módulo
2^b·3^h).

| Lo que era infinito | En qué se convirtió | Estado | Fuente |
|---|---|---|---|
| Todos los enteros de la raíz | Un certificado módulo 589824 da un socio menor en 583009 familias (98,84457 %). Quedan 6815 familias; Fase 4 resuelve 15 y quedan 6800 padres. | Lean (el certificado) | Ratón, [10.5281/zenodo.25173189](https://doi.org/10.5281/zenodo.25173189); Fase 4, [10.5281/zenodo.25471307](https://doi.org/10.5281/zenodo.25471307) |
| Encuentros en fechas cualesquiera | En los 6800 padres, la igualdad se genera con enlaces de a lo más 45 pasos por lado. El 45 es exacto: con 44 falla. | Lean | Pisos, teorema 3.3 |
| La prueba de que 45 basta | Un recubrimiento finito: los 5090 padres ligeros alcanzan, entre las fechas 16 y 44, todo número no múltiplo de 3 salvo una progresión. Esa progresión la cubre la V excepcional. | Lean | Pisos, teorema 3.4 |
| 6800 sucesiones infinitas de mínimos (una por padre) | 39 patrones, cada uno con un desplazamiento único. 39 es el mínimo posible. | Lean | Pisos, teorema 3.1 |
| El futuro completo de una órbita | Un lazo cerrado en el mapa, con coordenadas (altura, impares). | Lean | Pisos, teorema 4.5 |
| Los puntos más profundos del mapa | Si 3^26 divide a z+1, ningún viajero llega a z en menos de 25 pasos. Un viajero explícito del padre 589759 llega en exactamente 25. | Lean | Pisos, teorema 4.8 |

## Cómo surge la respuesta dentro de la reducción

Esta es la parte de la tesis que los teoremas del mapa ya muestran. El lazo
cerrado que hace la reducción es finito, y en sus coordenadas trae el
veredicto (Pisos, teoremas 4.5 y 4.6, Lean):

- **Lazo (2,1): la comprobación.** El viajero llega a 1, porque (2,1) es
  el ciclo 1 → 2 → 1.
- **Un lazo (h, w) con h > 0 que no sea múltiplo de (2,1): el
  contraejemplo.** La órbita termina en un ciclo de largo h con w pasos
  impares, distinto de 1 → 2 → 1.
  - Los múltiplos (2k, k) no cuentan: son el mismo ciclo 1 → 2 → 1
    recorrido k veces.
  - Prueba escrita: en un ciclo, 2^h es el producto de los factores
    3 + 1/x sobre sus pasos impares. Si h = 2w, entonces 4 ≤ 3 + 1/m, donde
    m es el menor impar del ciclo. Así m = 1.
- **Solo lazos (0,0): el caso que queda.** La órbita nunca se repite. Es el
  único caso infinito, y ahí vive el muro Y de esta fase.
- **Un certificado corto.** Un lazo de a lo más 81 enlaces con altura
  distinta de cero ya demuestra que el viajero llega a 1.
  - Cada enlace cambia la altura en 45 a lo más, así que la altura del lazo
    es a lo más 81·45 = 3645.
  - En Lean se comprueba que no hay ciclos clásicos de largo hasta 5947
    por encima de 4.

O sea, la reducción y la respuesta aparecen juntas: el mismo objeto finito
hace las dos cosas. Así lo dijo Omar.

## El muro Y de esta fase: dónde queda el infinito

- **Cadenas sin tope (Lean).** Cada enlace es finito, pero su número no
  está acotado.
  - Posición: raíz → padre 156507 → subfamilia t = 3204017810 + 2^44·3^29·n.
  - Para cada k hay en ella un viajero de la clase del 27 que necesita más
    de k enlaces para llegar al 27.
  - Pisos, observación 3.7.
- **La pregunta que queda (Lean).** La red de 45 tiene una sola clase si y
  solo si Collatz es cierta. Las piezas finitas suman de nuevo la misma
  pregunta infinita.
- **Órbitas que nunca se repiten.** El mapa solo ve lazos (0,0) y ningún
  lazo finito certifica ese caso.
- **Sin plazo común.** Fase 4, resultado F4-295.
- **Ocho formas X con su muro Y.** Están en *Where the methods stop*, cada
  una con su testigo numérico. Doan, en otro trabajo, describe cinco muros
  parecidos. Este patrón es la base de la tesis 1. Es una observación sobre
  los métodos probados, no un teorema.

## Qué es y qué no es

- **Es** una reducción exacta y verificada. La respuesta queda codificada en
  objetos finitos: los lazos del mapa.
- **No es** una prueba de Collatz. Que la red de 45 tenga una sola clase
  sigue abierto y equivale a Collatz.
- **Tesis de Omar** es que a Collatz se llega de cualquier forma X y siempre
  aparece un muro Y. También lo es que la respuesta surgirá junto con la
  reducción. Los resultados de arriba muestran la segunda parte en el mapa,
  pero solo en los casos con lazo no nulo.

## Cierre

El 22-12-2026 Omar declaró que la Fase 5 es el último intento de la
investigación. Esa fase reúne la igualdad identitaria, la red de 45 y la
cartografía. Omar se va con la satisfacción de haber hecho su mejor
intento.

**Lo publicado** (todo en Zenodo; índice en
[zenodo/LEEME.md](../zenodo/LEEME.md)):
- Ratón (25173189), Gatas y Ratón (25220569) y el Zorro (25330581);
- Fase 4 (25471307) y los cinco preprints del 21-12;
- los dos de la Fase 5: 25530793 y 25530845.

**Si alguien quiere seguir**, hay dos puntas abiertas:
- Por qué las cadenas largas de la red de 45 siempre terminan cerrando:
  ese es el muro de esta fase.
- Cómo distinguir en el mapa un contacto con una rama nueva de uno que solo
  repite una cola conocida. La pregunta es de Codex B.
