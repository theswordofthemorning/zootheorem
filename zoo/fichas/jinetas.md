<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐱 Jinetas

[English](../en/cards/jinetas.md)

*Genets. A tempting ordering of words, broken by three short examples.*

[Sala 4 · La Casa](../salas/4-la-casa.md) · [Índice](../README.md)

**Estado:** ✍️ Prueba escrita · ✅ Demostrado en Lean · ❌ Refutado

## Qué dice

Saltan de una palabra a otra cambiando 01 por 10. Parecía que cada salto movía la cuenta siempre en la misma dirección. No es así.

## Dicho con precisión

Mapa T. Al cambiar un 01 por 10 en una palabra, su término aditivo baja exactamente 2^i·3^q. El margen D·n − B de la semilla mínima, en cambio, puede bajar y luego subir.

## Un ejemplo

```text
palabra    semilla   aditivo   final   margen   ¿paradoja?
00111101   188       908       182     1536     no
01011101   18        746       20      −512     sí
10011101   189       665       182     1792     no
Cada palabra sale de la anterior cambiando un 01 por 10. El margen baja y luego sube.
```

## Su lugar en el árbol

Compara clases de restos vecinas de una misma generación.

## Cómo se sabe

- ✍️ **Prueba escrita.** La ley del intercambio.
- ✅ **Demostrado en Lean.** Prefijos y rachas ([`JinetasPrefijos.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/jinetas20261010/JinetasPrefijos.lean), [`JinetasRachas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/jinetas20261010/JinetasRachas.lean)).
- ❌ **Refutado.** Que el margen cambie siempre en la misma dirección.

## Qué no dice

> Que los prefijos sean compatibles no obliga a que exista una semilla positiva fija.

## Su historia

**Qué enseñó:** cambiar la palabra cambia también la semilla. Tres palabras de ocho bits bastaron para verlo.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py jinetas`
- Fuentes: [`LEEME.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/jinetas20261010/LEEME.md)
- Afirmaciones 290, 291, 292 y 293 del registro del laboratorio (3 demostradas y 1 refutada).

## En los pabellones

- En las fases: [Jinetas](../pabellones/fases.md#jinetas)

## Vecinas

[🐦 Perdices](perdices.md) · [🦌 Corzas](corzas.md)

---

← [🐦 Perdices](perdices.md) · [Recorrido completo](../recorridos/completo.md), parada 59 de 78 · [🦌 Corzas](corzas.md) →
