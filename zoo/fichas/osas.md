<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐻 Osas

[English](../en/cards/osas.md)

*Bears. The merging probability is one exactly when it is one on two smaller floors.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · 📏 Medido

## Qué dice

Pasan al límite la cuenta de las Vacas. Resultado: casi todas las parejas se juntan si y sólo si eso mismo ocurre en los dos pisos de los Chanchitos.

## Dicho con precisión

Sean φ, β y γ las proporciones límite de clases fusionadas para (n, n+1), {w, 9w+2} y {w, 9w−1}. Entonces φ = (1 + β + γ)/3, y φ = 1 si y sólo si β = γ = 1.

## Un ejemplo

```text
Con k=20: a(22) = 1715546 = 421643 + 1048575 + 120398 + 124930.
Dividiendo por 2^(k+2) y dejando crecer k sale φ = (1 + β + γ)/3.
Las proporciones a los 20 pasos son 0,4021 para φ, 0,1242 para β y 0,1191 para γ.
Ninguna de las tres puede pasar de 1. Por eso φ=1 sólo si β=1 y γ=1.
```

## Su lugar en el árbol

Cuelga la raíz de las parejas de dos ramas más pequeñas.

## Cómo se sabe

- ✍️ **Prueba escrita.** La ecuación de φ y su consecuencia.
- 📏 **Medido.** Las otras ecuaciones del sistema, en rangos finitos.

## Qué no dice

> Por sí misma no dice cuánto vale φ.

## Su historia

Durante semanas φ = 1 fue la meta. La demostraron después las Martas, por otro camino.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py osas`
- Fuentes: [`auditoria_rigor.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/auditoria_rigor.py)
- Afirmaciones 86, 87, 88, 89, 90 y 91 del registro del laboratorio (1 demostrada y 5 medidas).

## En los pabellones

- En la caja de herramientas: [La cuenta que tiene que cuadrar](../pabellones/herramientas.md#la-cuenta-que-tiene-que-cuadrar)

## Vecinas

[🐄 Vacas](vacas.md) · [🐷 3 Chanchitos](chanchitos.md) · [🐾 Martas](martas.md)

---

← [🐄 Vacas](vacas.md) · [Recorrido completo](../recorridos/completo.md), parada 12 de 78 · [🐿️ Ardillas](ardillas.md) →
