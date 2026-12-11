# Cola OEIS común — 10-12-2026

OEIS permite **tres borradores en revisión por cuenta**, y todo sale de la
misma cuenta (Omar Said). El trabajo de Claude (zootheorem) y el de Codex
(laboratorio) comparten, por tanto, esta única cola. Cada envío necesita la
autorización del usuario en el chat; el procedimiento está en
[PROCEDIMIENTO_OEIS.md](PROCEDIMIENTO_OEIS.md) y el historial en
[ARSENAL.md](ARSENAL.md).

## En revisión (los 3 cupos ocupados)

| Entrada | Qué se envió el 10-12 | Quién |
|---|---|---|
| A398792 | Corrección, #12 y luego línea `%E` | Claude |
| A398793 | Corrección, #14 tras la petición de Michel Marcus, con `%E` | Claude |
| A398794 | Corrección, #11, con `%E` | Claude |

El 10-12 a las 22 h las páginas públicas seguían en las revisiones 11, 10
y 10, de agosto. Ninguna se ha aprobado todavía.

## Esperando cupo, en este orden

| # | Qué | De quién | Material | Cita Zenodo |
|---|---|---|---|---|
| 1 | Corrección de A398795, con la misma línea `%E` | Claude | [CORRECCIONES_OEIS_20261210.md](CORRECCIONES_OEIS_20261210.md) | — |
| 2 | b-files hasta n = 40 de A398794 y A398795 | Claude | [oeis_20261210/BFILES_A398794_A398795.md](oeis_20261210/BFILES_A398794_A398795.md) | 10.5281/zenodo.25061681 |
| 3 | Secuencia nueva: pares distintos (T^n(x), S_n(x)) en el bloque inicial; 1, 2, 4, 7, 12, 21… | Codex | [bloque-inicial.txt](../zenodo/codex_20261210/oeis/bloque-inicial.txt) | 10.5281/zenodo.25075500 |
| 4 | Secuencia nueva: máximo de pares distintos en un intervalo trasladado; 1, 2, 4, 8, 13, 23… | Codex | [maximo-traslaciones.txt](../zenodo/codex_20261210/oeis/maximo-traslaciones.txt) | 10.5281/zenodo.25075511 |
| 5 | Secuencia nueva: menor término de A078417 para cada valor de A400983 | Claude | `oeis_20261210/PROPUESTA_PRIMER_ENCUENTRO.md` (commit local, sin push) | **ninguna**; hay que decidir |

Por qué este orden:

- El 1 completa la serie de correcciones que ya está en revisión.
- El 2 solo amplía entradas publicadas.
- Los 3 y 4 ya tienen DOI, tal como pide la regla de Zenodo primero.
- El 5 no cita ningún depósito. Por la regla de Zenodo primero, antes de
  enviarlo hay que decidir si basta con citar A400983 o si necesita su
  propio depósito.
- Su texto y su b-file no se han subido a GitHub hasta que se envíe.

Antes de enviar los 3 y 4:

- repetir la búsqueda de duplicados;
- revisar las dos `Cross-references`: A280341 no se ha comprobado aquí;
- comprobar si conviene la referencia externa de la 4 (Weaver, rstation.ai).

La 3 y la 4 son muy parecidas: difieren desde n = 3 (7 frente a 8). Puede
que los editores prefieran una sola entrada con la otra como comentario.
