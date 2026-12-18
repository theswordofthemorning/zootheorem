# Propuesta OEIS: menor par de igual altura para cada tiempo de encuentro

**Preparada el 10-12-2026. Enviada el 17-12-2026 como A403798, en estado
`proposed`**, con el texto de abajo y el b-file
[b_primer_encuentro_A078417.txt](b_primer_encuentro_A078417.txt), que ese día
se recomprobó con una búsqueda nueva hasta 10^9.

Es la vista inversa de A400983, publicada el 10-12. A400983 da, para cada
par (m, m+1) de A078417, en cuántos pasos de la función clásica f
(A006370) coinciden por primera vez sus trayectorias. Esta propuesta da, para
cada número de pasos n, el menor m de A078417 que tarda exactamente n. Busca
de duplicados el 10-12 con los 12 primeros términos, y otra vez desde
n = 5: «No results».

## Comprobaciones

- `encuentro_inverso.c` recorre todos los m ≤ 10^9 en orden. Calcula las
  alturas con memoria (no hay desbordes) y, para cada m de A078417,
  registra el primer k con f^k(m) = f^k(m+1).
  - Cada valor encontrado es mínimo, porque la búsqueda es exhaustiva y
    creciente.
  - Aparecen todos los n de 5 a 435. El primer n que falta es 436.
  - La búsqueda tardó 75 s. Hasta 10^9 hay 526 051 204 términos de A078417.
- `cotejo.py` es independiente y recalcula en Python hasta 3·10^5:
  - reproduce los 10 000 términos del b-file de A400983
    (`seqs/bfile_meeting_equal_height_3x1.txt`);
  - sus 200 mínimos coinciden con los de la búsqueda en C.
- a(4) = 0 por el comentario ya publicado en A400983: en cada clase
  m ≡ r (mod 16), f^4(m) y f^4(m+1) son afines en m y solo coinciden para
  r = 4 o 12, pares que ya se encuentran en tres pasos.
- **b-file:** `b_primer_encuentro_A078417.txt`, 433 términos, n = 3..435.

## Texto para el formulario

```text
%S 12,0,18,37,22,45,14,29,94,65,62,125,314,629,254,509,840,1680,943,1121,998,747,1195,2391,1671,1592,2682,1134,2269,4078,1771,2718,1179,2359,4033,7249,3144,5377,8478,4193,7169,2795,5591,5742,6267,5022,3051,4974,9949,4070,8136,13265,14689,7111,14223,9902,9480
%N Least m such that m and m+1 take the same number of Collatz steps to reach 1 and their trajectories first coincide after exactly n steps, or 0 if there is no such m.
%C Here f(x) = x/2 for even x and 3*x+1 for odd x (A006370), and the steps are counted as in A006577. The numbers m with the same number of steps as m+1 are A078417, and A400983 gives the step at which the trajectories of m and m+1 first coincide; a(n) is the first term of A078417 whose value in A400983 is n.
%C a(4) = 0, since A400983 never takes the value 4 (see the proof there).
%C The terms for n <= 435 come from an exhaustive search over m <= 10^9, in which every n from 5 to 435 occurs. It is not known whether a(n) > 0 for every n >= 5.
%e a(5) = 18: 18 -> 9 -> 28 -> 14 -> 7 -> 22 and 19 -> 58 -> 29 -> 88 -> 44 -> 22 first coincide after 5 steps, both 18 and 19 take 20 steps to reach 1, and the smaller terms 12 and 14 of A078417 have A400983 values 3 and 9.
%o (Python)
%o def f(x): return 3*x+1 if x % 2 else x//2
%o def h(x):
%o     s = 0
%o     while x != 1: x, s = f(x), s+1
%o     return s
%o def a(n):
%o     if n == 4: return 0
%o     m = 1
%o     while True:
%o         if h(m) == h(m+1):
%o             x, y, k = m, m+1, 0
%o             while x != y: x, y, k = f(x), f(y), k+1
%o             if k == n: return m
%o         m += 1
%Y Cf. A006370, A006577, A078417, A400983.
%K nonn
%O 3,1
```

El b-file se sube con el formulario (`upload_file0` y la casilla
`upload_bfile0`). OEIS genera solo el enlace «Table of n, a(n) for
n = 3..435», así que no hay que escribir ninguna línea `%H`.

## Antes de enviar

1. Volver a buscar duplicados ese día.
2. Comprobar que A400983 sigue diciendo «never 4» con su prueba.
3. Ejecutar `python3 cotejo.py ../../seqs/bfile_meeting_equal_height_3x1.txt
   <salida de encuentro_inverso 1000000000>` y comprobar el b-file.
