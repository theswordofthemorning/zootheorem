<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐟 Pirañas

[English](../en/cards/piranas.md)

*Piranhas. The collision excess shrinks on average, but not at every step.*

[Sala 7 · El foso](../salas/7-el-foso.md) · [Índice](../README.md)

**Estado:** 📏 Medido

## Qué dice

Se comen el exceso a mordiscos. En promedio dejan 7 de cada 10 en cada paso, aunque algún día el plato crece.

## Dicho con precisión

Se mide el exceso de choques de c módulo 2^m entre excursiones vivas. Con m = 8 baja de 255 a 0,025 en 26 pasos, con un factor medio cercano a 0,7.

## Un ejemplo

```text
t     exceso de choques módulo 2^8, desde c0 = 999983
0     255,0000
4     41,6667
8     3,6432
11    1,1889
14    0,3209
17    0,2127
Ritmo medio entre t=8 y t=17: 0,729 por paso.
Registro del laboratorio hasta t=26: exceso 0,025 y ritmo medio cercano a 0,7.
```

## Su lugar en el árbol

Una escala fija de restos, seguida durante varias generaciones.

## Cómo se sabe

- 📏 **Medido.** Tres arranques, t hasta 26.

## Qué no dice

> Es una tendencia. En algunos pasos el exceso sube.

## Su historia

**Qué enseñó:** la tabla era tan bonita que parecía una ley. Las Erizas probaron que no podía serlo de manera uniforme.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py piranas`
- Fuentes: [`excesocolision.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/excesocolision.py)
- Afirmación 203 del registro del laboratorio (1 medida).

## Vecinas

[🐋 Ballenas](ballenas.md) · [🦔 Erizas](erizas.md) · [🐦 Queltehues](queltehues.md)

---

← [🦔 Erizas](erizas.md) · [Recorrido completo](../recorridos/completo.md), parada 76 de 78 · [🐋 Ballenas](ballenas.md) →
