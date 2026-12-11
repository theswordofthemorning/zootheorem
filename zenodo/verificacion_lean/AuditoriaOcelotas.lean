import OcelotasVeinticuatro
import OcelotasOchentaYUno
import OcelotasCuarentaYDos
import OcelotasCotaGeneral
import OcelotasColaParametrica
import OcelotasPesos
import OcelotasLMNFuente
-- Definiciones que usan los enunciados del paper (sección de verificación formal)
#print Ocelotas.T
#print Ocelotas.PrimerCruce
#print OcelotasContador.rachas
#print OcelotasLMNFuente.LMN23
#print OcelotasOchentaYUno.RozierTerracol54
#print OcelotasCuarentaYDos.CensoPropio3e11
-- Enunciados citados
#check @OcelotasVeinticuatro.cst_veinticuatro_corolario
#check @OcelotasOchentaYUno.cst_condicional
#check @OcelotasCuarentaYDos.cst_condicional
#check @OcelotasVeinticuatro.fallo_exige_veinticinco
#check @OcelotasOchentaYUno.fallo_exige_ochenta_y_dos
#check @OcelotasCuarentaYDos.fallo_exige_cuarenta_y_tres
#check @OcelotasCotaGeneral.region_del_fallo
#check @OcelotasColaParametrica.region_del_fallo
#check @OcelotasLMNFuente.debil_de_corolario
-- Axiomas
#print axioms OcelotasVeinticuatro.cst_veinticuatro_corolario
#print axioms OcelotasOchentaYUno.cst_condicional
#print axioms OcelotasCuarentaYDos.cst_condicional
#print axioms OcelotasVeinticuatro.fallo_exige_veinticinco
#print axioms OcelotasOchentaYUno.fallo_exige_ochenta_y_dos
#print axioms OcelotasCuarentaYDos.fallo_exige_cuarenta_y_tres
#print axioms OcelotasCotaGeneral.region_del_fallo
#print axioms OcelotasColaParametrica.region_del_fallo
#print axioms OcelotasLMNFuente.debil_de_corolario
