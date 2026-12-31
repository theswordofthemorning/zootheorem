<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🪿 Garzas

[English](../en/cards/garzas.md)

*Herons. Where two roads arrive at the same number: exactly at 2 mod 3.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · 📏 Medido

## Qué dice

Esperan en los cruces. A un número se puede llegar por dos caminos sólo si deja resto 2 al dividirlo por 3.

## Dicho con precisión

Mapa T. A m se llega siempre desde 2m. También se llega desde (2m−1)/3 si y sólo si m ≡ 2 módulo 3. Si dos caminos distintos se juntan, lo hacen en un número así.

## Un ejemplo

```text
A 20 se llega desde 40 y desde 13, y 20 = 3·6+2.
A 21 y a 22 sólo se llega desde su doble, 42 y 44.
Comprobado hasta 20000: hay dos caminos de entrada justo cuando el resto módulo 3 es 2.
```

## Su lugar en el árbol

Mira el árbol al revés: qué números tienen dos hijos hacia atrás.

## Cómo se sabe

- ✍️ **Prueba escrita.** El lema de los dos caminos de entrada.
- 📏 **Medido.** La primera etapa del nombre: el sesgo de una moneda condicionada, casi todo en alturas k ≤ 3 y de hasta unos 0,03 por moneda.

## Qué no dice

> El nombre se usó en dos etapas. La medición antigua no es la prueba posterior.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py garzas`
- Fuentes: [`Garzas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/oeis20260924/Garzas.md), [`monedacondicionada.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/monedacondicionada.py)
- Afirmación 180 del registro del laboratorio (1 medida).

## En los pabellones

- En la biblioteca: [Llegar a tiempo y con la cuenta exacta](../pabellones/biblioteca.md#llegar-a-tiempo-y-con-la-cuenta-exacta), [Cuánto se puede haber crecido](../pabellones/biblioteca.md#cuánto-se-puede-haber-crecido)
- Con quién se cruzó: [K. Monks, K. G. Monks, K. M. Monks y M. Monks](../pabellones/visitantes.md#encontrarse-con-otro-número)
- Ideas de Omar: [O24](../pabellones/ideas.md#o24--las-v-y-la-línea-que-las-une), [O39](../pabellones/ideas.md#o39--dos-v-lejanas)

## Vecinas

[🪰 Libélulas](libelulas.md) · [🦌 Ciervas](ciervas.md) · [🦎 Komodo 3](komodo.md)

---

← [🦦 Nutrias](nutrias.md) · [Recorrido completo](../recorridos/completo.md), parada 15 de 78 · [🪰 Libélulas](libelulas.md) →
