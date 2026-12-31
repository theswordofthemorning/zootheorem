<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐟 Truchas

[English](../en/cards/truchas.md)

*Trout. A full theorem for a simplified model, swimming backwards in time.*

[Sala 2 · La granja](../salas/2-la-granja.md) · Los puentes · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

Nadan contra la corriente: leen la excursión desde el final hacia el principio. En un modelo simplificado, llamado V2, así se demuestra todo.

## Dicho con precisión

En V2 la altura es un paseo perezoso y no hay aritmética. Al invertir el tiempo aparece el paseo con peso h(k) = k − 1. La probabilidad de seguir vivo t pasos se comporta como 2/√(πt) desde k = 2.

## Un ejemplo

```text
Subir de k a k+1 al leer la excursión desde el final (peso k−1):
  desde  2: probabilidad 1 = 1,0000
  desde  3: probabilidad 3/4 = 0,7500
  desde  5: probabilidad 5/8 = 0,6250
  desde 10: probabilidad 5/9 = 0,5556
  desde 50: probabilidad 25/49 = 0,5102
Seguir vivo a los 100 pasos, por √100: 1,1214
Seguir vivo a los 400 pasos, por √400: 1,1266
Seguir vivo a los 900 pasos, por √900: 1,1276
El límite de esa columna es 2/√π = 1,1284.
```

## Su lugar en el árbol

Es un modelo de juguete, junto al árbol y no dentro.

## Cómo se sabe

- ✍️ **Prueba escrita.** El teorema del modelo V2 ([`teoremav2.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremav2.txt)).

## Qué no dice

> V2 no es la cadena real. El resultado no se traslada solo.

## Su historia

Truchas, Grullas y la reversión del tiempo formaban un programa llamado **Lurrus**. Era una subteoría, no un animal más.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py truchas`
- Fuentes: [`teoremav2.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremav2.txt)
- Afirmación 194 del registro del laboratorio (1 demostrada).

## Vecinas

[🦩 Grullas](grullas.md) · [🦌 Gacelas](gacelas.md) · [🐢 Tortugas](tortugas.md)

---

← [🕊️ Gaviotas](gaviotas.md) · [Recorrido completo](../recorridos/completo.md), parada 43 de 78 · [🦩 Grullas](grullas.md) →
