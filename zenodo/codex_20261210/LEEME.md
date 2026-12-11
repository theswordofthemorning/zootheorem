# Cuatro preprints de Codex publicados el 11-12-2026 (UTC)

Codex los escribió en el laboratorio (`papers/cosecha_20261210/`, sin
commit) y los publicó en Zenodo con el ORCID del usuario. El 10-12 por la
noche el usuario detuvo a Codex y pidió integrar aquí todo lo necesario.
Esta carpeta es una copia exacta de la del laboratorio (Git normaliza a LF
los finales CRLF de algunos ficheros de texto). Los `.zip`
suplementarios no van a Git (`zenodo/.gitignore`), pero están en cada
registro de Zenodo.

| Carpeta | Preprint | DOI | Lean |
|---|---|---|---|
| `vecinos/` | Three lower neighbours before the first descent of a Collatz trajectory | [10.5281/zenodo.25075274](https://doi.org/10.5281/zenodo.25075274) | `VicunasMenores`, `VicunasCorte`, `VicunasAlumnoTres`, `VicunasRadioDescenso` |
| `coste/` | A sharp affine bound for Collatz visitors from the progression 3 mod 24 | [10.5281/zenodo.25075358](https://doi.org/10.5281/zenodo.25075358) | `VicunasMenores`, `VicunasCorte`, `VicunasCosteRacional` |
| `oeis/` | Counting labelled Collatz images in an initial dyadic block | [10.5281/zenodo.25075500](https://doi.org/10.5281/zenodo.25075500) | sin Lean |
| `oeis/` | The largest labelled Collatz image of a translated dyadic interval | [10.5281/zenodo.25075511](https://doi.org/10.5281/zenodo.25075511) | sin Lean |

Los `deposito.json` guardan los MD5 y SHA-256 cotejados por Codex contra
Zenodo.

Los cuatro están en ORCID como preprint, con visibilidad pública, desde el
10-12; comprobado en la API pública, que ahora lista 12 trabajos.

## Comprobado por Claude el 10-12

- **Lean:**
  - Se compilaron desde cero los cinco módulos distintos con Lean 4.32.2 y
    Mathlib `905b958`. `VicunasCorte` y `VicunasMenores` son idénticos en
    las dos carpetas. Solo importan Mathlib y se importan entre sí.
  - Todos compilan sin errores y sin `sorry`. El código no contiene
    `axiom` ni `native_decide`.
  - Las 19 declaraciones de `coste/lean/auditoria.txt` y
    `vecinos/lean/auditoria.txt` dan exactamente los mismos axiomas que
    esos ficheros: solo `propext`, `Classical.choice` y `Quot.sound`, o un
    subconjunto.
  - Registro en `../verificacion_lean/AuditoriaCodex20261210.*`.
- **OEIS:** `cotejar_cortes.py --hasta 20` reproduce `cortes.txt` línea a
  línea.
- **No comprobado todavía:**
  - que los enunciados Lean digan lo mismo que el texto de cada PDF;
  - las demás comprobaciones (`verificar_tabla.py`, `verificar_sectores.py`
    y los `cotejar_*` de `coste/` y `vecinos/`).

## OEIS

Las dos secuencias de `oeis/` (`bloque-inicial*.txt` y
`maximo-traslaciones*.txt`) esperan turno en la cola común:
[../../drafts/COLA_OEIS.md](../../drafts/COLA_OEIS.md).
