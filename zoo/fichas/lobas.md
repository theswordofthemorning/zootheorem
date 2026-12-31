<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐺 Lobas

[English](../en/cards/lobas.md)

*She-wolves. No finite window can prove that growth is slower than 2.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita

## Qué dice

En lo alto de la torre nadie las alcanza: mientras k sea al menos 2, ningún paso puede fusionar. Por eso mirar sólo una parte de la torre no basta.

## Dicho con precisión

Desde un estado con altura k ≥ 2 la fusión tarda al menos k pasos. Antes, todas las continuaciones siguen vivas. Ninguna caja finita puede demostrar que el crecimiento λ sea menor que 2.

## Un ejemplo

```text
torre k   pasos   palabras vivas
2         1       2 de 2
4         3       8 de 8
6         5       32 de 32
8         7       128 de 128
11        10      1024 de 1024
```

## Su lugar en el árbol

Las alturas grandes dan muchas generaciones seguidas sin ninguna fusión.

## Cómo se sabe

- ✍️ **Prueba escrita.** La libertad de la torre y su consecuencia.

## Qué no dice

> Es un límite del método de cajas. No dice cuánto vale λ.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py lobas`
- Fuentes: [`matriztransferencia.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/matriztransferencia.py)
- Sin afirmación propia en el registro. Su apoyo está en el mapa y en los documentos enlazados.

## Vecinas

[🐈‍⬛ Pumas](pumas.md) · [🦞 Langostas](langostas.md)

---

← [🦊 Zorras](zorras.md) · [Recorrido completo](../recorridos/completo.md), parada 33 de 78 · [🐈‍⬛ Pumas](pumas.md) →
