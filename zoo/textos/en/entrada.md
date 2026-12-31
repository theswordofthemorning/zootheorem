# 🦁 The Collatz zoo

Between July and December 2026, Omar Said Duran and several AI systems worked on the Collatz conjecture.
Every idea was given an animal name. Here are all 78, each with its own card: what it says, an example
with numbers, how it is known and what it does **not** say.

**The Collatz conjecture is still open.** This zoo shows what was proved along the way, what was only
measured and what turned out to be false.

**[En español](README.md)** · [Guide for an AI](PARA_IA.md) · [Glossary](GLOSARIO.md)

![Map of the zoo with its eight rooms, one picture per animal and the fifteen pavilions](dibujos/mapa.svg)

## Visit it in your browser

Open [`visita.html`](visita.html) with a double click (on GitHub, download it first). It is the whole zoo in a single file: a
map you can click, a search box and a place to send your own numbers for a walk. It works offline, with nothing to install.

## The rule of the game

Take a number. If it is even, divide it by 2. If it is odd, multiply it by 3, add 1 and divide by 2.
Repeat. Do you always reach 1? We call this rule **T**. If you see a strange word, it is in the
[glossary](GLOSARIO.md).

## Choose a tour

| Tour | For whom | Stops |
|---|---|---:|
| ⏱️ [Ten minutes](recorridos/diez-minutos.md) | Anyone who can multiply by 3. | 5 |
| 📐 [The mathematician](recorridos/matematico.md) | Those who want the statements and their proofs. | 22 |
| 🎒 [Complete](recorridos/completo.md) | Those who want to meet them all. | 78 |

Here for something else?

| If you are looking for | Go to |
|---|---|
| The papers, in plain words | [The library](pabellones/biblioteca.md) and [the sequences](pabellones/secuencias.md) |
| The theorems, letter by letter | [The Lean cabinet](pabellones/lean.md) |
| How one idea led to another | [The five phases](pabellones/fases.md), [the calendar](pabellones/historia.md) and [Omar's sixty ideas](pabellones/ideas.md) |
| A way of working to copy | [The method workshop](pabellones/metodo.md) and [the toolbox](pabellones/herramientas.md) |
| What was tried and left | [The trails](pabellones/senderos.md) |
| The laboratory's full register | [The archive](pabellones/archivo.md): 3342 claims and 87 corrections |
| Who else has worked on this | [The distinguished visitors](pabellones/visitantes.md) |
| Where 1.585 or 0.866 comes from | [The cabinet of constants](pabellones/constantes.md) |
| Something to try | [The hall of doors](pabellones/abiertas.md), and before that [the eight walls](pabellones/muros.md) |

If you are an AI, start with the [guide for an AI](PARA_IA.md): it says how to read the data, how to cite and
which confusions to avoid.

## Bring your number

Pick any number and the zoo tells you how it walks, which family it belongs to and which cards speak about it:

<!-- numero 27 -->

It also understands `2^61-1`. If you are looking for a word, `python3 zoo/busca.py --en ghosts` looks in every page, and
`python3 zoo/archivo.py --en fantasma` looks in the laboratory's register, which is in Spanish.

## Check it yourself

```text
python3 zoo/ejemplos.py --en conejas     # the example of one animal
python3 zoo/ejemplos.py --en --sala 5    # those of one room
python3 zoo/ejemplos.py --en             # all 78
python3 zoo/vitrinas.py --en             # those of the pavilions
python3 zoo/compila.py --en --laboratorio PATH    # 17 Lean proofs, if you have Lean installed
python3 zoo/comprobar.py                 # the whole zoo: census, examples, pages, links, translation
```

Only Python 3 is needed. Each animal keeps its Spanish name as its id, so `conejas` are the Rabbits. The
sources link to a fixed version of the
[public laboratory](https://github.com/theswordofthemorning/conjeturadecollazpython/tree/1cdde78), whose
notes are in Spanish.

You may share and adapt the zoo if you credit the author: text and drawings under CC BY 4.0, code under
Apache 2.0 ([licence](../LICENSE.md)).
