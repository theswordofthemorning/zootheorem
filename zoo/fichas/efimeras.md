<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🪰 Efímeras

[English](../en/cards/efimeras.md)

*Mayflies. A seven-sigma effect that lived only one day.*

[Sala 2 · La granja](../salas/2-la-granja.md) · Los puentes · [Índice](../README.md)

**Estado:** 📏 Medido

## Qué dice

Viven un día. Un sesgo muy llamativo, de 7 sigmas, desapareció al mirar más tarde: venía de las cifras del número inicial.

## Dicho con precisión

La cadena real desde (2, c₀). La primera racha queda decidida por las últimas cifras de c₀. En las rachas que cierran después del paso 100, la diferencia entre los dos bits de apertura se anula.

## Un ejemplo

```text
arranque c0     tras bit 0       tras bit 1
999983          racha 0 fija     racha 1 o más
999999937       racha 1 o más    racha 0 fija
La primera racha está escrita en las cifras de c0, y cambia de un arranque a otro.
Registro del laboratorio, 260 000 excursiones: la diferencia entre bits de apertura era de 7
  sigmas
con c0 = 999983. En las rachas que cierran después del paso 100 se anuló (z = −0,2 y −0,4).
```

## Su lugar en el árbol

El efecto vive en las primeras generaciones y se borra en las siguientes.

## Cómo se sabe

- 📏 **Medido.** 260 000 excursiones, dos arranques.

## Qué no dice

> Vale para esas ventanas y esos arranques.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py efimeras`
- Fuentes: [`dominacioncondicionada.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/dominacioncondicionada.py)
- Afirmación 199 del registro del laboratorio (1 medida).

## Vecinas

[🦡 Mangostas](mangostas.md) · [🐍 Víboras](viboras.md) · [🦗 Cigarras](cigarras.md)

---

← [🦩 Grullas](grullas.md) · [Recorrido completo](../recorridos/completo.md), parada 45 de 78 · [🦡 Mangostas](mangostas.md) →
