<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦓 Cebras

[English](../en/cards/cebras.md)

*Zebras. Half the lemma survived; the other half was wrong and is kept as a warning.*

[Sala 7 · El foso](../salas/7-el-foso.md) · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · ❌ Refutado

## Qué dice

Tienen dos colores. La mitad blanca aguantó la revisión: una clasificación exacta con su umbral. La mitad negra era falsa y se retiró.

## Dicho con precisión

Si una fracción q de los factores es 3/2 y el resto 1/2, el producto decae cuando q < log 2/log 3 ≈ 0,6309. Se había leído como la deriva de log|u| en la cadena real, y eso no es cierto.

## Un ejemplo

```text
Umbral log 2 / log 3 = 0,630930
parte de factores 3/2   exponente medio
0,50                    −0,1438
0,60                    −0,0340
0,63                    −0,0010
0,64                    +0,0100
Lo que se cayó: en el fondo (k ≤ 1) con c ≠ 0 se tiene |u| ≥ 1/3. Ahí la parte sumada manda,
y la deriva medida fue de +0,02 por paso (en logaritmo natural), no de −0,13 como daba la
  fórmula.
```

## Su lugar en el árbol

La parte válida habla de factores, no de una rama del árbol.

## Cómo se sabe

- ✍️ **Prueba escrita.** La clasificación afín y el umbral de los factores.
- ❌ **Refutado.** La lectura como deriva de la cadena real.

## Qué no dice

> Cerca del fondo la parte que se suma pesa tanto como la que multiplica.

## Su historia

**Qué enseñó:** un umbral correcto para una parte de la fórmula no es un umbral para la fórmula entera. En el fondo |u| no puede bajar de 1/3, así que la bajada anunciada era imposible.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py cebras`
- Fuentes: [`registro.json`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/coherencia20260913/registro.json)
- Afirmación 172 del registro del laboratorio (1 demostrada).

## En los pabellones

- Constantes: [El equilibrio](../pabellones/constantes.md#el-equilibrio), [El listón de Everett](../pabellones/constantes.md#el-listón-de-everett)
- Errores que enseñaron algo: [Un listón demasiado bajo](../pabellones/metodo.md#un-listón-demasiado-bajo)

## Vecinas

[🕷️ Arañas](aranas.md) · [🐦‍⬛ Urracas](urracas.md) · [🐯 Tigresas](tigresas.md)

---

← [🪶 Avocetas](avocetas.md) · [Recorrido completo](../recorridos/completo.md), parada 72 de 78 · [🐦 Queltehues](queltehues.md) →
