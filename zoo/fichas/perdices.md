<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐦 Perdices

[English](../en/cards/perdices.md)

*Partridges. How quickly the chain forgets where it started, modulo powers of 3.*

[Sala 4 · La Casa](../salas/4-la-casa.md) · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · ✅ Demostrado en Lean

## Qué dice

Tienen mala memoria, y eso ayuda. Módulo 3^m, después de m pasos impares ya no se nota desde dónde se salió.

## Dicho con precisión

Mapa T sobre los restos módulo 3^m. Leer una palabra con s unos multiplica las diferencias por 3^s. Con s ≥ m, el resultado no depende del arranque. Además, si una órbita positiva nunca repite, la suma de los inversos de sus valores converge.

## Un ejemplo

```text
Restos módulo 9 tras leer una palabra, saliendo de 0, 1, …, 8:
  0000 (0 impares): 0 4 8 3 7 2 6 1 5
  0100 (1 impares): 8 2 5 8 2 5 8 2 5
  0110 (2 impares): 4 4 4 4 4 4 4 4 4
Con dos impares ya da igual dónde se empezó: 9 = 3^2.
Tres pasos sin bajar de 1 dejan a 3 y a 7: 3 → 5 → 8 → 4 y 7 → 11 → 17 → 26.
```

## Su lugar en el árbol

Trabaja en las generaciones ternarias.

## Cómo se sabe

- ✍️ **Prueba escrita.** El olvido.
- ✅ **Demostrado en Lean.** La suma de inversos y los mínimos futuros ([`COLISIONES.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/perdices20261007/COLISIONES.md), [`MINIMOS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/perdices20261007/MINIMOS.md)).

## Qué no dice

> Estrecha el retrato de una excepción. No la excluye: la fuga y los ciclos siguen abiertos.

## Su historia

La convergencia de la suma tiene un antecedente en García y Tal (1999). No se reclama prioridad.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py perdices`
- Fuentes: [`LEEME.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/perdices20261007/LEEME.md), [`PERDICES.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/casa20261005_recuperada/PERDICES.md)
- Publicado: [10.5281/zenodo.25071970](https://doi.org/10.5281/zenodo.25071970)
- Sin afirmación propia en el registro. Su apoyo está en el mapa y en los documentos enlazados.

## En los pabellones

- En la biblioteca: [El retrato de quien no repite](../pabellones/biblioteca.md#el-retrato-de-quien-no-repite)
- En las fases: [Perdices](../pabellones/fases.md#perdices), [El permanente](../pabellones/fases.md#el-permanente), [Regresos bajo un techo](../pabellones/fases.md#regresos-bajo-un-techo), [Cimas de precio](../pabellones/fases.md#cimas-de-precio)
- Su texto en Lean: [Quien no repite se aleja](../pabellones/lean.md#quien-no-repite-se-aleja)
- Senderos: [Los números de Mahler](../pabellones/senderos.md#los-números-de-mahler), [La ruta de Judas](../pabellones/senderos.md#la-ruta-de-judas), [¿Cuántos destinos quedan?](../pabellones/senderos.md#cuántos-destinos-quedan)
- Puertas abiertas: [¿Se cruza siempre el pronóstico?](../pabellones/abiertas.md#se-cruza-siempre-el-pronóstico)
- Con quién se cruzó: [M. Garcia y F. Tal](../pabellones/visitantes.md#casi-todos-los-números)
- Ideas de Omar: [O15](../pabellones/ideas.md#o15--hacer-chocar-propiedades), [O16](../pabellones/ideas.md#o16--guardar-la-semilla-en-la-salida), [O18](../pabellones/ideas.md#o18--reabrir-perdices-después-del-balance), [O19](../pabellones/ideas.md#o19--mirar-una-idea-de-otra-disciplina)

## Vecinas

[🦌 Corzas](corzas.md) · [🐱 Jinetas](jinetas.md) · [🐭 Chinchillas](chinchillas.md)

---

← [🪲 Luciérnagas](luciernagas.md) · [Recorrido completo](../recorridos/completo.md), parada 58 de 78 · [🐱 Jinetas](jinetas.md) →
