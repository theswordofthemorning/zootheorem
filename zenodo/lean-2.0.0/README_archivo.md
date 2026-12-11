# Formal proofs in Lean 4 on the Collatz problem: snapshot of 23 November 2026

Version 2.0.0, 9 December 2026.
Omar Javier Said Duran, Independent Researcher,
ORCID [0009-0009-1418-2558](https://orcid.org/0009-0009-1418-2558).
This version: [doi:10.5281/zenodo.25028395](https://doi.org/10.5281/zenodo.25028395).
All versions: [doi:10.5281/zenodo.23003499](https://doi.org/10.5281/zenodo.23003499).

## What this archive is

It holds every Lean file of the author's public working repository
<https://github.com/theswordofthemorning/conjeturadecollazpython> at commit
`25eb691dae7656cbe6a4b02f99a95d189d6af314` (23 November 2026). The folders
that contain them come along: notes, certificates, generators, independent
checkers and build records. Paths are those of the repository. Directory
names come from the working repository: *depuracion* means refinement, and
the date that follows is the day the folder was started.

Version 1.0.0 (27 September 2026) contained only the formalization of papers
I–III. Its files are included unchanged, except `lakefile.lean` and the build
record `evidencia_gao_lean.json`, which add the module `AlturaT`. The folder
`checks/` is the one of version 1.0.0.

One folder of the repository was left out,
`depuracion/cst20260930/revision_rozier_20261016`, because it contains
private correspondence.

The snapshot is split into `.tar.xz` parts of less than 10 MB, because of an
upload size limit. Extract all of them into the same folder, for example with
`for f in *.tar.xz; do tar -xJf "$f"; done`. Part 1 holds everything except
the Lean modules at the top level of `depuracion/cst20260930`, which are
divided among the other parts. This README and the licence are in every part.

Throughout, `C(n) = n/2` for even `n` and `C(n) = 3n+1` for odd `n` (the
classical map), and `T(n) = n/2` for even `n` and `T(n) = (3n+1)/2` for odd
`n` (the shortcut map). Nothing in this archive proves the Collatz
conjecture.

## How to read the claims

This is a snapshot of working folders, not a curated library. Each folder
has notes in Spanish (`LEEME.md` and the files it links). The notes keep
these categories apart:

- what is proved in Lean;
- what is proved in Lean under explicit hypotheses (external theorems or
  finite computations);
- what has only a written proof;
- what is measured;
- what is open.

Those notes are authoritative for their folders.

This README claims only the statements in the next section, with the
hypotheses stated there. The archive also contains exploratory and
unfinished material. For instance,
`depuracion/cst20260930/OcelotasCuarentaYSiete.lean` (47 runs) is **not** a
result: the computation it assumes was not run and the module was not
audited.

## Main results

### Papers I–III: consecutive integers

All in `depuracion/gao20260920/formal/`. Version 1.0.0 and the papers give
the details: I [doi:10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524),
II [doi:10.5281/zenodo.23003526](https://doi.org/10.5281/zenodo.23003526),
III [doi:10.5281/zenodo.23003528](https://doi.org/10.5281/zenodo.23003528).

| Paper | Statement | Lean declaration |
|---|---|---|
| I, Theorem A | the set of `n` with `C^k(n) = C^k(n+1)` for some `k ≤ log₂ n` has natural density one (Gao's conjecture as recorded by Lagarias) | `GaoEnunciado.conjetura_gao` |
| I, Theorem B | Gao's literal form: `d̄_k → 1` and `d(x) → 1` | `GaoLiteral.conjetura_gao_literal` |
| II, Theorem 1.1 | for all `L, N` there is `n ≥ N` such that `n, …, n+L` have the same height and the same total stopping time (Garner's conjecture) | `GarnerEnunciado.conjetura_garner` |
| III, Theorem A | the longest run of equal height in `[1, M)` tends to infinity (Wu's second conjecture) | `WuEnunciado.conjetura_wu_dos` |
| III, Theorem B | `d(M) → 1` (Wu's first conjecture) if and only if the integers that reach 1 have natural density one | `WuEnunciado.conjetura_wu_uno` |
| new in 2.0.0 | the conjectures of Garner and Wu stated with the height defined by `T`, the map that Garner (1985) uses; the `T`-height of `n` is its number of halvings `σ∞(n)` | `AlturaT.puente`, `AlturaT.conjetura_garner_T`, `AlturaT.conjetura_wu_dos_T`, `AlturaT.conjetura_wu_uno_T` |

### Paper IV: the coefficient stopping time

Folder `depuracion/cst20260930/`. Preprint:
[doi:10.5281/zenodo.25028197](https://doi.org/10.5281/zenodo.25028197); its
own archive holds this folder at the commit cited in the paper.

The coefficient stopping time `τ(n)` is the least `k ≥ 1` with `3^q < 2^k`,
where `q` counts the odd terms among `n, T(n), …, T^{k−1}(n)`. *Runs* are the
runs of odd terms in those first `τ(n)` steps. Each statement below assumes
`n ≥ 2` and `τ(n)` finite, and concludes `T^{τ(n)}(n) < n`. LMN is the bound
of Laurent, Mignotte and Nesterenko for linear forms in two logarithms.
External theorems and computations enter as explicit hypotheses of the Lean
theorems.

| Statement | Hypotheses | Lean |
|---|---|---|
| at most 24 runs | LMN | `OcelotasVeinticuatro`, `fallo_exige_veinticinco` |
| at most 42 runs | LMN; the author's computation up to `3·10^11` (`censo_41/`, `censo_42/`) | `OcelotasCuarentaYDos`, `fallo_exige_cuarenta_y_tres` |
| at most 46 runs (after the submission of the paper) | LMN; the author's computation up to `7·10^11` (`censo_46/`) | `OcelotasCuarentaYSeis`, `fallo_exige_cuarenta_y_siete` |
| at most 81 runs | LMN; the verification up to `2.8·10^19` by Rozier and Terracol | `OcelotasOchentaYUno`, `fallo_exige_ochenta_y_dos` |
| at most 83 runs (after the submission of the paper) | LMN, or Rhin's bound; Roosendaal's record, read as: every `n` from 2 to `46645791847966786687` reaches 1 in at most 2480 steps of `C` | `OcelotasRozier.cst_83_lmn`, `OcelotasRozier.cst_83_rhin` |
| for each fixed number of runs, an explicit finite region contains every counterexample | LMN | `region_del_fallo`, `OcelotasCotaGeneral`, `OcelotasColaParametrica` |
| cycles: if the conclusion holds up to `R` runs, every cycle of `T` that stays at or above 2 has more than `R` runs; instances for 24, 42, 46 and 81 | those of the instance | `OcelotasCiclos.ciclo_exige`, `OcelotasCiclosVeinticuatro`, `…CuarentaYDos`, `…CuarentaYSeis`, `…OchentaYUno` |

### Gao's question

Folder `depuracion/pandas20260930/`, module `Pandas.lean`. Gao (1993,
p. 266) asked whether `n` and `n+1` with the same height always have the same
number of halvings `σ∞`. Let `S(n)` count the steps `3n+1` before reaching 1,
and let `Res(n) = 2^σ∞(n) / (3^S(n) · n)`.

| Statement | Lean |
|---|---|
| `Res(n) ≥ 1` for every `n` that reaches 1 | `PandasGao.residuo_ge_uno` |
| if `Res(n) < 4` for every `n` that reaches 1, the answer is yes | `PandasGao.gao_de_residuo` |
| without hypotheses, the counterexamples have natural density zero | `PandasGao.gao_casi_siempre` |
| if `Res ≤ a/b < 4/3` on `[1, B)`, the answer is yes for every pair whose orbits enter `[1, B)` early, in the sense of `EntraPronto` | `PandasGao.gao_por_escalas` |

For `B = 2^20`, the base bound was computed outside Lean, by two independent
programs; the maximum is `1.2531…`, reached at 993. The condition then
covers the pairs whose orbits fall below `2^20` after at most `2^21` steps
`3n+1` above `2^20`.

### The carry-less map on F₂[x]

`depuracion/exploracionriemann20261122/JugueteF2x.lean` formalizes a
published bound. For the map of Hicks, Mullen, Yucas and Zavislak (Amer.
Math. Monthly 115, 2008), every nonzero `f` reaches 1 in at most `d² + 2d`
steps, where `d` is the degree of `f`: `JugueteF2x.llega_a_uno`.

## Other folders

| Folder | Content |
|---|---|
| `depuracion/frente20260910` | the density front of September: runs shared by `n` and `n+1` (`rachas.lean`, used by papers I–III), and notes with Lean lemmas and written arguments |
| `depuracion/gao20260920` | papers I–III: `formal/`, working notes, exact checks and build records |
| `depuracion/nashida20260928` | an audit of an external preprint ([doi:10.5281/zenodo.22986671](https://doi.org/10.5281/zenodo.22986671)); a conditional bridge to `Condoras` proved in Lean; the external result is not certified here |
| `depuracion/casa20261004`, `depuracion/casa20261005_recuperada` | the "house plan", what any proof must exclude, reduced to two walls: A, if `τ(n)` is finite then some `T^j(n) < n`; B, `τ(n)` is finite for every `n ≥ 2`; Lean lemmas of that route; both walls are open; `sesion_original/` keeps a recovered copy of the claims database of that date |
| `depuracion/perdices20261007`, `depuracion/perdices20261025`, `depuracion/perdices20261026` | hypothetical divergent orbits: sums of reciprocals (an antecedent is Garcia and Tal, 1999), future minima, repetitions and complexity of parity histories; Lean lemmas, written proofs and measurements, marked as such in the notes |
| `depuracion/jinetas20261010` | a mechanism based on carries, shown to be insufficient |
| `depuracion/judas20261016` | a dossier for the human review of papers I–IV; a pilot string rewriting system run through the termination prover AProVE, which gave no answer for the pilot |
| `depuracion/lean` | early Lean 4 files without Mathlib (August 2026): items A1–A63 of an audit of statements, and probes |
| top-level `*.lean` | early Lean 4 files without Mathlib (August 2026): kernels of the first lemmas of the "zoo" |
| `revision10_adv1` | a check of the integer division conventions for negative integers |
| `checks/` | the numerical checks of papers I–III, unchanged from version 1.0.0 |

## Building

The Lake project is `depuracion/gao20260920/formal`. It pins Lean 4.32.2
(`lean-toolchain`) and Mathlib commit
`905b95818eb32af7874a58b427f50c1711a5e96c` (`lake-manifest.json`). As in
version 1.0.0, with [elan](https://github.com/leanprover/elan) installed:

```text
cd depuracion/gao20260920/formal
lake exe cache get
lake build GaoCore GaoFormal
```

The modules of the other folders were compiled one by one in that
environment, in dependency order, for example

```text
lake env lean -R ../../cst20260930 -o <output>/<Module>.olean ../../cst20260930/<Module>.lean
```

driven by the scripts `comprobar_*` and `cotejar_*` of each folder. The
records `evidencia_*` and `lean_*` next to the modules keep the outputs, the
SHA-256 hashes and the axiom reports. The files of `depuracion/lean`, the
top-level files and `revision10_adv1` import nothing: they use only the
Lean 4 core.

This snapshot was not rebuilt as a whole for this deposit. The records
describe the original builds, made on Windows and Linux between August and
November 2026. On Windows, extract the archive into a short path such as
`C:\src`: Lake creates deep paths inside `.lake`, and a long base path can
exceed the limit of 260 characters.

## Axioms

For the theorems listed above, the audit records report only `propext`,
`Classical.choice` and `Quot.sound`, and no `sorryAx`. A scan of this
snapshot finds no `sorry`, `admit`, declared `axiom`, `native_decide`,
`extern` or `implemented_by` in the Lean code.

## Glossary

The identifiers and notes are in Spanish. Module names often use animal
names that the author gives to results (*ocelotas* ocelots, *perdices*
partridges, *jinetas* genets). Other words: *rachas* runs, *censo* census
(exhaustive computation), *fallo* failure (a counterexample), *exige*
requires, *cota* bound, *ciclos* cycles, *cola* tail, *pesos* weights,
*prefijos* prefixes, *tabla* table, *altura* height, *mitades* halvings,
*residuo* residue, *llega a uno* reaches one, *encuentro* meeting,
*enunciado* statement, *juguete* toy, *casa* house, *muro* wall,
*evidencia* record, *comprobar* check, *cotejar* cross-check.

## License

Copyright 2026 Omar Javier Said Duran. The contents of this archive are
distributed under the Apache License 2.0 (`LICENSE`), the license of Mathlib.
The papers are distributed separately under CC BY 4.0.

## Use of AI tools

The formalization, the certificates and the checks were produced with
extensive assistance from large language models: Anthropic's Claude models
and OpenAI's ChatGPT and Codex. Each paper declares the models used for it.
Every theorem listed above is checked by the Lean kernel, under the
hypotheses stated.

## How to cite

O. J. Said Duran, *Formal proofs in Lean 4 on the Collatz problem: snapshot
of 23 November 2026*, software, version 2.0.0, Zenodo, 2026.
doi:10.5281/zenodo.25028395.
