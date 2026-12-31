<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦉 Lechuzas

[English](../en/cards/lechuzas.md)

*Owls. In some cousin maps, neighbours can never merge in a balanced way.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · 🔢 Conteo exacto

## Qué dice

Ven de noche lo que otros no: en algunos mapas primos de Collatz, dos vecinos no se juntan nunca con los pasos impares igualados.

## Dicho con precisión

Mapa (qx+r)/2. Si un primo impar p divide a r y no divide a 2q, entonces n y n+1 nunca se encuentran a la misma hora con igual número de pasos impares.

## Un ejemplo

```text
(3x+5)/2, con el primo 5: 0 encuentros equilibrados entre vecinos hasta 2^13, en 13 pasos.
(5x+3)/2, con el primo 3: 0 encuentros equilibrados entre vecinos hasta 2^13, en 13 pasos.
(7x+3)/2, con el primo 3: 0 encuentros equilibrados entre vecinos hasta 2^13, en 13 pasos.
Con (3x+1)/2, en las mismas condiciones, ya se juntan 3012 clases módulo 2^13.
```

## Su lugar en el árbol

Habla de los árboles de otros mapas, como 5x+3 o 7x+3.

## Cómo se sabe

- ✍️ **Prueba escrita.** La obstrucción módulo p.
- 🔢 **Conteo exacto.** Cero encuentros hasta k = 22 en 5x+3 y 7x+3.

## Qué no dice

> Hace falta la condición sobre el primo. Un encuentro desigual no queda excluido.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py lechuzas`
- Fuentes: [`cadenaqnr.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cadenaqnr.py)
- Publicado: [10.5281/zenodo.25061681](https://doi.org/10.5281/zenodo.25061681)
- Afirmación 169 del registro del laboratorio (1 demostrada).

## En los pabellones

- En la biblioteca: [Cambiar el 3 por otro número](../pabellones/biblioteca.md#cambiar-el-3-por-otro-número)
- Secuencias: [A398795](../pabellones/secuencias.md#a398795--lo-mismo-con-7x1)
- Puertas abiertas: [¿Hay un mapa sin encuentros?](../pabellones/abiertas.md#hay-un-mapa-sin-encuentros)
- Con quién se cruzó: [A. Petojević y S. Tamura](../pabellones/visitantes.md#vecinos-de-la-misma-altura)

## Vecinas

[🦅 Águilas](aguilas.md) · [🔭 Suricatas](suricatas.md)

---

← [🦅 Águilas](aguilas.md) · [Recorrido completo](../recorridos/completo.md), parada 27 de 78 · [🐇 Liebres](liebres.md) →
