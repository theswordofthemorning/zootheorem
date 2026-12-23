# Dos preprints de la Fase 5, 22 de diciembre de 2026

Omar Javier Said Duran · [ORCID](https://orcid.org/0009-0009-1418-2558)

El 22 de diciembre Omar pidió dos papers en estilo kawaii: uno con los muros
y otro con los tres pisos de la igualdad identitaria. Los resultados son de
Codex B, que los obtuvo y formalizó en el laboratorio. Claude redactó los
manuscritos y el script de comprobación. Ambos comparten un suplemento.

| Paper | DOI de versión | DOI de concepto | Archivos locales |
|---|---|---|---|
| Where the methods stop: eight walls of a Collatz laboratory, each with a witness | [10.5281/zenodo.25530793](https://doi.org/10.5281/zenodo.25530793) | 10.5281/zenodo.25530792 | [PDF](muros/said-duran-2026-walls.pdf) · [fuente](muros/said-duran-2026-walls.tex) · [huellas](muros/deposito.json) |
| Three floors of Collatz identity: numbers, V's and a map | [10.5281/zenodo.25530845](https://doi.org/10.5281/zenodo.25530845) | 10.5281/zenodo.25530844 | [PDF](pisos/said-duran-2026-three-floors.pdf) · [fuente](pisos/said-duran-2026-three-floors.tex) · [huellas](pisos/deposito.json) |

La idea central que los papers no dicen así está en la
[nota de cierre](../../drafts/IGUALDAD_IDENTITARIA_INFINITO_A_FINITO_20261222.md): la igualdad identitaria convierte lo
infinito en finito.

Publicados el 22-12 a las 14:58 UTC, con acceso abierto. El texto se
distribuye bajo CC BY 4.0 y el código bajo Apache 2.0. Ninguno de los dos
prueba la conjetura de Collatz.

## Suplemento compartido

`said-duran-2026-phase5-supplement.zip` (3123833 bytes, MD5
`babf1818fb3b4bb44ac43f443fbf1749`) está en los dos registros. Se arma
desde [suplemento/](suplemento/README.md) y Git no guarda el ZIP. Contiene:

- `checks.py` con 57 comprobaciones de los ejemplos y su salida;
- la lista de los 6800 padres;
- la instantánea de `CodexBFase5` de Codex B del 22-12;
- 663 registros de axiomas y los recibos `leanchecker`;
- el chequeo de dependencias.

## Qué se comprobó

- **Ejemplos.** `python3 -I -B checks.py` pasa sus 57 comprobaciones en
  menos de un segundo.
- **Lean.** El 22-12 se corrió `formal/dependency-check/Dep.lean` con Lean
  4.35.0-rc2 en el HP, contra los objetos ya compilados por Codex B. Se
  trabajó en `/tmp` y no se escribió en sus carpetas.
  - Recorre las constantes de los 77 enunciados citados, igual que
    `#print axioms`.
  - Todos alcanzan solo `propext`, `Classical.choice` y `Quot.sound`.
  - Solo `CodexBClaseComun.positiva` y los dos teoremas del muro 8 que la
    usan alcanzan la ley de encuentro de Banthia (`meeting_density`).
  - Otros 21 enunciados usan de esa biblioteca solo la definición
    `collatz`.
- **Recibos.** Los recibos `leanchecker` cubren los módulos de los muros
  3, 4, 5, 7 y 8, los del piso 2 y `CodexBRetorno5947`. Los módulos del
  muro 6 y los nuevos del piso 3 tienen solo registros de compilación. El
  puente con Banthia tiene su propio recibo,
  `evidencia/CodexBDensidadComun.txt`.
- **Fuentes importadas.** Las fuentes del laboratorio que se importan
  coinciden por SHA-256 con el suplemento de Fase 4 (25471307) o con el
  repositorio público del laboratorio. El MD5 del ZIP de Fase 4 en Zenodo
  coincide con la copia del laboratorio.
- **Descargas públicas.** Las cuatro descargas coincidieron byte a byte con
  los originales.

## Para la próxima vez

- Zenodo dejó atascado en 0 % el segundo archivo de una subida doble.
  Conviene subir un archivo por llamada y esperar a que la API lo marque
  `completed`.
- La llamada de publicación superó los 45 s de la herramienta del
  navegador. Antes de repetirla hay que consultar el estado del registro.
  Esta vez ambos ya estaban publicados.
