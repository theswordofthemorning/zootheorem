<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦅 Halconas

[English](../en/cards/halconas.md)

*Falcons. The live weight in any finite band of heights fades to zero.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

Desde lo alto vigilan una franja de alturas. El peso de las parejas que siguen vivas en ella se apaga con el tiempo.

## Dicho con precisión

Para cada K, la proporción de palabras de t bits que siguen vivas con k ≤ K tiende a 0 cuando t crece.

## Un ejemplo

```text
t     peso de las palabras vivas con k ≤ 2
4     0,7500
8     0,4453
12    0,3760
16    0,3278
20    0,2922
24    0,2651
```

## Su lugar en el árbol

Una franja de alturas fija, seguida por todas las generaciones.

## Cómo se sabe

- ✍️ **Prueba escrita.** Corolario de Abejas, Hormigas y Moscas.

## Qué no dice

> Es peso sobre el total. No es lo mismo que el peso entre las que siguen vivas.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py halconas`
- Fuentes: [`minorizacion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/minorizacion.py)
- Sin afirmación propia en el registro. Su apoyo está en el mapa y en los documentos enlazados.

## Vecinas

[🐝 Abejas](abejas.md) · [🪰 Moscas](moscas.md) · [🐇 Liebres](liebres.md)

---

← [🐝 Abejas](abejas.md) · [Recorrido completo](../recorridos/completo.md), parada 24 de 78 · [🪽 Golondrinas](golondrinas.md) →
