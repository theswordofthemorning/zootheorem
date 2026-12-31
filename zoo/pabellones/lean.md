<!-- Página generada por zoo/generar.py. No la edites a mano. -->

# 🔬 El gabinete de Lean

[English](../en/pavilions/lean.md)

*The Lean cabinet. 24 results, exactly as the machine read them, with their translation alongside.*

**24 resultados, tal como los leyó la máquina, con su traducción al lado.**

Lean es un programa que revisa demostraciones paso a paso. Si falta un paso, no compila. Estos son los enunciados literales del laboratorio, copiados de sus archivos.

Lean garantiza que la conclusión se sigue de lo que está escrito. No garantiza que lo escrito diga lo que uno cree: eso hay que leerlo. Por eso cada enunciado lleva su traducción y lo que deja fuera.

Dos señales para leerlos. Una flecha doble, `↔`, es una equivalencia: las dos partes son la misma pregunta, y no dice cuál es la respuesta. Un nombre entre paréntesis antes de los dos puntos, como `(h : …)`, es una condición.

## El atajo de las Leonas

Si v es impar, v y 3v + 1 caen en el mismo número con un solo paso de T. Aquí v se escribe 2u + 1.

```lean
theorem vortice_fusion (u : Int) : T (3 * (2 * u + 1) + 1) = T (2 * u + 1)
```

> **Qué no dice.** Dice que se juntan. No dice a dónde van.

Archivo: [`cadenakc.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cadenakc.lean) · compila solo · [🦁 Leonas](../fichas/leonas.md)

## La familia de las Conejas

Para cada m, los dos números anteriores a 2^(2m+2) llegan al mismo sitio en 2m + 4 pasos, y el teorema dice a cuál. Con m = 1 son el 14 y el 15, que llegan al 20 en 6 pasos.

```lean
theorem conejas (m : Nat) :
    ∃ t : Int, pot3 (2 * m + 1) = 4 * t + 3 ∧
      CaminoN (2 * m + 4) (pot2 (2 * m + 2) - 2) (3 * t + 2) ∧
      CaminoN (2 * m + 4) (pot2 (2 * m + 2) - 1) (3 * t + 2)
```

> **Qué no dice.** Nada de las demás parejas. Sólo habla de esa familia.

Archivo: [`conejas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/conejas.lean) · compila solo · [🐇 Conejas](../fichas/conejas.md)

## El 3 no vuelve

Si un número no es múltiplo de 3, nada de lo que venga después en su camino lo será.

```lean
theorem komodo (n l : Nat) (h : l % 3 ≠ 0) : (Titer n l) % 3 ≠ 0
```

> **Qué no dice.** No prohíbe empezar en un múltiplo de 3. Prohíbe llegar a uno.

Archivo: [`teoremadekomodo3.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremadekomodo3.lean) · compila solo · [🦎 Komodo 3](../fichas/komodo.md)

## Lejos del suelo no hay treses

Una cadena que empieza en el suelo y sube nunca tiene un desnivel múltiplo de 3.

```lean
theorem cabras (c0 : Int) {s : Estado} (h : Camino ⟨0, c0⟩ s)
    (hk : 1 ≤ s.k) : s.c % 3 ≠ 0
```

> **Qué no dice.** Habla del desnivel c de la cadena, no de los números que caminan.

Archivo: [`cabras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cabras.lean) · compila solo · [🐐 Cabras](../fichas/cabras.md)

## Subir dos pisos

Que 4t + 1 y 4t + 2 estén juntos tras k + 2 pasos, con los mismos impares, es lo mismo que tener juntos a 3t + 1 y 3t + 2 tras k.

```lean
theorem fusion_desplaza (k t : Nat) :
    (Titer (k + 2) (4 * t + 1) = Titer (k + 2) (4 * t + 2) ∧
     S (k + 2) (4 * t + 1) = S (k + 2) (4 * t + 2))
    ↔ (Titer k (3 * t + 1) = Titer k (3 * t + 2) ∧
       S k (3 * t + 1) = S k (3 * t + 2))
```

> **Qué no dice.** Pasa la pregunta a otra pareja. No la responde.

Archivo: [`recursionvertical.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/recursionvertical.lean) · compila solo · [🐆 Panteras](../fichas/panteras.md)

## El espejo de los signos

Contar los restos que se juntan con su vecino da lo mismo con 3n + 1 que con 3n − 1, para cualquier número de pasos.

```lean
theorem espejo (k : Nat) : amenos k = amas k
```

> **Qué no dice.** Por eso esa cuenta no puede distinguir a Collatz de un mapa que sí tiene otros ciclos.

Archivo: [`espejoak.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/espejoak.lean) · compila solo · [🦅 Águilas](../fichas/aguilas.md)

## La probabilidad se agota

Para cualquier margen ε, a partir de cierto número de pasos la probabilidad de que dos vecinos sigan sin juntarse es como mucho ε.

```lean
theorem martas (ε : ℝ) (hε : 0<ε) : ∃ h0 : ℕ, ∀ h, h0≤h →
    1-probabilidad_fusion h (.vivo 0 1)≤ε
```

> **Qué no dice.** Es una probabilidad sobre restos. El paso a números de verdad es el teorema siguiente.

Archivo: [`Martas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Martas.lean) · [🐾 Martas](../fichas/martas.md)

## Casi todos los vecinos se juntan

`gao_encuentro n` significa que n y n + 1 coinciden en el mismo paso de C, en no más de log₂ n pasos. El teorema dice que la proporción de números que lo cumplen se acerca a 1 tanto como se quiera.

```lean
theorem gao (ε : ℝ) (hε : 0<ε) : ∃ N0 : ℕ, ∀ N, N0≤N →
    (1-ε)*(N:ℝ)≤(((Finset.range N).filter gao_encuentro).card:ℝ)
```

> **Qué no dice.** No dice «todos». Quedan excepciones, y no dice cuáles.

Archivo: [`Tejonas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Tejonas.lean) · [🦡 Tejonas](../fichas/tejonas.md) · [🐾 Martas](../fichas/martas.md)

## Gao, tal como lo escribió

Las dos cantidades que Gao definió en 1993 tienden a 1. Las definiciones están en `Hienas.lean`, copiadas de su artículo.

```lean
theorem conjetura_gao_literal : Hienas.FormaGao ∧ Hienas.FormaGaoD
```

> **Qué no dice.** El enunciado es corto porque las definiciones están fuera. Hay que leerlas.

Archivo: [`GaoLiteral.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/GaoLiteral.lean) · [🐺 Hienas](../fichas/hienas.md)

## Filas tan largas como quieras

Para cada largo L y cada N hay un n ≥ N tal que n, n + 1, …, n + L llegan a 1 en exactamente h pasos y con d divisiones, los mismos h y d para todos.

```lean
theorem alpacas (L N : ℕ) : ∃ n h d : ℕ, N≤n ∧ ∀ i, i≤L →
    collatz^[h] (n+i)=1 ∧ (∀ k, k<h → collatz^[k] (n+i)≠1) ∧ pares (n+i) h=d
```

> **Qué no dice.** Asegura que las filas existen. No dice dónde está la primera.

Archivo: [`Alpacas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/Alpacas.lean) · [🦙 Alpacas](../fichas/alpacas.md)

## Las dos preguntas de Wu

La fila más larga por debajo de M crece sin límite. Y que casi todos los números estén en alguna fila equivale a que casi todos lleguen a 1.

```lean
theorem conjetura_wu_dos : Tendsto L atTop atTop

theorem conjetura_wu_uno :
    Tendsto d atTop (𝓝 1) ↔ Tendsto proporcionLlegan atTop (𝓝 1)
```

> **Qué no dice.** La segunda es una equivalencia. Ninguno de sus dos lados está demostrado.

Archivo: [`WuEnunciado.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/gao20260920/formal/WuEnunciado.lean) · [🦅 Cóndoras](../fichas/condoras.md)

## Casi todos bajan mucho

Para todo exponente θ mayor que log 3 / log 4, casi todo n pasa por un número menor que n^θ en no más de log₂ n pasos de T.

```lean
theorem korec_real {θ : ℝ} (hθ : Real.log 3 / Real.log 4 < θ) {ε : ℝ} (hε : 0 < ε) :
    ∃ N₀ : ℕ, ∀ N, N₀ ≤ N →
      (((Finset.range N).filter fun n =>
        ¬ ∃ k, k ≤ Nat.log 2 n ∧ ((T^[k] n : ℕ) : ℝ) < (n : ℝ) ^ θ).card : ℝ) ≤ ε * N
```

> **Qué no dice.** El teorema es de Korec, de 1994. Del laboratorio es la formalización.

Archivo: [`CasaKorec.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/casa20261004/CasaKorec.lean) · [🐭 Chinchillas](../fichas/chinchillas.md)

## Quien no repite se aleja

Si el camino de n nunca repite un valor, la suma de los inversos de todos sus valores converge.

```lean
theorem reciprocos_sumables {n : ℕ} (hn : 0 < n)
    (hi : Function.Injective (fun j => T^[j] n)) :
    Summable (fun j => (1 : ℝ) / (T^[j] n : ℝ))
```

> **Qué no dice.** No dice que exista un número así. García y Tal tenían en 1999 un antecedente de esta idea.

Archivo: [`PerdicesColisiones.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/perdices20261007/PerdicesColisiones.lean) · [🐦 Perdices](../fichas/perdices.md) · [🦌 Corzas](../fichas/corzas.md)

## El pronóstico, con su condición a la vista

Si el primer cruce de n llega en el paso k y hasta ahí hay como mucho 24 rachas, entonces n baja por primera vez justo en ese paso.

```lean
theorem cst_veinticuatro_lmn (hL : LMNDebil) {n k : ℕ} (hn : 2 ≤ n)
    (hk : PrimerCruce n k) (hr : rachas n k ≤ 24) :
    (∀ j, j < k → n ≤ T^[j] n) ∧ T^[k] n < n
```

> **Qué no dice.** `LMNDebil` es una hipótesis: una cota sobre logaritmos publicada por otros autores. Lean comprueba lo que se deduce de ella, no la cota.

Archivo: [`OcelotasVeinticuatro.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/cst20260930/OcelotasVeinticuatro.lean) · [🐆 Ocelotas](../fichas/ocelotas.md)

## Bastaría un residuo menor que 4

Si todos los residuos fueran menores que 4, dos vecinos con la misma altura tendrían también las mismas divisiones.

```lean
theorem gao_de_residuo (hR : ∀ m h, altura m h → residuo m h < 4) : PreguntaGao
```

> **Qué no dice.** `hR` es la condición. Leen demostró después, en trabajos aparte, una cota que la cumple.

Archivo: [`Pandas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/pandas20260930/Pandas.lean) · [🐼 Pandas](../fichas/pandas.md)

## La ley de Omar

`LeyDeOmar` dice que cada número mayor que 1 es igual, en el sentido de los caminos que se tocan, a otro más pequeño. El teorema dice que eso es exactamente Collatz.

```lean
theorem ley_iff_collatz : LeyDeOmar ↔ Collatz
```

> **Qué no dice.** Es una equivalencia. Demuestra que las dos preguntas son la misma y deja las dos abiertas.

Archivo: [`IgualdadIdentitaria.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/IgualdadIdentitaria.lean) · compila solo · [🐭 Ratón](../fichas/raton.md)

## La tabla del Ratón

Sólo hay que mirar a los números cuyo resto módulo 589824 está en una lista de 6815. `MF` es 589824.

```lean
theorem cuantas_abiertas : listaAbiertas.length = 6815

theorem collatz_iff_ley_en_abiertas :
    Collatz ↔ ∀ N, 2 ≤ N → N % MF ∈ listaAbiertas →
      ∃ m, 1 ≤ m ∧ m < N ∧ Identicos N m
```

> **Qué no dice.** Estar en la lista quiere decir que la tabla no tiene regla para esa familia.

Archivo: [`Contraofensiva.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/Contraofensiva.lean) · compila solo · [🐭 Ratón](../fichas/raton.md)

## De 6815 a 6800

La misma reducción con quince familias menos. `pendientes` es la lista de los 6800 padres.

```lean
theorem cuenta : pendientes.length=6800

theorem reduccion :
    Collatz ↔ ∀ n, 2≤n → n%MF ∈ pendientes → ∃ m, 1≤m ∧ m<n ∧ Identicos n m
```

> **Qué no dice.** Cada familia de la lista sigue teniendo infinitos miembros.

Archivo: [`QuinceMenos.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/QuinceMenos.lean) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## Dos clases bastan

Todos los números llegan a 1 si y sólo si cada número de las clases 3 y 7 módulo 12 comparte algún punto del camino con otro más pequeño.

```lean
theorem criterio_dos_restos :
    (∀ m, 0 < m → Llega m) ↔
    (∀ m, (m % 12 = 3 ∨ m % 12 = 7) → TieneVisita m)
```

> **Qué no dice.** Son dos clases, y cada una es infinita.

Archivo: [`VicunasCoberturaUniversal.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/revision20261210/VicunasCoberturaUniversal.lean) · [🦙 Vicuñas](../fichas/vicunas.md)

## Cada uno con su triple

`Triple` dice que el camino de cada número se encuentra con el de su triple. Eso equivale a que todos lleguen a 1.

```lean
theorem escala : CotaRama.Ley ↔ Triple
```

> **Qué no dice.** Encontrar al 27 y al 81 no basta. Hacen falta todos.

Archivo: [`EscalaTres.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/EscalaTres.lean) · [🧜 Tritonas](../fichas/tritonas.md)

## Ningún plazo sirve para una familia entera

En cada uno de los 6800 padres, y para cualquier plazo L, hay miembros tan grandes como se quiera que sí tienen un compañero menor y que ninguna regla directa de L pasos o menos detecta.

```lean
theorem sinPlazo {r : Nat} (a : r%589824 ∈ QuinceMenos.pendientes) (L K : Nat) :
    ∃ n, K<n ∧ Pendiente n ∧ n%589824=r%589824 ∧
      (∃ m, 0<m ∧ m<n ∧ Identicos n m) ∧ ∀ h≤L, ¬Directa n h
```

> **Qué no dice.** Habla de un tipo de regla, `Directa`. Esos números están resueltos: lo que falla es el plazo.

Archivo: [`CierreFechas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/zorro20261213/CierreFechas.lean) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## Vaciar la criba

Collatz equivale a esto: para cualquier tope B hay una precisión K con la que la criba descarta, en todos los padres, a todos los parámetros menores que B.

```lean
theorem criterio : Collatz ↔ ∀ B, ∃ K, Vacia B K
```

> **Qué no dice.** K puede depender de B, y nadie sabe cómo crece.

Archivo: [`ColaCeros.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/fase4_20261218/lean/ColaCeros.lean) · [🦊 El Zorro de 3 Collatz](../fichas/zorro.md)

## El número 45

Los enlaces de hasta D pasos por lado recuperan toda la igualdad entre viajeros justo cuando D es 45 o más. Con D = 45, que haya un solo grupo equivale a Collatz.

```lean
theorem umbral : completa D ↔ 45≤D

theorem collatz : unica 45 ↔ Collatz
```

> **Qué no dice.** Cada enlace es corto. El teorema no dice cuántos hay que encadenar.

Archivo: [`CodexBUmbralExacto.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/codexB/CodexBFase5/cruces/CodexBUmbralExacto.lean) · [🐭 Ratón](../fichas/raton.md) · [🪶 Avocetas](../fichas/avocetas.md)

## El mismo entero

`E` es cualquier procedimiento que cumpla tres condiciones sencillas, las de `Admisible`. El primer número que `E` no consigue resolver es el primero que no llega a 1.

```lean
theorem mismo_entero (a : Admisible E) (m : Nat) :
    Primero (Acepta E) m ↔ Primero Llega m
```

> **Qué no dice.** Vale tanto si ese número existe como si no. El teorema no lo decide.

Archivo: [`ElMismoEntero.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/papers/navidad_20261225/ElMismoEntero.lean) · [🐭 Ratón](../fichas/raton.md) · [🪶 Avocetas](../fichas/avocetas.md)

## Compílalos tú

Hay 17 archivos que no necesitan ninguna biblioteca. Con Lean instalado y un clon del laboratorio se compilan en menos de un minuto:

```text
git clone https://github.com/theswordofthemorning/conjeturadecollazpython
python3 zoo/compila.py --laboratorio conjeturadecollazpython
```

El 31 de diciembre de 2026 se compilaron los 17 con Lean 4.32.2, sin errores y sin ningún `sorry`, que es como Lean llama a un hueco. Los demás teoremas de esta página necesitan Mathlib u otros archivos del laboratorio. Esos no se han vuelto a compilar para el zoo.

- [`aterrizajen2.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/aterrizajen2.lean)
- [`cabras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cabras.lean)
- [`cadenakc.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/cadenakc.lean)
- [`conejas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/conejas.lean)
- [`contracciondegatas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/contracciondegatas.lean)
- [`espejoak.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/espejoak.lean)
- [`lecturaracha.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/lecturaracha.lean)
- [`lemasdeperras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/lemasdeperras.lean)
- [`recursionvertical.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/recursionvertical.lean)
- [`teoremadekomodo3.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/teoremadekomodo3.lean)
- [`tortolas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/tortolas.lean)
- [`unionpalabras.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/unionpalabras.lean)
- [`urracas.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/urracas.lean)
- [`zoologico.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/zoologico.lean)
- [`invariantes.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/frente20260910/invariantes.lean)
- [`IgualdadIdentitaria.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/IgualdadIdentitaria.lean)
- [`Contraofensiva.lean`](https://github.com/theswordofthemorning/conjeturadecollazpython/blob/1cdde78/depuracion/raton20261212/Contraofensiva.lean)

## La biblioteca entera

En la versión que enlaza el zoo, el laboratorio guarda 7358 archivos Lean. Ahí hay de todo: resultados, copias, ensayos y borradores. Lo que cuenta como resultado es lo que enumeran los papers y sus guías.

---

← [🛤️ Las cinco fases](fases.md) · [Índice](../README.md#los-pabellones) · [🤝 Los visitantes ilustres](visitantes.md) →
