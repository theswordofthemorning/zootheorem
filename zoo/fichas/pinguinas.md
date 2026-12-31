<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐧 Pingüinas

[English](../en/cards/pinguinas.md)

*Penguins. The load E − 2O goes further south without end.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** 🔗 Condicional

## Qué dice

Siempre más al sur. Restan a las divisiones el doble de los pasos impares, y ese número baja sin límite.

## Dicho con precisión

Mapa T. Sea λ = E − 2O, con E las divisiones y O los pasos impares hasta la primera llegada a 1. Bajo la ley gaussiana de Leen, λ toma todos los valores enteros negativos.

## Un ejemplo

```text
27: E=70 divisiones, O=41 impares, carga 70 − 82 = −12.
Cada vez más al sur (primer n con esa carga):
  6171 (−27), 13255 (−28), 26623 (−32), 35655 (−34), 52527 (−36), 77031 (−37), 142587 (−40),
  156159 (−41)
```

## Su lugar en el árbol

Etiqueta cada número que llega a 1 con su carga.

## Cómo se sabe

- 🔗 **Condicional.** Usa la ley de Leen, un resultado externo.

## Qué no dice

> Sólo habla de los números que llegan a 1. Falta revalidar el resultado externo.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py pinguinas`
- Fuentes: [`FRONTERA_CARGA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/FRONTERA_CARGA.md)
- Afirmación 375 del registro del laboratorio (1 demostrada).

## En los pabellones

- En la biblioteca: [¿A qué hora se llega?](../pabellones/biblioteca.md#a-qué-hora-se-llega)
- Con quién se cruzó: [R. Banthia](../pabellones/visitantes.md#casi-todos-los-números)

## Vecinas

[🦩 Flamencas](flamencas.md) · [🦙 Alpacas](alpacas.md)

---

← [🦗 Cigarras](cigarras.md) · [Recorrido completo](../recorridos/completo.md), parada 55 de 78 · [🦩 Flamencas](flamencas.md) →
