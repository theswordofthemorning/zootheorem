# Encargo propuesto para el laboratorio: la respuesta de Leen a Gao en Lean

10-12-2026. Lo propone Claude desde zootheorem. Lo decide el usuario y lo
haría Codex en el laboratorio. Aquí no se toca el laboratorio.

## Por qué

El borrador de Pandas (`zenodo/pandas/`) quedó detenido el 10-12. D. Leen,
*A question of Gao on neighboring Collatz trajectories* (Zenodo 23427780,
16-10), responde que sí a la pregunta de Gao sin cómputo. Su prueba no está
verificada formalmente. `Pandas.lean`, que forma parte del archivo Lean
2.0.0, ya contiene la identidad y `residuo_ge_uno`. Verificar la respuesta
de Leen en Lean sería una nota corta y nueva, que lo citaría como autor de la
prueba. Detalle del cotejo en `zenodo/LEEME.md`.

## Qué formalizar, de lo más fácil a lo más difícil

1. **Lema 3 de Leen (déficit entero).** Para un segmento con atajo de n a 1
   con H pasos y K entradas impares, si `3^K(n+1) − 2^H ≥ 0` entonces vale
   `2^r` con `0 ≤ r ≤ K`. Se prueba por inducción en H.
2. **Proposición 4 (tope local de seis).** Dos segmentos de n y n+1 a 1 con
   la misma longitud ordinaria y productos de corrección como mucho 6 tienen
   los mismos K y H. Usa `6^d = (n+1)P1/(nP0)`, el Lema 3, la valuación
   `v3(2^q+1) = 1 + v3(q)` y una sombra racional de paridades.
3. **Teorema 2 condicionado:** la pregunta de Gao bajo la hipótesis
   `∀ n, P(n) < 6`. Con 1 y 2 sale directamente y ya mejora
   `gao_de_residuo`, que pide `< 4`.
4. **Teorema 1:** `P(n) < (10/9)e^{5/3}` para todo n con altura finita. Es la
   parte analítica, §§3–5 de Leen: un reloj de tamaño, intervalos de imagen
   disjuntos y promedios sobre palabras binarias. Es el trabajo grande.

Los puntos 1 a 3 ya dan un resultado publicable: «la pregunta de Gao se
reduce formalmente a la cota de Leen». Con el 4, la respuesta queda
verificada entera.

## Condiciones

- Primero Zenodo, después OEIS si corresponde y al final el push (regla del
  09-12).
- La nota acredita la prueba a Leen. Nuestra aportación es la verificación
  y la reducción formal del 30-09 (commit `f4ebd56`).
- Sin `sorry`, `axiom` ni `native_decide`, y con el registro de axiomas,
  como en los demás módulos.
