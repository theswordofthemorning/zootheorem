import CodexBMediaProgresion
/- The hypotheses here are mean regularity and the two branch identities.
   The paper supplies them for relative phases using balanced coalescence. -/
namespace CodexBDensidadGao
open CodexBMediaProgresion
variable {F : ℕ → ℕ → ℝ} {c : ℕ}
structure Reloj (c : ℕ) (F : ℕ → ℕ → ℝ) : Prop where
  acotado : ∀ i n, 0 ≤ F i n ∧ F i n ≤ 1
  suave : ∀ i, Suave (F i)
  par : ∀ i n, F i (2*n) = F (i+1) n
  otro : ∀ i n, F i (2*n+1) = F (i+c+1) (3*n+2)
theorem regular (h : Reloj c F) (i : ℕ) : Suave (F i) := h.suave i
theorem doble (h : Reloj c F) (i n : ℕ) : F i (2*n)=F (i+1) n := h.par i n
theorem impar (h : Reloj c F) (i n : ℕ) :
    F i (2*n+1)=F (i+c+1) (3*n+2) := h.otro i n
end CodexBDensidadGao
#print axioms CodexBDensidadGao.regular
#print axioms CodexBDensidadGao.doble
#print axioms CodexBDensidadGao.impar
