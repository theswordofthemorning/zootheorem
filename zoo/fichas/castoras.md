<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦫 Castoras

[English](../en/cards/castoras.md)

*Beavers. An exact balance sheet, and a small example that defeats the hoped-for shrinking.*

[Sala 7 · El foso](../salas/7-el-foso.md) · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · ✅ Demostrado en Lean · ❌ Refutado

## Qué dice

Construyeron un dique con todas las corrientes anotadas. El balance es exacto, pero no obliga al agua a bajar.

## Dicho con precisión

El exceso de choques tras un paso se escribe con cuatro corrientes exactas. Un reparto inventado en los ocho restos módulo 8 hace crecer el exceso por 48/25.

## Un ejemplo

```text
Reparto inventado en k=2 sobre los restos 0…7: [4, 3, 0, 3, 0, 3, 0, 3]
Un paso después: k=2 → [8, 0, 0, 0], k=3 → [3, 3, 3, 3]
Exceso antes: 5/8. Exceso después: 6/5. Razón: 48/25, mayor que 1.
Bastó un ejemplo para saber que el balance, solo, no hace encoger el exceso.
```

## Su lugar en el árbol

Una sola generación, con un reparto elegido a mano.

## Cómo se sabe

- ✍️ **Prueba escrita.** El balance y los contraejemplos.
- ✅ **Demostrado en Lean.** Sus ingredientes algebraicos.
- ❌ **Refutado.** Que el balance, solo, haga encoger cualquier reparto.

## Qué no dice

> El contraejemplo es un reparto inventado. No dice que la cadena real llegue a producirlo.

## Su historia

**Qué enseñó:** antes de buscar una prueba general conviene probar con el reparto más pequeño posible. Aquí bastaron ocho números.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py castoras`
- Fuentes: [`Castoras.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/frente20260910/Castoras.md)
- Afirmación 210 del registro del laboratorio (1 demostrada).

## Vecinas

[🦔 Erizas](erizas.md) · [🐟 Pirañas](piranas.md) · [🔭 Suricatas](suricatas.md)

---

← [🐦 Queltehues](queltehues.md) · [Recorrido completo](../recorridos/completo.md), parada 74 de 78 · [🦔 Erizas](erizas.md) →
