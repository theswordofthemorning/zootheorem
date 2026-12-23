# Relative clock residues within Collatz meeting classes

Omar Javier Said Duran · [ORCID](https://orcid.org/0009-0009-1418-2558)

[Preprint and supplement](https://doi.org/10.5281/zenodo.25501594) · Version 1 · 21 December 2026

## Examples

Run the following in the extracted directory with Python 3.10 or later.
Only the standard library is used.

```sh
python3 -IB examples.py > reproduced.txt
diff -u examples.txt reproduced.txt
```

The script follows each start from 1 to 65536 to its first 1, with an
error if 2000 steps are exceeded. It tabulates the balance modulo six
and checks the conversion to the two time residues on that range.
For 90 and 91 it also computes the possible clocks using the divisibility
criterion proved in the paper. These counts illustrate a limiting law.

## What Lean checks

The main declaration is `CodexBRepartoReloj.progresiones`.
It proves the cyclic case of the comparison lemma when the two
shifts are 1 and c. The inputs in `CodexBDensidadGao.Reloj` are
boundedness, vanishing mean absolute variation and the even and odd
branch identities. Periodicity, the partition identity and the limiting
total mean are additional explicit hypotheses.

* `CodexBReparte`, `CodexBPromedioSigno`, `CodexBAlternancia`
  and `CodexBMediaProgresion` compare columns and cutoffs.
* `CodexBEscalasProximas` and `CodexBEscalasPeriodo` construct
  nearby scales with the required exponent constraints.
* `CodexBMediasReloj` transports the means. `CodexBRepartoReloj`
  proves equality of limits and the progression formula.

This selection isolates the comparison argument by exposing its
assumptions and trimming imports. Finite sums are rewritten as
products by an inverse for compatibility with Lean 4.32.2.
The finite-group proof, the application using balanced coalescence and
the class density theorem, and the cycle arguments are in the manuscript.
No external density theorem is built by this supplement.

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
builds 9 modules in a temporary directory, runs `leanchecker` and
checks 21 printed axiom lists against `propext`, `Classical.choice`
and `Quot.sound`. Original module names and some comments are in Spanish.

Compile the paper with `tectonic -X compile clocks.tex`. The reference
build used Tectonic 0.17.0. The initial build can fetch TeX packages.

## Credits and licenses

Copyright 2026 Omar Javier Said Duran. Text and tables are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is
distributed under Apache 2.0. See `LICENSE-code.txt`.
OpenAI Codex assisted with mathematics, verification, writing and
assembly under the author's direction.
