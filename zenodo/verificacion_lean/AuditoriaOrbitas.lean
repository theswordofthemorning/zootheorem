import PerdicesMinimos
import CasaTablero

/-! Auditoría independiente (10-12-2026) de las declaraciones citadas en
"Injective Collatz orbits" (Zenodo 10.5281/zenodo.25071970). -/

#print CasaPlano.Cruza
#print CasaPlano.MuroA
#print CasaPlano.MuroB
#print CasaPlano.FugaPura
#print CasaPlano.Circuito
#print CasaPlano.Collatz
#print PerdicesTamano.inverso
#print PerdicesTamano.normalizado
#print PerdicesCola.cola

#check @PerdicesColisiones.cuenta_imagen
#check @PerdicesColisiones.cuenta_orbita
#check @PerdicesColisiones.suma_orbital
#check @PerdicesColisiones.normalizado_limite
#check @PerdicesColisiones.pronostico_supera
#check @PerdicesCola.estatura_al_menos
#check @PerdicesCola.suma_inversos_total
#check @PerdicesCola.cola_al_menos_uno
#check @PerdicesCola.cola_paso
#check @PerdicesCola.cola_relativa_limite
#check @PerdicesMinimos.cola_piso
#check @PerdicesMinimos.reinicio_grande
#check @PerdicesMinimos.muroB_iff_sin_inyectivas
#check @PerdicesMinimos.collatz_iff_cruce_sin_circuitos
#check @CasaPlano.collatz_iff_muros
#check @CasaPlano.muroA_sin_circuitos
#check @CasaTablero.vecino_grieta

#print axioms PerdicesColisiones.cota_afin
#print axioms PerdicesColisiones.patrones_sesenta
#print axioms PerdicesColisiones.entradas_sesenta
#print axioms PerdicesColisiones.imagen_pocas_subidas
#print axioms PerdicesColisiones.cuenta_imagen
#print axioms PerdicesColisiones.inyectiva_en_orbita
#print axioms PerdicesColisiones.cuenta_orbita
#print axioms PerdicesColisiones.suma_finita
#print axioms PerdicesColisiones.suma_orbital
#print axioms PerdicesColisiones.reciprocos_sumables
#print axioms PerdicesColisiones.normalizado_acotado
#print axioms PerdicesColisiones.normalizado_monotono
#print axioms PerdicesColisiones.normalizado_limite
#print axioms PerdicesColisiones.orbita_supera
#print axioms PerdicesColisiones.pronostico_supera
#print axioms PerdicesColisiones.sin_planeador_intermitente
#print axioms PerdicesTamano.identidad_producto
#print axioms PerdicesTamano.identidad_afin
#print axioms PerdicesCola.identidad_pares
#print axioms PerdicesCola.identidad_todos
#print axioms PerdicesCola.estatura_al_menos
#print axioms PerdicesCola.inverso_limite
#print axioms PerdicesCola.inversos_sumables
#print axioms PerdicesCola.suma_inversos_total
#print axioms PerdicesCola.cola_identidad
#print axioms PerdicesCola.cola_al_menos_uno
#print axioms PerdicesCola.cola_paso
#print axioms PerdicesCola.cola_antes_ceros
#print axioms PerdicesCola.cola_relativa_limite
#print axioms PerdicesMinimos.inyectiva_reinicio
#print axioms PerdicesMinimos.suma_infinita_piso
#print axioms PerdicesMinimos.normalizado_traslado
#print axioms PerdicesMinimos.estatura_traslado
#print axioms PerdicesMinimos.cola_traslado
#print axioms PerdicesMinimos.cola_piso
#print axioms PerdicesMinimos.fuga_piso
#print axioms PerdicesMinimos.maximo_futuro
#print axioms PerdicesMinimos.fuga_del_maximo
#print axioms PerdicesMinimos.reinicio_grande
#print axioms PerdicesMinimos.muroB_iff_sin_inyectivas
#print axioms PerdicesMinimos.collatz_iff_cruce_sin_circuitos
#print axioms CasaRetrato.rasgo_sin_repetir
#print axioms CasaPlano.techo
#print axioms CasaPlano.collatz_iff_muros
#print axioms CasaPlano.muroA_sin_circuitos
#print axioms CasaPlano.muroA_de_cst
#print axioms CasaTablero.vecino_grieta
#print axioms CasaTablero.collatz_iff_sin_intrusos
