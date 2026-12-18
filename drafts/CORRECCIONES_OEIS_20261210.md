# OEIS: correcciones y b-file listos para enviar — 10-12-2026

Sustituye a [las correcciones del 17-09](CORRECCIONES_PUBLICADAS_20260917.md).
Aquellas se escribieron antes del preprint I (27-09) y dicen «if phi=1»,
cuando el Corolario C de I prueba que a(n)/2^n → 1. Enviarlas así habría
dado a entender que no conocemos nuestro propio resultado.

**Enviado el 10-12** desde la sesión OEIS del usuario, que pidió terminar los
cuatro puntos. Se siguió [el procedimiento](PROCEDIMIENTO_OEIS.md).

| Ficha | Revisión | Estado en My Drafts | Comprobado |
|---|---|---|---|
| A398792 | #12, 09:19 EST | **proposed** | Texto guardado idéntico al preparado (SHA-256); OEIS añadió `changed` en `%K`; una nota |
| A398793 | #11, 09:21 EST; #14, 09:57 | **proposed** otra vez | Michel Marcus (09:37) pidió quitar A(n) y escribir A398792(n). Se cambió en la #14, se respondió con una nota y se reenvió |
| A400983 | b-file | **publicada** (#12, 09:36 EST) | `b400983_1.txt` en el servidor, idéntico al local (con LF); enlace autogenerado «Table of n, a(n) for n = 1..10000»; una nota. Ya publicada como `/A400983/b400983.txt` |

| A398794 | #11, 09:59 EST | **proposed** | Enviada en el cupo que liberó A400983. El texto guardado es idéntico al preparado (SHA-256), y en la relación con 3x+1 dice «in the comment above»; una nota |

Michel Marcus pidió el 10-12 que constara la edición:
- en A398792 (09:41): «Should say that comments have been extensively edited»;
- en A398793 (10:00): «Should say comments edited».

A las 11:06–11:07 EST se agregó la línea `%E`:
- A398792 (#14): `%E Comments extensively edited by _Omar Said_, Dec 10 2026`;
- A398793 (#16): `%E Comments edited by _Omar Said_, Dec 10 2026`;
- A398794 (#13): la misma línea, sin que se pidiera, para evitar otra vuelta.

Se dejó una nota en las dos primeras y se reenviaron las tres a `proposed`.

**Pendiente:** A398795, cuando se libere un cupo. Al enviarla, agregar
`%E Comments edited by _Omar Said_, <fecha>`.

## Estado vivo y comprobaciones del 10-12

Fichas leídas el 10-12 con `fmt=text`. Ninguna ha cambiado desde el 17-09.

| Ficha | Revisión viva | b-file |
|---|---|---|
| A398792 | #11 (23-08) | no |
| A398793 | #10 (23-08) | no |
| A398794 | #10 (28-08) | no |
| A398795 | #6 (28-08) | no |
| A400983 | #7 (15-10) | **no** |

Comprobado contra los datos vivos con un script nuevo:
- a(n) = A398792(n+1) − 2·A398792(n) en los 35 términos;
- el telescopado exacto en fracciones;
- A398792(32)/2^32 = 0,435658… y A398792(36)/2^36 = 0,444068…;
- a(35)/a(34) = 1,946860… en A398793;
- en n = 22, densidades 0,409018 (q=3), 0,004387 (q=5) y 0,107272 (q=7). En
  n = 29 sigue q=7 > q=5;
- que a(n)/2^n no decrece en las tres fichas;
- la familia (2^j−2, 2^j−1) con T, para j par de 2 a 80: primer encuentro en
  el paso j+2, en (3^j−1)/4, con j entradas impares en cada camino y valores
  previos (3^(j−1)−1)/2 y (3^j−1)/2.

Referencias:
- **Barina 2025:** según Crossref, el título es *Improved verification limit
  for the convergence of the Collatz conjecture*, J. Supercomputing 81,
  art. 810, y el resumen da 2^71.
- **Leen 23268751:** su ecuación (2) da a(t) = 2^t(1 − κ/√t + o(t^(−1/2)))
  y nombra A398792. Su coeficiente es 2E[M]/√π, con 1 ≤ E[M] < ∞.
- **Lagarias II:** la entrada 125 es Wu–Huang (2001a).
- **Corolario C de I:** se cotejó en `papers/jar/articulo_I_gao_jar.tex` del
  laboratorio.

**b-file de A400983:** se recalcularon desde cero los primeros 10 000
términos. Coinciden con `seqs/bfile_meeting_equal_height_3x1.txt` y con los
87 términos visibles. Ninguno vale 4, el mínimo es 3 y el último m usado es
23 348.

## Orden de envío

OEIS admite tres ediciones activas. Hay cinco.

1. **A398792:** su comentario de densidad es falso tal como está y φ = 1 ya
   está probado.
2. **A398793:** afirma una equivalencia falsa sobre la razón límite.
3. **A400983:** subir el b-file `seqs/bfile_meeting_equal_height_3x1.txt`
   con el nombre `b400983.txt`. La ficha necesita además una línea `%H`:
   `Omar Said, <a href="/A400983/b400983.txt">Table of n, a(n) for n = 1..10000</a>`.
4. **A398794 y A398795,** cuando se liberen cupos. Lo que corrigen es menor.

---

## 1. A398792

Texto vigente en el servidor (12-12, #18, `proposed`):
[copia completa](oeis_20261212/A398792_REVISION_18.md). Jason Yuen quitó
las líneas `%D` repetidas y retocó dos enlaces; los bloques de REFERENCES y
LINKS de abajo ya están sincronizados con el servidor.

**Sustituir el primer comentario** («By Terras's theorem…») por:

```text
By Terras's theorem, the first n input parities depend only on the residue modulo 2^n, and f^n(2^n*m+r) = 3^s*m+f^n(r), where s counts the odd inputs f^i(r), 0 <= i < n. Thus every counted residue represents pairs (2^n*m+r,2^n*m+r+1) meeting with equal odd-input counts for every m >= 0. For m >= 1, neither path reaches 1 before step n; if the common tail reaches 1, their finite classical total stopping times are equal. Barina verified convergence for positive starting values below 2^71; this finite verification does not prove convergence for all lifts.
```

**Sustituir el comentario que empieza `a(n+1) >= 2*a(n)`** por estos dos:

```text
a(n+1) >= 2*a(n): with m = 1 in Terras's identity, both r and r+2^n inherit the counted property, so a(n)/2^n is nondecreasing. Let F_n be the periodic set of nonnegative integers x such that x and x+1 have equal images and equal odd-input counts after n iterations. Then F_n has density a(n)/2^n and is contained in F_(n+1).
```

```text
a(n)/2^n -> 1: this is Corollary C of Said Duran's preprint (see links), whose proof is formally verified in Lean 4. Hence F = union_n F_n has natural density 1. Leen proved a(n) = 2^n*(1 - kappa/sqrt(n) + o(n^(-1/2))) for a constant kappa > 0, so the convergence is slow: a(36)/2^36 = 0.444068...
```

**Sustituir el comentario `Relation to the 3x+1 problem`** por:

```text
Relation to the 3x+1 problem: the sequence counts finite meeting patterns of consecutive integers; the classes at n = 3 and n = 5 are the families of Garner and of Wu and Huang. By the first comment, the members of a counted pair have equal finite total stopping times whenever their common trajectory reaches 1. A density-one statement for pairs of equal height therefore needs in addition that almost all positive integers reach 1, which is open. The sequence is not evidence for or against the Collatz conjecture: the map (3x-1)/2 gives the same values (see the comment above).
```

**REFERENCES.** El 10-12 se envió corregida la línea `%D` de Barina. El 12-12
Jason Yuen quitó (#16) las de Barina, Gao, Garner y Terras porque repetían
LINKS. Sólo queda:

```text
J.-B. Wu and G.-L. Huang, Family of consecutive integer pairs of the same height in the Collatz conjecture, Mathematica Applicata (Wuhan) 14 (2001), suppl., 21-25. MR 1885838.
```

**LINKS.** Se añadieron siete enlaces por orden de apellido, conservando en
su sitio el de zootheorem. El bloque es el campo completo del servidor tras
#17 (12-12): «2006-2012» en Lagarias y punto final en zootheorem.

```text
David Barina, <a href="https://doi.org/10.1007/s11227-025-07337-0">Improved verification limit for the convergence of the Collatz conjecture</a>, J. Supercomputing 81 (2025), 810.
Guo-Gang Gao, <a href="https://doi.org/10.1016/0012-365X(93)90240-T">On consecutive numbers of the same height in the Collatz problem</a>, Discrete Math. 112 (1993), 261-267.
Lynn E. Garner, <a href="https://doi.org/10.1016/S0012-365X(85)80020-0">On heights in the Collatz 3n+1 problem</a>, Discrete Math. 55 (1985), 57-64.
Jeffrey C. Lagarias, <a href="https://arxiv.org/abs/math/0608208">The 3x+1 Problem: An Annotated Bibliography, II (2000-2009)</a>, arXiv:math/0608208 [math.NT], 2006-2012; entry 125 is the paper of Wu and Huang.
David Leen, <a href="https://doi.org/10.5281/zenodo.23268751">Exact rates in Collatz synchronization</a>, Zenodo, 2026.
Omar Said, <a href="https://github.com/theswordofthemorning/zootheorem">Statements, proofs, sequence data and verification scripts</a>.
Omar Javier Said Duran, <a href="https://doi.org/10.5281/zenodo.23003524">Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao</a>, Zenodo, 2026.
Riho Terras, <a href="https://doi.org/10.4064/aa-30-3-241-252">A stopping time problem on the positive integers</a>, Acta Arith. 30 (1976), 241-252.
```

No se reproducen datos, programa, ejemplo, `%F` ni `%Y`: no cambiaron.

**Nota para la discusión:**

```text
Updates the density comments. The limit a(n)/2^n -> 1 was proved after they were written (Corollary C of the linked Zenodo preprint, formally verified in Lean 4); Leen's linked preprint gives the rate kappa/sqrt(n) and names this sequence. The old comment called a(n)/2^n a lower bound for the density of pairs of equal height; that needs the convergence qualification now stated. Also corrects the title of Barina's 2025 paper and adds links for the references.
```

## 2. A398793

**Sustituir el comentario de la familia `(2^j - 2, 2^j - 1)`** por:

```text
For every even j >= 2, the pair (2^j-2,2^j-1) first meets after j+2 iterations at (3^j-1)/4, with j odd inputs on each path. At the preceding step its two values are (3^(j-1)-1)/2 and (3^j-1)/2. Thus a(j+1) >= 1 for every even j >= 2, and new classes occur at infinitely many levels.
```

El texto vivo dice que el encuentro es en el repunit (3^(j−1)−1)/2. Es falso:
ese es uno de los valores anteriores al encuentro. Para j = 2, los caminos
2, 1, 2, 1, 2 y 3, 5, 8, 4, 2 se encuentran en 2.

**Sustituir el comentario sobre `a(n+1)/a(n)`** por (texto final de la #14, tras la petición de Michel Marcus):

```text
The last ratio in the data is a(35)/a(34) = 138581314/71181933 = 1.94686... Telescoping gives A398792(N)/2^N = Sum_{k=1..N-1} a(k)/2^(k+1). Since A398792(n)/2^n -> 1, Sum_{k>=1} a(k)/2^(k+1) = 1. Whether a(n+1)/a(n) converges is not established.
```

El texto vivo afirma que «el límite 2 equivale a que A398792(n)/2^n converja
a la densidad de pares de igual altura». Es falso en las dos direcciones.
Una razón límite 2 no fija la suma: b_n = ⌊2^n/(n+1)^2⌋ tiene razón 2 y
suma menor que 1/2. Y la asintótica de A398792 por sí sola no da la razón
de sus diferencias.

**Nota para la discusión:**

```text
Corrects two comments. The pair (2^j-2,2^j-1) meets at (3^j-1)/4, not at the repunit (3^(j-1)-1)/2, which is one of the values one step before; for j = 2 the paths 2,1,2,1,2 and 3,5,8,4,2 meet at 2. The ratio comment claimed an equivalence that does not hold; it now gives the telescoping identity and the value of the sum, which follows from the limit proved in A398792.
```

## 3. A400983: b-file

- Fichero: `seqs/bfile_meeting_equal_height_3x1.txt`. Son 10 000 líneas
  `n a(n)`, de n = 1 a 10000, sin cabecera.
- Se sube como `b400983.txt` y se añade como primera línea `%H`:

```text
Omar Said, <a href="/A400983/b400983.txt">Table of n, a(n) for n = 1..10000</a>
```

Nota para la discusión: `Adds a b-file with 10000 terms, recomputed independently; it agrees with the displayed data.`

## 4. A398794 y A398795: cuando haya cupo

**A398794, sustituir el segundo comentario** («The density a(n)/2^n at
n = 22…») por:

```text
The density a(n)/2^n at n = 22 is 0.0044, against 0.409 for the Collatz map (A398792) and 0.107 for 7x+1 (A398795). For positive odd q, when both inputs have the same parity their difference is multiplied by 1/2 (both even) or q/2 (both odd). Under the uniform residue-class law, conditioned on a finite parity history for which the next inputs have the same parity, the next unused parity bit is fair, so the conditional expected multiplier is (1+q)/4. This identity concerns only such steps, without conditioning on future meetings or survival.
```

**Sustituir `Relation to the 3x+1 problem` en A398794 y en A398795** por:
(En A398794, «in A398794» se cambió el 10-12 por «in the comment above», porque la ficha no se cita a sí misma.)

```text
Relation to the 3x+1 problem: these counts compare finite meeting patterns for q=3,5,7. On steps with equal input parity under the law specified in A398794, q=3 is the unique positive odd q with expected difference multiplier 1. This does not describe the mean change over arbitrary steps or prove a statement about limiting merging densities. The observed densities are not ordered by q: at n=22 the value for q=7 exceeds that for q=5.
```

**A398795, sustituir el comentario de la obstrucción por primos** por:

```text
For the map f(x)=x/2 for even x and (q*x+c)/2 for odd x, with q and c odd integers, suppose an odd prime p divides c but not q. Then no consecutive pair can meet with equal odd-input counts: modulo p, a path with n steps and s odd inputs maps x to 2^(-n)*q^s*x. Equal n and s give the same invertible factor for x and x+1, so meeting would force x == x+1 (mod p), a contradiction.
```

El texto vivo usa `r` a la vez como término constante del mapa y como
representante de la clase.

**Nota para la discusión (las dos fichas):**

```text
Restates the expected-multiplier remark with its conditioning made explicit: (1+q)/4 is the conditional mean over steps where both inputs have the same parity, not a mean over arbitrary steps. In A398795 the prime-obstruction comment now uses c for the constant term, which was also called r, the name of the residue.
```

## Fuera de alcance

- Las extensiones de Irvine (A398794 y A398795 hasta n = 29) y las de Irvine
  y Yunjae Lee en A400486, A400487 y A400985 no se tocan.
- No se reclama como verificación propia el rango que añadió Irvine.
