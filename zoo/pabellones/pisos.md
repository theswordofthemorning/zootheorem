<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🏠 La casa de los tres pisos

[English](../en/pavilions/floors.md)

*The house of three floors. Identity equality, built floor by floor: numbers, V's and a map.*

**La igualdad identitaria, construida piso a piso: números, uves y un mapa.**

Omar propuso tres cosas: llamar iguales a dos números cuando sus caminos se tocan, comparar también los puntos donde se tocan y dibujarlos en un mapa. Codex B convirtió cada propuesta en teoremas con prueba en Lean.

El techo de la casa es la conjetura: que todos los números sean iguales a 1. Sigue abierto. El paper completo es [Three floors of Collatz identity](https://doi.org/10.5281/zenodo.25530845).

Para repetir los ejemplos de esta página:

```text
python3 zoo/vitrinas.py pisos
```

![La casa: números abajo, uves en medio, un mapa arriba y la conjetura en el tejado](../dibujos/pisos.svg)

## Piso 1 · Los números

*Two numbers are the same when their paths meet; Collatz says that everybody is the same as 1.*

Dos personas son parientes si sus árboles se cruzan en algún antepasado. Aquí, dos números son **iguales** si sus caminos se tocan alguna vez, aunque lleguen a horas distintas. Omar lo llamó igualdad identitaria.

```text
Con el mapa C:
196: 196 → 98 → 49 → 148
197: 197 → 592 → 296 → 148
El 27 y el 221 se tocan más tarde y a horas distintas: 27 llega a 9232 en 77 pasos y 221 en 80.
```

**Qué se sabe**

- ✅ **Demostrado en Lean**. Es una relación de equivalencia, y es la misma con T que con C.
- ✅ **Demostrado en Lean**. Collatz dice que hay un solo grupo. Equivale a que cada número mayor que 1 sea igual a uno menor.
- ✅ **Demostrado en Lean**. Una tabla resuelve 583009 de 589824 familias y otras 15 se cierran aparte. Quedan 6800 padres.

> **Qué no dice.** Saber que dos números son iguales no dice si llegan a 1.

**Para seguir:** [🐭 Ratón](../fichas/raton.md) · [🧜 Tritonas](../fichas/tritonas.md)

## Piso 2 · Las uves

*If every traveller may look 45 steps ahead and pass the message on, the whole relation appears.*

Dos caminos que se encuentran dibujan una V. Omar preguntó si dos uves podían compararse entre sí. De ahí salió la red: cada viajero mira 45 pasos adelante, saluda a quien haya pasado por el mismo sitio y pasa el mensaje.

```text
De 327679 a 27, con enlaces de a lo más 45 pasos por lado:
    327679 da 45 pasos → 17257616 ← da 33 pasos 3443741799
3443741799 da 45 pasos →  1023830 ← da 18 pasos 505023
    505023 da 45 pasos →    12163 ← da 27 pasos 113767
    113767 da 45 pasos →      917 ← da 21 pasos 3615
      3615 da 41 pasos →       20 ← da 30 pasos 159
       159 da 11 pasos →     4616 ← da 45 pasos 27
De los 6800 primeros miembros, 5078 encuentran a un viajero menor con un solo enlace.
```

**Qué se sabe**

- ✅ **Demostrado en Lean**. Con enlaces de 45 pasos por lado aparece toda la igualdad identitaria entre viajeros. Con 44, no.
- ✅ **Demostrado en Lean**. A todo punto que no sea múltiplo de 3 llega a tiempo un viajero «ligero», de los padres con 11 o 12 impares en los 16 primeros pasos. Sólo se escapa una progresión, 87377889166 + 3^24·n, y a ella llegan justo los dos brazos de una V.
- ✅ **Demostrado en Lean**. En la red de 14 y 28 pasos, los 6800 padres siguen sólo 39 patrones. Con 38 no alcanza.
- ✅ **Demostrado en Lean**. 327679 y 27 necesitan seis enlaces, y no hay cadena más corta. En general no hay tope: existen parejas que piden más de los que digas.
- 🔢 **Conteo exacto**. En el censo de los 6800 primeros miembros, 5078 encuentran a un viajero menor con un enlace, y el que más necesita es 35655, con siete.

> **Qué no dice.** Que la red de 45 tenga un solo grupo es exactamente la conjetura. No está demostrado.

**Para seguir:** [🐭 Ratón](../fichas/raton.md) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## Piso 3 · El mapa

*Give every meeting two coordinates; a closed loop on the map is a cycle of the orbit.*

Omar propuso dibujar varias ramas como ejes y apuntar a qué altura aparece cada V. Codex B lo llamó cartografía identitaria. A cada encuentro se le ponen dos coordenadas: la diferencia de pasos y la diferencia de impares. Ese par es el **desfase**.

```text
447 y 511 se tocan en 767, con desfase (22, 14).
511 y 111 se tocan en 20, con desfase (−4, −4).
Sumando: (22, 14) + (−4, −4) = (18, 10). Y 447 con 111, medido directamente, da (18, 10).
447 y 111 no tienen ningún punto común en 45 pasos por lado: el 511 hace de puente.
El lazo del 1:   1 → 2 → 1, dos pasos y uno impar. Su desfase es (2, 1).
```

**Qué se sabe**

- ✅ **Demostrado en Lean**. Los desfases se suman a lo largo de una cadena, y la red de 45 los reproduce sin error.
- ✅ **Demostrado en Lean**. Un viajero llega a 1 justo cuando tiene un lazo de desfase (2, 1). Otro lazo distinto de cero sería un ciclo nuevo. Si todos valen cero, el camino no se repite nunca.
- ✅ **Demostrado en Lean**. Basta un lazo de a lo más 81 enlaces con altura distinta de cero para saber que llega a 1.
- ✅ **Demostrado en Lean**. Hay puntos muy hondos: si 3^26 divide a z + 1, ningún viajero llega a z en menos de 25 pasos.

> **Qué no dice.** El mapa copia los encuentros que ya existen. No inventa otros nuevos.

**Para seguir:** [🪶 Avocetas](../fichas/avocetas.md) · [🐭 Ratón](../fichas/raton.md)

---

← [🧱 Los ocho muros](muros.md) · [Índice](../README.md#los-pabellones) · [📅 El calendario](historia.md) →
