<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🪽 Golondrinas

[English](../en/cards/golondrinas.md)

*Swallows. The modified chain keeps coming back to the bottom.*

[Sala 2 · La granja](../salas/2-la-granja.md) · La cadena · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · ✅ Demostrado en Lean

## Qué dice

Siempre vuelven. En la cadena modificada, donde en lugar de fusionar se rebota, el viajero regresa al fondo una y otra vez.

## Dicho con precisión

La cadena modificada cambia la fusión en (1, 1) por un paso a (2, 2). Desde cualquier estado visita k ≤ 1 infinitas veces, con probabilidad 1.

## Un ejemplo

```text
La altura k no tiende a subir ni a bajar, salvo en k=0 con c impar y en (1, 1), donde sube 1.
Probabilidad de no haber vuelto todavía a k ≤ 1 saliendo de (3, 1):
  a los  4 pasos: 0,7500
  a los 10 pasos: 0,6123
  a los 16 pasos: 0,5008
  a los 22 pasos: 0,4392
```

## Su lugar en el árbol

Vuelve a las alturas bajas en infinitas generaciones.

## Cómo se sabe

- ✍️ **Prueba escrita.** El teorema.
- ✅ **Demostrado en Lean.** El aterrizaje 2-ádico que usa la prueba ([`aterrizajen2.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/aterrizajen2.lean)).

## Qué no dice

> Llegar al fondo no es lo mismo que caer en el estado que fusiona.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py golondrinas`
- Fuentes: [`oscilacion.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/oscilacion.py)
- Afirmaciones 167 y 179 del registro del laboratorio (2 demostradas).

## Vecinas

[🐇 Liebres](liebres.md) · [🐀 Ratas](ratas.md) · [🦡 Mangostas](mangostas.md)

---

← [🦅 Halconas](halconas.md) · [Recorrido completo](../recorridos/completo.md), parada 25 de 78 · [🦅 Águilas](aguilas.md) →
