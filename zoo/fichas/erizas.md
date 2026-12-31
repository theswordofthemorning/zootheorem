<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦔 Erizas

[English](../en/cards/erizas.md)

*Hedgehogs. No fixed start shrinks at one uniform geometric rate.*

[Sala 7 · El foso](../salas/7-el-foso.md) · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · ✅ Demostrado en Lean

## Qué dice

Se hacen bola y no dejan pasar. Demuestran que cierta velocidad de mezcla, la misma para todas las escalas y todas las horas, no existe.

## Dicho con precisión

Para ningún arranque fijo hay un ρ < 1/2 que haga encoger el exceso de choques por ese factor en todas las escalas y todos los tiempos grandes.

## Un ejemplo

```text
pasos t     cifras binarias de la caja   por paso
10^2        119                          1,1892
10^4        2993                         0,2993
10^6        93346                        0,0933
10^8        2950027                      0,0295
La mitad de las excursiones vivas cabe en una caja con 2^(esas cifras) lugares.
Como las cifras por paso tienden a 0, los choques no pueden bajar a un ritmo geométrico fijo.
```

## Su lugar en el árbol

Vale para cada arranque, en todas las generaciones a la vez.

## Cómo se sabe

- ✍️ **Prueba escrita.** La obstrucción ([`Erizas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/frente20260910/Erizas.md)).
- ✅ **Demostrado en Lean.** Algunos ingredientes.

## Qué no dice

> No descarta controles en una escala fija.

## Su historia

**Qué enseñó:** la mitad de las excursiones vivas cabe en una caja pequeña. En una caja pequeña los choques son inevitables. Con eso se cerró la versión uniforme de la ruta de Pirañas y Ballenas.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py erizas`
- Fuentes: [`Erizas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/frente20260910/Erizas.md)
- Afirmación 211 del registro del laboratorio (1 demostrada).

## Vecinas

[🐟 Pirañas](piranas.md) · [🐋 Ballenas](ballenas.md) · [🦫 Castoras](castoras.md)

---

← [🦫 Castoras](castoras.md) · [Recorrido completo](../recorridos/completo.md), parada 75 de 78 · [🐟 Pirañas](piranas.md) →
