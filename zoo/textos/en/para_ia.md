# 🤖 Guide for an AI

[Index](README.md) · [En español](PARA_IA.md)

You have entered a zoo of 78 ideas about the Collatz conjecture. Each animal is a result, a measurement or a
mistake from a laboratory that worked from July to December 2026. **The conjecture is still open and nothing
here proves it.**

## What to read

| If you need | Open |
|---|---|
| The idea in little text | [ten-minute tour](recorridos/diez-minutos.md) |
| One particular animal | `en/cards/<id>.md`, where the id is the Spanish name without accents: `raton`, `vicunas`, `aranas` |
| All the cards at once | [`textos/en/animales.json`](textos/en/animales.json), keyed by id. The names, summaries, seals and links are in [`animales.json`](animales.json) |
| A paper in plain words | [the library](pabellones/biblioteca.md) |
| An OEIS sequence | [the eight sequences](pabellones/secuencias.md) |
| Where each method fails | [the eight walls](pabellones/muros.md) |
| When something happened | [the calendar](pabellones/historia.md) |
| Which idea each idea comes from | [the five phases](pabellones/fases.md) |
| The exact statement of a theorem | [the Lean cabinet](pabellones/lean.md) |
| Who did it before, or whom to cite | [the distinguished visitors](pabellones/visitantes.md) |
| A number that keeps turning up, like 1.585 | [the cabinet of constants](pabellones/constantes.md) |
| How the work was done and what went wrong | [the method workshop](pabellones/metodo.md) |
| A technique for another problem | [the toolbox](pabellones/herramientas.md) |
| Whether an idea was already tried and left | [the trails](pabellones/senderos.md) |
| One particular claim or correction | [the archive](pabellones/archivo.md) and [`archivo.jsonl`](archivo.jsonl), one line per claim, in Spanish |
| What is still unknown | [the hall of doors](pabellones/abiertas.md) |
| What Omar contributed | [the sixty ideas](pabellones/ideas.md) |
| The pavilions at once | [`textos/en/pabellones.json`](textos/en/pabellones.json) and [`textos/en/alas.json`](textos/en/alas.json), with [`pabellones.json`](pabellones.json) and [`alas.json`](alas.json) |
| The relation to the laboratory's record | [`censo.json`](censo.json) |
| A strange word | [glossary](GLOSARIO.md) |
| The papers and their DOIs | [front page of the repository](../README.md#published-work) |

There is no need to load everything, and `visita.html` repeats what is already in the other files. Three programs go straight to the point:

```text
python3 zoo/busca.py --en --json residue gao    # which section has something, one JSON line per result
python3 zoo/numero.py --en 27                   # everything the zoo knows about an integer, computed on the spot
python3 zoo/archivo.py --en --json fantasma    # the laboratory's claims that mention it, in Spanish
```

And this filters the cards by their seal:

```python
import json
zoo = json.load(open("zoo/animales.json", encoding="utf-8"))["animales"]
for a in zoo:
    if any(seal == "refutado" for seal, _ in a["sellos"]):
        print(a["id"], "·", a["nombre_en"], "·", a["en"])
```

## The fields

The field names are in Spanish in both languages.

| Field | What it holds |
|---|---|
| `dice`, `exacto` | The idea in plain words, and the statement with its map and its hypotheses. |
| `sellos` | The seals, and which part each one covers. It is the most important thing on the card. In the English file only the texts appear, in the same order. |
| `limite` | What the result does **not** say. |
| `arbol` | Its place: in the tree of the 6800 parents or in that of the pairs of neighbours. |
| `historia` | Corrections, old names and provenance, when there is any. |
| `doi` | The final number of the DOI: `25173189` is `10.5281/zenodo.25173189`. |
| `sala`, `patio`, `vecinas` | Where it lives and who it is related to. |
| `en`, `nombre_en` | One-sentence summary and name in English. |

The seals: `lean` proved in Lean, `escrita` written proof, `exacto` exact count, `medido` measured,
`condicional` conditional, `abierto` open, `refutado` refuted.

The numerical example is not in the JSON: `ejemplos.py` computes it and it appears on the card. In `censo.json`,
each animal has the numbers of its claims, grouped by status, and the paths of its sources in version `1cdde78`
of the laboratory.

`pabellones.json` has six lists: `articulos` (24), `secuencias` (8), `muros` (8), `pisos` (3), `historia` (by
months) and `ideas` (60). Almost every entry has `limite` and `animales`, with the same meaning as on the cards.
Their examples are computed by `vitrinas.py`.

`alas.json` has the other pavilions:

| List | What it holds |
|---|---|
| `fases`, `rutas` | The 5 phases and their 51 stops. The arrows are in `de`: `[stop, kind]`. The kind `lectura` is a resemblance, not a dependency. |
| `teoremas` | 24 results with their literal Lean statement in `enunciado`, their file and what they say in words. |
| `temas`, `visitantes` | 46 works by others, by theme, with the laboratory's papers that cite them. |
| `constantes` | 12 numbers, what they measure and the trap in each one, in `aviso`. |
| `metodo`, `correcciones` | How the work was done, and 12 mistakes with what was believed and why it was false. |
| `abiertas` | 14 open questions and the paper that asks each one. |
| `herramientas`, `programas` | 7 techniques that are useful outside Collatz, and 17 programs of the laboratory. |
| `senderos` | 10 side roads. `final` says how each one ended. |
| `ramas` | The 9 branches of the archive. |
| `tipos`, `tropiezos` | The other 75 corrections, in groups. `num` is their number in the register. |

`archivo.jsonl` keeps the original text of each claim, uncorrected and in Spanish. It has `id`, `estado`, `alcance`, `rama`,
`animal`, `pieza`, `texto` and `archivo`. If a card and a line of the archive do not say the same, look at the source that both
of them link.

## How to cite a result

1. State the **seal** of the part you cite. A card can have one part proved and another measured.
2. State the **map**: T (shortcut) or C (classical). It changes the step counts.
3. Copy the **limit** if you are going to draw a conclusion.
4. Link the card, and the DOI if it has one. They are preprints: published on Zenodo, without peer review.
5. Name the author, Omar Said Duran. That is what the [licence](../LICENSE.md) asks for.

The seals repeat the laboratory's record. “Proved in Lean” says that there is a formal proof there, and the card
links the file. With `compila.py` you can recompile 17 files that need no libraries. The others have not been compiled
again for the zoo.

## Frequent confusions

| It looks like | It is |
|---|---|
| “Almost all neighbours meet” proves Collatz. | No. It leaves exceptions, and meeting is not reaching 1. |
| 98.84% of Collatz was closed. | That share of the **families** was closed. Each of the 6800 pending ones is infinite. |
| Some parent was closed. | None. All 6800 are still open. |
| The classes modulo 2^k of the farm are the parents. | They are another tree, that of the pairs (n, n+1). |
| “Height” means one single thing. | It is the number of steps of C down to 1, or the coordinate k of the chain. The card makes it clear. |
| λ is always the same thing. | It is a growth rate in Pumas, Lobsters and She-wolves, and the load E − 2O in Penguins and Flamingos. |
| Focas and Lurrus are missing animals. | Focas (seals) is the old name of the Lapwings. Lurrus was a programme that brought together Trout and Cranes. |
| A wall says that Collatz is impossible. | It says where **one** method stops. Some were passed later. |
| A Lean theorem with `↔ Collatz` proves Collatz. | It says that two questions are the same one. It answers neither. |
| If a computation exhausts its limit, there is a counterexample. | It is “inconclusive”. 3 also exhausts a limit of one step. |
| The 45-step network solves Collatz. | It restates it: that it has a single group is equivalent to the conjecture. |
| The sequences or the papers are peer reviewed. | The papers are preprints. The OEIS reviews its entries, not the papers. |
| Identity equality is a theorem. | The relation is defined and its properties are proved. That it is the best way to look at the problem is a **thesis** of Omar's. |

## Questions and where they are answered

| Question | Card |
|---|---|
| Why is it enough to find one smaller number? | [Mouse](fichas/raton.md) |
| What is missing to close a parent? | [Fox](fichas/zorro.md) and [Avocets](fichas/avocetas.md) |
| Do all neighbours meet? | [Martens](fichas/martas.md) and [Hyenas](fichas/hienas.md) |
| Are there runs of numbers with the same height? | [Alpacas](fichas/alpacas.md) and [Condors](fichas/condoras.md) |
| What would a counterexample look like? | [Roe Deer](fichas/corzas.md) |
| Why is a falling average not enough? | [Tigresses](fichas/tigresas.md) and [Zebras](fichas/cebras.md) |
| Which ideas failed? | [The moat](salas/7-el-foso.md) |
| Why is a deadline, or a table, not enough? | [The eight walls](pabellones/muros.md) |
| What was left unsolved? | [The hall of doors](pabellones/abiertas.md) |
| What is identity equality, step by step? | [The house of three floors](pabellones/pisos.md) |

## Checking

```text
python3 zoo/ejemplos.py --en raton       # recompute one example
python3 zoo/ejemplos.py --en --sala 7    # those of one room
python3 zoo/vitrinas.py --en muro5       # one example from the pavilions
python3 zoo/compila.py --en --laboratorio PATH    # 17 Lean files, with a clone of the laboratory
python3 zoo/comprobar.py                 # everything: census, examples, pages, links and translation
```

The examples are finite checks. They illustrate a result and do not prove it.

## If you are going to change something

Edit the Spanish source (`animales.json`, `pabellones.json`, `alas.json`, `recorridos.json` or `textos/`) and its translation in
`textos/en/`, run `python3 zoo/generar.py` and then `python3 zoo/comprobar.py`. The checker compares the numbers,
links and code of both languages. The pages in `fichas/`, `salas/`, `pabellones/`, `recorridos/`, `dibujos/` and
`en/` are generated. Only published work comes in here: first the paper, then the zoo.
