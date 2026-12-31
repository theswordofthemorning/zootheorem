<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐯 Tigresas

[English](../en/cards/tigresas.md)

*Tigresses. Each shared step multiplies the state by 1/2 or 3/2, with average exactly 1.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

En cada paso la coordenada c se encoge a la mitad o crece vez y media, con una moneda justa. En promedio, ni gana ni pierde.

## Dicho con precisión

En la cadena de Leonas, los factores de c son 1/2 y 3/2 con bits justos. Su media es 1 y la media de su logaritmo es negativa.

## Un ejemplo

```text
En el estado (2, 40): con bit 0 pasa a (2, 20) y con bit 1 a (2, 56).
En el estado (2, 240): con bit 0 pasa a (2, 120) y con bit 1 a (2, 356).
Al sumar 200 en la entrada, la salida suma 100 = 200·1/2 o 300 = 200·3/2.
Media de los factores: (1/2 + 3/2)/2 = 1. Media de sus logaritmos en base 2: −0,2075, negativa.
```

## Su lugar en el árbol

Describe cuánto cambia la coordenada al bajar una generación binaria.

## Cómo se sabe

- ✍️ **Prueba escrita.** Los factores y sus dos medias.

## Qué no dice

> Que la media sea 1 no decide el destino de un número concreto. La frontera k = 0 con c impar va aparte.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py tigresas`
- Fuentes: [`subrenovacionc.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/subrenovacionc.py)
- Afirmación 155 del registro del laboratorio (1 demostrada).

## En los pabellones

- Constantes: [Lo que multiplica un paso](../pabellones/constantes.md#lo-que-multiplica-un-paso)
- En la caja de herramientas: [Una cota aunque la media no baje](../pabellones/herramientas.md#una-cota-aunque-la-media-no-baje)
- Ideas de Omar: [O06](../pabellones/ideas.md#o06--de-las-ramas-al-tronco)

## Vecinas

[🦁 Leonas](leonas.md) · [🕷️ Arañas](aranas.md) · [🦅 Águilas](aguilas.md)

---

← [🦁 Leonas](leonas.md) · [Recorrido completo](../recorridos/completo.md), parada 18 de 78 · [🕷️ Arañas](aranas.md) →
