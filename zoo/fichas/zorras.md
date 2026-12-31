<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦊 Zorras

[English](../en/cards/zorras.md)

*Vixens. Every word at state (1, 2) becomes a merge two steps later.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · 📏 Medido

## Qué dice

Conocen un atajo: quien está en la casilla (1, 2) puede fusionar en dos pasos. Por eso los estrenos nunca son menos que los que esperan ahí.

## Dicho con precisión

Si b(t) cuenta las palabras de t bits en (1, 1) y N_t(1,2) las que están en (1, 2), entonces b(t+2) ≥ N_t(1, 2).

## Un ejemplo

```text
t     estrenos en t+3   palabras en (1, 2) al paso t   parte de las vivas
3     2                 2                             0,2857
6     6                 4                             0,0870
9     34                19                            0,0556
12    190               106                           0,0405
15    1148              623                           0,0307
18    7451              3962                          0,0250
21    50913             26685                         0,0214
```

## Su lugar en el árbol

Compara una generación con la que está dos más abajo.

## Cómo se sabe

- ✍️ **Prueba escrita.** La desigualdad.
- 📏 **Medido.** Que (1, 2) guarda al menos el 1,5 % de las vivas, t = 8, …, 32.

## Qué no dice

> El porcentaje es una medición. No es una prueba de densidad.

## Su historia

No confundir con El Zorro de 3 Collatz, que es la fase 3. Las Zorras llegaron primero.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py zorras`
- Fuentes: [`retornoslambda.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/retornoslambda.py)
- Afirmación 153 del registro del laboratorio (1 medida).

## Vecinas

[🕊️ Palomas](palomas.md) · [🐈‍⬛ Pumas](pumas.md) · [🦊 El Zorro de 3 Collatz](zorro.md)

---

← [🐀 Ratas](ratas.md) · [Recorrido completo](../recorridos/completo.md), parada 32 de 78 · [🐺 Lobas](lobas.md) →
