# 🦁 zootheorem

**A guided zoo of 78 ideas about the Collatz conjecture, and the papers that came out of them.**

Take a number. If it is even, divide it by 2. If it is odd, multiply it by 3, add 1 and divide by 2. Repeat.
Do you always reach 1? From July to December 2026, Omar Said Duran and several AI systems worked on that
question and gave every idea an animal name. This repository is the showroom: each animal has a card with
a worked example, its proof status and what it does *not* say.

**The conjecture remains open. Nothing here proves it.**

[![Map of the zoo with its eight rooms, one picture per animal and the fifteen pavilions](zoo/dibujos/map.svg)](zoo/en/README.md)

To walk through it on your own computer, download [`zoo/visita.html`](zoo/visita.html) and open it: the whole zoo in one
file, with a map you can click, a search box and a place to try your own numbers. It works offline, in English and Spanish.

*En español: un zoológico con 78 ideas sobre Collatz. Cada ficha trae un ejemplo con números, su estado y
sus límites. [Entra por aquí](zoo/README.md), o descarga [`zoo/visita.html`](zoo/visita.html) y ábrela en tu navegador.*

## Start here

| You are | Go to |
|---|---|
| Curious, with ten minutes | [Five stops](zoo/en/tours/ten-minutes.md) · [en español](zoo/recorridos/diez-minutos.md) |
| A mathematician | [The mathematical tour](zoo/en/tours/mathematician.md) and the [papers](#published-work) · [en español](zoo/recorridos/matematico.md) |
| Someone who wants to meet them all | [All 78 animals, in order](zoo/en/tours/complete.md) · [en español](zoo/recorridos/completo.md) |
| Looking for a paper or a sequence in plain words | [The library](zoo/en/pavilions/library.md) and [the sequences](zoo/en/pavilions/sequences.md) · [en español](zoo/pabellones/biblioteca.md) |
| Curious about where the methods fail | [The eight walls](zoo/en/pavilions/walls.md) · [en español](zoo/pabellones/muros.md) |
| After the exact statement of a theorem | [The Lean cabinet](zoo/en/pavilions/lean.md) · [en español](zoo/pabellones/lean.md) |
| Interested in how it happened | [The five phases](zoo/en/pavilions/phases.md), [the calendar](zoo/en/pavilions/calendar.md) and [Omar's sixty ideas](zoo/en/pavilions/ideas.md) · [en español](zoo/pabellones/fases.md) |
| Interested in how to work like this | [The method, and twelve mistakes](zoo/en/pavilions/method.md) and [the toolbox](zoo/en/pavilions/toolbox.md) · [en español](zoo/pabellones/metodo.md) |
| Wondering whether an idea was already tried | [The trails](zoo/en/pavilions/trails.md) and [the archive](zoo/en/pavilions/archive.md) of 3342 claims · [en español](zoo/pabellones/senderos.md) |
| Looking for something to try | [Fourteen open questions](zoo/en/pavilions/open-questions.md) · [en español](zoo/pabellones/abiertas.md) |
| An AI | [The guide for an AI](zoo/en/AI_GUIDE.md) and [`zoo/animales.json`](zoo/animales.json) · [en español](zoo/PARA_IA.md) |

The thread through the later rooms is Omar's **igualdad identitaria**: two numbers are equal if their paths
ever touch, even at different times. The thesis is that this equality turns the infinite into the finite.
[The closing note](drafts/IGUALDAD_IDENTITARIA_INFINITO_A_FINITO_20261222.md) (Spanish) sets out the
evidence and keeps it apart from what is proved.

![583009 of 589824 families are closed; 15 more were closed in phase 3 and 6800 parents remain](zoo/dibujos/tree.svg)

## Published work

Twenty-four open-access records on Zenodo: 23 preprints and the Lean archive. They are citable and
permanent, and they have not been peer reviewed. New here? *The Same Integer* tells the whole story.

| Date | Title | DOI |
|---|---|---|
| 2026-09-27 | Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao | [10.5281/zenodo.23003524](https://doi.org/10.5281/zenodo.23003524) |
| 2026-09-27 | Arbitrarily long runs of consecutive integers with the same Collatz height | [10.5281/zenodo.23003526](https://doi.org/10.5281/zenodo.23003526) |
| 2026-09-27 | On two conjectures of Wu on consecutive integers of the same height in the Collatz problem | [10.5281/zenodo.23003528](https://doi.org/10.5281/zenodo.23003528) |
| 2026-12-09 | On Terras's coefficient stopping time conjecture for Collatz sequences with few local maxima | [10.5281/zenodo.25028197](https://doi.org/10.5281/zenodo.25028197) |
| 2026-12-09 | Lean 4 formalization of partial results on the Collatz problem (snapshot of 23 November 2026) | [10.5281/zenodo.25028395](https://doi.org/10.5281/zenodo.25028395) |
| 2026-12-10 | A formally verified balance criterion for Gao's question on consecutive integers of equal Collatz height | [10.5281/zenodo.25058809](https://doi.org/10.5281/zenodo.25058809) |
| 2026-12-10 | Balanced merging of consecutive integers under the maps (qx+r)/2: the merging equation, single-step families and exact counts beyond negative drift | [10.5281/zenodo.25061681](https://doi.org/10.5281/zenodo.25061681) |
| 2026-12-10 | Injective Collatz orbits: an explicit collision count, a finite normalized limit, and a formally verified reduction to the coefficient stopping time | [10.5281/zenodo.25071970](https://doi.org/10.5281/zenodo.25071970) |
| 2026-12-11 | Three lower neighbours before the first descent of a Collatz trajectory | [10.5281/zenodo.25075274](https://doi.org/10.5281/zenodo.25075274) |
| 2026-12-11 | A sharp affine bound for Collatz visitors from the progression 3 mod 24 | [10.5281/zenodo.25075358](https://doi.org/10.5281/zenodo.25075358) |
| 2026-12-11 | Counting labelled Collatz images in an initial dyadic block | [10.5281/zenodo.25075500](https://doi.org/10.5281/zenodo.25075500) |
| 2026-12-11 | The largest labelled Collatz image of a translated dyadic interval | [10.5281/zenodo.25075511](https://doi.org/10.5281/zenodo.25075511) |
| 2026-12-13 | Merging with smaller numbers in the Collatz problem: a Lean-verified residue-class certificate and an obstruction from the negative cycles | [10.5281/zenodo.25173189](https://doi.org/10.5281/zenodo.25173189) |
| 2026-12-15 | A four-step threshold for visits from smaller integers before balanced Collatz coalescence | [10.5281/zenodo.25220569](https://doi.org/10.5281/zenodo.25220569) |
| 2026-12-17 | Two rotations and the first connection to a smaller integer in a Collatz graph | [10.5281/zenodo.25330581](https://doi.org/10.5281/zenodo.25330581) |
| 2026-12-21 | A sharp dichotomy for Collatz meeting times modulo 589824 | [10.5281/zenodo.25471307](https://doi.org/10.5281/zenodo.25471307) |
| 2026-12-21 | Sharp deadlines for Collatz preimages with prescribed odd counts | [10.5281/zenodo.25499827](https://doi.org/10.5281/zenodo.25499827) |
| 2026-12-21 | The first meeting with a smaller Collatz orbit at each sufficiently large time | [10.5281/zenodo.25501036](https://doi.org/10.5281/zenodo.25501036) |
| 2026-12-21 | The tail constant for maximum gain in the inverse Collatz tree | [10.5281/zenodo.25500472](https://doi.org/10.5281/zenodo.25500472) |
| 2026-12-21 | Synchronized Collatz blocks near dyadic fractions of a prescribed start | [10.5281/zenodo.25501296](https://doi.org/10.5281/zenodo.25501296) |
| 2026-12-21 | Relative clock residues within Collatz meeting classes | [10.5281/zenodo.25501594](https://doi.org/10.5281/zenodo.25501594) |
| 2026-12-22 | Where the methods stop: eight walls of a Collatz laboratory, each with a witness | [10.5281/zenodo.25530793](https://doi.org/10.5281/zenodo.25530793) |
| 2026-12-22 | Three floors of Collatz identity: numbers, V's and a map | [10.5281/zenodo.25530845](https://doi.org/10.5281/zenodo.25530845) |
| 2026-12-25 | The Same Integer. Infinite families and finite certificates in the 3x+1 problem | [10.5281/zenodo.25618137](https://doi.org/10.5281/zenodo.25618137) |

Files, checksums and provenance of the December deposits: [zenodo/LEEME.md](zenodo/LEEME.md) (in Spanish).

### OEIS

Eight sequences by Omar Said: [A398792](https://oeis.org/A398792), [A398793](https://oeis.org/A398793),
[A398794](https://oeis.org/A398794), [A398795](https://oeis.org/A398795), [A400486](https://oeis.org/A400486),
[A400487](https://oeis.org/A400487), [A400983](https://oeis.org/A400983) and [A400985](https://oeis.org/A400985).
Two later drafts, A403797 and A403798, were declined on 2026-12-20: OEIS now asks for a peer-reviewed
reference for Collatz-type sequences. Working state: [drafts/ARSENAL.md](drafts/ARSENAL.md).

## Check it yourself

Only Python 3 is needed, with no extra packages.

```text
python3 zoo/numero.py --en 27             # bring your own number
python3 zoo/busca.py --en ghosts          # search every page
python3 zoo/archivo.py --en fantasma      # search the laboratory's 3342 claims (in Spanish)
python3 zoo/ejemplos.py --en conejas      # one animal's example (without --en, in Spanish)
python3 zoo/ejemplos.py --en --sala 5     # one room
python3 zoo/vitrinas.py --en muros        # one pavilion: the eight walls
python3 zoo/comprobar.py                  # the whole zoo: census, examples, pages, links, translation
python3 zoo/compila.py --en --laboratorio PATH    # 17 Lean files, given a clone of the laboratory

python3 verify/verify_merging_classes.py  # direct through n=20
python3 verify/verify_q_family.py         # q=5,7 through 18; obstruction through 14
python3 verify/verify_strata.py           # e8,e10,e12 through 20
python3 verify/verify_consistency.py      # stored lists and constants
lean lean/mirror_theorem.lean             # formal mirror theorem
```

The Lean files behind the cards live in the
[public laboratory](https://github.com/theswordofthemorning/conjeturadecollazpython/tree/1cdde78), and every
card links to a fixed version. Proofs, exact finite counts and measurements are always labelled apart.
Balanced merging alone does not prove convergence or equal finite heights.

## What is in the repository

| Content | Location |
|---|---|
| The zoo: 78 cards, eight rooms, fifteen pavilions, three tours | [In English](zoo/en/README.md) · [en español](zoo/README.md) · [interactive, one file](zoo/visita.html) |
| Papers and their files, with checksums | [zenodo/](zenodo/LEEME.md) |
| Merging counts, doubling, density bound, mirror | [Paper 01](papers/01-merging-classes.md) |
| q=5,7 counts and prime obstruction | [Paper 02](papers/02-generalized-maps.md) |
| Fractional moments under explicit hypotheses | [Paper 03](papers/03-uniform-fractional-moment-bound.md) |
| Integer data | `seqs/` |
| Current OEIS checklist and history lookup | [drafts/ARSENAL.md](drafts/ARSENAL.md) |
| External citations of the preprints, OEIS state on 09-12 | [drafts/CITAS_EXTERNAS_20261209.md](drafts/CITAS_EXTERNAS_20261209.md) |
| Gao port to Lean v4.35 sent to the Palomar registry (29-09), with its history | [palomar/LEEME.md](palomar/LEEME.md) |
| History of the 6800 parents, from 589824 families (Spanish) | [drafts/HISTORIA_6800_PADRES.md](drafts/HISTORIA_6800_PADRES.md) |
| Research plan and its closing status | [PLAN_INVESTIGACION.md](PLAN_INVESTIGACION.md) |

The first notes study `T(x)=x/2` (even), `(qx+r)/2` (odd), with q, r odd. Collatz is q=3, r=1, OEIS A014682.
To work on the repository, start with [AGENTS.md](AGENTS.md). The
[September README](archivo/contexto_20260913/README.md.txt) is preserved.

## Citing and licence

Cite the paper you use by its DOI, and the zoo through [CITATION.cff](CITATION.cff).
Text, figures and data are shared under CC BY 4.0 and code under Apache 2.0: see [LICENSE.md](LICENSE.md).
Each Zenodo record states its own licence.
