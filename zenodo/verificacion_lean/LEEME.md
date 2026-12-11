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
| Ocelotas (IV) | 10.5281/zenodo.25028197 | `ccedd6cfd3ff` | unos 650 | pendiente | Pendiente |
| Mapas (qx+r)/2 | 10.5281/zenodo.25061681 | — | sin Lean | — | Lo comprueba `mapas/comprobar_*.py` |

- **Órbitas:** las definiciones impresas coinciden con el paper.
  - `T` y `S` vienen de `Ocelotas.lean`.
  - `Cruza` es τ y `Desciende` es σ.
  - `C` es el mapa 3n+1.
  - `estatura` es el supremo de R_k, que es monótona.
- **Pandas:** `altura`, `mitades` (σ∞), `triples` (S), `residuo` y
  `PreguntaGao` coinciden con la nota.
- **Avisos:** el único aviso de código en los 718 módulos es un argumento
  de `simp` sin usar en `OcelotasPrefijosTestigos`.

## Pendiente

1. **Ocelotas:** cierre de los teoremas del paper en `ccedd6cfd3ff`.
   - `cst_veinticuatro_corolario`, `cst_condicional` (`OcelotasOchentaYUno`,
     `OcelotasCuarentaYDos`), los `fallo_exige_*` y `region_del_fallo`.
   - También `OcelotasPesos`, `OcelotasColaParametrica` y
     `debil_de_corolario`.
   - Después, una auditoría propia de axiomas sobre la tabla del paper.
2. **Opcional, papers I–III y archivo Lean 2.0.0:** `lake build GaoCore
   GaoFormal`.
3. **Al terminar:** sustituir en `../LEEME.md` las líneas que dicen «no se
   recompiló».
   - Cualquier nota en Zenodo necesita autorización del usuario en el chat.
