import CodexBAlturasCerradas
import CodexBAntesDeLaCapa25
import CodexBCapa25
import CodexBCartografia
import CodexBClaseComun
import CodexBCoordenadasEn45
import CodexBCopiaDeUnGrupo
import CodexBCorteDeLaRed
import CodexBCorteDiecisiete
import CodexBDiezSinPlazo
import CodexBDosHuecosDeTritos
import CodexBDosRelevos
import CodexBDosSubfamilias17
import CodexBDosTachaduras
import CodexBExactamenteDoscientosNoventaYOcho
import CodexBFallaCuarentaYCuatro
import CodexBGruposEnCadaClase
import CodexBMinimoDePatrones
import CodexBOchentaYUnEnlaces
import CodexBOnceCruces
import CodexBPatronPropio
import CodexBPuntoCuarentaYCuatro
import CodexBRedAmpliada
import CodexBRedDeOmar
import CodexBRedYDosRelojes
import CodexBReglasDeDecision
import CodexBRelojesComoDatos
import CodexBResistentesDeLaRed
import CodexBRetorno5947
import CodexBSeisEnlaces327679
import CodexBSieteHastaUnMenor
import CodexBSinRadioDeEncuentro
import CodexBSinTabla17
import CodexBSoloDosRelevos
import CodexBTreintaYNueve
import CodexBUmbralDeVentanas
import CodexBUmbralExacto
import CodexBVDeLaExcepcion
import CodexBVentanaPorCortes

/-! Dependency check for the statements cited in the two preprints of
22 December 2026. For each name it follows every constant used by its type
and value, as `#print axioms` does, and reports whether R. Banthia's
`CollatzLocal.Ceiling.meeting_density` is reached, how many constants come
from Banthia's library (modules under `Level` or `CollatzPosDens`), and
which axioms are reached. -/

open Lean Elab Command

def collectUsed (env : Environment) (root : Name) : NameSet := Id.run do
  let mut seen : NameSet := {}
  let mut todo : Array Name := #[root]
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    match env.find? n with
    | some ci =>
      todo := todo ++ ci.type.getUsedConstants
      match ci.value? (allowOpaque := true) with
      | some v => todo := todo ++ v.getUsedConstants
      | none => pure ()
    | none => pure ()
  return seen

elab "#dependencias " ids:ident* : command => do
  let env ← getEnv
  for id in ids do
    let n := id.getId
    if (env.find? n).isNone then
      logInfo m!"MISSING {n}"
      continue
    let s := collectUsed env n
    let md := s.contains `CollatzLocal.Ceiling.meeting_density
    let mut ext : Array Name := #[]
    let mut axs : Array Name := #[]
    for m in s.toList do
      match env.getModuleIdxFor? m with
      | some idx =>
        let mn := env.header.moduleNames[idx.toNat]!
        if mn.getRoot == `Level || mn.getRoot == `CollatzPosDens then ext := ext.push m
      | none => pure ()
      match env.find? m with
      | some (.axiomInfo _) => axs := axs.push m
      | _ => pure ()
    let axsOrd := axs.qsort (fun a b => a.toString < b.toString)
    logInfo m!"RESULT {n} constants={s.size} meeting_density={md} banthia_constants={ext.size} {ext.toList.take 3} axioms={axsOrd.toList}"

#dependencias CodexBAlturasCerradas.desvia CodexBAlturasCerradas.dos_uno CodexBAlturasCerradas.positivo CodexBAlturasCerradas.sin_circuito CodexBAlturasCerradas.unicas CodexBAntesDeLaCapa25.control CodexBCapa25.ausente CodexBCapa25.cubre CodexBCapa25.exacta CodexBCartografia.estira CodexBCartografia.inversa CodexBCartografia.triangula CodexBCartografia.une CodexBClaseComun.positiva CodexBCoordenadasEn45.completa CodexBCoordenadasEn45.registra CodexBCopiaDeUnGrupo.conserva CodexBCopiaDeUnGrupo.formula CodexBCorteDeLaRed.igual CodexBCorteDeLaRed.llega CodexBCorteDiecisiete.cita CodexBCorteDiecisiete.espera CodexBCorteDiecisiete.no_cierra CodexBCorteDiecisiete.punto CodexBCorteDiecisiete.sin_plazo CodexBDiezSinPlazo.diez CodexBDosHuecosDeTritos.dos CodexBDosHuecosDeTritos.medio CodexBDosHuecosDeTritos.menos_uno CodexBDosRelevos.cuarenta_y_cinco CodexBDosSubfamilias17.dos_series CodexBDosTachaduras.juntos CodexBExactamenteDoscientosNoventaYOcho.ambos CodexBFallaCuarentaYCuatro.falla CodexBFallaCuarentaYCuatro.separados CodexBGruposEnCadaClase.cualquiera CodexBGruposEnCadaClase.simultaneo CodexBMinimoDePatrones.minimo CodexBMinimoDePatrones.unica CodexBOchentaYUnEnlaces.breve CodexBOchentaYUnEnlaces.detecta CodexBOchentaYUnEnlaces.fuerza CodexBOchentaYUnEnlaces.triangulo CodexBOnceCruces.once CodexBPatronPropio.del327679 CodexBPuntoCuarentaYCuatro.no_antes CodexBRedAmpliada.final_comun CodexBRedAmpliada.mixta CodexBRedDeOmar.descarta CodexBRedDeOmar.equivalencia CodexBRedYDosRelojes.equivale CodexBRedYDosRelojes.todas CodexBRedYDosRelojes.uniforme CodexBReglasDeDecision.pared CodexBRelojesComoDatos.ambos CodexBRelojesComoDatos.error CodexBResistentesDeLaRed.dos_tercios CodexBResistentesDeLaRed.umbral CodexBRetorno5947.sin_retorno CodexBSeisEnlaces327679.minimo CodexBSeisEnlaces327679.seis CodexBSieteHastaUnMenor.capa CodexBSieteHastaUnMenor.izquierda CodexBSieteHastaUnMenor.necesario CodexBSieteHastaUnMenor.segunda_ruta CodexBSinRadioDeEncuentro.arbitraria CodexBSinTabla17.combinada CodexBSinTabla17.falla CodexBSinTabla17.ventana CodexBSoloDosRelevos.exacta CodexBTreintaYNueve.treinta_y_nueve CodexBUmbralDeVentanas.suficiente CodexBUmbralExacto.collatz CodexBUmbralExacto.identidad CodexBUmbralExacto.umbral CodexBVDeLaExcepcion.uve CodexBVentanaPorCortes.exacta
