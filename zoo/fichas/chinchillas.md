<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐭 Chinchillas

[English](../en/cards/chinchillas.md)

*Chinchillas. Almost every number drops well below its starting point.*

[Sala 4 · La Casa](../salas/4-la-casa.md) · [Índice](../README.md)

**Estado:** ✅ Demostrado en Lean

## Qué dice

Son suaves pero firmes: casi todos los números bajan mucho, no sólo un poco. Recuperan en Lean un teorema de Korec.

## Dicho con precisión

Mapa T. Para p ≤ q con 3^q < 4^p, casi todo n tiene algún valor de su órbita por debajo de n^(p/q). Cubre todo exponente mayor que log 3/log 4 ≈ 0,79248.

## Un ejemplo

```text
3^5 = 243 y 4^4 = 256. Como 243 < 256, vale el exponente 4/5:
  casi todo número n baja en algún momento de n^0,8.
El límite del método es log 3/log 4 = 0,79248.
En 9893 números entre 2^19 y 2^20, tras 20 pasos, el exponente mediano fue 0,788.
```

## Su lugar en el árbol

La raíz, en densidad.

## Cómo se sabe

- ✅ **Demostrado en Lean.** El teorema de Korec y versiones con ahorro ([`CasaKorec.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/casa20261005_recuperada/CasaKorec.lean), [`CasaPotencia.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/casa20261005_recuperada/CasaPotencia.lean)).

## Qué no dice

> «Casi todo» no es «todo». El resultado es de Korec (1994); lo del laboratorio es la formalización.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py chinchillas`
- Fuentes: [`CHINCHILLAS.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/casa20261005_recuperada/CHINCHILLAS.md), [`CONCILIACION.md`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/jinetas20261010/CONCILIACION.md)
- Sin afirmación propia en el registro. Su apoyo está en el mapa y en los documentos enlazados.

## En los pabellones

- En la biblioteca: [El retrato de quien no repite](../pabellones/biblioteca.md#el-retrato-de-quien-no-repite)
- En las fases: [La Casa](../pabellones/fases.md#la-casa)
- Su texto en Lean: [Casi todos bajan mucho](../pabellones/lean.md#casi-todos-bajan-mucho)
- Con quién se cruzó: [I. Korec](../pabellones/visitantes.md#casi-todos-los-números), [T. Tao](../pabellones/visitantes.md#casi-todos-los-números)

## Vecinas

[🦌 Corzas](corzas.md) · [🐦 Perdices](perdices.md) · [🐆 Ocelotas](ocelotas.md)

---

← [🦌 Corzas](corzas.md) · [Recorrido completo](../recorridos/completo.md), parada 61 de 78 · [🐆 Ocelotas](ocelotas.md) →
