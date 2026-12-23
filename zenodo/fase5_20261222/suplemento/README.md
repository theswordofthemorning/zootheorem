# Supplement to two Collatz preprints of 22 December 2026

This supplement is shared by two preprints:

- O. J. Said Duran, *Where the methods stop: eight walls of a Collatz
  laboratory, each with a witness*, Zenodo, 2026,
  https://doi.org/10.5281/zenodo.25530793
- O. J. Said Duran, *Three floors of Collatz identity: numbers, V's and a
  map*, Zenodo, 2026, https://doi.org/10.5281/zenodo.25530845

The Collatz conjecture remains open. The papers record what was proved,
what was counted exactly, and where the methods stop.

## Contents

| Path | What it is |
|---|---|
| `checks.py` | Recomputes every number in the worked examples of both papers (57 checks), with exact integers and the Python standard library only. |
| `checks-output.txt` | Output of `checks.py`. |
| `padres.txt` | The 6800 parent residues r modulo 589824 (the root left by earlier work). |
| `papers/` | LaTeX sources of both preprints. |
| `formal/CodexBFase5/` | Snapshot of the laboratory's phase 5 folder (Codex B) as of 22 December 2026: Lean sources in `cruces/`, `lean/` and `puente/`, Python controls in `control/`, their outputs in `evidencia/`, and notes in Markdown. |
| `formal/logs/` | Compilation and axiom logs, one for each module of `cruces/`. |
| `formal/receipts/` | Receipts of second checks with `leanchecker` (`pase59a` to `pase112a`), with the SHA-256 of the sources they compiled. |
| `formal/dependency-check/` | `Dep.lean` and its output: for each Lean statement cited in the papers, the axioms it reaches and whether it reaches R. Banthia's meeting law. |
| `LICENSE-code.txt` | Apache License 2.0, for the code. |

The notes inside `formal/CodexBFase5/` are in Spanish. A short glossary:
*padre* = parent class r + 589824 t, *viajero* = traveler (element of the
root), *subfamilia* = subfamily (t fixed modulo 2^b 3^h), *red de Omar* =
the network of 14- and 28-step pieces, *red de 45* = meetings within 45
steps, *cartografía identitaria* = the map with coordinates (height, odd
steps), *muro* = wall, *cruce* = crossing, *tritos* = base-3 digits.

## Running the checks

```sh
python3 -I -B checks.py
```

Run it inside this folder; it reads `padres.txt`. It takes well under a
second, prints one line per check, and exits with status 0 when every check
passes.

## Status of the statements

- **Lean.** The statements named in the footnotes of the papers. They were
  compiled with Lean 4.35.0-rc2 and Mathlib. The dependency check reports
  that all of them reach only the axioms `propext`, `Classical.choice` and
  `Quot.sound`.
- **Exact counts.** The census of links in *Three floors* (programs
  `control/CodexBCartografia.py` and `control/CodexBContrasteCartografia.py`,
  output `evidencia/CodexBCartografia.txt`) and the discard share of the
  14/28-step network (`control/CodexBMasasDePatrones.py`,
  `control/CodexBContrasteDeMasas.py`, output
  `evidencia/CodexBMasasDePatrones.txt`).
- **Written arguments.** Marked as such in the papers.
- **External input.** Wall 8 of *Where the methods stop* uses R. Banthia's
  formal meeting law (`CollatzLocal.Ceiling.meeting_density`), through the
  bridge module `puente/CodexBClaseComun.lean`; its receipt is
  `evidencia/CodexBDensidadComun.txt`. No other cited statement reaches that
  law. Walls 2 and 4 use counts from Table 4 of the phase 4 preprint.

## Building the Lean files

The sources import, besides Mathlib:

1. Lean files of earlier laboratory work. `PadresCompletos`, `ImparesSocio`,
   `LeyInversa` and `PrecioLibre` are in the supplement of the phase 4
   preprint (https://doi.org/10.5281/zenodo.25471307). `PadrePar`,
   `ReservaPar` and the literal statement `GaoLiteral` are in the public
   laboratory repository, https://github.com/theswordofthemorning/conjeturadecollazpython,
   under `depuracion/`. The file `formal/CodexBFase5/evidencia/CodexBAxiomas.txt`
   gives the SHA-256 of the phase 4 supplement archive and of the six
   imported sources other than `GaoLiteral`. The receipts in
   `formal/receipts/` give the SHA-256 of `GaoLiteral`: an adapted copy was
   compiled, and its original is listed as `Original GaoLiteral`.
2. R. Banthia's Lean development, revision
   `13d5a77337e26bec24e11c0b70c441deddf3a15c` of
   https://github.com/anotb/collatz-density-local (Apache-2.0), through
   `puente/CodexBClaseComun.lean` only.

The laboratory's own rebuild procedure is described in
`formal/CodexBFase5/CodexBPruebas.md` and implemented in
`formal/CodexBFase5/control/`.

## Authorship and licences

The results were obtained and formalized by OpenAI Codex ("Codex B") under
the author's direction. Claude (Anthropic) wrote the manuscripts and
`checks.py`. Text and tables: CC BY 4.0. Code: Apache License 2.0.
