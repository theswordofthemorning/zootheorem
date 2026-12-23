# zootheorem

Results on balanced merging of consecutive integers for
`T(x)=x/2` (even), `(qx+r)/2` (odd), with q,r odd.
Collatz uses q=3,r=1, OEIS A014682.

**Start with [PLAN_INVESTIGACION.md](PLAN_INVESTIGACION.md).**
Read only the paper or verifier needed for the task; do not preload
submission history or the companion laboratory's archives.

| Content | Location |
|---|---|
| Merging counts, doubling, density bound, mirror | [Paper 01](papers/01-merging-classes.md) |
| q=5,7 counts and prime obstruction | [Paper 02](papers/02-generalized-maps.md) |
| Fractional moments under explicit hypotheses | [Paper 03](papers/03-uniform-fractional-moment-bound.md) |
| Integer data | `seqs/` |
| Current OEIS checklist and history lookup | [drafts/ARSENAL.md](drafts/ARSENAL.md) |
| Closing note (22-12): igualdad identitaria turns the infinite into the finite, Omar's thesis with its evidence (Spanish) | [drafts/IGUALDAD_IDENTITARIA_INFINITO_A_FINITO_20261222.md](drafts/IGUALDAD_IDENTITARIA_INFINITO_A_FINITO_20261222.md) |
| External citations of the preprints, OEIS state on 09-12 | [drafts/CITAS_EXTERNAS_20261209.md](drafts/CITAS_EXTERNAS_20261209.md) |
| Zenodo deposits: procedure, files and DOIs | [zenodo/LEEME.md](zenodo/LEEME.md) |
| Gao port to Lean v4.35 sent to the Palomar registry (29-09), with its history | [palomar/LEEME.md](palomar/LEEME.md) |

## Published work

Open-access preprints and the Lean archive on Zenodo. The earlier records
were checked on 2026-12-17, the [five new deposits](zenodo/cosecha_20261221/LEEME.md)
on 2026-12-21 and the [two phase 5 papers](zenodo/fase5_20261222/LEEME.md) on 2026-12-22.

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
| 2026-12-21 | Sharp deadlines for Collatz preimages with prescribed odd counts | [10.5281/zenodo.25499827](https://doi.org/10.5281/zenodo.25499827) |
| 2026-12-21 | The first meeting with a smaller Collatz orbit at each sufficiently large time | [10.5281/zenodo.25501036](https://doi.org/10.5281/zenodo.25501036) |
| 2026-12-21 | The tail constant for maximum gain in the inverse Collatz tree | [10.5281/zenodo.25500472](https://doi.org/10.5281/zenodo.25500472) |
| 2026-12-21 | Synchronized Collatz blocks near dyadic fractions of a prescribed start | [10.5281/zenodo.25501296](https://doi.org/10.5281/zenodo.25501296) |
| 2026-12-21 | Relative clock residues within Collatz meeting classes | [10.5281/zenodo.25501594](https://doi.org/10.5281/zenodo.25501594) |
| 2026-12-22 | Where the methods stop: eight walls of a Collatz laboratory, each with a witness | [10.5281/zenodo.25530793](https://doi.org/10.5281/zenodo.25530793) |
| 2026-12-22 | Three floors of Collatz identity: numbers, V's and a map | [10.5281/zenodo.25530845](https://doi.org/10.5281/zenodo.25530845) |

Files, checksums and provenance of the December deposits:
[zenodo/LEEME.md](zenodo/LEEME.md) (in Spanish).

OEIS entries, all by Omar Said: [A398792](https://oeis.org/A398792), [A398793](https://oeis.org/A398793), [A398794](https://oeis.org/A398794), [A398795](https://oeis.org/A398795), [A400486](https://oeis.org/A400486), [A400487](https://oeis.org/A400487), [A400983](https://oeis.org/A400983), [A400985](https://oeis.org/A400985)
are published; [A403797](https://oeis.org/draft/A403797) and
[A403798](https://oeis.org/draft/A403798) were submitted on 2026-12-17 and
await review. Working state: [drafts/ARSENAL.md](drafts/ARSENAL.md).

```text
python verify/verify_merging_classes.py   # direct through n=20
python verify/verify_q_family.py         # q=5,7 through 18; obstruction through 14
python verify/verify_strata.py           # e8,e10,e12 through 20
python verify/verify_consistency.py      # stored lists and constants
lean lean/mirror_theorem.lean            # formal mirror theorem
```

Python verifiers need only the standard library. Run checks relevant
to the change; documentation edits do not require fresh large sweeps.
Distinguish written/formal proofs, exact finite counts and measurements.
Balanced merging alone does not prove convergence or equal finite heights.
The [previous README](archivo/contexto_20260913/README.md.txt) is preserved.
