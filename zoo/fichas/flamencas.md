<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦩 Flamencas

[English](../en/cards/flamencas.md)

*Flamingos. Every load comes back in every high enough window.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** 🔗 Condicional

## Qué dice

Vuelven a la misma laguna cada temporada. Cada carga reaparece una y otra vez, sin saltarse ninguna ventana lo bastante alta.

## Dicho con precisión

Mapa T, λ como en Pingüinas. Fijada una carga, todo intervalo [Y, 1,065·Y) suficientemente alto contiene números con esa carga, incluso dentro de una progresión fija módulo 2^b·3^a.

## Un ejemplo

```text
ventana               cuántos con carga −12   el primero
[2000, 2130)          11                      2023
[5000, 5325)          0                       ninguno
[10000, 10650)        0                       ninguno
[20000, 21300)        83                      20002
[50000, 53250)        15                      50011
[100000, 106500)      5                       101159
Abajo hay ventanas vacías. El teorema promete visitas en las suficientemente altas, y no dice
  desde dónde.
```

## Su lugar en el árbol

Encuentra miembros de cada carga dentro de cualquier subfamilia fijada.

## Cómo se sabe

- 🔗 **Condicional.** Usa la ley local de Leen y la densidad de predecesores de Mazur.

## Qué no dice

> No se sabe a partir de qué Y empieza a cumplirse.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py flamencas`
- Fuentes: [`VENTANAS_CARGA.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261209/VENTANAS_CARGA.md)
- Afirmación 377 del registro del laboratorio (1 demostrada).

## En los pabellones

- En la biblioteca: [¿A qué hora se llega?](../pabellones/biblioteca.md#a-qué-hora-se-llega)

## Vecinas

[🐧 Pingüinas](pinguinas.md) · [🦙 Alpacas](alpacas.md)

---

← [🐧 Pingüinas](pinguinas.md) · [Recorrido completo](../recorridos/completo.md), parada 56 de 78 · [🪲 Luciérnagas](luciernagas.md) →
