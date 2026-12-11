# Artículo I en JAR: qué actualizar por Leen — 10-12-2026

Esta nota es para cuando JAR responda, o para una versión 2 en Zenodo.
- **Envío:** el 01-10, por SNAPP (`6ea1db0a…`). No hay noticias registradas
  desde el 04-10.
- **Fuente:** `papers/jar/articulo_I_gao_jar.tex` del laboratorio, que aquí
  solo se lee.

Hay dos observaciones del §«Remarks and open questions» que han quedado
superadas. No son errores: eran preguntas abiertas que otros respondieron
después citándonos.

## Observación 1, «A rate»

Ahora dice que la Remark `rem:rate` deja abierta cualquier forma
cuantitativa del Teorema A. Texto propuesto:

```latex
\item \emph{A rate.} Our proof gives no rate (Remark~\ref{rem:rate}). After this paper appeared as a preprint, Leen \cite{LeenRates} determined the exact order: in the notation of Corollary~C, $a(t)=2^t\bigl(1-\kappa/\sqrt t+o(t^{-1/2})\bigr)$ for a constant $\kappa>0$, and Petojevi\'c and Tamura \cite{PT} proved bounds of the same order $t^{-1/2}$ for general coprime bases.
```

## Observación 3, «Gao's question»

Ahora dice que el argumento del Lema `lem:bridge` no la prueba en general.
Texto propuesto:

```latex
\item \emph{Gao's question.} Gao asked whether $\operatorname{height}(n)=\operatorname{height}(n+1)$ implies $\sigma_\infty(n)=\sigma_\infty(n+1)$, and checked it for $n<2^{18}$ \cite[p.~266]{Gao93}. The argument of Lemma~\ref{lem:bridge} proves it when the trajectories meet within $\log_2 n$ steps. After this paper appeared as a preprint, Leen \cite{LeenGao} answered the question affirmatively for all $n$, by proving that Roosendaal's residue is always less than $6$.
```

En «What is not proved», la frase «Our proof yields no useful rate» sigue
siendo cierta y se puede dejar.

## Bibliografía

```latex
\bibitem{LeenRates} D.~Leen, \emph{Exact rates in Collatz synchronization}, preprint, Zenodo, 2026, \url{https://doi.org/10.5281/zenodo.23268751}.
\bibitem{LeenGao} D.~Leen, \emph{A question of Gao on neighboring Collatz trajectories}, preprint, Zenodo, 2026, \url{https://doi.org/10.5281/zenodo.23427780}.
\bibitem{PT} A.~Petojevi\'c and S.~Tamura, \emph{Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps}, arXiv:2611.39424, 2026.
```

## Comprobado el 10-12

- **Leen 23268751:** su ecuación (2) da `a(t) = 2^t(1 − κ/√t + o(t^(−1/2)))`
  y nombra el Corolario C y A398792.
- **Leen 23427780:** sus Teoremas 1 y 2 dan `P(n) < (10/9)e^{5/3} < 6` y
  responden la pregunta de Gao. Cita nuestro §7(3).
- **Petojević–Tamura:** su resumen da `f_n(c) ≤ min(1, C·sqrt((1+log(2+|c|))/(n+1)))`
  y la cota inferior del mismo orden. Su §11 usa el Corolario C.
- La cota del Teorema 1 de Leen no se auditó aquí.
