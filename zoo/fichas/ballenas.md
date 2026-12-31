<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐋 Ballenas

[English](../en/cards/ballenas.md)

*Whales. The same excess, measured separately at each height.*

[Sala 7 · El foso](../salas/7-el-foso.md) · [Índice](../README.md)

**Estado:** 🔢 Conteo exacto · ❌ Refutado

## Qué dice

Bajan a cada profundidad por separado, para que la mezcla entre alturas no disimule nada.

## Dicho con precisión

Se calcula el exceso de choques dentro de cada altura k y se promedia. Nunca es menor que el exceso con todas las alturas mezcladas.

## Un ejemplo

```text
t     exceso mezclando alturas   exceso separado por altura
0     255,0000                   255,0000
4     41,6667                    169,6667
8     3,6432                     25,5495
11    1,1889                     5,6447
14    0,3209                     1,3557
17    0,2127                     0,6294
La segunda columna nunca queda por debajo de la primera.
```

## Su lugar en el árbol

Las mismas generaciones de Pirañas, separadas por altura.

## Cómo se sabe

- 🔢 **Conteo exacto.** Conteos enteros de palabras, con tres arranques.
- ❌ **Refutado.** La contracción uniforme que se quería proponer.

## Qué no dice

> Las mediciones se conservan. La contracción uniforme queda descartada por Erizas.

## Su historia

**Qué enseñó:** separar por alturas limpia la medición, pero no crea una ley.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py ballenas`
- Fuentes: [`conteoconjunto.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/conteoconjunto.py)
- Afirmación 200 del registro del laboratorio (1 medida).

## Vecinas

[🐟 Pirañas](piranas.md) · [🦔 Erizas](erizas.md)

---

← [🐟 Pirañas](piranas.md) · [Recorrido completo](../recorridos/completo.md), parada 77 de 78 · [🐢 Tortugas](tortugas.md) →
