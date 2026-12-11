# Citas externas y estado OEIS — 09-12-2026

Registro de quién cita los preprints del 27-09-2026 y del estado OEIS
observado el 09-12. Una cita es una atribución de otro autor: no es un
dictamen independiente de prioridad ni una auditoría de la prueba. Se cotejaron versiones de preprint. No consta en estos registros un dictamen editorial sobre la prueba.

## Nuestros preprints citados (Zenodo, 27-09-2026)

| Preprint | DOI de versión | DOI general |
|---|---|---|
| Gao: *Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao* | 10.5281/zenodo.23003524 | 10.5281/zenodo.23003523 |
| Garner: *Arbitrarily long runs of consecutive integers with the same Collatz height* | 10.5281/zenodo.23003526 | 10.5281/zenodo.23003525 |
| Wu: *On two conjectures of Wu on consecutive integers of the same height in the Collatz problem* | 10.5281/zenodo.23003528 | 10.5281/zenodo.23003527 |
| Archivo Lean 4 de Gao, Garner y Wu | 10.5281/zenodo.23003500 | — |

## Índices de citas (consultados el 09-12)

- **DataCite:** 26 citas a Gao, 6 a Garner y 4 a Wu. Incluyen las citas
  cruzadas entre nuestros tres preprints y cuentan por separado las versiones
  de Zenodo.
- **OpenAlex:** 12, 2 y 2.
- **Semantic Scholar:** no indexa estos DOI.
- **Google Scholar:** no consultado.

Ninguno de estos índices ve hexagonmath, y DataCite tampoco ve arXiv.

## Trabajos citantes: 13 de 5 autores o equipos

El 13 se añadió el 10-12: es Leen 23427780, que no estaba en el registro del 09-12.

Las doce citas se comprobaron en los textos. En los siete registros de Leen se cotejó también la bibliografía del PDF de la versión indicada.

| Autor | Trabajo | Fecha | Identificador | Qué atribuye o usa | Comprobado |
|---|---|---|---|---|---|
| D. Leen | *Exact rates in Collatz synchronization* | 09-10 | zenodo.23268751 | Primera prueba pública de la densidad uno cualitativa (Teoremas A y B). Identifica su tiempo de absorción con el Corolario C, cita A398792 y dice responder la Observación 3.7 y §7(1): 1−a(t)/2^t ∼ κ/√t | Leído |
| D. Leen | *Gao's dyadic density-one coalescence conjecture* | 09-10 | zenodo.23268762 | El resumen presenta la prueba como independiente y atribuye la primera prueba pública a Said Duran. La introducción identifica la formalización Lean 4. | Leído |
| D. Leen | *Quantitative synchronization of Collatz trajectories* | 09-10 | zenodo.23268755 | El resumen y la introducción atribuyen a Said Duran la primera prueba pública cualitativa. Extiende la estimación a desplazamientos. | Leído |
| D. Leen | *Joint laws and local synchronization for Collatz minima and arrival times* | 09-10 | zenodo.23268759 | Al presentar las hipótesis sobre coalescencia atribuye a Said Duran la primera prueba pública. | Leído |
| D. Leen | *The stochastic 3x+1 model is a theorem* | 09-10 (v2 25-10) | zenodo.23268765 | El cuadro de dependencias del apéndice identifica el Corolario C. Indica también qué demostraciones alternativas usa en otras partes. | Leído |
| D. Leen | *Brownian motion in Collatz orbits* | 09-10 | zenodo.23269488 | Atribuye a Said Duran la primera prueba pública y compara la absorción con el Corolario C. | Leído |
| D. Leen | *Extremal stopping-time coefficients for the Collatz map* | 09-10 | zenodo.23268829 | Identifica la coalescencia como insumo I2 y acredita a Said Duran la primera prueba pública. | Leído |
| D. Leen | *A question of Gao on neighboring Collatz trajectories* | 17-10 (fechado 16-10) | zenodo.23427780 | Cita nuestro preprint de Gao v1, §7(3), donde la pregunta de igual altura quedaba abierta, y la responde que sí con una cota de residuo menor que 6. No cita Pandas. | Leído el 10-12 |
| A. Petojević y S. Tamura | *Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps* | 29-11 | arXiv:2611.39424 | La introducción atribuye la coalescencia con densidad uno. La §11 usa el Corolario C, lo extiende a traslaciones fijas y lo generaliza a T_{ℓ,m} | Leído |
| Z. S. Ladin (Univ. de Delaware) | *Synchronization constants of Collatz-type maps* | 06-12 | zenodo.24901908 | Gao probado por Said Duran, con Lean, y de forma independiente por Leen | Leído |
| Z. S. Ladin | *Exact synchronization rates for Collatz-type maps with prime-power modulus* | 07-12 | zenodo.24910598 | Gao probado por Said Duran y Leen | Leído |
| M. Cerdá Bennassar | *Conexión entre los triángulos T(a) y los segmentos de Collatz II* | 07-12 | zenodo.24944215 | Cita Gao y Garner. Su densidad uno queda condicionada a nuestro teorema, explícitamente no auditado | Leído |
| K. Frinkle y B. Nikzad | *On Dyadic Anchor Streaks, λ-Class Records, and Signature Breaks* | 08-12 (borrador) | hexagon:2612.00891v1 (**no es arXiv**) | Cita Gao, Garner y Wu. Usa g_t → 1 sin suponer terminación | Leído |

No nos cita D. Leen, *A Gaussian law for Collatz total stopping times*: es el
teorema gaussiano que usan los borradores de carga. Tampoco nos cita
*The mean relative maximum of Collatz trajectories* (23429555, 17-10).
Leen tiene 14 registros de Collatz en Zenodo, según una búsqueda del 10-12.

## Uso de nuestro código y de nuestras fichas

- **lefttosolve2/open-math-agents (GitHub):**
  - Tiene fusionadas `proofs/oeis-a400985.lean` y
    `proofs/oeis-a078441.lean`, que portan el Lean de Garner (23003526 y
    23003500) con nuestro copyright.
  - Las revisiones #111112 (cerrada) y #182929 (abierta) marcan esos
    problemas como ya resueltos por nosotros.
  - Las revisiones #173566, #200472 y #223484 citan zootheorem sobre
    A398795, A398793 y A398792.
  - Los PRs abiertos #230532, #233062 y #234510 (09-12) se apoyan en las
    pruebas Lean de Gao y Garner.
- **arthurcolle/math.distributed.systems, issue #7 (26-11):**
  - Vuelve a probar Gao en Lean, nos reconoce como primeros y enlaza
    `gao-palomar`.
  - Presenta como nueva una tasa 1/√k sin citar a Leen (09-10).
  - Dice haber revisado el preprint v1, nuestras notas y "dos repositorios
    públicos" al 23-11.
  - Menciona una versión en revisión en Qeios.
- **Tráfico de GitHub del 25-11 al 08-12** (solo se conservan 14 días):

  | Repo | Visitas (únicas) | Clones (únicos) |
  |---|---|---|
  | conjeturadecollazpython | 2 (2) | 41 (26) |
  | gao-palomar | 1 (1) | 38 (22) |
  | zootheorem | 2 (2) | 20 (12) |

  El patrón apunta a clonado automático, y parte de los clones pueden ser
  propios. Nadie enlaza públicamente al laboratorio: no aparece en búsquedas
  de código e issues de GitHub ni en OEIS.

## Estado OEIS observado el 09-12

**My Drafts (0):** no hay ediciones ni propuestas activas, así que los tres
slots están libres.

Secuencias nuevas, todas con `%A _Omar Said_`:

| Ficha | Autoría | Contenido | Añadidos ajenos |
|---|---|---|---|
| A400486 | 27-09; #12 | m < 2^n−1 con coalescencia de m y m+1 en a lo sumo n pasos (forma de Gao) | a(29)–a(30) de Irvine; a(31)–a(32) de Yunjae Lee |
| A400487 | 27-09; #13 | k < 2^n con el mismo número de pasos que un vecino | a(27)–a(29) de Irvine; a(30)–a(32) de Yunjae Lee |
| A400983 | 11-10; #7 | Tiempo de encuentro de los pares de A078417; es la [propuesta del 24-09](PROPUESTA_ENCUENTRO_20260924.md) | Comentario nuevo: a(n) nunca vale 4 |
| A400985 | 11-10; #9 | Racha más larga de igual altura por debajo de 2^n | a(32) de Yunjae Lee |

- **A400983:** sus 87 términos visibles coinciden con
  `seqs/bfile_meeting_equal_height_3x1.txt` (10 000 términos; ninguno vale
  4). La ficha **no tiene b-file adjunto**.
- **A398792:** sigue en la revisión #11 (23-08). Las
  [correcciones](CORRECCIONES_PUBLICADAS_20260917.md) siguen sin enviarse.
  A398793–A398795 no se revisaron hoy.
