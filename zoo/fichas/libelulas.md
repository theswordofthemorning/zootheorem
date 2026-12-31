<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🪰 Libélulas

[English](../en/cards/libelulas.md)

*Dragonflies. The number of mixed steps in a balanced merge is always even.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · 🔢 Conteo exacto

**También se llamó:** Libélula y Teorema de la libélula.

## Qué dice

Cada paso mixto le da un paso impar a uno de los dos y no al otro. Si al final los dos tienen los mismos, los pasos mixtos se pagaron de dos en dos.

## Dicho con precisión

Mapa T. Si n ≠ m se juntan con igual número de pasos impares, la cantidad de pasos mixtos es par y al menos 2.

## Un ejemplo

```text
pasos mixtos   clases que se estrenan hasta el nivel 13
      1        0
      2        11
      3        0
      4        9
      5        0
      6        52
      7        0
      8        53
      9        0
     10        17
     11        0
     12        1
```

## Su lugar en el árbol

Vale en cualquier rama donde haya un encuentro equilibrado.

## Cómo se sabe

- ✍️ **Prueba escrita.** El balance de los pasos.
- 🔢 **Conteo exacto.** Todos los niveles hasta 2^26.

## Qué no dice

> Es un balance ya documentado antes. El laboratorio no reclama prioridad.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py libelulas`
- Fuentes: [`Garzas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/oeis20260924/Garzas.md)
- Sin afirmación propia en el registro. Su apoyo está en el mapa y en los documentos enlazados.

## Vecinas

[🪿 Garzas](garzas.md) · [🐎 Yeguas](yeguas.md) · [🦒 Jirafas](jirafas.md)

---

← [🪿 Garzas](garzas.md) · [Recorrido completo](../recorridos/completo.md), parada 16 de 78 · [🦁 Leonas](leonas.md) →
