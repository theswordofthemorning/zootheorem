<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦡 Tejonas

[English](../en/cards/tejonas.md)

*Badgers. The bridge from random coins back to actual integers.*

[Sala 3 · Los vecinos famosos](../salas/3-los-vecinos-famosos.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Excavan el túnel entre el azar y los números de verdad. Lo que vale para las monedas vale, contando, para las parejas de enteros.

## Dicho con precisión

Para todo t, los estados de las parejas (n, n+1) con n recorriendo un sistema completo de restos módulo 2^t se reparten exactamente como los de las 2^t palabras de t bits.

## Un ejemplo

```text
estado a los 12 pasos   parejas (n, n+1), n=1…4096   palabras de 12 bits
juntos                  1476                         1476
(0, 1)                  83                           83
(1, 1)                  60                           60
(1, 2)                  106                          106
(2, -1)                 98                           98
Coinciden en los 361 estados distintos, sin excepción.
```

## Su lugar en el árbol

Identifica cada palabra de t bits con una clase de restos de la generación t.

## Cómo se sabe

- ✅ **Demostrado en Lean.** El transporte exacto ([`Tejonas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Tejonas.lean)).

## Qué no dice

> Es una igualdad de conteos completos. No dice qué hará un número concreto. Falta revisión humana.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py tejonas`
- Fuentes: [`Tejonas.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/Tejonas.md)
- Publicado: [10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524)
- Afirmación 231 del registro del laboratorio (1 demostrada).

## En los pabellones

- En la biblioteca: [Casi todos los vecinos se juntan](../pabellones/biblioteca.md#casi-todos-los-vecinos-se-juntan), [Un vecino en la mitad del camino](../pabellones/biblioteca.md#un-vecino-en-la-mitad-del-camino)
- Secuencias: [A400486](../pabellones/secuencias.md#a400486--la-cuenta-de-gao)
- Muros: [Muro 8 · Los relojes](../pabellones/muros.md#muro-8--los-relojes)
- En las fases: [La ley de los mínimos](../pabellones/fases.md#la-ley-de-los-mínimos), [La clase y el reloj](../pabellones/fases.md#la-clase-y-el-reloj)
- Su texto en Lean: [Casi todos los vecinos se juntan](../pabellones/lean.md#casi-todos-los-vecinos-se-juntan)
- Constantes: [La mitad y el tercio](../pabellones/constantes.md#la-mitad-y-el-tercio)
- Puertas abiertas: [¿Cómo de cerca está el buen vecino?](../pabellones/abiertas.md#cómo-de-cerca-está-el-buen-vecino)
- Con quién se cruzó: [R. Banthia](../pabellones/visitantes.md#casi-todos-los-números)
- Ideas de Omar: [O07](../pabellones/ideas.md#o07--una-clase-y-un-individuo)

## Vecinas

[🐾 Martas](martas.md) · [🦁 Leonas](leonas.md) · [🐺 Hienas](hienas.md)

---

← [🐾 Martas](martas.md) · [Recorrido completo](../recorridos/completo.md), parada 50 de 78 · [🐺 Hienas](hienas.md) →
