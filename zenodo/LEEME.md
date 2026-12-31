# Depósitos en Zenodo desde zootheorem

09-12-2026. El usuario pidió traer aquí lo necesario y subir a Zenodo los
papers del trabajo anterior al 09-12, uno por uno y con cautela. Lo que Codex
hizo el 09-12 queda fuera hasta que se cierre. La cartera completa está en
`archivo/escritorio/notas/Cartera_de_papers_Collatz.md`, una copia local que
no se sube (se movió desde el escritorio el 13-12).

## Procedimiento por paper

1. Se copia aquí lo necesario. El laboratorio solo se lee (`git archive`,
   `git show`).
2. Se comprueba: el PDF frente a la fuente, los nombres Lean citados, que no
   haya `sorry`, correos ni secretos en el código, y las huellas MD5 y
   SHA-256.
3. Se crea un **borrador** en Zenodo desde la sesión del usuario en Chrome y
   se cotejan los MD5 subidos.
4. **La publicación la autoriza el usuario en el chat.** Publicar es
   irreversible: el DOI queda para siempre.
5. Se anota aquí el DOI. Si corresponde, sigue OEIS, y solo después el push.

Cómo se hizo con Ocelotas, para repetirlo:

- **Borrador:** `POST /api/records` desde una pestaña de zenodo.org con la
  sesión del usuario. El cuerpo es `metadatos.json` y la cabecera
  `X-CSRFToken` sale de la cookie `csrftoken`.
- **Ficheros:** se suben por el campo de subida de la página del borrador
  (`/uploads/<id>`). La herramienta del navegador solo admite menos de 10 MB
  por llamada; por eso el código va en partes.
- **Cotejo:** `GET /api/records/<id>/draft/files` da el tamaño y el MD5 de
  cada fichero.
  Desde el 22-12 conviene subir un fichero por llamada: en una subida
  doble el segundo quedó en 0 %. Hay que esperar a que la API lo marque
  `completed`, lo que tardó hasta un minuto.
- **DOI y publicación:** `POST /api/records/<id>/draft/pids/doi`, y después
  `POST /api/records/<id>/draft/actions/publish`.
  El 22-12 la publicación superó los 45 s de la herramienta del navegador.
  Antes de repetirla hay que leer `GET /api/records/<id>`: ambos registros ya
  estaban publicados. La cookie `csrftoken` cambia tras un `POST`, así que
  se lee de nuevo antes de cada llamada.
- **Versión nueva de un registro** (archivo Lean 2.0.0):
  - `POST /api/records/<id publicado>/versions` crea el borrador, sin
    ficheros.
  - El `PUT /api/records/<id>/draft` debe llevar `pids`; si no, se pierde el
    DOI reservado.
- **Editar los metadatos de un registro publicado** (10-12, descripción de
  25028395):
  - `POST /api/records/<id>/draft` abre el borrador de edición.
  - `GET` del borrador con `Accept: application/vnd.inveniordm.v1+json`;
    sin esa cabecera vuelve el formato antiguo, que no trae `pids`.
  - `PUT` con `access`, `files: {enabled: true}`, `metadata`, `pids` y
    `custom_fields`. En `metadata.rights` hay que enviar solo `{id}`: si se
    reenvía el título que devuelve el `GET`, Zenodo da un error de validación.
  - `POST /api/records/<id>/draft/actions/publish` publica. El DOI no cambia.

Los archivos comprimidos no van a Git (`.gitignore`). Los scripts de cada
carpeta los rehacen desde el commit del laboratorio.

## Estado

| # | Paper | Carpeta | Estado |
|---|---|---|---|
| 1 | Ocelotas (IV): CST con pocas rachas | `ocelotas/` | **Publicado** el 09-12: [10.5281/zenodo.25028197](https://doi.org/10.5281/zenodo.25028197) |
| 2 | Criterio de equilibrio para la pregunta de Gao (Pandas, rehecho) | `pandas/` | **Publicado** el 10-12: [10.5281/zenodo.25058809](https://doi.org/10.5281/zenodo.25058809) |
| 3 | Mapas (qx+r)/2 | `mapas/` | **Publicado** el 10-12: [10.5281/zenodo.25061681](https://doi.org/10.5281/zenodo.25061681) |
| 4 | Fusión balanceada: el primer zoológico | — | Por redactar |
| 5 | Órbitas inyectivas (Perdices y Casa) | `orbitas/` | **Publicado** el 10-12: [10.5281/zenodo.25071970](https://doi.org/10.5281/zenodo.25071970) |
| 6 | Archivo Lean 2.0.0 | `lean-2.0.0/` | **Publicado** el 09-12: [10.5281/zenodo.25028395](https://doi.org/10.5281/zenodo.25028395) |
| 7 | Auditoría de matemática con IA | — | Por redactar |
| 8 | Obstrucciones | — | Por redactar |
| 9 | Tres vecinos menores antes del primer descenso (Codex) | `codex_20261210/vecinos/` | **Publicado** el 11-12 UTC: [10.5281/zenodo.25075274](https://doi.org/10.5281/zenodo.25075274) |
| 10 | Cota afín para visitantes desde 3 mod 24 (Codex) | `codex_20261210/coste/` | **Publicado** el 11-12 UTC: [10.5281/zenodo.25075358](https://doi.org/10.5281/zenodo.25075358) |
| 11 | Imágenes etiquetadas en el bloque diádico inicial (Codex) | `codex_20261210/oeis/` | **Publicado** el 11-12 UTC: [10.5281/zenodo.25075500](https://doi.org/10.5281/zenodo.25075500) |
| 12 | Máxima imagen etiquetada de un intervalo trasladado (Codex) | `codex_20261210/oeis/` | **Publicado** el 11-12 UTC: [10.5281/zenodo.25075511](https://doi.org/10.5281/zenodo.25075511) |
| 13 | Fusión con menores: certificado Lean y obstrucción (fase 2 del Ratón) | `raton/` | **Publicado** el 13-12 en Chile, [10.5281/zenodo.25173189](https://doi.org/10.5281/zenodo.25173189) |
| 14 | Gatas y Ratón, plazos y tamaño de la primera visitante | [gatas_raton/](gatas_raton/) | **Publicado** el 15-12, [10.5281/zenodo.25220569](https://doi.org/10.5281/zenodo.25220569) |
| 15 | Dos rotaciones y la primera conexión a un menor (Fase 3 del Zorro, Codex) | [zorro/](zorro/) | **Publicado** el 17-12 a las 14:33 UTC, [10.5281/zenodo.25330581](https://doi.org/10.5281/zenodo.25330581). El 17-12 bajamos las dos descargas públicas y su MD5 coincide con el de Zenodo y con las copias del laboratorio. Cita el `MixedDescent.lean` de Principia. Desde el 17-12 está en ORCID como preprint público, añadido por DOI; el perfil público tiene ahora 15 trabajos. |
| 16 | Plazos óptimos para preimágenes | [plazos](cosecha_20261221/plazos/) | Publicado el 21-12, [10.5281/zenodo.25499827](https://doi.org/10.5281/zenodo.25499827) |
| 17 | Primer encuentro con la órbita de un entero menor | [encuentros](cosecha_20261221/encuentros/) | Publicado el 21-12, [10.5281/zenodo.25501036](https://doi.org/10.5281/zenodo.25501036) |
| 18 | Ganancia máxima en el árbol inverso | [ganancia](cosecha_20261221/ganancia/) | Publicado el 21-12, [10.5281/zenodo.25500472](https://doi.org/10.5281/zenodo.25500472) |
| 19 | Bloques sincronizados en escalas diádicas | [bloques](cosecha_20261221/bloques/) | Publicado el 21-12, [10.5281/zenodo.25501296](https://doi.org/10.5281/zenodo.25501296) |
| 20 | Residuos relativos de los relojes | [relojes](cosecha_20261221/relojes/) | Publicado el 21-12, [10.5281/zenodo.25501594](https://doi.org/10.5281/zenodo.25501594) |
| 21 | Muros de la Fase 5, cada uno con testigo (Codex B) | [muros](fase5_20261222/muros/) | Publicado el 22-12, [10.5281/zenodo.25530793](https://doi.org/10.5281/zenodo.25530793) |
| 22 | Tres pisos de la igualdad identitaria: números, V y mapa (Codex B) | [pisos](fase5_20261222/pisos/) | Publicado el 22-12, [10.5281/zenodo.25530845](https://doi.org/10.5281/zenodo.25530845) |
| 23 | Dicotomía exacta de los tiempos de encuentro módulo 589824 (Fase 4, Codex B) | [fase4](fase4_20261221/) | Publicado el 21-12, [10.5281/zenodo.25471307](https://doi.org/10.5281/zenodo.25471307) |
| 24 | *The Same Integer*, edición de Navidad (Codex B) | [navidad](navidad_20261225/) | Publicado el 25-12 UTC, [10.5281/zenodo.25618137](https://doi.org/10.5281/zenodo.25618137) |

El [registro del 21 de diciembre](cosecha_20261221/LEEME.md) reúne los cinco PDF,
las fuentes de los suplementos y el cotejo de las descargas públicas.
El [registro del 22 de diciembre](fase5_20261222/LEEME.md) reúne los dos papers
de la Fase 5, su suplemento compartido y el chequeo de dependencias Lean.

### Pendiente (10-12, noche)

1. **Lean:** Órbitas, Pandas y Ocelotas están recompilados y auditados
   desde el 10-12. Opcionalmente quedan los papers I–III del archivo 2.0.0.
   Detalle en [verificacion_lean/](verificacion_lean/LEEME.md).
2. **OEIS:** la cola es común con Codex; ver
   [../drafts/COLA_OEIS.md](../drafts/COLA_OEIS.md). Cada envío necesita
   autorización del usuario, con un máximo de tres borradores a la vez:
   - correcciones de A398795, con [análisis](../drafts/CORRECCIONES_OEIS_20261210.md);
   - b-files de A398792, A398794 y A398795;
   - la secuencia nueva del primer encuentro de A078417, **enviada el 17-12
     como A403798** y rechazada el 20-12: OEIS pide ahora una referencia
     con revisión por pares.
   - Todo está en [`drafts/oeis_20261210/`](../drafts/oeis_20261210/).
3. **Versiones 2 posibles:**
   - Órbitas, con Pandas–fuga cuando Codex lo commitee;
   - Ocelotas, con Simons y las extensiones a 46 y 83 rachas.
4. **Papers por redactar:** 4, 7 y 8 de la tabla.
5. **Git:** `zenodo/` y los drafts del 09 y el 10-12 tienen commit y push
   desde el 10-12, con autorización del usuario.
   - `drafts/oeis_20261210/` tuvo commit local sin push hasta el envío a
     OEIS; se subió el 17-12, después de enviar A403798.
   - Los HTML de Codex y su párrafo en el plan quedan fuera, sin commit.
   - El borrador detenido de Pandas solo existe en local.

Lo de esta carpeta es trabajo de Claude en zootheorem, salvo
`codex_20261210/`, que trajo Claude: son los cuatro preprints que Codex
publicó el 11-12 y cuyas fuentes solo existían sin commit en el
laboratorio. También `zorro/`, el preprint de Codex de la Fase 3, que
Claude trajo el 17-12 desde el commit `91f5fc7` del laboratorio. El 10-12 por la noche el usuario detuvo a Codex ("Astra"):
desde entonces Claude es el único que trabaja, y zootheorem es el
repositorio de referencia.

## Ocelotas

- **Registro:** publicado el 09-12-2026 con autorización del usuario en el
  chat.
  - DOI [10.5281/zenodo.25028197](https://doi.org/10.5281/zenodo.25028197).
  - DOI de concepto 10.5281/zenodo.25028196, que siempre resuelve a la última
    versión.
  - Es público y tiene cuatro ficheros; los MD5 se cotejaron en Zenodo.
- **Pendiente:**
  - **Hecho el 10-12** con autorización del usuario: se avisó a Research in
    Number Theory (RNTB-D-26-00587) del preprint, con su DOI y licencias, y
    de la referencia a Simons que falta. Fue respuesta a la confirmación de
    envío. Springer Nature pide declarar los preprints mientras dura la
    evaluación y no los considera publicación previa.
  - La versión 2 (Simons, 46 y 83 rachas) se publica como nueva versión del
    mismo concepto.
- **PDF:** `said-duran-2026-ocelotas-cst-few-local-maxima.pdf`, idéntico byte
  a byte al enviado a Research in Number Theory el 12-10 (19 páginas).
  - MD5 `5c6b053329dad40d629fcb0434fe3023`
  - SHA-256 `d8e8dac9d7894d0b457b5cdf94b9d1a64eecd80fb96c0a57bf2dbb19d9c45c9a`
- **Código:** tres partes `said-duran-ocelotas-lean-ccedd6cfd3ff-partN-of-3.tar.xz`,
  cada una de menos de 10 MB (el límite de subida desde el navegador), que
  juntas restauran 1625 ficheros. Contienen `depuracion/cst20260930` en el
  commit `ccedd6cfd3ff` que cita el paper, los ficheros del proyecto Lean
  (4.32.2, Mathlib 905b95818eb3), el README en inglés y la licencia Apache
  2.0. Las rehace `armar_archivos.sh`.

  | Parte | Bytes | MD5 |
  |---|---|---|
  | 1 | 1 750 396 | `3a0bd16939f0ec0eeec396cac6e9115c` |
  | 2 | 4 437 908 | `877c6292b26ffc9b089e3d3b6332b110` |
  | 3 | 6 896 328 | `adf85ec706b5858ca5e02bfa8a7bbee8` |

- Conviene archivar este código en Zenodo aunque ya esté en GitHub: si algún
  día se reescribe el historial del laboratorio, el commit `ccedd6cfd3ff` que
  cita el paper desaparecería.
- **Comprobado:**
  - el PDF contiene el commit y las 42 rachas;
  - los teoremas citados existen;
  - no hay `sorry`;
  - en el código no hay correos ni secretos.
  - Al publicar no se recompiló el Lean. **Recompilado el 10-12**
    ([verificacion_lean/](verificacion_lean/LEEME.md)):
    - las 697 fuentes del cierre son idénticas a las de `25eb691`; 670 se
      reutilizaron de la compilación de ese día y 27 se compilaron;
    - todo dio rc=0, sin `sorry`;
    - los 9 teoremas citados y los 26 308 `#print axioms` internos solo
      muestran los tres axiomas estándar o un subconjunto;
    - los enunciados coinciden con el texto del paper.
- **Simons:** Rozier avisó después del envío de que J. L. Simons investigó lo
  mismo (survey del NAW de 2022). El PDF no lo cita. La descripción del
  registro lo dice, y la versión 2 lo integrará junto con las extensiones a
  46 y 83 rachas.
- **Metadatos:** `metadatos.json`. Licencias CC BY 4.0 (texto) y Apache 2.0
  (código).

## Archivo Lean 2.0.0

- **Registro:** publicado el 09-12-2026 con autorización del usuario en el
  chat, como versión nueva del registro Lean de septiembre.
  - DOI [10.5281/zenodo.25028395](https://doi.org/10.5281/zenodo.25028395).
  - El concepto 10.5281/zenodo.23003499 resuelve ahora a esta versión; la
    1.0.0 sigue en 23003500.
  - Es público y tiene cuatro ficheros; los MD5 se cotejaron en Zenodo.
- **Contenido:** 2965 ficheros. Es todo el Lean del laboratorio en el commit
  `25eb691` (23-11, último push), con las carpetas que lo contienen, más el
  README en inglés (`lean-2.0.0/README_archivo.md`) y la licencia y
  `checks/` de la 1.0.0. Lo de Codex del 09-12 no entra: no tiene commit.
  Lo rehace `lean-2.0.0/armar_archivos.sh`.
- **Excluido:** `depuracion/cst20260930/revision_rozier_20261016`, por la
  correspondencia con Rozier (su correo personal y el texto de la respuesta).
- **Comprobado:**
  - las cuatro partes juntas reproducen el commit byte a byte, salvo la
    carpeta excluida;
  - no hay correos, contraseñas ni claves;
  - en el código no hay `sorry`, `admit`, `axiom`, `native_decide`, `extern`
    ni `implemented_by`;
  - los registros de auditoría de cada resultado citado solo muestran
    `propext`, `Classical.choice` y `Quot.sound`, sin `sorryAx`.
  - Al publicar no se recompiló. El 10-12 se recompilaron desde cero 718
    módulos de este commit, todos sin errores ni `sorry`: los cierres de
    órbitas y de Pandas ([verificacion_lean/](verificacion_lean/LEEME.md)).
    El resto (papers I–III, `GaoCore`, `GaoFormal`) sigue pendiente.
- **Lo que no se reclama:** el README declara que 47 rachas
  (`OcelotasCuarentaYSiete.lean`) no es un resultado: el censo se canceló y
  el módulo no se auditó. Las demás carpetas se describen sin afirmar más que
  sus propias notas.
- **A tener en cuenta:** las notas incluidas mencionan el estado de los
  envíos (I en JAR, el rechazo de AFM del 28-09). Ya eran públicas en
  GitHub.
- **Partes:** la 1 lleva todo menos los módulos de nivel superior de
  Ocelotas, que se reparten entre la 2 y la 4.

  | Parte | Bytes | MD5 |
  |---|---|---|
  | 1 | 2 071 288 | `9c72515e27104bba41ee331c4f0fa6e6` |
  | 2 | 4 544 080 | `6939b70ba844e22c5ec59a5805e58ff2` |
  | 3 | 3 960 680 | `a5a350686a8931eb743e10941aa16dc1` |
  | 4 | 4 286 444 | `e9f65780a4471a2556d840526bbe1130` |

- **Metadatos:** `lean-2.0.0/metadatos.json`. Licencia Apache 2.0.

## Mapas (qx+r)/2: publicado el 10-12

Fuente: `mapas/mapas_qxr.tex`. Las tablas se llenan con `llenar_tablas.py`
desde `conteo_mapas_salida.txt`. Programa: `conteo_mapas.py`, que solo usa
la biblioteca estándar, tarda 2 minutos y ocupa 1 GB.

- **Cotejo:**
  - La obstrucción por primos (Paper 02, Teorema 2) es el caso ℓ = 2 de
    Petojević–Tamura, Prop. 13.37 (29-11). La publicamos antes: commit
    `0cbb7b6` del 09-08 y OEIS A398795 en agosto. Es de una línea, así que
    el paper la presenta como caso particular, con la fecha.
  - Para q = 3 todo está resuelto: L = 1 si r = ±3^a, y 0 si no
    (P–T Cor. 13.41, Leen 23268751 Teorema 7.3, nuestro artículo I).
  - P–T y Ladin (24901908, 24910598) suponen deriva negativa, que con
    ℓ = 2 obliga a q = 3. Los casos q ≥ 5 quedan fuera, aunque la rigidez
    de P–T (Teorema 13.46) vale sin deriva.
  - El espejo a_{q,−r} = a_{q,r} vale para todo q (es el Lema 13.39 de
    P–T con v = −1).
- **Nuevo, demostrado** (Teorema A, elemental):
  - Ecuación de fusión: q^s = r(C_x − C_y).
  - Cota de tiempo: |r|(2^{t−1} − 1) > q − 1.
  - Fusiones con un solo paso impar: existen si y solo si r | q y
    q/r = 2^a − 1; entonces son la clase 2^a mod 2^{a+1}, se funden en el
    tiempo a + 1 y dan L ≥ 2^{−a−1}. Esto explica la familia de Mersenne
    (q = 7, 15, 31) y los casos (q, q) y (9, 3).
- **Nuevo, conteo exacto** por encuentro a medio camino sobre la cadena de
  pares:
  - a_{5,1} y a_{7,1} hasta n = 40. OEIS publica 29 términos de cada
    una: hasta 22 son nuestros y del 23 al 29 los calculó Sean A. Irvine en
    agosto. Coinciden todos con nuestro cálculo, así que lo nuevo va de 30 a 40.
  - Para q = 3 reproduce el b-file de A398792 en sus 36 términos.
  - Tabla de q ≤ 33 en n = 36, y variantes de r en n = 30.
- **Medido, no demostrado:**
  - L_5 ≈ 0,008 y L_7 ≈ 0,1085, por extrapolación geométrica de los
    incrementos.
  - Conjetura: L_{q,1} < 1 para q ≥ 5. Con P–T 13.46 implicaría que
    ningún desplazamiento se funde casi seguro.
  - Con q = 25 y q = 29 no hay fusión hasta n = 36.
- **Publicado el 10-12** con la autorización del usuario en el chat
  («dale con el paper»):
  - DOI 10.5281/zenodo.25061681; DOI de concepto 10.5281/zenodo.25061680.
  - Acceso público y versión 1, con licencias CC BY 4.0 y Apache 2.0.
  - Cinco ficheros, con los MD5 cotejados en el registro público:

    | Fichero | MD5 |
    |---|---|
    | `said-duran-2026-qxr-balanced-merging.pdf` (141 340 B, 10 páginas) | `ca93ae5823a5d013093d67f1cb0b6095` |
    | `mapas_qxr.tex` | `cbbe1edde741aa54c75a206b91a0edd7` |
    | `conteo_mapas.py` | `12e67bd9c033add4a8f14848d222fbbb` |
    | `conteo_mapas_salida.txt` | `a10b886c82ca11a0a6379befbf686827` |
    | `llenar_tablas.py` | `1e8cddee33d89f0cc5d07aed3b251967` |

  - SHA-256 del PDF:
    `84b3c77627c1cd78e064f9b2e51d4fe9934e9dc2ee953782d0e6bbd0adfa6ec8`.
  - Metadatos en `mapas/metadatos.json`.
- **Pendiente:** ampliar los b-files de A398794 y A398795 hasta n = 40,
  citando el DOI, cuando OEIS cierre las propuestas abiertas.

## Órbitas inyectivas (Perdices y Casa): publicado el 10-12

El usuario lo pidió así: «directo a zenodo», con cuidado. Fuente:
`orbitas/orbitas_inyectivas.tex`, 11 páginas, compilado con tectonic.

- **Título:** *Injective Collatz orbits: an explicit collision count, a
  finite normalized limit, and a formally verified reduction to the
  coefficient stopping time*.
- **Base:** solo trabajo de octubre con commit, en `25eb691`:
  - `perdices20261007`: COLISIONES, COLA y MINIMOS, más
    `PerdicesTamano`.
  - `casa20261004`: CasaPlano, CasaTablero y CasaRetrato.
  - Todo está en el archivo Lean 2.0.0. Pandas–fuga (09-12, sin commit)
    queda fuera; puede ir en una versión 2.
- **Contenido:**
  - Teorema A: cuenta de imágenes `3·2^{99m}`.
  - Teorema B: suma de inversos ≤ 3·2^100, ξ finito con n+1 ≤ ξ, P_k → ∞,
    Σ I_j = 4(ξ−n)−1, la cola t_k y la cota desde un piso.
  - Teorema C:
    - reinicio con τ = ∞;
    - muro B ⇔ ninguna órbita inyectiva;
    - Collatz ⇔ B y ningún circuito;
    - Collatz ⇔ A y B.
  - Dos familias de prefijos con prueba escrita, sin Lean.
- **Prioridad:**
  - Garcia–Tal (1999) tiene el principio de colisiones; la suma de
    inversos se deduce de su (6) y no se reclama.
  - Se cita la pregunta 513539 de MathOverflow. No se pudo releer porque
    el sitio bloquea la descarga; título y número salen de la nota del
    laboratorio.
  - Para C(1)–(2) dice «no lo hemos encontrado» y no reclama prioridad.
  - Verger-Gaugry (arXiv:2611.14569, 09-11) usa S-unidades y primos; no
    hay solapamiento. Se leyó el PDF.
- **Comprobado:**
  - Cada nombre Lean citado existe en `25eb691`, con el enunciado que dice
    el paper.
  - Las auditorías `evidencia_{tamano,colisiones,cola,minimos,casa}.txt`
    solo muestran `propext`, `Classical.choice` y `Quot.sound`.
  - No hay `sorry` en las carpetas citadas.
  - Los módulos están en las partes del archivo 2.0.0.
  - **Recompilado el 10-12** desde cero, con Lean 4.32.2 (elan) y Mathlib
    `905b958` con su caché oficial, sobre un `git archive 25eb691` en
    `~/lean-verificacion/` (fuera de los dos repos).
    - El cierre de `PerdicesMinimos` y `CasaTablero` tiene 689 módulos:
      todos con rc=0 y ninguno con `sorry`. El único aviso de código es un
      argumento de `simp` sin usar en `OcelotasPrefijosTestigos`.
    - La auditoría propia `auditorias/AuditoriaOrbitas.lean` imprime las
      definiciones y enunciados, más los axiomas de las 48 declaraciones
      de la tabla del paper. Solo aparecen `propext`, `Classical.choice` y
      `Quot.sound`, sin `sorryAx` ni `ofReduceBool`.
    - Las definiciones (`T`, `S`, `Cruza`, `Desciende`, muros, `C`,
      `estatura` como supremo de R_k) coinciden con el paper.
- `comprobar_orbitas.py` es un script nuevo e independiente:
  - usa aritmética exacta y tarda 2 s;
  - reproduce su salida;
  - comprueba las constantes, la biyección y la cota afín (k ≤ 14), las
    identidades (24 200 casos) y la cola finita (19 200 casos);
  - comprueba los ejemplos (q ≤ 64, L ≤ 256) y el ciclo de 13 en 5x+1.
- El PDF no lleva correo; solo la dirección y el ORCID.
- **Zenodo:**
  - DOI 10.5281/zenodo.25071970; DOI de concepto 10.5281/zenodo.25071969.
  - Acceso público, versión 1, licencias CC BY 4.0 y Apache 2.0.
  - Relaciones:
    - referencias a Garcia–Tal, Verger-Gaugry y Rozier–Terracol;
    - suplemento: el archivo Lean 25028395.
  - Publicado a las 21:39 UTC. Los MD5 del registro público coinciden:

    | Fichero | MD5 |
    |---|---|
    | `said-duran-2026-injective-collatz-orbits.pdf` (148 269 B) | `c57e67175406dbee8e9dc8ae93ac3973` |
    | `orbitas_inyectivas.tex` | `b021d0b133ce09eeee16e4329bb987ec` |
    | `comprobar_orbitas.py` | `fc521a1b0fcf419dbba545c967b5cb69` |
    | `comprobar_orbitas_salida.txt` | `8f5ad6e441a945507020aecac4b4d1b2` |

  - SHA-256 del PDF:
    `7325fea68229c346419dc411198d5d020bcd9ceb30652129f165dc3c23f18183`.
  - Metadatos en `orbitas/metadatos.json`.

## Pandas rehecho: nota corta que acredita a Leen (10-12)

El usuario eligió rehacer Pandas como nota. Fuente: `pandas/nota_gao_leen.tex`.
El borrador del 09-12 queda en `articulo_pandas_gao.tex` como historia, solo en
local: no va a Git (`zenodo/.gitignore`), porque su resumen dice que la pregunta
sigue abierta y Leen ya la había respondido el 16-10.

- **Título:** *A formally verified balance criterion for Gao's question on
  consecutive integers of equal Collatz height*. Son 9 páginas, compiladas
  con tectonic.
- **Contenido:**
  - La respuesta a la pregunta es de Leen, y la nota lo dice en el resumen
    y en la introducción.
  - El criterio (Teorema A) y `Res < 4 ⇒ sí` (Corolario B) están
    verificados en Lean: `PandasGao.pandas` y `gao_de_residuo`.
  - Corolario nuevo: la cota de Leen `Res < (10/9)e^{5/3} = 5,88277` más el
    criterio resuelven todo par con n ≥ 51. En n = 50 da 6·50/51 = 5,88235,
    que no basta. Los 14 pares con n ≤ 50 se comprueban directamente; el
    residuo máximo hasta 51 es Res(36) = 1,2486.
  - Lo que no está formalizado: la identidad (3), el paso final del
    Corolario C y la cota de Leen.
  - **Recompilado el 10-12:** el cierre de `Pandas` (29 módulos más sobre la
    base de órbitas) da rc=0 y ningún `sorry`. Las 16 declaraciones de la
    tabla de la nota dependen solo de `propext`, `Classical.choice` y
    `Quot.sound`. `altura`, `mitades`, `triples`, `residuo` y `PreguntaGao`
    coinciden con la nota
    ([verificacion_lean/](verificacion_lean/LEEME.md)).
  - La densidad cero y el transporte por escalas se recogen como resultados
    anteriores a Leen.
- **Fechas comprobadas:** `Pandas.lean` tiene un único commit, `f4ebd56`
  del 30-09, sin cambios hasta `25eb691`. Todos los teoremas citados ya
  estaban el 30-09, y en GitHub a más tardar el 02-10.
- **Zenodo:**
  - Borrador 25058809, creado con `metadatos.json`, con licencias CC BY 4.0
    y Apache 2.0.
  - Relaciones: referencia a Leen 23427780 y 23252399, a I 23003524 y a
    Gao 1993; el archivo Lean 25028395 figura como suplemento.
  - Cuatro ficheros, con los MD5 cotejados en Zenodo:

    | Fichero | MD5 |
    |---|---|
    | `said-duran-2026-gao-balance-criterion.pdf` (133 649 B) | `68ad816f84b194715584c5a0ff7266ba` |
    | `nota_gao_leen.tex` | `5229a57cc7000c8ec54f047cb2a4d951` |
    | `comprobar_pandas.py` | `e4f22cc3bb1a1d53cdcbf7009471802b` |
    | `comprobar_pandas_salida.txt` | `0004eb90db548c5d95c213939ffcf8c8` |

  - SHA-256 del PDF:
    `cad8329de2fabc642700c928e0358fad3e6b3bac94a59e5052af232c17761449`.
  - `comprobar_pandas.py` se volvió a ejecutar el 10-12 y reproduce su
    salida.
- **Publicado el 10-12** a las 16:08 UTC, con la autorización del usuario
  en el chat:
  - DOI 10.5281/zenodo.25058809; DOI de concepto 10.5281/zenodo.25058808.
  - Acceso público y versión 1.
  - Los cuatro MD5 del registro público coinciden con los de arriba.

## Pandas: detenido por el cotejo del 10-12 (historia)

**No publicar el borrador tal como está.** El 10-12 se cotejó con los
trabajos de Leen en Zenodo y con Petojević–Tamura.

- D. Leen, *A question of Gao on neighboring Collatz trajectories*,
  Zenodo 23427780, fechado el 16-10 y publicado el 17-10.
  - **Teorema 2:** responde que sí a la pregunta de Gao para todo par, sin
    cómputo y sin suponer la terminación.
  - **Teorema 1:** prueba la cota `1 ≤ Res(n) < (10/9)e^{5/3} < 6`.
  - Su Proposición 4 parte de la misma identidad `2^{H+K} = 6^K n P` que
    nuestro Teorema A. El caso `d = 1` lo cierra con un déficit entero y una
    sombra racional de paridades.
  - Cita nuestro preprint de Gao (23003524, v1, §7(3)) como la fuente donde
    la pregunta quedaba abierta. No cita Pandas.
- D. Leen, suplemento de *Gaussian but not locally Gaussian*, Zenodo
  23252399, del 09-10. Prueba con ayuda de ordenador que
  `Res(n) ≤ 2,392260` para todo n que llega a 1. Su `Rmax(2^22)` es
  0,32555, que es log₂ Res(993): coincide con nuestro máximo.
- Por eso son falsas dos frases del borrador: que no se conoce ninguna cota
  de `Res` independiente de n (lo es desde el 09-10) y que la pregunta sigue
  abierta (lo es desde el 16-10).
- **Fechas:** Pandas es el commit `f4ebd56` del 30-09. Estaba en GitHub a
  más tardar el 02-10, según el reflog de `origin/main` en esta máquina.
  Nuestra reducción es anterior a Leen, pero él hizo lo difícil. No se
  propone reclamar prioridad.
- **Petojević–Tamura** (arXiv:2611.39424) no tratan la pregunta de Gao ni el
  residuo. Para el paper 3 hay que mirar su §13.13, «Rescaled residue
  systems and the maps 3x+r».
- **Lo que podría seguir siendo nuestro:** verificar en Lean la respuesta de
  Leen. `Pandas.lean` ya tiene la identidad y `Res ≥ 1`. Faltan su
  Proposición 4 y la cota del Teorema 1. Sería trabajo nuevo del
  laboratorio, no de este encargo.
- **Efectos en lo ya publicado:**
  - La descripción del archivo Lean 2.0.0 presenta la pregunta de Gao con
    tres respuestas parciales, sin mencionar a Leen. Esas tres respuestas
    son ciertas, pero la descripción había quedado vieja. **Hecho el 10-12**,
    junto con la errata `PandasGao`; ver abajo.
  - La respuesta a los árbitros de JAR para el artículo I debe citar a Leen
    23427780 a propósito de su §7(3).

Lo que sigue es el estado del 09-12, que se conserva como referencia.

Ficheros en `pandas/`:

- `articulo_pandas_gao.tex`: el artículo completo, en inglés y con el preámbulo
  del IV. Contiene los Teoremas A–D y los Corolarios B y E, la formalización y las
  referencias. No se ha compilado porque en esta máquina no hay TeX.
- `comprobar_pandas.py` y `comprobar_pandas_salida.txt`: el tercer programa
  independiente (mapa T, comparación exacta, 8 s). Reproduce las cifras del
  laboratorio: máximo en 993 y sus dobles, 500 898 pares, ninguno con σ∞
  distinto, 399 979 cubiertos por encuentros y la racha 943..949.

Pendiente, en este orden:

1. Copia de revisión en PDF. `herramientas/katex_render.mjs` ya renderiza TeX
   con el KaTeX de VS Code sin red: entra un JSON `[{tex, display}]` por stdin y
   sale HTML. Falta `herramientas/tex_a_html.py`, que convierte el subconjunto de
   LaTeX usado, incrusta las fuentes woff2 de KaTeX e imprime con
   `google-chrome --headless --no-pdf-header-footer --print-to-pdf`, usando un
   `--user-data-dir` temporal para no tocar la sesión de Zenodo. La alternativa
   es instalar tectonic, con permiso del usuario.
   **Resuelto el 10-12:** con permiso del usuario se instaló tectonic 0.17.0
   en `~/.local/bin`; el SHA-256 coincide con el que publica GitHub. Para
   compilar: `tectonic fichero.tex`. El borrador de Pandas compila; solo hay
   cajas desbordadas en las líneas 252 y 302.
2. Lectura del autor. Puntos que conviene confirmar:
   - La frase de «Use of AI tools». Copia la del IV (Claude Opus 5.5 y
     ChatGPT, agosto–diciembre de 2026); hay que confirmar si menciona Codex.
   - La observación heurística 5.5: unos 8,7·10^5 dígitos binarios. Avisa de
     que el Corolario E no dice nada sobre enteros grandes.
   - Frinkle et al. (2025) no se pudo leer porque está tras el login de
     Springer. No se sabe si comprobaron la pregunta de Gao más allá de 2^24.
   - La página de Roosendaal falló por un error de certificado. Su búsqueda
     hasta 3·10^19 se cita a través de Luo, y el récord por debajo de 2^32 a
     través de A127789 (comentario de Hasler, 2018).
3. Cotejo de solapamiento con Leen y Petojević–Tamura, que según la
   cartera trabajan preguntas de este tipo. No se hizo el 09-12. Hay que
   hacerlo antes de publicar y, si procede, citarlos.
4. Metadatos de Zenodo y depósito, con permiso explícito del usuario: el PDF,
   el `.tex`, `comprobar_pandas.py` y su salida. Hay que relacionarlo con el
   archivo Lean 25028395 y con el artículo I (23003524).

Estado de git en ese momento: nada de `zenodo/` tenía commit. El orden es
DOI, luego OEIS y luego push. El commit y el push llegaron el 10-12: ver el
punto 5 de «Pendiente».

Ya comprobado: LaDue (2018) y Luo (arXiv:2506.23070) no tratan la pregunta de
Gao ni la identidad `6^d`. `Res ≥ 1` se atribuye a Andrei–Kudlek–Niculescu
(2000) y a Monks (2002), siguiendo a Luo. En el commit 25eb691 (`origin/main`),
`Pandas.lean` no contiene `sorry`, axiomas propios ni `native_decide`.

## Errata del archivo Lean 2.0.0: corregida en la descripción el 10-12

El `README.md` publicado dentro de las partes de 25028395 nombra cuatro
teoremas como `Pandas.*` cuando son `PandasGao.*`: `residuo_ge_uno`,
`gao_de_residuo`, `gao_casi_siempre` y `gao_por_escalas`. La copia local
`lean-2.0.0/README_archivo.md` ya está corregida.

El 10-12, con autorización del usuario en el chat, se editó la descripción
del registro publicado. Los ficheros no se tocaron y no se creó versión
nueva.
- Se añadió un párrafo «Correction (10 December 2026)» con los nombres
  correctos.
- Se añadió una nota en el punto de Gao: Leen 23427780 respondió la
  pregunta, y los tres resultados formales siguen valiendo tal como están
  enunciados.
- Comprobado antes de publicar:
  - la descripción viva era exactamente la anterior más esos dos añadidos;
  - el resto de los metadatos quedó igual;
  - se conservó el DOI;
  - los cuatro ficheros mantienen sus MD5.
- Publicado a las 14:17:57 UTC. `lean-2.0.0/metadatos.json` es la copia
  local de la descripción nueva.

Cuando haya otra versión del archivo, el README debe llevar los nombres
corregidos.

## Fusión con menores (fase 2 del Ratón), publicado el 13-12

*Merging with smaller numbers in the Collatz problem: a Lean-verified
residue-class certificate and an obstruction from the negative cycles*,
15 páginas. [Registro abierto](https://zenodo.org/records/25173189) con DOI
[10.5281/zenodo.25173189](https://doi.org/10.5281/zenodo.25173189).
Omar autorizó la publicación en el chat. Zenodo la registró a las
22:58:30 del 13 de diciembre en Chile (01:58:30 UTC del 14). Fecha de
publicación de la ficha y del manuscrito, 13-12-2026. El DOI de todas
las versiones es 10.5281/zenodo.25173188.

- **Ficheros del depósito** (`raton/`):
  - `said-duran-2026-merging-smaller-collatz.pdf`, MD5
    `d36e55ddea4a330e4c087ab12a04db51`;
  - `said-duran-2026-merging-smaller-supplement.zip`, MD5
    `15ddf92db9f67b655ecece8c34101ac8`, 41 ficheros con `SHA256SUMS.txt`;
  - `metadatos.json` (mismo patrón que vecinos: CC BY 4.0 y Apache-2.0).
- **Fuentes:** la base es el commit público `50f9c00` del laboratorio
  (12-12). Los módulos de la cota de cadenas (Teorema D, de Codex) son del
  árbol de trabajo del 13-12 y no tienen commit; el suplemento los publica
  con sus huellas.
- **Comprobado el 13-12 desde el zip extraído**, siguiendo el README:
  - huellas;
  - `cotejos.py` y `recuento_independiente.py` (16 y 22, estrictas,
    tardías y solo descenso);
  - `rebeldes_eternos.py`;
  - `certificado.py` regenera `Contraofensiva.lean` idéntico;
  - Lean 4.32.2: núcleo en 1 s y 33 s; cadenas con Mathlib en 37 s;
  - axiomas estándar, sin `sorry` ni `native_decide`.
- **Antecedentes citados tras el cotejo:**
  - Ansari (la misma ley);
  - Dyachenko (metadatos por Crossref; la página de Preprints.org no cargó);
  - 1337isnot1337 (mismo criterio, certificados solo por programa);
  - MIMISAMA156 (obstrucción con relojes acotados del 02-12; su Lean no lo
    vimos);
  - Leavens–Vermeulen, Hercher (Lema 9), Bařina, Angeltveit, Hamdous y Pang.
- **Revisión final de Codex.** La reducción de Lean usa una lista de
  longitud 6815. La sección F de `cotejos.py` verifica el rango, que no
  haya duplicados y la igualdad con la lista independiente. También reproduce
  la tabla de exponentes y el cambio de 27 a 703. A profundidad 22 coincidieron
  los 261750 restos ordenados de ambos programas. El resumen y el registro
  distinguen la prueba escrita para −1 de la búsqueda para −5 y −17
  hasta profundidad 34 y seis duplicaciones. Se conservó el alcance de Fase 2.
- **Verificación pública.** El DOI resolvió al registro. Se cotejaron el ORCID,
  la descripción, el título y las dos licencias con los metadatos públicos
  en formato InvenioRDM. Ambas descargas anónimas coincidieron byte a byte.
  SHA-256 del [PDF](https://zenodo.org/records/25173189/files/said-duran-2026-merging-smaller-collatz.pdf?download=1)
  `74ecd93ea2ab5d72025438ecb1ef68f6647e64d95fc142c1fbf3b017b42d22a5`.
  SHA-256 del [suplemento](https://zenodo.org/records/25173189/files/said-duran-2026-merging-smaller-supplement.zip?download=1)
  `1ecae3f19563296cec952c0fc18de627455dee3d30e61363412454b7664c1117`.
  Para reconstruirlo se ejecuta `python3 -B raton/preparar_suplemento.py`
  desde `zenodo/`. No hay ficha OEIS asociada.
- En ORCID como preprint público desde el 15-12, añadido por DOI.

## Gatas y Ratón, publicado el 15-12

[A four-step threshold for visits from smaller integers before balanced Collatz coalescence](https://doi.org/10.5281/zenodo.25220569).
Preprint en inglés, versión 1. El DOI de todas las versiones es
[10.5281/zenodo.25220568](https://doi.org/10.5281/zenodo.25220568).

- [Fuente del artículo](gatas_raton/supplement/four_steps.tex), [metadatos](gatas_raton/metadatos.json)
  y [reproducción](gatas_raton/supplement/README.md). Tectonic 0.17.0 generó 11 páginas.
- El preprint usa 48 módulos sin cambios del laboratorio en `1220c68` y añade
  [Paper.lean](gatas_raton/supplement/lean/Paper.lean). Compilación limpia con
  Lean 4.32.2. Los teoremas de altura, exclusión de un mínimo bajo el techo,
  plazos y cota de tamaño sólo requieren propext, Classical.choice y Quot.sound.
  Los dos controles de bloques no requieren axiomas. La rotación y los límites
  son prueba escrita. Dos ejemplos de optimalidad y las familias de 378 y
  2635 pasos se cotejaron por separado en Python.
- Se verificaron el DOI de la versión, el ORCID, el título, la descripción,
  ambas licencias y el acceso público. Las dos descargas anónimas coinciden
  byte a byte con los ficheros locales. Huellas SHA-256 del
  [PDF](https://zenodo.org/records/25220569/files/said-duran-2026-four-steps.pdf?download=1)
  `e69af31f2fa20819283dc1d59352a6a4c0ac95aec96747908f5c0808ad6e7fe7`
  y del [ZIP](https://zenodo.org/records/25220569/files/said-duran-2026-four-steps-supplement.zip?download=1)
  `decd8dad28ec5e9aa25db5c02b43f07bc05d429da37aef26f7d19c3c0ac5804c`.
- Dos [candidatas OEIS](https://github.com/theswordofthemorning/conjeturadecollazpython/tree/main/depuracion/oeis20261215)
  en el laboratorio. La segunda se envió el 17-12 como A403797, que cita este
  preprint ([propuesta](../drafts/oeis_20261217/PROPUESTA_VISITA_ANTES_DEL_DESCENSO.md)).
  La primera no se envió: hasta 10^5 coincide con el tiempo de caída A126241
  salvo en los términos de A403797.
- En ORCID como preprint público desde el 15-12, añadido por DOI.

## Zorro (Fase 3), publicado el 17-12

[Two rotations and the first connection to a smaller integer in a Collatz graph](https://doi.org/10.5281/zenodo.25330581).
Preprint en inglés preparado por Codex en el laboratorio, versión 1. El DOI
de todas las versiones es
[10.5281/zenodo.25330580](https://doi.org/10.5281/zenodo.25330580).

- **Qué estudia:** en el grafo no dirigido de cuatro reducciones del mapa T,
  H(m) es el menor techo de un camino que une un terminal m > 1 con un entero
  menor (infinito si no hay camino). Dos rotaciones irracionales determinan
  los átomos límite de H(m)/m por debajo de 2. Los argumentos de límite son
  prueba escrita; las reglas locales están en Lean. Collatz sigue abierto.
- **Ficheros:** [PDF](zorro/said-duran-2026-two-rotations.pdf),
  [fuente](zorro/supplement/two-rotations.tex),
  [reproducción](zorro/supplement/README.md), [metadatos](zorro/metadatos.json)
  y [huellas y descargas](zorro/deposito.json). El ZIP no va a Git; su
  contenido es la carpeta `zorro/supplement/`.
- **Procedencia:** `papers/fase3_20261217/` del laboratorio en el commit
  [`91f5fc7`](https://github.com/theswordofthemorning/conjeturadecollazpython/tree/91f5fc7/papers/fase3_20261217),
  extraída con `git archive`. Notas de trabajo en
  [`depuracion/zorro20261213/`](https://github.com/theswordofthemorning/conjeturadecollazpython/tree/91f5fc7/depuracion/zorro20261213).
- **Comprobado el 17-12 en zootheorem:**
  - el PDF (134 479 bytes) y el ZIP (524 034 bytes) tienen el MD5 que da la
    API pública de Zenodo y las huellas SHA-256 de `deposito.json`;
  - las 334 huellas de `supplement/SHA256SUMS.txt` cuadran, y el ZIP
    descomprimido es idéntico a la carpeta;
  - `lean-output.txt` registra 1094 consultas que sólo usan propext,
    Classical.choice y Quot.sound, y 67 sin axiomas. En los `.lean` no hay
    `sorry`, `admit`, `native_decide` ni declaraciones `axiom`;
  - no hay correos, rutas locales ni claves.
  - No se recompiló aquí. La compilación limpia de 322 módulos con Lean
    4.32.2 y el cotejo en Python hasta 4 800 000 son del laboratorio.
