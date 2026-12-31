<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦅 Águilas

[English](../en/cards/aguilas.md)

*Eagles. Among the maps qx+r, only q = 3 is perfectly balanced.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

Desde arriba comparan a toda la familia de mapas qx+r. Sólo Collatz queda justo en el filo: con q = 3 el factor medio es exactamente 1.

## Dicho con precisión

Para (qx+r)/2 con q y r impares, los pasos compartidos multiplican por 1/2 o q/2. La media es (1+q)/4, que vale 1 sólo si q = 3.

## Un ejemplo

```text
q    factores     media (1+q)/4
1    1/2 y 1/2    1/2
3    1/2 y 3/2    1   ← Collatz, justo 1
5    1/2 y 5/2    3/2
7    1/2 y 7/2    2
```

## Su lugar en el árbol

No es una rama de este árbol: compara árboles de mapas distintos.

## Cómo se sabe

- ✍️ **Prueba escrita.** La media y su caso de igualdad.

## Qué no dice

> Estar en el filo no demuestra que las órbitas terminen.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py aguilas`
- Fuentes: [`cadenaqnr.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cadenaqnr.py)
- Publicado: [10.5281/zenodo.25061681](https://doi.org/10.5281/zenodo.25061681)
- Afirmación 168 del registro del laboratorio (1 demostrada).

## En los pabellones

- En la biblioteca: [Cambiar el 3 por otro número](../pabellones/biblioteca.md#cambiar-el-3-por-otro-número)
- Secuencias: [A398794](../pabellones/secuencias.md#a398794--lo-mismo-con-5x1), [A398795](../pabellones/secuencias.md#a398795--lo-mismo-con-7x1)
- Su texto en Lean: [El espejo de los signos](../pabellones/lean.md#el-espejo-de-los-signos)
- Constantes: [Lo que multiplica un paso](../pabellones/constantes.md#lo-que-multiplica-un-paso), [Por qué el 3](../pabellones/constantes.md#por-qué-el-3)
- En la caja de herramientas: [Dos viajeros, un solo estado](../pabellones/herramientas.md#dos-viajeros-un-solo-estado), [El control del espejo](../pabellones/herramientas.md#el-control-del-espejo)
- Senderos: [El espejo](../pabellones/senderos.md#el-espejo)
- Puertas abiertas: [¿Hay un mapa sin encuentros?](../pabellones/abiertas.md#hay-un-mapa-sin-encuentros), [¿Cuántos se juntan con 7, 15, 31…?](../pabellones/abiertas.md#cuántos-se-juntan-con-7-15-31), [¿Se puede probar que con 5 no se juntan todos?](../pabellones/abiertas.md#se-puede-probar-que-con-5-no-se-juntan-todos)
- Con quién se cruzó: [A. Petojević y S. Tamura](../pabellones/visitantes.md#vecinos-de-la-misma-altura)

## Vecinas

[🐯 Tigresas](tigresas.md) · [🦉 Lechuzas](lechuzas.md)

---

← [🪽 Golondrinas](golondrinas.md) · [Recorrido completo](../recorridos/completo.md), parada 26 de 78 · [🦉 Lechuzas](lechuzas.md) →
