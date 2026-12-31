<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐄 Vacas

[English](../en/cards/vacas.md)

*Cows. An exact accounting identity for how many classes merge at each level.*

[Sala 2 · La granja](../salas/2-la-granja.md) · El corral de la fusión · [Índice](../README.md)

**Estado:** 🔢 Conteo exacto · ✍️ Prueba escrita

## Qué dice

Cuentan todas las clases que ya se juntaron y las reparten en cuatro montones. La cuenta cuadra siempre, sin redondeos.

## Dicho con precisión

Mapa T. Si a(k) es el número de clases módulo 2^k que se juntan en a lo sumo k pasos, a(k+2) = a(k) + (2^k − 1) + G(k) + H(k). Los sumandos vienen de n ≡ 1 módulo 4, de los pares con dos mixtos, de los demás pares y de n ≡ 3 módulo 4.

## Un ejemplo

```text
k    a(k+2)  =  a(k)  + (2^k−1) +  G(k) +  H(k)
3        8   =     1  +     7   +    0  +    0
4       18   =     3  +    15   +    0  +    0
5       39   =     8  +    31   +    0  +    0
6       82   =    18  +    63   +    0  +    1
7      170   =    39  +   127   +    1  +    3
8      351   =    82  +   255   +    5  +    9
9      721   =   170  +   511   +   16  +   24
10    1476   =   351  +  1023   +   44  +   58
11    3012   =   721  +  2047   +  110  +  134
Cada sumando se contó aparte, mirando todos los restos módulo 2^(k+2).
```

## Su lugar en el árbol

Reparte la raíz de las parejas según sus dos primeras generaciones binarias.

## Cómo se sabe

- 🔢 **Conteo exacto.** La identidad con los cuatro montones contados aparte, k = 3, …, 14.
- ✍️ **Prueba escrita.** Los dos primeros montones salen de Gatas y Perras. Osas usa la identidad como teorema.

## Qué no dice

> G y H se conocen por conteo. No tienen aquí una fórmula cerrada.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py vacas`
- Fuentes: [`identidadexacta.py`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/identidadexacta.py)
- Afirmación 49 del registro del laboratorio (1 medida).

## En los pabellones

- En la biblioteca: [Cuántas etiquetas distintas hay](../pabellones/biblioteca.md#cuántas-etiquetas-distintas-hay), [La mejor ventana](../pabellones/biblioteca.md#la-mejor-ventana)
- Secuencias: [A398792](../pabellones/secuencias.md#a398792--los-vecinos-que-ya-se-juntaron)
- Constantes: [La mitad y el tercio](../pabellones/constantes.md#la-mitad-y-el-tercio), [El 43,57 %](../pabellones/constantes.md#el-4357-)
- Errores que enseñaron algo: [Los patrones que faltaban](../pabellones/metodo.md#los-patrones-que-faltaban)
- En la caja de herramientas: [Contar todos en vez de sortear](../pabellones/herramientas.md#contar-todos-en-vez-de-sortear)

## Vecinas

[🐻 Osas](osas.md) · [🐈 Gatas](gatas.md) · [🐕 Perras](perras.md) · [🐿️ Ardillas](ardillas.md)

---

← [🐆 Panteras](panteras.md) · [Recorrido completo](../recorridos/completo.md), parada 11 de 78 · [🐻 Osas](osas.md) →
