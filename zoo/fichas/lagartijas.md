<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦎 Lagartijas

[English](../en/cards/lagartijas.md)

*Lizards. With high probability the chain gets many chances to merge.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Pierden la cola y vuelven a intentarlo. Demuestran que casi siempre habrá muchísimas oportunidades de fusionar.

## Dicho con precisión

Con N = 2^m, h = N^6 y m ≥ 10, la probabilidad de no haber fusionado a los h pasos y haber tenido menos de N oportunidades es a lo sumo 3/N + 66/h + 1/(4h³).

## Un ejemplo

```text
m      N = 2^m     cota 3/N + 66/h + 1/(4h³), con h = N^6
10     1024        2,930e-03
12     4096        7,324e-04
16     65536       4,578e-05
20     1048576     2,861e-06
Con m=10, la probabilidad de no haber tenido 1024 oportunidades es menor que 0,3 %.
```

## Su lugar en el árbol

Cuenta entradas a las alturas bajas durante h generaciones.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La cota ([`Lagartijas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Lagartijas.lean)).

## Qué no dice

> Es una cota finita. El límite lo ponen las Martas. Falta revisión humana.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py lagartijas`
- Fuentes: [`Lagartijas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/Lagartijas.md)
- Publicado: [10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524)
- Afirmaciones 227 y 229 del registro del laboratorio (2 demostradas).

## En los pabellones

- En la biblioteca: [Casi todos los vecinos se juntan](../pabellones/biblioteca.md#casi-todos-los-vecinos-se-juntan)

## Vecinas

[🦌 Gacelas](gacelas.md) · [🐾 Martas](martas.md) · [🐜 Hormigas](hormigas.md)

---

← [🦌 Gacelas](gacelas.md) · [Recorrido completo](../recorridos/completo.md), parada 48 de 78 · [🐾 Martas](martas.md) →
