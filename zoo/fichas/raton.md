<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐭 Ratón

[English](../en/cards/raton.md)

*The Mouse. Collatz is the same as: every number meets a smaller one.*

[Sala 5 · El Ratón y el Zorro](../salas/5-el-raton-y-el-zorro.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

La idea de Omar que cambió el juego: no hace falta seguir a un número hasta el 1. Basta que en algún momento **se encuentre con uno más pequeño**, aunque lleguen a distinta hora.

## Dicho con precisión

Collatz equivale a que cada n > 1 comparta algún valor de su camino con un entero positivo menor, con relojes independientes. Una tabla finita módulo 589824 = 9·2^16 da ese menor en 583009 familias.

## Un ejemplo

```text
15 se encuentra con el menor 13 en 20: 15 llega en 6 pasos y 13 en 1.
27 es más terco: con 58 pasos por lado no encuentra a ningún menor. En el paso 59 cae justo
  sobre 23.
57788187 y 28892475 se encuentran en 692, a los 159 y a los 74 pasos.
De 589824 familias, el certificado da un gemelo menor en 583009: el 98,84457 %.
Quedaron 6815 sin regla.
```

## Su lugar en el árbol

Es el tronco: raíz → 589824 familias. Deja 6815 abiertas.

## Cómo se sabe

- ✅ **Demostrado en Lean.** La equivalencia ([`IgualdadIdentitaria.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/IgualdadIdentitaria.lean)) y la tabla módulo 589824 ([`Contraofensiva.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/Contraofensiva.lean)).

## Qué no dice

> Falta un encuentro para cada número de las familias abiertas. La equivalencia no es una prueba de Collatz.

## Su historia

Omar la propuso el 11 de diciembre de 2026, como una copa donde las ramas se unen. Es una relación de igualdad: si dos caminos se tocan, comparten todo su futuro.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py raton`
- Fuentes: [`RATON.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/RATON.md), [`FASE_2_RATON_CON_COLLATZ.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/FASE_2_RATON_CON_COLLATZ.md), [`METODOS_PARA_X.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/METODOS_PARA_X.md), [`IgualdadIdentitaria.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/IgualdadIdentitaria.lean), y 229 más en [`censo.json`](../censo.json)
- Publicado: [10.5281/zenodo.25173189](https://doi.org/10.5281/zenodo.25173189)
- 131 afirmaciones del registro del laboratorio (129 demostradas y 2 medidas). La lista está en [`censo.json`](../censo.json).

## En los pabellones

- En la biblioteca: [Basta con encontrar a uno menor](../pabellones/biblioteca.md#basta-con-encontrar-a-uno-menor), [Cuatro pasos antes](../pabellones/biblioteca.md#cuatro-pasos-antes), [Dieciséis pasos o ningún plazo](../pabellones/biblioteca.md#dieciséis-pasos-o-ningún-plazo), [La hora de la primera cita](../pabellones/biblioteca.md#la-hora-de-la-primera-cita), [La casa de los tres pisos](../pabellones/biblioteca.md#la-casa-de-los-tres-pisos), [The Same Integer](../pabellones/biblioteca.md#the-same-integer)
- Muros: [Muro 1 · Los fantasmas](../pabellones/muros.md#muro-1--los-fantasmas), [Muro 2 · Los plazos](../pabellones/muros.md#muro-2--los-plazos), [Muro 5 · Cuarenta y cuatro pasos](../pabellones/muros.md#muro-5--cuarenta-y-cuatro-pasos)
- Pisos: [Piso 1 · Los números](../pabellones/pisos.md#piso-1--los-números), [Piso 2 · Las uves](../pabellones/pisos.md#piso-2--las-uves), [Piso 3 · El mapa](../pabellones/pisos.md#piso-3--el-mapa)
- En las fases: [Igualdad identitaria](../pabellones/fases.md#igualdad-identitaria), [Los frentes de Ratón](../pabellones/fases.md#los-frentes-de-ratón), [El certificado de Ratón](../pabellones/fases.md#el-certificado-de-ratón), [La red de 45 pasos](../pabellones/fases.md#la-red-de-45-pasos), [El mapa de las uves](../pabellones/fases.md#el-mapa-de-las-uves), [El mismo entero](../pabellones/fases.md#el-mismo-entero)
- Su texto en Lean: [La ley de Omar](../pabellones/lean.md#la-ley-de-omar), [La tabla del Ratón](../pabellones/lean.md#la-tabla-del-ratón), [El número 45](../pabellones/lean.md#el-número-45), [El mismo entero](../pabellones/lean.md#el-mismo-entero)
- Constantes: [Los números de la casa](../pabellones/constantes.md#los-números-de-la-casa)
- Puertas abiertas: [La pregunta grande](../pabellones/abiertas.md#la-pregunta-grande), [¿Son tan duros los otros fantasmas?](../pabellones/abiertas.md#son-tan-duros-los-otros-fantasmas), [¿Avisa la primera visita?](../pabellones/abiertas.md#avisa-la-primera-visita), [¿Se puede empaquetar la excepción?](../pabellones/abiertas.md#se-puede-empaquetar-la-excepción)
- Con quién se cruzó: [L. E. Garner](../pabellones/visitantes.md#los-cimientos), [K. M. Monks](../pabellones/visitantes.md#encontrarse-con-otro-número), [R. Burson](../pabellones/visitantes.md#encontrarse-con-otro-número), [M. Ansari](../pabellones/visitantes.md#encontrarse-con-otro-número), [lyapunov_weaver y otros, en rStation](../pabellones/visitantes.md#encontrarse-con-otro-número), [G. T. Leavens y M. Vermeulen](../pabellones/visitantes.md#comprobar-con-ordenador), [D. Bařina](../pabellones/visitantes.md#comprobar-con-ordenador), [V. Angeltveit](../pabellones/visitantes.md#comprobar-con-ordenador)
- Ideas de Omar: [O09](../pabellones/ideas.md#o09--volver-a-mirar-el-valor), [O20](../pabellones/ideas.md#o20--la-copa-de-un-árbol-infinito), [O21](../pabellones/ideas.md#o21--el-alcance-de-la-igualdad), [O23](../pabellones/ideas.md#o23--una-base-x-de-familias)

## Vecinas

[🦊 El Zorro de 3 Collatz](zorro.md) · [🧜 Tritonas](tritonas.md) · [🦎 Camaleonas](camaleonas.md) · [🦇 Murciélagas](murcielagas.md) · [🦙 Vicuñas](vicunas.md)

---

← [🦙 Vicuñas](vicunas.md) · [Recorrido completo](../recorridos/completo.md), parada 66 de 78 · [🦊 El Zorro de 3 Collatz](zorro.md) →
