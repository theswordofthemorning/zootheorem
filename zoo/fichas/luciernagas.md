<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🪲 Luciérnagas

[English](../en/cards/luciernagas.md)

*Fireflies. Fresh light on somebody else’s data.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** 📏 Medido

## Qué dice

Ponen luz en datos ajenos. Volvieron a analizar las simulaciones publicadas por Ladin y sacaron intervalos con garantía.

## Dicho con precisión

Sea M el número de salidas futuras de una pareja desde el nivel cero. Con las cadenas de Ladin y bits independientes, los intervalos conjuntos del 99 % para la media de M se muestran abajo.

## Un ejemplo

```text
Salidas futuras medias, intervalos conjuntos del 99 % (registro del laboratorio):
  desde (0, 1):    9,925 a 10,053   con 20 000 000 de cadenas de Ladin
  desde (2, +1):  12,629 a 13,139   con 141 106
  desde (2, −1):  12,874 a 13,235   con 372 803
La identidad 4·g(1,1) = g(2,1) + g(2,−1) regala otro intervalo: 6,37575 a 6,59350.
```

## Su lugar en el árbol

Compara la raíz de las parejas con dos de sus ramas, (2, 1) y (2, −1).

## Cómo se sabe

- 📏 **Medido.** Reanálisis de 20 millones de cadenas simuladas.

## Qué no dice

> Son intervalos de muestreo. Dependen del modelo de bits independientes.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py luciernagas`
- Fuentes: [`MUESTREO_CAPACIDADES.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/MUESTREO_CAPACIDADES.md)
- Afirmación 389 del registro del laboratorio (1 medida).

## En los pabellones

- Con quién se cruzó: [Z. S. Ladin](../pabellones/visitantes.md#vecinos-de-la-misma-altura)

## Vecinas

[🦗 Cigarras](cigarras.md) · [🐾 Martas](martas.md)

---

← [🦩 Flamencas](flamencas.md) · [Recorrido completo](../recorridos/completo.md), parada 57 de 78 · [🐦 Perdices](perdices.md) →
