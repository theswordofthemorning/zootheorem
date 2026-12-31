<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# Sala 1 · El árbol

[English](../en/rooms/1-the-tree.md)

*Dónde está cada cosa, y la idea que lo ordena todo.*

Casi todo el zoo se entiende con un dibujo. Todos los números positivos cuelgan de una raíz, y se van
separando según el resto que dejan.

```text
todos los enteros positivos                 la raíz
└─ 589824 familias                          el resto módulo 589824 = 9 · 2^16
   ├─ 583009 cerradas                       por la tabla del Ratón
   ├─ 15 cerradas                           en la fase 3
   └─ 6800 padres                           P(t) = r + 589824·t,  t = 0, 1, 2, …
      └─ subfamilias                        t fijo módulo 2^b · 3^h
```

![583009 de 589824 familias están cerradas; otras 15 se cerraron en la fase 3 y quedan 6800 padres](../dibujos/arbol.svg)

- **Familia cerrada:** todos sus miembros mayores que 1 se encuentran con un número menor.
- **Padre:** una familia que sigue pendiente. Tiene infinitos miembros.
- **Subfamilia:** una parte de un padre. Al fijar más cifras de t se baja una **generación**.

Hay otro dibujo al lado, el de las **parejas de vecinos** (n, n+1). Sus ramas son las clases de restos
módulo 2^k. Ahí vive la [granja](2-la-granja.md), y no hay que confundirla con los padres.

## La idea que lo ordena

> **La igualdad identitaria convierte lo infinito en finito.** Tesis de Omar.

Dos números son «iguales» si sus caminos se tocan alguna vez, aunque lleguen a horas distintas. Desde
ese punto comparten todo el futuro. Si cada número mayor que 1 es igual a uno menor, bajando de menor en menor se llega a 1.

Lo que hace esta igualdad es reducir. De infinitos números se pasó a 589824 familias, y de ahí a 6800.
Que sea la mejor manera de mirar el problema es una **tesis**, no un teorema. Los resultados que la apoyan
sí están demostrados o contados, y cada uno lleva su sello.

Para leer más: [la tesis con su evidencia](../../drafts/IGUALDAD_IDENTITARIA_INFINITO_A_FINITO_20261222.md) y
[la historia de los 6800 padres](../../drafts/HISTORIA_6800_PADRES.md).

[Índice](../README.md) · [Sala 2 · La granja](2-la-granja.md) →
