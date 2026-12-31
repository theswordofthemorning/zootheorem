<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🕊️ Gaviotas

[English](../en/cards/gaviotas.md)

*Gulls. A martingale bound for the bias of a conditioned coin.*

[Sala 2 · La granja](../salas/2-la-granja.md) · Los puentes · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · 🔢 Conteo exacto

## Qué dice

Al mirar sólo los caminos que terminan en el fondo, la moneda parece trucada. Las Gaviotas demuestran que el truco no puede ser grande.

## Dicho con precisión

Si F es el suceso «terminar en k ≤ 1», |E[(Ee − E0)·1_F]| ≤ √(N·V), donde N es el número esperado de monedas compartidas y V la varianza que aporta F.

## Un ejemplo

```text
T     lo que se quiere acotar   la cota
6     0,1094                    0,7252
10    0,0840                    0,9556
14    0,0639                    1,1260
```

## Su lugar en el árbol

Promedia sobre todos los caminos de una generación dada.

## Cómo se sabe

- ✍️ **Prueba escrita.** La desigualdad.
- 🔢 **Conteo exacto.** La suma completa queda bajo el umbral 0,2446 en T = 16, 20, 24 y 28.

## Qué no dice

> Los límites cuando T crece conservan una hipótesis local.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py gaviotas`
- Fuentes: [`gaviotas.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/gaviotas.py)
- Afirmación 183 del registro del laboratorio (1 demostrada).

## Vecinas

[🐦‍⬛ Urracas](urracas.md) · [🪿 Garzas](garzas.md) · [🕊️ Tórtolas](tortolas.md)

---

← [🔭 Suricatas](suricatas.md) · [Recorrido completo](../recorridos/completo.md), parada 42 de 78 · [🐟 Truchas](truchas.md) →
