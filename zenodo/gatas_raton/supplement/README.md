# A four-step threshold for visits from smaller integers before balanced Collatz coalescence

Omar Javier Said Duran · [ORCID](https://orcid.org/0009-0009-1418-2558) · 15 December 2026
[Preprint and archive](https://doi.org/10.5281/zenodo.25220569)

## Reproduce the checks

Unpack the archive and run these commands in the directory containing this file.
Use Lean 4.32.2 on a 64-bit system, Bash, Python 3.9 or newer and GNU coreutils.
The Lean release is pinned in `lean-toolchain`. No Mathlib, Lake package download,
database, network service or local laboratory checkout is needed once Lean is installed.

```sh
sha256sum -c SHA256SUMS.txt
bash check.sh > local-lean.txt
diff -u lean-output.txt local-lean.txt
python3 -B check.py > local-python.txt
diff -u python-output.txt local-python.txt
```

The first transcript line includes the local platform and Lean commit, which may
differ between installations. The checker reads `order.txt`, uses a fresh
temporary directory for compiled modules and removes it on exit. Compilation can
take several minutes and several GiB of RAM. Run Python without -O so the exact
assertions stay enabled. Its check of N2 jumps across runs of inverse doublings
and prunes by a bound on v+1. Its block checks use rational coefficients.
It also constructs two finite examples by lifting parity words. A finite example
cannot establish a supremum.

To build the manuscript, use `tectonic four_steps.tex` in this folder.
The reference PDF was built with Tectonic 0.17.0. First use may need TeX resources.
A typeset PDF can have different binary metadata after recompilation.

## Reading the formalization

Start at [Paper.lean](lean/Paper.lean). The 48 imported sources are exact copies
from the [laboratory snapshot](https://github.com/theswordofthemorning/conjeturadecollazpython/tree/1220c68e889209385e1afc35e9fee18955727318).
`Salidas.lean` comes from `depuracion/raton20261212`, the other 47 from
`depuracion/zorro20261213`. The English interface `Paper.lean` was added for
the preprint. The other files use Spanish names and comments. The finite tables
are proof inputs checked inside Lean, so their generators are unnecessary.

| Paper | Main declarations and scope |
| --- | --- |
| Map, clocks | `Salidas.T`, `Salidas.iterar`, `Reinicios.peso`. The first argument to iterar is the number of shortcut steps. |
| A | `Paper.peak` and `Paper.obstruction`. The peak bound is an implication given a balanced meeting. |
| B | `Paper.deadlines` and `Paper.physical`, including both directions of each optimum. The certificate in `Franjas.Plazos.Certificado` includes the lift at t = 0. |
| C | `Paper.size` gives a visitor satisfying the upper inequality at the first feasible time. Taking the minimum preserves the inequality. |
| Rotation | `Rotacion.bloques` and `Rotacion.sitio` verify the finite inequalities, endpoint residues and inverse weights. |

The irrational rotation, choice of a finite word, passage to sufficiently
large positive lifts, and both sharpness limits in C are written mathematics
in Section 6. Those limiting arguments have no claim of full formalization.
The results leave the Collatz conjecture open.

## Rights

The manuscript, its TeX source and tables are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lean, Python and shell code are licensed under the [Apache License 2.0](LICENSE-code.txt).
