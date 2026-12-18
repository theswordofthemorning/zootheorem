/- Statements for the paper. All clocks count applications of Salidas.T. -/
import VisitaFusion
import TechoFisico
import BloquesRotacion

namespace Paper
open Salidas Reinicios Franjas Franjas.Plazos

def Balanced (n h : Nat) : Prop :=
  iterar h n = iterar h (n+1) ∧ peso h n = peso h (n+1)

def Region (n h : Nat) : Prop :=
  0 < n ∧ Balanced n h ∧
  ∀ i ≤ h, n ≤ iterar i n ∧ 2 * iterar i n ≤ 17*n ∧ 2 * iterar i (n+1) ≤ 17*n

def First (n h : Nat) : Prop :=
  Region n h ∧ ∀ i < h, iterar i n ≠ iterar i (n+1)

def Visit (n i J : Nat) : Prop :=
  ∃ j u, j ≤ J ∧ j ≤ i ∧ 0 < u ∧ u < n ∧ iterar j u = iterar i n

theorem translate {n h : Nat} :
    Region n h ↔ 0 < n ∧ Llega n n (n+1) 0 0 h := by
  simp only [Region,Balanced,Llega,Marco,Nat.zero_add]
  exact ⟨fun ⟨p,⟨x,y⟩,z⟩ => ⟨p,z,x,y⟩,fun ⟨p,z,x,y⟩ => ⟨p,⟨x,y⟩,z⟩⟩

theorem peak {n M h : Nat} (hn : 1<n) (f : Balanced n h)
    (c : ∀ i ≤ h, n ≤ iterar i n ∧ iterar i n ≤ M ∧ iterar i (n+1) ≤ M)
    (ht : M < 12*n+8) :
    ∃ i m, 1 ≤ i ∧ i < h ∧ 0 < m ∧ m < n ∧ T m = iterar i n ∧ 12*m+8 ≤ M := by
  obtain ⟨i,m,_,a,_,b,d,_,e,g⟩ :=
    AlturaVecinas.Visita.visita hn ⟨f.2,f.1⟩ c ht
  exact ⟨i+1,m,by omega,a,b,d,e,g⟩

theorem pointwise {n i J : Nat} (w : Certificado n i J) : Visit n i J := by
  obtain ⟨j,m,b,a,e,f,g,_,k,y⟩ := w
  let t := n/2^i
  have v : n%2^i+2^i*t = n := Nat.mod_add_div n (2^i)
  have z := y t
  rw [v] at z
  exact ⟨j,m+b*t,a,e,by omega,by have := Nat.mul_le_mul_right t k; omega,z⟩

theorem deadlines {J d : Nat} (a : 1 ≤ J) :
    (∀ n h, First n h → ∃ i, i+d ≤ h ∧ Certificado n i J) ↔
      d ≤ if J < 4 then 4 else 41 := by
  rw [← Franjas.Plazos.optimo a]
  exact ⟨fun w n h p r u => w n h ⟨translate.mpr ⟨p,r⟩,u⟩,
    fun w n h f => w n h (translate.mp f.1).1 (translate.mp f.1).2 f.2⟩

theorem physical {J d : Nat} (a : 1 ≤ J) :
    (∀ n h, First n h → ∃ i, i+d ≤ h ∧ Visit n i J) ↔
      d ≤ if J < 4 then 4 else 41 := by
  constructor
  · intro w
    split
    · obtain ⟨p,r,v,_,_,_,u⟩ := Una.Ejemplo.optima
      obtain ⟨i,x,j,m,b,_,_,e,g⟩ := w _ _ ⟨translate.mpr ⟨by omega,r⟩,v⟩
      apply Nat.le_of_not_gt; intro neg
      exact u i (by omega) j (by omega) m e g
    · obtain ⟨p,r,v,_,_,_,u⟩ := Demora.Ejemplo.optima
      obtain ⟨i,x,j,m,_,b,_,e,g⟩ := w _ _ ⟨translate.mpr ⟨by omega,r⟩,v⟩
      apply Nat.le_of_not_gt; intro neg
      exact u i (by omega) j (by omega) m e g
  · intro d' n h f
    obtain ⟨i,b,c⟩ := (deadlines a).mpr d' n h f
    exact ⟨i,b,pointwise c⟩

theorem size {n h i J : Nat} (g : Region n h) (b : i ≤ h)
    (p : 4 ≤ J) (q : J ≤ 15) (v : Visit n i J) (early : ∀ t < i, ¬ Visit n t J) :
    ∃ j u, j ≤ J ∧ j ≤ i ∧ 0 < u ∧ u < n ∧ iterar j u = iterar i n ∧
      512*u+951 ≤ 459*n := by
  obtain ⟨a,l⟩ := translate.mp g
  obtain ⟨j,u,e,d,y,x,f⟩ := v
  have here : Capas.Visita n i J := ⟨i,Nat.le_refl i,j,by omega,u,y,x,f⟩
  have before : ∀ t<i, ¬Capas.Visita n t J := by
    rintro t h' ⟨s,b',k,r,z,m,w,c⟩
    exact early s (by omega) ⟨k,z,by omega,by omega,m,w,c⟩
  obtain ⟨k,r,s,z,c,t,w,o,_⟩ := Fisica.primera a l b p q here before
  exact ⟨k,z,r,s,c,t,w,o⟩

def ReachesOne (n : Nat) : Prop := ∃ k, iterar k n = 1

theorem obstruction {n M h : Nat} (hn : 1 < n) (bad : ¬ReachesOne n)
    (least : ∀ m, 0 < m → m < n → ReachesOne m)
    (f : Balanced n h) (ceiling : ∀ i ≤ h, iterar i n ≤ M ∧ iterar i (n+1) ≤ M) :
    12*n+8 ≤ M := by
  have lower : ∀ i, 0 < iterar i n := by
    intro i
    induction i with
    | zero => rw [iterar]; omega
    | succ i ih =>
      rw [(AlturaVecinas.ultimo i n).1]
      unfold T
      split <;> omega
  have floor_n (i : Nat) : n ≤ iterar i n := by
    apply Nat.le_of_not_gt
    intro less
    obtain ⟨k,b⟩ := least _ (lower i) less
    exact bad ⟨i+k,by rw [sumar,b]⟩
  apply Nat.le_of_not_gt
  intro under
  obtain ⟨i,m,_,_,p,r,e,_⟩ := peak hn f (fun t a => ⟨floor_n t,ceiling t a⟩) under
  obtain ⟨k,b⟩ := least m p r
  cases k with
  | zero =>
    rw [iterar] at b
    subst m
    exact bad ⟨i+1,by rw [sumar,←e]; rfl⟩
  | succ k =>
    rw [iterar,e] at b
    exact bad ⟨i+k,by rw [sumar,b]⟩

#print axioms obstruction
#print axioms peak
#print axioms deadlines
#print axioms physical
#print axioms size
#print axioms Franjas.residuo
#print axioms Franjas.Capas.primerasVisitas
#print axioms Rotacion.bloques
#print axioms Rotacion.sitio
end Paper
