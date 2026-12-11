# Lean 4 formalization and certificates for "On Terras's coefficient stopping time conjecture for Collatz sequences with few local maxima"

Author: Omar Javier Said Duran (ORCID 0009-0009-1418-2558), Independent
Researcher.

## What this archive is

The snapshot is split into three `.tar.xz` files, because of an upload size
limit. Extract all three into the same folder, for example with
`for f in *.tar.xz; do tar -xJf "$f"; done`. Part 1 holds everything except
the generated modules `*PrefijosAlto*.lean`, which are divided between parts
2 and 3. This README and the licence are in every part.

It is a snapshot of the directory `depuracion/cst20260930` of the public repository
<https://github.com/theswordofthemorning/conjeturadecollazpython> at commit
`ccedd6cfd3ff` (12 October 2026). That is the commit cited in the paper's
*Data availability* statement. The archive also contains the Lean project
files of `depuracion/gao20260920/formal` at the same commit: `lakefile.lean`,
`lean-toolchain` and `lake-manifest.json`. They pin Lean 4.32.2 (commit
f3b06c705e6c) and Mathlib (commit 905b95818eb3). Nothing was changed apart
from adding this README and the licence. Identifiers, comments and notes in
the sources are in Spanish.

## Main results

Notation: T(n) = n/2 for even n and (3n+1)/2 for odd n. τ(n) is the
coefficient stopping time, and r(n) is the number of runs of odd terms in the
first τ(n) steps.

| Paper | Statement | Lean |
|---|---|---|
| Theorem A | If τ(n) is finite and r(n) ≤ 24, then T^τ(n)(n) < n | `OcelotasVeinticuatro`, `fallo_exige_veinticinco` |
| Theorem B | The same with r(n) ≤ 81, using in addition the verification of Rozier and Terracol up to 2.8·10^19 | `OcelotasOchentaYUno`, `OcelotasPesos`, `fallo_exige_ochenta_y_dos` |
| Theorem D | The same with r(n) ≤ 42, using instead a verification up to 3·10^11 (computation in `censo_41/`, `censo_42/`) | `OcelotasCuarentaYDos`, `fallo_exige_cuarenta_y_tres` |
| Theorem C | For each fixed number of runs, an explicit finite region containing every possible counterexample | `region_del_fallo`, `OcelotasCotaGeneral`, `OcelotasColaParametrica` |

All of these rest on the lower bound of Laurent, Mignotte and Nesterenko for
linear forms in two logarithms. That bound and the finite verifications are
explicit hypotheses of the Lean theorems. The final theorems depend only on
the axioms `propext`, `Classical.choice` and `Quot.sound`. Nothing is proved
about the finiteness of τ(n).

## How the modules were compiled

From `depuracion/gao20260920/formal`, after `lake exe cache get`, each module
was compiled in dependency order with:

```text
lake env lean -R ../../cst20260930 -o <output>/<Module>.olean ../../cst20260930/<Module>.lean
```

The output directory goes on the Lean search path. The `comprobar_*_lean.py`
and `cotejar_*_lean.py` programs drive these compilations. The records
`lean_*.txt` and `evidencia_*_lean.json` give, for each module, its SHA-256
hash, the compiler's exit code and the output of `#print axioms`.

These records come from the original builds, made on Windows in
September–October 2026. The archive was not rebuilt for this deposit.

## Licence

The code is licensed under Apache 2.0 (`LICENSE`). The paper itself is
licensed separately, under CC BY 4.0.
