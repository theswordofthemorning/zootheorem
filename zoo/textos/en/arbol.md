Almost the whole zoo can be understood with one drawing. All the positive integers hang from a root, and
they split according to the remainder they leave.

```text
all the positive integers                   the root
└─ 589824 families                          the remainder modulo 589824 = 9 · 2^16
   ├─ 583009 closed                         by the Mouse's table
   ├─ 15 closed                             in phase 3
   └─ 6800 parents                          P(t) = r + 589824·t,  t = 0, 1, 2, …
      └─ subfamilies                        t fixed modulo 2^b · 3^h
```

![583009 of 589824 families are closed; 15 more were closed in phase 3 and 6800 parents remain](../dibujos/arbol.svg)

- **Closed family:** all its members greater than 1 meet a smaller number.
- **Parent** (*padre*): a family that is still pending. It has infinitely many members.
- **Subfamily** (*subfamilia*): a part of a parent. Fixing more digits of t goes down one **generation**.

There is another drawing beside it, that of the **pairs of neighbours** (n, n+1). Its branches are the residue
classes modulo 2^k. The [farm](2-la-granja.md) lives there, and it should not be confused with the parents.

## The idea behind it all

> **Identity equality turns the infinite into the finite.** Omar's thesis.

Omar calls it *igualdad identitaria*. Two numbers are “equal” if their paths ever touch, even if they arrive at
different times. From that point on they share the whole future. If every number greater than 1 is equal to a
smaller one, going down from smaller to smaller one reaches 1.

What this equality does is reduce. Infinitely many numbers became 589824 families, and those became 6800.
That it is the best way to look at the problem is a **thesis**, not a theorem. The results that support it
are proved or counted, and each one carries its seal.

To read more, in Spanish: [the thesis with its evidence](../../drafts/IGUALDAD_IDENTITARIA_INFINITO_A_FINITO_20261222.md) and
[the history of the 6800 parents](../../drafts/HISTORIA_6800_PADRES.md).
