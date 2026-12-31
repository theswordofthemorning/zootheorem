<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐦 Queltehues

[English](../en/cards/queltehues.md)

*Lapwings. The coins were not free once the path was known.*

[Sala 7 · El foso](../salas/7-el-foso.md) · [Índice](../README.md)

**Estado:** ❌ Refutado · 📏 Medido

**También se llamó:** Focas.

## Qué dice

Gritaron antes de tiempo. Se creía que, conocido el camino de alturas, las monedas restantes seguían siendo libres. No lo son.

## Dicho con precisión

Afirmación caída: «dado el camino de alturas k₀, k₁, …, los bits de los pasos compartidos son justos e independientes».

## Un ejemplo

```text
Desde (3, 2), las 4096 palabras de 12 bits hacen 2292 caminos de alturas distintos.
En 2292 de ellos el camino ya sesga algún bit compartido.
De 14021 posiciones compartidas, 12398 quedan decididas del todo por el camino.
Una moneda libre no podría hacer eso.
```

## Su lugar en el árbol

Miraba ramas enteras agrupadas por su camino de alturas.

## Cómo se sabe

- ❌ **Refutado.** La independencia de las monedas dado el camino: 10 648 de 10 649 grupos la incumplen.
- 📏 **Medido.** La mezcla entre excursiones sin condicionar, con tres arranques.

## Qué no dice

> La medición sin condicionar se conserva como herramienta.

## Su historia

Antes se llamaban **Focas**. **Qué enseñó:** condicionar gasta información. Las Tórtolas mostraron por qué: la última cifra decide el paso siguiente, y el camino de alturas la delata.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py queltehues`
- Fuentes: [`lemadelamezcla.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/lemadelamezcla.txt), [`actarevision1008.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/actarevision1008.txt)
- Sin afirmación propia en el registro. Su apoyo está en el mapa y en los documentos enlazados.

## Vecinas

[🕊️ Tórtolas](tortolas.md) · [🐟 Pirañas](piranas.md)

---

← [🦓 Cebras](cebras.md) · [Recorrido completo](../recorridos/completo.md), parada 73 de 78 · [🦫 Castoras](castoras.md) →
