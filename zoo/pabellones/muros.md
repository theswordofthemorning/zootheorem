<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🧱 Los ocho muros

[English](../en/pavilions/walls.md)

*The eight walls. Where each method stopped, with a number that shows it.*

**Dónde se detuvo cada método, con un número que lo enseña.**

Un muro tiene tres piezas: un método, un número concreto en el que se detiene y una prueba de que ahí se detiene. Sirve al que viene detrás, porque le dice dónde mirar.

Un muro es el límite de **un método**, no de las matemáticas. Algunos se rodearon después por otro lado. El paper completo es [Where the methods stop](https://doi.org/10.5281/zenodo.25530793).

Aquí un **viajero** es cualquier miembro de los 6800 padres.

Para repetir los ejemplos de esta página:

```text
python3 zoo/vitrinas.py muros
```

![Los ocho muros, uno por ladrillo](../dibujos/muros.svg)

## Muro 1 · Los fantasmas

*A positive integer can copy a negative cycle for as long as we like, so no residue table covers everything.*

**El método.** Dar una regla fija por familia de restos, como hace la tabla del Ratón.

**Dónde se detiene.** Hay positivos que copian a un ciclo negativo tanto tiempo como se quiera. Los de la forma 2^a·s − 1 copian al −1 durante a pasos. Por fina que sea la tabla, le quedan cinco clases sin cubrir.

```text
31 = 2^5 − 1 da cinco pasos impares seguidos, como el −1:   31 → 47 → 71 → 107 → 161 → 242
65535 = 2^16 − 1 aguanta 16 y llega a 3^16 − 1 = 43046720.
Los cinco padres que copian al −1 durante 16 pasos: 65535, 262143, 327679, 458751, 524287.
```

**Cómo se sabe**

- ✍️ **Prueba escrita**. Teorema C del paper del Ratón.

> **Qué no dice.** Ningún número positivo copia para siempre. Al acabarse la copia, puede bajar.

**Para seguir:** [🦎 Camaleonas](../fichas/camaleonas.md) · [🐭 Ratón](../fichas/raton.md)

## Muro 2 · Los plazos

*No common deadline works on 6815 classes; in five parents, not even one deadline per cell.*

**El método.** Poner una fecha límite: «en D pasos, todos se han encontrado con alguien menor».

**Dónde se detiene.** En 6815 familias no hay plazo que sirva para todos los miembros. En los cinco padres que más imitan al −1 tampoco basta un plazo distinto por casilla: con 373 bits, más de 100 de cada mil millones de casillas contienen a alguien que lo rompe.

```text
De 2 a 131071 hay 1304 números que tardan más de 16 pasos en citarse con uno menor.
1301 son de los 6800 padres. Los otros 3 son de las 15 familias que se cerraron aparte.
Los récords de espera:  el 27, 59 pasos,  el 703, 81 pasos,  el 35655, 135 pasos.
Esta lista es finita. Que la espera no tenga tope lo dice el teorema.
```

**Cómo se sabe**

- ✍️ **Prueba escrita**. La división en dos casos.
- 🔢 **Conteo exacto**. Las cotas de los cinco padres.

> **Qué no dice.** Que no haya un plazo común no impide que cada número tenga su cita.

**Para seguir:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md) · [🐭 Ratón](../fichas/raton.md)

## Muro 3 · Diecisiete pasos y una tabla

*In parent 31483, no finite table of residues decides who is the least member of a 17-step group.*

**El método.** Enlazar viajeros que se tocan en 17 pasos por lado y decidir con una tabla de restos quién es el menor de cada grupo.

**Dónde se detiene.** En el padre 31483 ninguna tabla lo decide. Por grande que sea el módulo, hay dos subfamilias infinitas con los mismos restos: en una todos son el menor de su grupo y en la otra ninguno lo es.

```text
T^9(27327) = 116731
T^7(83103) = 473303 = T^17(116731)
27327 y 83103 se enlazan a través de 116731, que es mayor que los dos.
Ninguno tiene un enlace directo de 17 pasos con un viajero menor (revisados los 6800 primeros
  miembros).
Quien sólo mire a los vecinos directos creerá que cada uno es el menor de su grupo.
```

**Cómo se sabe**

- ✅ **Demostrado en Lean**. El teorema para toda tabla.

> **Qué no dice.** Excluye las tablas de tamaño fijo. Una fórmula que lea tantas cifras como necesite queda fuera del muro.

**Para seguir:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md) · [🪶 Avocetas](../fichas/avocetas.md)

## Muro 4 · El punto común

*In the five hardest parents, a whole 17-step group must pass through one point, so a lonely traveller stays lonely.*

**El método.** Cerrar la red de 17 pasos en los cinco padres más duros.

**Dónde se detiene.** En esos padres, todo el grupo de x tiene que pasar por un mismo punto, el paso 17 de x. Si x todavía no se ha citado con nadie menor en ese paso, es el menor de su grupo y la red no le ayuda.

```text
T^17(65535) = 21523360, y 2 · 21523360 + 1 = 3^16.
Mirando hacia atrás desde ahí, 698 números llegan en 16 pasos o menos. Ninguno es viajero.
Por eso todo el grupo de 17 pasos de 65535 tiene que pasar por 21523360.
```

**Cómo se sabe**

- ✅ **Demostrado en Lean**. El punto común.
- 🔗 **Condicional**. Que eso deje casillas sin cerrar usa las cotas del muro 2.

> **Qué no dice.** Habla de la red de 17 pasos. Con más pasos hay más enlaces.

**Para seguir:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## Muro 5 · Cuarenta y cuatro pasos

*Links of at most 44 steps miss some true meetings; 45 steps catch them all.*

**El método.** Reconstruir la igualdad identitaria entre viajeros con enlaces cortos, de a lo más D pasos por lado.

**Dónde se detiene.** Con D = 44 falta algún enlace de verdad. Con D = 45 no falta ninguno. El umbral es exacto.

```text
x = 1889806600921947 (padre 156507)   e   y = 5536542779631 (padre 551151)
Con 45 pasos se enlazan: T^45(x) = T^35(y) = 770701808.
Con 44 no. El paso 44 de x es 513801205, y nadie más llega ahí antes: se revisaron los 819427
números que lo pisan en 43 pasos o menos y ninguno es viajero.
Por eso todo el grupo de x pasa por ese punto. El camino de y no pasa, así que no está en el
  grupo.
```

**Cómo se sabe**

- ✅ **Demostrado en Lean**. El umbral, en las dos direcciones.

> **Qué no dice.** Con 45 pasos cada enlace es corto, pero hacen falta cadenas tan largas como se quiera.

**Para seguir:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md) · [🐭 Ratón](../fichas/raton.md)

## Muro 6 · Diez cruces

*Eleven protected crossings force a descent at step 298; ten allow any delay.*

**El método.** Encadenar cruces: saltos de 28 pasos que llevan a un viajero algo menor sin que el camino baje todavía.

**Dónde se detiene.** Once cruces seguidos obligan a bajar en el paso 298. Con diez se puede tardar tanto como se quiera.

```text
Y = 89450774564835970726556119973367663175150404916970448307512897714723592657214132506563726361
  56297307
Tiene 100 cifras y vive en el padre 91. Hace 11 cruces: diez caen en el padre 327679 y el último
  en el 2715.
En los pasos 1 a 297 siempre está por encima de donde salió. En el 298 baja por primera vez.
```

**Cómo se sabe**

- ✅ **Demostrado en Lean**. Las dos partes.

> **Qué no dice.** Para cada plazo se elige otra subfamilia. No hay aquí un número que espere para siempre.

**Para seguir:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md) · [🦌 Gacelas](../fichas/gacelas.md)

## Muro 7 · Las copias

*Every finite picture of the 14/28-step network repeats infinitely often, inside any Collatz class we choose.*

**El método.** Buscar en el dibujo de la red algo que delate a un contraejemplo.

**Dónde se detiene.** Cada grupo finito de la red de 14 y 28 pasos se repite infinitas veces, con los mismos padres y las mismas flechas. Y las copias se pueden poner en el grupo de Collatz que uno quiera.

```text
El original:  129238183968859 → 155260935977727 → 186523498709083
              padre 91          padre 244479      padre 91
La copia 1:   972293381323857126723509631887081563
           →  1168069496130217274493337407497157375
           →  1403266106709659827505637218735751259
Mismos padres y mismas flechas. Se comprobaron las copias 1 a 5.
```

**Cómo se sabe**

- ✅ **Demostrado en Lean**. El teorema de las copias.

> **Qué no dice.** Habla de los dibujos finitos de una red concreta.

**Para seguir:** [🦊 El Zorro de 3 Collatz](../fichas/zorro.md) · [🪶 Avocetas](../fichas/avocetas.md)

## Muro 8 · Los relojes

*If a second Collatz class existed, no rule built on periodic data would beat a constant guess.*

**El método.** Leer dos relojes completos de cada viajero, además de todos sus restos, y adivinar a qué grupo pertenece.

**Dónde se detiene.** Si hubiera un segundo grupo, estaría repartido igual en todas las clases de restos. Ninguna regla de ese tipo ganaría a contestar siempre lo mismo.

```text
Supón que otro grupo tuviera 3 de cada 10 números, igual de repartido en todas las clases de
  restos.
la regla dice «sí» en    se equivoca en
    0 % de las clases    30 % de los números
   10 % de las clases    34 % de los números
   20 % de las clases    38 % de los números
   50 % de las clases    50 % de los números
  100 % de las clases    70 % de los números
Contestar siempre «no» es lo mejor que se puede hacer, y eso no mira ningún dato.
```

**Cómo se sabe**

- ✅ **Demostrado en Lean**. El teorema.
- 🔗 **Condicional**. Usa la ley de encuentro de Banthia, un desarrollo formal externo.

> **Qué no dice.** No dice que ese segundo grupo exista.

**Para seguir:** [🦡 Tejonas](../fichas/tejonas.md) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## Lo que tienen en común

Los cinco padres más duros son los que copian al −1 durante 16 pasos, y en ellos se juntan los muros 1, 2 y 4. En los muros 3 y 6 el testigo cambia cuando crece el plazo. Los muros 7 y 8 dicen que un segundo grupo, si existiera, se parecería de cerca al grupo del 1.

De ahí la pista que deja el paper: un paso útil tendría que usar a la vez que el número es un entero positivo y algo propio del 3.

---

← [🔢 Las ocho secuencias](secuencias.md) · [Índice](../README.md#los-pabellones) · [🏠 La casa de los tres pisos](pisos.md) →
