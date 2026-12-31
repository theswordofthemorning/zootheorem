# Glossary

[Index](README.md) · [En español](GLOSARIO.md)

| Word | What it means |
|---|---|
| **T**, the shortcut | n/2 if n is even, (3n+1)/2 if it is odd. |
| **C**, the classical map | n/2 if n is even, 3n+1 if it is odd. One odd step of T is two steps of C. |
| **Meeting** | Two paths that step on the same number. If they do it at the same time, we say **merge**. If the clocks differ, it is enough for identity equality. |
| **Balanced merge** | Both paths took the same number of odd steps. It holds for the whole residue class. |
| **Mixed step** | One of the two travellers is on an even number and the other on an odd one. Otherwise the step is **shared**. |
| **Stratum** | The merges with one same number of mixed steps. |
| **Vortex** | The pair {b, 3b+1} with b odd: they merge at the next step. |
| **Residue class** | All the numbers with the same remainder modulo 2^k. |
| **Level**, generation | The exponent k. Going down one level splits each class in two. |
| **Parent** (*padre*) | One of the 6800 families r + 589824t that are still pending. |
| **Subfamily** (*subfamilia*) | A part of a parent, with t fixed modulo 2^b·3^h. |
| **Word** | A list of zeros and ones that gives the parities: 0 even, 1 odd. |
| **Chain**, state (k, c) | A pair written as {v, 3^k·v + c}. The number v is the **anchor** and k is the **height in the tower**. |
| **Live word** | One that has not yet led to a merge. |
| **Modified chain** | The same chain, but at (1, 1) it bounces to (2, 2) and never stops. |
| **a(k)** | How many classes modulo 2^k have merged with their neighbour within k steps. |
| **b(t)** | The new classes: b(t) = a(t+1) − 2a(t). |
| **φ** | The limit of a(k)/2^k: the proportion of pairs of neighbours that merge. The [Martens](fichas/martas.md) prove that it equals 1. |
| **Height of n** | How many steps of C n takes to reach 1. It is not the height in the tower. |
| **Residue** of n | Res(n) = 2^halvings/(3^odd·n), up to the first arrival at 1. |
| **λ** | Two different uses: a growth rate in Pumas, Lobsters and She-wolves, and the load E − 2O in Penguins and Flamingos. |
| **v₂(x)** | How many times x can be divided by 2. |
| **Density** | The proportion of numbers up to x, as x grows. Density 1 does not mean “all”. |
| **Ghosts** | The negative cycles of T: those of −1, −5 and −17. |
| **Traveller** | Any member of the 6800 parents. |
| **Cell** | A small subfamily, seen as a square on a board: the t with one same remainder modulo 2^b·3^h. |
| **Bits** and **trits** | The b binary digits and the h base-3 digits that are fixed in a cell. |
| **Deadline** | A number of steps within which something must have happened. |
| **Visitor** | A number, almost always smaller, whose path goes through the same place. |
| **V** | Two paths that meet, and the point where they do. |
| **Link** of D steps | Two travellers that touch when each takes at most D steps. |
| **Network of 45** | The travellers joined by links of 45 steps. It recovers the whole of identity equality among them. |
| **Network of 14 and 28** | Another network, with pieces of 14 and 28 steps. In the laboratory it is called Omar's network. |
| **Offset** | The difference of steps and the difference of odd steps of two paths that meet. |
| **Crossing** | A jump of 28 steps that leads to a smaller traveller before the path has come down. |
| **Wall** | The place where a method stops, with a number that shows it and a proof. |
| **Preprint** | A paper published without peer review. All of the laboratory's papers are preprints. |
