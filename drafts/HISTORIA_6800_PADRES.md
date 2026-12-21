# Historia de los 6800 padres

20 de diciembre de 2026 · resumen de Claude para Omar

**Fuentes** (rutas dentro del laboratorio):
- `depuracion/zorro20261213/QUINCE_MENOS.md`
- `FASE_3_EL_ZORRO_DE_3_COLLATZ.md`
- en `depuracion/fase4_20261218/`: el registro de tandas `tandas.json`, `ESTADO.md` y `LIMITE_RELOJ.md`

**Horas:** son de Chile y aproximadas. Corresponden a la primera mención de cada tanda en los registros de sesión de Astra.

**Estado:** se copia de cada tanda.
- *Demostrado*: prueba, en Lean o en papel.
- *Medido*: cuenta hecha con programas.

## Dónde están en el árbol

- **Raíz:** todos los enteros positivos.
- **Las 589824 familias:** se fija n módulo 589824 = 9·2¹⁶, es decir, 16 generaciones binarias y 2 ternarias.
- **Un padre:** una de esas familias que sigue pendiente, n = r + 589824t con t ≥ 0.
- **Una subfamilia de 373 bits** (en el laboratorio, «casilla»): además se fija t módulo 2³⁷³, o sea, 373 generaciones binarias debajo del padre. Cada padre tiene 2³⁷³ subfamilias.
- **Con 14 tritos:** también se fija t módulo 3¹⁴, que son 14 generaciones ternarias más.
- **Subfamilia cerrada:** todo miembro mayor que 1 se junta con un positivo menor. Es la ley de Omar dentro de ella.
- **Cobertura de un padre:** la fracción de sus subfamilias que están cerradas. Aquí se cuenta al revés, en **partes por mil millones que quedan abiertas** en el peor padre.
- **La meta, «el 9»:** 99,99999 %, o sea, bajar de 100 partes por mil millones.

## Antes de la fase 4: de 589824 familias a 6800 padres

| Cuándo | Qué pasó | Familias abiertas | Estado |
|---|---|---:|---|
| Fase 2, Ratón | El certificado de clases deja 6815 familias abiertas y cierra el 98,84457 %. Es el paper de Ratón. | 6815 | Lean |
| Inicio de la fase 3 | «Quince restos menos» cierra 15 familias más, hasta el 98,84711 %. Desde aquí son los 6800 padres. | 6800 | Lean |
| Fase 3, el Zorro (13-12 a 18-12) | La meta era «pasar de 6800 a 6799» empezando por el padre 212383. No se retiró ningún padre: «se mantienen las 6800 obligaciones». Probar que todo ese padre es idéntico a su base equivaldría a Collatz. | 6800 | — |

El 18-12 los 6800 estaban todos vivos. Ninguno estaba retirado, y tampoco se sabía qué parte de cada uno estaba cerrada.

## Fase 4: medir qué parte de cada padre está cerrada

En la tabla, cada cifra es lo que queda abierto en el peor padre, en partes por mil millones.

| Tanda | Cuándo | Qué pasó | 373 bits | Con 14 tritos | Estado |
|---|---|---|---:|---:|---|
| F4-1 | 18-12 22:51 | Empieza la fase con el padre piloto 212383 y sus fantasmas: cuánto duran sus copias. | — | — | medido |
| F4-57 | 19-12 01:02 | Primera cota para cada padre: criba de peso y signo a fecha 389. El piloto 212383 deja cerca de 8,5. | menos de 788 | — | medido |
| F4-70 | 19-12 11:18 | Enteros reales: t < 2²¹ en cada padre, 14.260.633.600 orígenes. Solo 941 no han bajado al llegar al paso 389. | — | — | medido |
| F4-113 | 19-12 15:44 | Primer piso en Lean para cada padre: más del 99,99995 %. | menos de 499,6 | — | demostrado |
| F4-131 | 19-12, tarde | **Ley de la espera.** Mide la parte de un padre cuyo primer encuentro con un menor (su V útil) llega después de la fecha 16+n. Esa parte cae como (R/2)ⁿ/(n+1)^(3/2), con R/2 ≈ 0,966. | — | — | demostrado |
| F4-147 | 19-12 18:37 | Cada padre tiene al menos una subfamilia cerrada por completo, a lo más 56 generaciones más abajo. | — | — | demostrado; Lean revisa partes |
| F4-159 | 19-12 18:56 | Primer cruce con 14 tritos. El peor es 327679. | — | menos de 448,6 | medido |
| F4-162 | 19-12 18:56 | Piso en Lean: más del 99,9999509 % en cada padre. Es el último piso demostrado en Lean. | menos de 491,0 | — | demostrado |
| F4-218 | 19-12 23:19 | Combina altura, salida e igualdades del paso 34. Con tritos, el promedio de los padres deja 38,6 abiertas. | 476,3 | 448,2 | medido |
| F4-241 | 20-12 13:52 | Mejoran los 6800 padres. | 473,7 | 445,7 | medido |
| F4-255 | 20-12 15:18 | Se fijan los peores: 65535 en bits y 262143 con tritos. La meta del 99,99999 % aparece en el registro. | 473,6 | 445,0 | medido |
| F4-278 | 20-12 17:26 | Primera cuenta de padres sobre la meta: 6340 en bits y 6349 con tritos. | 472,8 | 444,2 | medido |
| F4-295 | 20-12 18:38 | **El muro.** Con fechas tope por subfamilia, ninguno de los cinco padres de peso 16 baja de 100: se quedan entre 102 y 123,5. | — | — | demostrado |
| F4-325 y F4-331 | 20-12 20:56 a 21:05 | Con 14 tritos se llega a 6354 padres sobre la meta (F4-325). Las cifras son de F4-331. | 471,8 | 443,2 | medido |
| F4-332 | 20-12 21:25 | Entran las cotas de Codex B. | 471,5 | 442,9 | medido |
| F4-362 | 20-12 23:17 | Estado actual: 6340 padres sobre la meta en bits y 6354 con tritos. | 471,1 | 442,5 | medido |

## Qué cuenta esta historia

- **Los saltos grandes fueron al principio.**
  - A las dos horas de empezar la fase 4 ya había una cota: menos de 788 (F4-57).
  - A las 17 horas, Lean garantizaba menos de 500 (F4-113).
  - Después la curva se aplanó: 491 (F4-162), 476 (F4-218) y 471 ahora.
- **El 20-12 completo:**
  - El peor padre bajó unas 5 partes.
  - La cuenta en bits sigue en 6340 desde que se contó por primera vez (F4-278).
  - Con 14 tritos subió de 6342 a 6354.
- **Lo que falta:**
  - Siguen sobre 100 un total de 460 padres en bits y 446 con tritos.
  - Los cinco de peso 16 (65535, 262143, 327679, 458751 y 524287) no pueden bajar de 100 con fechas tope (F4-295).
- **Los 6800 siguen vivos en sentido estricto.**
  - Ninguna de las 365 tandas retiró un padre entero: su campo `retirados` está vacío en todas.
  - Lo que cambió es que de cada padre se sabe que más del 99,99995 % de sus subfamilias de 373 bits están cerradas.
- **Lo que ya es mapa y no fuerza:**
  - F4-131 dice a qué ritmo llega la V útil.
  - F4-147 dice que cada padre tiene una subfamilia cerrada entera.
  - F4-295 dice dónde está el muro.
