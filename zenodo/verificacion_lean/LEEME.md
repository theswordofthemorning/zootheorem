# Recompilación del Lean de los papers publicados (10-12-2026)

Antes de esto solo se habían revisado los registros de compilación y axiomas
del laboratorio. Desde el 10-12 hay toolchain propia y el Lean se recompila
desde cero, fuera de los dos repos.

## Entorno

- **Toolchain:** elan 4.5.0 en `~/.elan`, con Lean 4.32.2 (commit
  `f3b06c7`, el mismo que los registros originales).
- **Mathlib:** commit `905b958`. Los paquetes fijados en
  `lake-manifest.json` se copiaron de `.lake/packages` del laboratorio, solo
  leyendo. Después se bajó la caché oficial con `lake exe cache get`.
- **Fuentes:** sale de `git archive <commit> depuracion` del laboratorio, en
  `~/lean-verificacion/c25eb691/` y `~/lean-verificacion/cccedd6/`. El
  laboratorio solo se lee.
- **Salidas:** `~/lean-verificacion/out_<commit>/`. Allí quedan un `.olean`,
  un `.ok` y la salida completa de Lean por cada módulo.

## Ficheros de esta carpeta

- `compilar.py` compila en orden de dependencias y en paralelo.
  - Uso: `TRABAJOS=3 python3 compilar.py RAIZ_DEPURACION SALIDA Mod1 Mod2…`
  - Cada módulo se compila con `lake env lean -R carpeta -o X.olean` desde
    `gao20260920/formal`.
  - Se detiene al primer fallo y retoma desde los `.ok`.
  - Anota `rc`, el tiempo y si la salida contiene `sorry` o `sorryAx`.
  - Con más de 3 trabajos hay riesgo de quedarse sin memoria: la máquina
    tiene 15 GB, no tiene swap y Codex trabaja a la vez.
- `registro_25eb691.txt` tiene una línea por cada módulo compilado del
  commit `25eb691`.
- `Auditoria*.lean` son las auditorías propias y `*.salida.txt` su salida.
  - Se ejecutan con
    `LEAN_PATH=~/lean-verificacion/out_25eb691 lake env lean Auditoria….lean`,
    desde `gao20260920/formal` del árbol extraído.
  - Lake avisa en cada módulo «repository … has local changes» por los
    nueve paquetes copiados. No afecta a la prueba, y en estas copias se
    quitaron esas líneas, que llevan rutas locales.

## Resultados

| Paper | DOI | Commit | Módulos | Auditoría | Resultado |
|---|---|---|---|---|---|
| Órbitas inyectivas | 10.5281/zenodo.25071970 | `25eb691` | 689 (cierre de `PerdicesMinimos` y `CasaTablero`) | 48 declaraciones | Todo rc=0, sin `sorry`; solo `propext`, `Classical.choice` y `Quot.sound` |
| Pandas (nota sobre Leen) | 10.5281/zenodo.25058809 | `25eb691` | 29 más (cierre de `Pandas`) | 16 declaraciones | Todo rc=0, sin `sorry`; solo los tres axiomas estándar |
| Ocelotas (IV) | 10.5281/zenodo.25028197 | `ccedd6cfd3ff` | 697 (670 reutilizados de `25eb691` con fuente idéntica, 27 compilados) | 9 teoremas citados, más 26 308 `#print axioms` internos | Todo rc=0, sin `sorry`; solo los tres axiomas estándar o un subconjunto |
| Mapas (qx+r)/2 | 10.5281/zenodo.25061681 | — | sin Lean | — | Lo comprueba `mapas/comprobar_*.py` |

- **Órbitas:** las definiciones impresas coinciden con el paper.
  - `T` y `S` vienen de `Ocelotas.lean`.
  - `Cruza` es τ y `Desciende` es σ.
  - `C` es el mapa 3n+1.
  - `estatura` es el supremo de R_k, que es monótona.
- **Pandas:** `altura`, `mitades` (σ∞), `triples` (S), `residuo` y
  `PreguntaGao` coinciden con la nota.
- **Ocelotas:**
  - `T`, `S`, `PrimerCruce`, `rachas`, `LMN23`, `RozierTerracol54` y
    `CensoPropio3e11` coinciden con el texto en Verbatim del paper.
  - Los tres teoremas principales dicen lo mismo que el texto del paper;
    solo cambia cómo imprime Lean los cuantificadores. `cst_veinticuatro_corolario` es hasta 24
    rachas con LMN23; los `cst_condicional` son hasta 81 rachas con LMN23 y
    Rozier–Terracol hasta 2,8·10^19, y hasta 42 rachas con LMN23 y el censo
    propio hasta 3·10^11.
  - `fallo_exige_*`, las dos `region_del_fallo` y `debil_de_corolario`
    dependen solo de `propext`, `Classical.choice` y `Quot.sound`. Los
    resultados externos son hipótesis, no axiomas.
  - Recuento de los `#print axioms` que llevan dentro los 697 módulos:
    - 26 279 dan los tres estándar, 22 dan `propext` y `Quot.sound`, 7 dan
      solo `propext` y 4 no dependen de ningún axioma;
    - ningún `sorryAx`.
  - El paper declara 26 022 consultas en «650 módulos nuevos» (26 013, 5 y
    4). No dice qué 650 son, así que no se reprodujo esa partición exacta.
    El cierre completo es mayor, y en él tampoco aparece nada fuera de los
    tres axiomas.
- **Avisos:** el único aviso de código en los 745 módulos distintos es un
  argumento de `simp` sin usar en `OcelotasPrefijosTestigos`.

### Reutilización entre commits (Ocelotas)

- Los 697 ficheros fuente del cierre de Ocelotas en `ccedd6cfd3ff` son
  idénticos (SHA-256) a los de `25eb691`.
- `reutilizar.py` copia el `.olean` de un módulo ya compilado hoy en
  `25eb691` solo si su fuente es idéntica y también lo son todas sus
  dependencias. Así, lo reutilizado es un sub-DAG de una sola compilación
  coherente.
- **Reproducibilidad:** antes de reutilizar, una primera pasada compiló otra
  vez parte del cierre en `ccedd6cfd3ff`. De 199 módulos compilados en los
  dos commits, 198 dan `.olean` idénticos byte a byte. El único distinto,
  `OcelotasPrefijosTestigos`, solo cambia la ruta de carpeta guardada en el
  aviso de `simp`.
- **Registros:** `registro_ccedd6_reutilizados.txt` (670 módulos, con
  SHA-256) y `registro_ccedd6_compilados.txt`. Este último contiene las dos
  pasadas: la primera, que se detuvo, y la final de 27 módulos, que tardó
  157 s.
- La auditoría `AuditoriaOcelotas.lean` se ejecuta con
  `LEAN_PATH=~/lean-verificacion/out_ccedd6`.

## Pendiente

1. **Opcional, papers I–III y archivo Lean 2.0.0:** `lake build GaoCore
   GaoFormal`.
2. Cualquier nota en Zenodo sobre esta recompilación necesita autorización
   del usuario en el chat.
