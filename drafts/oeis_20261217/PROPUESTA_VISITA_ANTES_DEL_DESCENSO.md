# Propuesta OEIS: visita de un menor antes del descenso — 17-12-2026

**Enviada el 17-12-2026 como A403797, en estado `proposed`**, con el texto
de abajo y el b-file [b403797.txt](b403797.txt). Es la segunda candidata de Codex
(`depuracion/oeis20261215/` del laboratorio). Se completó con comentarios,
programa y enlaces. La primera candidata no se propone: coincide con
A126241, el tiempo de caída, salvo en 6240 de los 99 999 términos hasta
10^5, que son justamente los términos de esta.

## Comprobaciones del 17-12

- El programa de abajo (`%o`) reproduce los 6240 términos del b-file del
  laboratorio.
- [cotejo_candidatas_codex.py](cotejo_candidatas_codex.py) es otra
  implementación y coincide en los mismos 6240 términos.
- Hasta 10^5 se comprobó la equivalencia «término ⇔ el primer encuentro
  ocurre antes del tiempo de caída». Se comparó con nuestro cálculo del
  tiempo de caída, que coincide con los 98 términos visibles de A126241.
- 31 = T^3(27) y T(31) = 47 = T^4(27), pero 31 no es término. Sin la
  condición j ≤ i sí lo sería.
- Familia 64t+15: los seis pasos y la igualdad 81t+20 = T(54t+13) se
  comprobaron para t < 5000. Además son identidades de polinomios. Todos
  sus miembros menores que 10^5 son términos.
- La sección 1.1 del preprint define la visita con 0 ≤ j ≤ min(i, J)
  (`four_steps.tex`, líneas 60–65). Aquí no hay cota J.
- Búsqueda en OEIS del 17-12 con los 12 primeros términos: sin resultados.

## Texto para el formulario

```text
%S 15,63,79,91,95,103,111,143,155,167,207,223,231,251,255,271,283,287,319,335,351,359,367,383,399,411,415,447,463,479,487,511,527,539,543,575,591,607,615,655,671,719,735,763,783,795,799,831,839,847,863,879,895,911,923,927,975,991,999,1007,1023,1039,1051,1055,1071
%N Numbers n >= 2 such that T^i(n) = T^j(m) for some 1 <= m < n and 0 <= j <= i with T^k(n) >= n for 0 <= k <= i, where T is the Collatz map A014682.
%C In words: before the trajectory of n first drops below n, it reaches a value that the trajectory of some smaller positive number has already reached at the same or an earlier step.
%C Equivalently, n is a term if and only if the first such meeting occurs before the dropping time A126241(n); a drop T^i(n) < n is itself a meeting, with m = T^i(n) and j = 0.
%C Like a drop below n, such a meeting shows that n is not the least counterexample to the Collatz conjecture, since from that step on the trajectory of n follows that of a smaller number.
%C The condition j <= i matters: without it, every n on the trajectory of a smaller number would qualify. For example, 31 = T^3(27) is not a term, although T(31) = 47 = T^4(27).
%C The sequence is infinite: for t >= 0, the trajectory of 64t+15 begins 64t+15, 96t+23, 144t+35, 216t+53, 324t+80, 162t+40, 81t+20, stays at or above 64t+15, and 81t+20 = T(54t+13) with 54t+13 < 64t+15.
%C Said Duran's preprint (Section 1.1) defines these visits with the extra bound j <= J.
%C There are 6240 terms below 10^5.
%H Omar Javier Said Duran, <a href="https://doi.org/10.5281/zenodo.25220569">A four-step threshold for visits from smaller integers before balanced Collatz coalescence</a>, Zenodo, 2026.
%e 15 is a term: its trajectory 15, 23, 35, 53, 80, 40, 20 stays at or above 15, and 20 = T(13) with 13 < 15 and 1 <= 6. It first drops below 15 at the next step, to 10.
%o (Python)
%o def T(x): return x//2 if x % 2 == 0 else (3*x+1)//2
%o def A(N):  # terms <= N
%o     first, out = {1: 0, 2: 0}, []  # first[v] = least j with T^j(m) = v for some m < n
%o     for n in range(2, N+1):
%o         x, i = n, 0
%o         while True:
%o             x, i = T(x), i+1
%o             if x < n: break
%o             if first.get(x, i+1) <= i:
%o                 out.append(n); break
%o         x, j = n, 0
%o         while x != 1:
%o             if first.get(x, j+1) > j: first[x] = j
%o             x, j = T(x), j+1
%o     return out
%o print(A(1071))
%Y Cf. A014682, A126241.
%K nonn
%O 1,1
```

El b-file es `depuracion/oeis20261215/b_antes_del_descenso.txt`, del
laboratorio: 6240 términos, n = 1..6240. Se sube con el formulario. OEIS
genera solo el enlace «Table of n, a(n) for n = 1..6240».
