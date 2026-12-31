<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐆 Ocelotas

[English](../en/cards/ocelotas.md)

*Ocelots. The forecast and the real descent agree when there are few odd runs.*

[Sala 4 · La Casa](../salas/4-la-casa.md) · [Índice](../README.md)

**Estado:** 🔗 Condicional · ✅ Demostrado en Lean

## Qué dice

Acechan el momento de la bajada. El pronóstico dice cuándo debería bajar un número, y ellas demuestran que acierta si hubo pocas rachas de subida.

## Dicho con precisión

Mapa T. Sea τ el primer paso en que 3^impares < 2^pasos. La conjetura de Terras dice que n baja de sí mismo justo en el paso τ. Aquí vale si hasta τ hay a lo sumo 83 rachas de pasos impares.

## Un ejemplo

```text
27: el pronóstico 3^impares/2^pasos baja de 1 en el paso 59, tras 15 rachas de impares.
  El número baja de 27 en el paso 59: el mismo.
De 2 a 29999 coincidieron siempre. El que más rachas usó fue 10087, con 25.
```

## Su lugar en el árbol

Acompaña a cada n en su propia fecha de bajada.

## Cómo se sabe

- 🔗 **Condicional.** 83 rachas: usa una cota externa (LMN o Rhin) y el cálculo de Roosendaal hasta 46 645 791 847 966 786 687.
- ✅ **Demostrado en Lean.** Las implicaciones, con esas hipótesis a la vista.

## Qué no dice

> Supone que τ existe. No prueba Collatz. Falta revisión humana.

## Su historia

El camino fue largo: 2 rachas, 10, 17, 24, 46 y 83. Cada salto dice qué hipótesis nueva usa.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py ocelotas`
- Fuentes: [`VEINTICUATRO_LEAN.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/cst20260930/VEINTICUATRO_LEAN.md), [`SETENTA_Y_SIETE_LEAN.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/cst20260930/SETENTA_Y_SIETE_LEAN.md), [`PESOS_RACHAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/cst20260930/PESOS_RACHAS.md), [`CICLOS_CALIBRACION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/cst20260930/CICLOS_CALIBRACION.md), y 2 más en [`censo.json`](../censo.json)
- Publicado: [10.5281/zenodo.25028197](https://doi.org/10.5281/zenodo.25028197)
- 36 afirmaciones del registro del laboratorio (35 demostradas y 1 medida). La lista está en [`censo.json`](../censo.json).

## En los pabellones

- En la biblioteca: [El pronóstico de bajada](../pabellones/biblioteca.md#el-pronóstico-de-bajada), [El archivo de pruebas en Lean](../pabellones/biblioteca.md#el-archivo-de-pruebas-en-lean)
- Su texto en Lean: [El pronóstico, con su condición a la vista](../pabellones/lean.md#el-pronóstico-con-su-condición-a-la-vista)
- Constantes: [La constante de Wagon](../pabellones/constantes.md#la-constante-de-wagon)
- Senderos: [¿Hay otra vuelta?](../pabellones/senderos.md#hay-otra-vuelta)
- Puertas abiertas: [¿Acierta siempre el pronóstico?](../pabellones/abiertas.md#acierta-siempre-el-pronóstico)
- Con quién se cruzó: [R. Terras](../pabellones/visitantes.md#los-cimientos), [R. P. Steiner](../pabellones/visitantes.md#ciclos-y-logaritmos), [G. Rhin](../pabellones/visitantes.md#ciclos-y-logaritmos), [M. Laurent, M. Mignotte y Yu. Nesterenko](../pabellones/visitantes.md#ciclos-y-logaritmos), [J. L. Simons y B. M. M. de Weger](../pabellones/visitantes.md#ciclos-y-logaritmos), [C. Hercher](../pabellones/visitantes.md#ciclos-y-logaritmos), [O. Rozier y C. Terracol](../pabellones/visitantes.md#ciclos-y-logaritmos)
- Ideas de Omar: [O12](../pabellones/ideas.md#o12--cerrar-un-cerco-por-varios-lados), [O14](../pabellones/ideas.md#o14--la-racha-25-y-la-vuelta-completa), [O17](../pabellones/ideas.md#o17--comprobar-la-constante-de-rhin)

## Vecinas

[🦌 Corzas](corzas.md) · [🐭 Chinchillas](chinchillas.md) · [🐼 Pandas](pandas.md)

---

← [🐭 Chinchillas](chinchillas.md) · [Recorrido completo](../recorridos/completo.md), parada 62 de 78 · [🐼 Pandas](pandas.md) →
