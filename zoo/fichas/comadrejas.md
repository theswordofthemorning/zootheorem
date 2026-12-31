<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦡 Comadrejas

[English](../en/cards/comadrejas.md)

*Weasels. Two coordinates that measure how far a pair is from the meeting point.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

En vez de mirar los dos números, miran cuánto les falta para el vórtice. Esa distancia es D. Cuando D llega a 0 con el menor impar, se juntan en el paso siguiente.

## Dicho con precisión

Pareja {s, s+g} con el mapa T. Se define D = g − 2s − 1. Hay vórtice exactamente cuando D = 0 y s es impar. En los pasos compartidos D pasa a (D−1)/2 o (3D−1)/2, y si D es negativo nunca deja de serlo. La coordenada E = D − 3s evoluciona sola en cada tramo compartido.

## Un ejemplo

```text
paso   chico s   grande s+g   D = g − 2s − 1
  0       14        15        -28
  1        7        23        1
  2       11        35        1
  3       17        53        1
  4       26        80        1
  5       13        40        0
D=0 con s impar: es el vórtice. En el paso siguiente los dos valen 20.
```

## Su lugar en el árbol

Acompañan a una pareja concreta por su camino. No forman una rama propia.

## Cómo se sabe

- ✍️ **Prueba escrita.** Las reglas de D y de E, y el rebote de {2w, 6w+1} a {w, 9w+2}.

## Qué no dice

> El catálogo de familias de E es una medición aparte.

## Su historia

Omar preguntó qué aportaba una tercera coordenada, H. La respuesta ahorró trabajo: nada nuevo, porque H = 2D − E es el mayor de la pareja menos 1.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py comadrejas`
- Fuentes: [`nuevasfusion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/nuevasfusion.py)
- Afirmaciones 41, 42, 43 y 45 del registro del laboratorio (4 demostradas).

## Vecinas

[🦌 Ciervas](ciervas.md) · [🦁 Leonas](leonas.md) · [🐷 3 Chanchitos](chanchitos.md)

---

← [🐎 Yeguas](yeguas.md) · [Recorrido completo](../recorridos/completo.md), parada 4 de 78 · [🐕 Perras](perras.md) →
