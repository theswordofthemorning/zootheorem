<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦒 Jirafas

[English](../en/cards/jirafas.md)

*Giraffes. A merge is shared by a whole residue class exactly when odd steps are balanced.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · ✅ Demostrado en Lean

## Qué dice

Desde arriba se ve la diferencia entre una coincidencia de dos números y un encuentro de toda su clase. La señal es simple: los dos caminos deben haber dado el mismo número de pasos impares.

## Dicho con precisión

Mapa T. Un encuentro de n y m en el paso t vale para todas las parejas (n + 2^t·u, m + 2^t·u) si y sólo si los dos caminos tienen igual número de pasos impares hasta t.

## Un ejemplo

```text
Equilibrada: (4, 5) se junta en 3 pasos, con 1 impar cada uno.
  Lo mismo hacen (4+8u, 5+8u) para u = 0, …, 499: vale para toda la clase.
Suelta: (7, 8) se junta en 10 pasos, con 5 impares contra 4.
  Pero (1031, 1032), que es la misma pareja más 2^10, no se junta en ese paso.
Módulo 2^12 hay 1476 clases que se juntan enteras, y 4 coincidencias sueltas entre los
  representantes.
```

## Su lugar en el árbol

Permite subir de un número a su clase módulo 2^t. Es el paso de un miembro a toda la familia.

## Cómo se sabe

- ✍️ **Prueba escrita.** La equivalencia completa.
- ✅ **Demostrado en Lean.** Su núcleo algebraico ([`zoologico.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/zoologico.lean)).

## Qué no dice

> Habla de clases. No convierte sola una medida de probabilidad en una densidad de enteros.

## Su historia

El nombre es de Omar. Una versión antigua cambiaba un límite por una densidad sin permiso. Ese paso se retiró y la caracterización quedó en pie.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py jirafas`
- Fuentes: [`Matematica.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/coherencia20260913/Matematica.md)
- Afirmaciones 95 y 97 del registro del laboratorio (2 demostradas).

## En los pabellones

- Secuencias: [A398792](../pabellones/secuencias.md#a398792--los-vecinos-que-ya-se-juntaron)
- Errores que enseñaron algo: [El 4 llega antes](../pabellones/metodo.md#el-4-llega-antes), [El lema ya era de Gao](../pabellones/metodo.md#el-lema-ya-era-de-gao)
- En la caja de herramientas: [La tabla de las distancias](../pabellones/herramientas.md#la-tabla-de-las-distancias)
- Con quién se cruzó: [L. E. Garner](../pabellones/visitantes.md#vecinos-de-la-misma-altura)
- Ideas de Omar: [O01](../pabellones/ideas.md#o01--el-cuarto-camino)

## Vecinas

[🦌 Ciervas](ciervas.md) · [🦁 Leonas](leonas.md) · [🦡 Tejonas](tejonas.md)

---

← [🐈 Gatas](gatas.md) · [Recorrido completo](../recorridos/completo.md), parada 7 de 78 · [🐷 3 Chanchitos](chanchitos.md) →
