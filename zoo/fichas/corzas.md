<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🦌 Corzas

[English](../en/cards/corzas.md)

*Roe Deer. A portrait of the number that would escape forever.*

[Sala 4 · La Casa](../salas/4-la-casa.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Dibujan al fugitivo sin haberlo visto nunca. Si existiera, tendría que ser rarísimo, y aquí están sus rasgos.

## Dicho con precisión

Mapa T. Un fugitivo cumple 3^(impares hasta k) ≥ 2^k para todo k. Entonces su órbita no está acotada, nunca repite, no vuelve bajo su inicio, deja resto 3 módulo 4 y sube en más de 63 de cada 100 pasos. Los fugitivos tienen densidad 0.

## Un ejemplo

```text
pasos K   restos sin bajar nunca de 1   de 2^K
3         2                             25,00 %
6         8                             12,50 %
10        64                            6,25 %
14        734                           4,48 %
Todos los que aguantan dejan resto 3 módulo 4.
Como 3^63 < 2^100, un fugitivo tendría que subir en más de 63 de cada 100 pasos.
```

## Su lugar en el árbol

Sobrevive en una parte cada vez más pequeña de cada generación binaria.

## Cómo se sabe

- ✅ **Demostrado en Lean.** El retrato completo ([`CasaFugitivo.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/casa20261005_recuperada/CasaFugitivo.lean)).

## Qué no dice

> Es un retrato. No demuestra que no haya fugitivos.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py corzas`
- Fuentes: [`CORZAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/casa20261005_recuperada/CORZAS.md), [`CONCILIACION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/jinetas20261010/CONCILIACION.md)
- Sin afirmación propia en el registro. Su apoyo está en el mapa y en los documentos enlazados.

## En los pabellones

- En la biblioteca: [El retrato de quien no repite](../pabellones/biblioteca.md#el-retrato-de-quien-no-repite)
- En las fases: [La Casa](../pabellones/fases.md#la-casa)
- Su texto en Lean: [Quien no repite se aleja](../pabellones/lean.md#quien-no-repite-se-aleja)
- Constantes: [El equilibrio](../pabellones/constantes.md#el-equilibrio)
- Senderos: [Los números de Mahler](../pabellones/senderos.md#los-números-de-mahler)
- Puertas abiertas: [¿Se cruza siempre el pronóstico?](../pabellones/abiertas.md#se-cruza-siempre-el-pronóstico)
- Con quién se cruzó: [J.-L. Verger-Gaugry](../pabellones/visitantes.md#casi-todos-los-números)
- Ideas de Omar: [O13](../pabellones/ideas.md#o13--la-casa), [O14](../pabellones/ideas.md#o14--la-racha-25-y-la-vuelta-completa), [O15](../pabellones/ideas.md#o15--hacer-chocar-propiedades), [O50](../pabellones/ideas.md#o50--conservar-los-enlaces-en-orden), [O52](../pabellones/ideas.md#o52--reconocer-al-mismo-viajero-por-dos-caminos)

## Vecinas

[🐭 Chinchillas](chinchillas.md) · [🐦 Perdices](perdices.md) · [🐆 Ocelotas](ocelotas.md)

---

← [🐱 Jinetas](jinetas.md) · [Recorrido completo](../recorridos/completo.md), parada 60 de 78 · [🐭 Chinchillas](chinchillas.md) →
