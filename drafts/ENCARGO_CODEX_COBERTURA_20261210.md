# Encargo propuesto para el laboratorio: qué separa las visitas de un enunciado para todo m

10-12-2026. Lo propone Claude desde zootheorem a pedido del usuario, que se
lo pasa a Codex. El laboratorio solo se leyó; no se escribió nada en él.

## Por qué

La línea de `ESTADO_INVESTIGACION.md` «Tras cuatro divisiones, ≥99,9532 %
reciben visita hasta 18 o en 3b+5 para b≥300» se lee fácilmente como «un
0,05 % queda sin visita». Así la leímos nosotros al principio.

Según `QUINTA_DIVISION.md` y `SALIDAS_DEL_CICLO.md`, en la progresión
m=8ᵇu−5 (b bloques impar–impar–par y cuatro divisiones) **todo** candidato
recibe visita de un menor a más tardar en J=3b+5, antes del descenso. Si la
quinta salida divide, la visita viene de los siete vecinos 13…35. Si es
impar, viene de m+5−2ᵇ y m+5−2^(b+1). El 99,9532 % de
`LIMITE_QUINTA_DIVISION.md` dice *cuándo* llega la primera visita (en los
pasos 0–18 o exactamente en 3b+5), no *si* llega.

**Pedido 0:** confirmar esta lectura y, si es correcta, reescribir esa
línea del estado para que no admita la otra.

## La pregunta

¿Qué falta exactamente entre los resultados de visitas y un enunciado para
todo m sin descenso?

### 1. Mapa de cobertura

Una tabla con cada familia estudiada, definida por la forma de la palabra
de paridades inicial y la condición ternaria. Para cada una:

- lo que vale para **todo** candidato: visita antes del descenso, en qué
  paso y de quién, con sus hipótesis y rangos;
- lo que vale solo **en densidad**, con su intervalo;
- lo que queda abierto.

Cada entrada debe marcar si es prueba (escrita o en Lean), conteo finito
exacto o medición. Como mínimo deberían estar `QUINTA_DIVISION`,
`SALIDAS_DEL_CICLO`, `VISITA_CONSTRUIDA`, `CUENCAS_Y_VECINOS`,
`RAMPAS_SIN_TOPE`, `UNA_DIVISION`, `SEGUNDA_SUBIDA` y
`RAMPAS_LARGAS_DEL_CUARTO`.

Si el criterio finito de `SALIDAS_DEL_CICLO` lo permite, añadir una cifra.
Para k = 10, 15, 20, …, sea D(k) la densidad de las clases módulo 2ᵏ (y 3ʲ
donde haga falta) que no quedan cubiertas por la unión de dos conjuntos:

- las clases que descienden en k pasos (Terras);
- las clases donde todo miembro recibe visita antes del descenso.

Comparar D(k) con el resto que deja Terras solo. Así se ve si las visitas
achican lo abierto más rápido que el descenso.

### 2. La rampa de unos

El caso más difícil que vimos es m≡−1 mod 2ᵗ con 3|m. Según
`RAMPAS_SIN_TOPE`, entre el 97,03 % y el 97,83 % sobrevive a todos los
menores durante la rampa.

- ¿Qué pasa con ellos después de la rampa y antes del descenso, de modo
  uniforme en t?
- ¿Hay una subfamilia de densidad positiva donde todo candidato recibe
  visita antes del descenso para todo t grande, como ocurre con la
  progresión de −5?
- `RAMPAS_LARGAS_DEL_CUARTO` da fracciones para t = 18, 19 y 150. Falta la
  ley cuando t→∞.

### 3. ¿Puede un argumento por clases llegar a «todos»?

La progresión de −5 se cierra por clases aunque su límite 2-ádico, −5, es
un entero negativo en ciclo. El límite de la rampa de unos es −1, punto fijo
de T. ¿Pasa lo mismo con ella?

- **Si no se cierra:** mostrar la obstrucción. Por ejemplo, probar que para
  cada K hay clases módulo 2ᴷ·3ᴶ dentro de la familia con miembros sin
  visita equilibrada antes del descenso. Eso probaría que las clases solas
  no bastan y que hace falta información de tamaño, como en el plazo
  uniforme de Ocelotas. Indicar qué información.
- **Si se cierra:** explicar qué diferencia a −1 de −5 en este método.

### 4. Excepciones de los resultados en densidad

Para cada resultado «en densidad» de la tabla, decir en cuál de estos
casos está su conjunto de excepciones:

- (a) vacío, con prueba;
- (b) no vacío, con un ejemplo explícito de m;
- (c) desconocido.

Los m explícitos son el dato más útil.

## Entrega

- Una nota en la carpeta de revisión (por ejemplo
  `COBERTURA_DE_VISITAS.md`) con la tabla y un programa que reproduzca el
  censo. Lean solo donde sea barato.
- Commit cuando Codex lo considere listo. Desde zootheorem solo se puede
  citar o archivar lo que está en un commit del laboratorio. El último
  commit es `25eb691`, del 23-11; desde entonces todo está sin commit,
  incluido `PLAZO_UNIFORME`, que iría en la versión 2 de Ocelotas.

## Condiciones

- Distinguir prueba, conteo finito exacto y medición. Conservar las
  hipótesis (b≥300, 3|m, restos ternarios) y los rangos.
- Ningún enunciado universal sin la cadena completa.
- Primero Zenodo, después OEIS si corresponde y al final el push.
