<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦩 Grullas

[English](../en/cards/grullas.md)

*Cranes. The typical exit size barely depends on where you start.*

[Sala 2 · La granja](../salas/2-la-granja.md) · Los puentes · [Índice](../README.md)

**Estado:** 📏 Medido

## Qué dice

Migran desde lugares muy distintos y llegan casi al mismo sitio. Lo midieron en el modelo y en la cadena real.

## Dicho con precisión

En V2, la mediana del valor absoluto al terminar una excursión larga se acerca a 17,50. En la cadena real, la mediana de log₁₀|u| al volver va de 1,195 a 1,263 para arranques de 997 a 999 999 937.

## Un ejemplo

```text
4000 excursiones simuladas al revés en el modelo V2, semilla fija: mediana 17,65.
Registro del laboratorio con 20 000: mediana 17,50.
En la cadena real, registro del laboratorio, mediana de log10|u| al volver:
  desde c0 = 997:          +1,195
  desde c0 = 999983:       +1,213
  desde c0 = 999999937:    +1,263
```

## Su lugar en el árbol

Compara excursiones que nacen en estados muy alejados.

## Cómo se sabe

- 📏 **Medido.** Las dos medianas.

## Qué no dice

> Es una medición. Falta el control uniforme para convertirla en teorema.

## Su historia

Formaba parte del programa **Lurrus**, con las Truchas.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py grullas`
- Fuentes: [`medianauniversal.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/medianauniversal.py)
- Afirmaciones 192 y 195 del registro del laboratorio (2 medidas).

## Vecinas

[🐟 Truchas](truchas.md) · [🦌 Gacelas](gacelas.md)

---

← [🐟 Truchas](truchas.md) · [Recorrido completo](../recorridos/completo.md), parada 44 de 78 · [🪰 Efímeras](efimeras.md) →
