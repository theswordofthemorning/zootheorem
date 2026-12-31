<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦌 Gacelas

[English](../en/cards/gacelas.md)

*Gazelles. Long excursions are common enough, and end in a controlled window.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Escapan durante mucho rato, pero no para siempre. Dan un mínimo garantizado de escape y una ventana de tiempo para el regreso.

## Dicho con precisión

Excursión desde (2, c₀) hasta la altura k = 1. La función k − 1 se conserva en promedio, y la probabilidad de seguir fuera a los t pasos es al menos 1/(t+1). Hay además una ventana explícita de regreso con |c| acotado.

## Un ejemplo

```text
Excursión desde (2, 5), hasta llegar a k=1:
t     probabilidad de seguir fuera   1/(t+1)
1     0,5000                         0,5000
2     0,5000                         0,3333
5     0,4375                         0,1667
10    0,3398                         0,0909
16    0,2673                         0,0588
22    0,2285                         0,0435
```

## Su lugar en el árbol

Una excursión: sale de las alturas bajas y vuelve varias generaciones después.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La supervivencia y la ventana conjunta ([`Supervivencia.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Supervivencia.lean), [`Ventana.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Ventana.lean)).

## Qué no dice

> Cada ventana tiene sus hipótesis. No se mezclan entre sí.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py gacelas`
- Fuentes: [`Gacelas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/frente20260910/Gacelas.md)
- Publicado: [10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524)
- Afirmaciones 213, 218, 222 y 225 del registro del laboratorio (4 demostradas).

## En los pabellones

- En la biblioteca: [Casi todos los vecinos se juntan](../pabellones/biblioteca.md#casi-todos-los-vecinos-se-juntan)
- Muros: [Muro 6 · Diez cruces](../pabellones/muros.md#muro-6--diez-cruces)

## Vecinas

[🦡 Mangostas](mangostas.md) · [🐜 Hormigas](hormigas.md) · [🦎 Lagartijas](lagartijas.md)

---

← [🦡 Mangostas](mangostas.md) · [Recorrido completo](../recorridos/completo.md), parada 47 de 78 · [🦎 Lagartijas](lagartijas.md) →
