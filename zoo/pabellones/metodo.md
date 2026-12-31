<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🧭 El taller del método

[English](../en/pavilions/method.md)

*The method workshop. How the work was done, and twelve mistakes that taught something.*

**Cómo se trabajó, y doce errores que enseñaron algo.**

Sirve para dos cosas: para entender por qué hay que fiarse de un resultado del zoo, y para copiar la forma de trabajar en otro problema.

La segunda mitad es la parte más útil: doce cosas que se creyeron y eran falsas.

Para repetir los ejemplos de esta página:

```text
python3 zoo/vitrinas.py metodo
```

## Quién hizo qué

Omar Said puso las preguntas, las imágenes y el rumbo. Los programas y las pruebas se escribieron con ayuda de inteligencia artificial: Claude, de Anthropic, y ChatGPT y Codex, de OpenAI. Cada paper lo declara.

En los documentos de diciembre, Codex firma como **Astra**. Desde el 20 de diciembre hubo dos: Codex A y **Codex B**, que llevó la fase 5.

Por eso el zoo separa dos cosas. Las [ideas de Omar](ideas.md) están con su nombre. Lo que se demostró con ellas lleva su sello y su archivo.

Fuente: [`MapaDeAportacionesEInvestigaciones.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/MapaDeAportacionesEInvestigaciones.md), [`fase5.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/fase5.md)

## Tres miradas sobre cada cuenta

Un resultado se contrasta de tres maneras: con una **deducción**, con un **cálculo aparte** y con una **comparación**.

Las tres fallan de formas distintas. Una deducción puede olvidar una hipótesis. Un programa puede tener un error. Una comparación puede confundir dos mapas. Es raro que las tres se equivoquen igual.

La idea: [O03 · Tres miradas sobre cada cuenta](ideas.md#o03--tres-miradas-sobre-cada-cuenta) · Fuente: [`derivados.md.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/archivo/contexto_20260913/derivados.md.txt)

## Tres preguntas antes de celebrar

Son del 15 de diciembre. Se responden juntas en cada paso:

- **¿Hablamos siempre del mismo número?** Juntar propiedades de números distintos no hace un número que las tenga todas.
- **¿Dónde bastaría para cerrar?** Se dice qué cota haría falta, con qué constantes y desde dónde.
- **Si saliera, ¿qué familias infinitas quedarían resueltas?** Si la respuesta es «ninguna», se escribe así.

La idea: [O31 · Tres preguntas en cada paso](ideas.md#o31--tres-preguntas-en-cada-paso) · Fuente: [`FASE_3_EL_ZORRO_DE_3_COLLATZ.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_3_EL_ZORRO_DE_3_COLLATZ.md)

## Seis niveles

La misma pregunta se puede mirar desde seis alturas. Se elige una, y al volver hay que seguir hablando del mismo número.

| Nivel | Qué se mira | Qué se pregunta |
|---|---|---|
| 0 · Cajón | Una pareja | ¿Dónde se juntan? |
| 1 · Casa | Un padre | ¿Qué vale para todos sus miembros? |
| 2 · Barrio | Padres con algo en común | ¿Qué se puede trasladar de uno a otro? |
| 3 · Ciudad | Los 6800 padres | ¿Dónde está el peor? |
| 4 · Planeta | Números negativos y 2-ádicos | ¿Qué se pierde al mirar sólo un trozo? |
| 5 · Especie | Mapas hermanos: 3n − 1 y 5n + 1 | ¿Qué tiene de especial 3n + 1? |

La idea: [O34 · Seis niveles de abstracción](ideas.md#o34--seis-niveles-de-abstracción) · Fuente: [`FASE_4_NIVELES_DE_ABSTRACCION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_4_NIVELES_DE_ABSTRACCION.md)

## La caja de cambios

No todo pide el mismo esfuerzo. Omar propuso cinco marchas:

| Marcha | Qué se hace |
|---|---|
| 1ª | Prueba en Lean |
| 2ª | Dos recuentos exactos, hechos por separado |
| 3ª | Ensayo amplio |
| 4ª | Exploración breve |
| 5ª | Lectura y analogía |

Y tres reglas. Tras 3 muros seguidos, se sube de nivel. Una sorpresa obliga a poner la 3ª en el paso siguiente. Y a la 1ª sólo se entra con un ensayo favorable en la mano.

La idea: [O35 · La caja de cambios](ideas.md#o35--la-caja-de-cambios) · Fuente: [`FASE_4_NIVELES_DE_ABSTRACCION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_4_NIVELES_DE_ABSTRACCION.md), [`BALANCE.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/BALANCE.md)

## La pregunta de la fase 5

Omar la escribió así:

> Si Collatz fuera falsa, ¿qué aspecto tendría que tener nuestra carretera para respetar simultáneamente todo lo que ya hemos demostrado?

Se convirtió en cinco pasos: fijar el número *m* que fallaría, seguir lo que está obligado a cumplir, trabajar hacia atrás desde lo que lo descartaría, mirar el cruce de las dos listas e intentar refutar el enlace. Refutar quiere decir buscar en el propio laboratorio un caso que cumpla lo supuesto y no la conclusión.

La idea: [O37 · La carretera de los nueves](ideas.md#o37--la-carretera-de-los-nueves) · Fuente: [`fase5.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/fase5.md)

## El registro

Cada afirmación se apuntó con su estado y con el programa o la prueba que la sostiene. El registro del 20 de diciembre tiene 3342 afirmaciones: 2511 demostradas, 807 medidas, 13 conjeturadas y 11 refutadas. Otra tabla guarda 87 correcciones: lo que se creía, por qué era falso y qué se aprendió.

También se clasificaron los caminos probados. Son quince métodos: paridades y fórmula afín, reunión con un menor, reformulaciones, imitación de ciclos negativos, repetición y fuga, ciclos positivos, densidad y cobertura, excursiones y continuaciones inversas, comparación de multiplicadores, reescritura y satisfacibilidad, mapas de control, red de encuentros, plazos y cobertura, finitud y transporte, y contraste con otros trabajos.

Fuente: [`registro.json`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/combinado/registro.json), [`README.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/combinado/README.md)

## Doce errores que enseñaron algo

El número es el que llevan en el registro de correcciones del laboratorio, que tiene 87. Las otras 75 están en [el archivo](archivo.md#las-87-correcciones).

### La constante del coral

*Corrección 4*

**Se creía.** El dibujo del coral daba 1,7345 divisiones por cada multiplicación, y parecía una constante.

**Era falso.** Era el valor de una sola muestra. Al agrandarla, la cifra se movió.

> **Qué se aprendió.** Antes de llamar constante a un número medido, cambia el tamaño de la muestra.

### La constante del otro mapa

*Corrección 6*

**Se creía.** 6,952 era la constante de parada del mapa clásico.

**Era falso.** Es la del atajo T. La de C es 10,428.

> **Qué se aprendió.** Toda constante lleva al lado el nombre de su mapa.

[🦌 Ciervas](../fichas/ciervas.md)

### Los patrones que faltaban

*Corrección 7*

**Se creía.** Cada resto módulo 2^k tiene su propio patrón de pares e impares, también con el mapa clásico C.

**Era falso.** Sólo pasa con T. Con C, después de un impar viene siempre un par, y los patrones son muchos menos: los números de Fibonacci.

```text
    k    restos   patrones con T   patrones con C
    4        16               16                8
    8       256              256               55
   12      4096             4096              377
Los de C son 8, 55 y 377: números de Fibonacci.
```

> **Qué se aprendió.** Las comprobaciones van antes que el dibujo.

[🐄 Vacas](../fichas/vacas.md)

### El límite que se movía

*Corrección 14*

**Se creía.** Un ajuste decía que la parte de vecinos que se juntan se pararía en 0,594.

**Era falso.** Con un dato más, el mismo ajuste decía 0,606. El límite verdadero resultó ser 1.

> **Qué se aprendió.** Un ajuste que cambia cada vez que llega un dato mide la muestra, no el límite.

[🐾 Martas](../fichas/martas.md)

### El 10 no llega a 20

*Corrección 16*

**Se creía.** Una desigualdad sobre la altura máxima de los caminos valía para todo n.

**Era falso.** Faltaba decir «n impar». El 10 sube hasta 16, y necesitaría llegar a 20. Los 243 récords publicados la cumplían todos.

```text
El 10: 10 → 5 → 16 → 8 → 4 → 2 → 1. Sube hasta 16, y la fórmula pedía 20.
Hasta 100000 la fórmula falla en 28325 pares y en ningún impar mayor que 1.
```

> **Qué se aprendió.** Los extremos confirman. Los controles refutan.

### Un listón demasiado bajo

*Corrección 25*

**Se creía.** La condición de Everett pedía más de 0,7369 divisiones por multiplicación.

**Era falso.** Pide más de 1,73697. Y tampoco basta con pasar el equilibrio: el 7 lo pasa y acaba en 8.

```text
De 3 a 20000, 17433 números pasan en algún momento el listón equivocado, 0,7369, sin estar por
  debajo de donde salieron. El primero es el 3:
3 → 10 → 5: una multiplicación y una división, y 5 es mayor que 3.
```

> **Qué se aprendió.** Una condición que garantiza algo tiene que ser más exigente que el límite exacto, nunca más floja.

[🦓 Cebras](../fichas/cebras.md)

### El número que nos convenía

*Corrección 26*

**Se creía.** Un ciclo nuevo tendría al menos 217976794617 pasos, según un artículo revisado.

**Era falso.** Se copió bien, y la cifra pedía un rango de comprobación que nadie tiene. Con el récord real salen 114208327604.

> **Qué se aprendió.** Revisa con la misma dureza los números que te favorecen.

### El 4 llega antes

*Corrección 30*

**Se creía.** 8k + 4 y 8k + 5 tardan lo mismo en llegar a 1, para todo k.

**Era falso.** Con k = 0 falla: el 4 llega a 1 antes de encontrarse con el 5. Encontrarse, sí se encuentran siempre.

```text
    4 y 5    alturas 2 y 5
   12 y 13   alturas 9 y 9
   20 y 21   alturas 7 y 7
   28 y 29   alturas 18 y 18
Sólo falla la primera. De k = 1 a 4999 coinciden todas, y las dos se encuentran siempre en 6k +
  4.
```

> **Qué se aprendió.** Los enunciados «para todo» se rompen en los números pequeños.

[🦒 Jirafas](../fichas/jirafas.md)

### Un récord con dueño

*Corrección 34*

**Se creía.** La fila de 120 números seguidos con la misma altura era un hallazgo del laboratorio.

**Era falso.** Wu la había publicado décadas antes.

```text
De 136696632 a 136696751: 120 números seguidos, todos con altura 247.
El de antes tiene altura 291 y el de después, 102.
```

> **Qué se aprendió.** Antes de apuntarte un récord, mira hasta dónde llegaron los demás.

[🦙 Alpacas](../fichas/alpacas.md) · [🦅 Cóndoras](../fichas/condoras.md)

### El lema ya era de Gao

*Corrección 41*

**Se creía.** El lema que alarga los encuentros era «elemental, demostrado aquí».

**Era falso.** Es de Gao, de 1993, hasta con la misma letra. Lo encontró una revisión externa.

> **Qué se aprendió.** También lo elemental se busca en la literatura.

[🦒 Jirafas](../fichas/jirafas.md) · [🐺 Hienas](../fichas/hienas.md)

### El programa que nunca corrió

*Corrección 42*

**Se creía.** Un programa publicaba sus resultados.

**Era falso.** Tenía dos comillas sin cerrar. Nunca se había ejecutado en esa versión.

> **Qué se aprendió.** Un resultado escrito no es un resultado ejecutado.

### Quedarse sin tiempo

*Corrección 81*

**Se creía.** Si una búsqueda agota su tope de pasos, ha encontrado un contraejemplo.

**Era falso.** El 3 llega a 1, y con un tope de un solo paso también lo agota.

> **Qué se aprendió.** Quedarse sin tiempo se llama «no concluyente».

---

← [⚖️ El gabinete de las constantes](constantes.md) · [Índice](../README.md#los-pabellones) · [🧰 La caja de herramientas](herramientas.md) →
