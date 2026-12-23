# Synchronized Collatz blocks near dyadic fractions of a prescribed start

Omar Javier Said Duran · [ORCID](https://orcid.org/0009-0009-1418-2558)

[Preprint and supplement](https://doi.org/10.5281/zenodo.25501296) · Version 1 · 21 December 2026

## Certificate and computations

Run the following in the extracted directory with Python 3.10 or later.
Only the standard library is used.

```sh
python3 -IB generate.py > generated.txt
diff -u generation.txt generated.txt
python3 -IB generate.py --lean > generated.lean
cmp lean/CodexBTablaSiete.lean generated.lean
python3 -IB check.py > checked.txt
diff -u check-output.txt checked.txt
```

The generator searches for seven successive inverse odd steps, allowing
intervening doublings and adjusting the final residue. The row with index
i gives (duration, starting index) for target 3i+2. The integer in the
second position represents a start of the form 3b+2. The generator also
checks two lifts of each row. No optimality assumption is made.

The independent checker reads the table as data, advances all 2187 starts
with integer arithmetic and checks the moment, both tail comparisons,
the geometric ratio and the four first arrivals. It checks the two
forward identities by enumeration only at depths 0 to 16. The proof by
induction in the article applies to all depths.

## What Lean checks

* `Shortcut` gives the map, weight, concatenation and translation.
* `CodexBCertificaSiete` and `CodexBTablaSiete` certify every row,
  the total duration and the integer moment bound by kernel reduction.
* `CodexBMomentoSiete`, `CodexBReparte` and `CodexBInversas` give
  the real moment bound, permutation, path and moment product.
* `CodexBMargenes` and `CodexBColaInversa` verify the numerical
  inequalities and the bound on costly targets, including normalization.

The supplement isolates these steps from the larger development.
`Shortcut` supplies the elementary dependencies and the generator
uses the local layout. The block insertion, forward counting, exceptional
set and fixed-radius theorem are written arguments. The external inputs
are identified in the paper.

## Rebuild and replay

Run these commands from the directory containing this README.
Install Elan and the pinned Lean toolchain first. Mathlib and its
dependencies require network access and several gigabytes of disk.

```sh
sha256sum --check --quiet SHA256SUMS.txt
lake update
lake exe cache get
lake env python3 -IB build.py > reproduced-lean.txt
diff -u lean-output.txt reproduced-lean.txt
```

The reference build used Lean 4.32.2 and Mathlib at the commit in
`lakefile.toml`. The version line may vary by platform. The script
builds 8 modules in a temporary directory, runs `leanchecker` and
checks 21 printed axiom lists against `propext`, `Classical.choice`
and `Quot.sound`. Original module names and some comments are in Spanish.

Compile the paper with `tectonic -X compile blocks.tex`. The reference
build used Tectonic 0.17.0. The initial build can fetch TeX packages.

## Credits and licenses

Copyright 2026 Omar Javier Said Duran. Text and tables are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is
distributed under Apache 2.0. See `LICENSE-code.txt`.
OpenAI Codex assisted with mathematics, verification, writing and
assembly under the author's direction.
