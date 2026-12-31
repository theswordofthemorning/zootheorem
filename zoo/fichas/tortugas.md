<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🐢 Tortugas

[English](../en/cards/tortugas.md)

*Turtles. A clock that was only conditional, later replaced by a proven one.*

[Sala 7 · El foso](../salas/7-el-foso.md) · [Índice](../README.md)

**Estado:** 🔗 Condicional

## Qué dice

Querían probar que cada excursión llega a tiempo. Lo consiguieron con una condición que nunca se demostró. Otros animales hicieron el reloj de otra forma.

## Dicho con precisión

Si las rachas reales estuvieran dominadas como en el modelo, la excursión número i terminaría antes de i^(2+ε) desde cierto punto. La dominación quedó sin probar.

## Un ejemplo

```text
excursiones   plazo i^2,5    plazo i^2
10            2,68           3,30
1000          4,38           8,45
100000        4,93           13,64
Son las excursiones que se esperan fuera de plazo si durar más de T tiene probabilidad cercana a
  1,128/√T.
Con i^2,5 la suma se queda por debajo de 5,64. Con i^2 crece sin tope.
```

## Su lugar en el árbol

Medía los tiempos entre excursiones, a lo largo de todas las generaciones.

## Cómo se sabe

- 🔗 **Condicional.** Depende de una dominación de rachas no demostrada.

## Qué no dice

> Sigue como conjetura en el registro. No se usa en los resultados publicados.

## Su historia

**Qué enseñó:** llegó tarde, pero dejó clara la pieza que faltaba. Mangostas y Gacelas construyeron después un reloj con prueba propia.

## Para comprobarlo

- Repetir el ejemplo: `python3 zoo/ejemplos.py tortugas`
- Fuentes: [`notalb.txt`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/notalb.txt)
- Afirmación 201 del registro del laboratorio (1 conjeturada).

## Vecinas

[🦡 Mangostas](mangostas.md) · [🦌 Gacelas](gacelas.md) · [🐇 Liebres](liebres.md)

---

← [🐋 Ballenas](ballenas.md) · [Recorrido completo](../recorridos/completo.md), parada 78 de 78
