import CodexBReparte
open Finset
noncomputable section
namespace Auditoria.Arbol
def acum (f : ℕ → ℝ) (n : ℕ) := ∑ i ∈ range n, f i
def trozo (f : ℕ → ℝ) (a b : ℕ) := acum f b - acum f a
lemma trozo_suma (g : ℕ → ℝ) {a b : ℕ} (h : a ≤ b) :
    trozo g a b = ∑ i ∈ Ico a b, g i := (sum_Ico_eq_sub g h).symm
end Auditoria.Arbol
end

namespace CodexBPromedioSigno
open Auditoria.Arbol
noncomputable section
variable {f g : ℕ → ℝ} {a b : ℕ}

def media (f : ℕ → ℝ) (N : ℕ) := acum f N/(N:ℝ)

theorem diferencia (l : ∀ i, |f i|≤1) (v : 0<a) (e : a≤b) :
    |media f b-media f a|≤2*((b:ℝ)-a)/a := by
  have p : 0<(a:ℝ) := by exact_mod_cast v
  have q : (a:ℝ)≤b := by exact_mod_cast e
  have h : 0<(b:ℝ) := p.trans_le q
  have u (s : Finset ℕ) : |∑ i ∈ s, f i|≤(#s:ℝ) :=
    (abs_sum_le_sum_abs _ _).trans ((sum_le_card_nsmul _ _ 1 (fun i _=>l i)).trans_eq (by simp))
  have t : |acum f b-acum f a|≤(b:ℝ)-a := by
    rw [←trozo,trozo_suma f e]
    simpa only [Nat.card_Ico,Nat.cast_sub e] using u (Ico a b)
  have g : |acum f a|≤(a:ℝ) := by simpa [acum] using u (range a)
  unfold media
  calc
    _ = |((a:ℝ)*(acum f b-acum f a)-((b:ℝ)-a)*acum f a)/(b*a:ℝ)| := by
      congr 1;field_simp;ring
    _ ≤ (a*((b:ℝ)-a)+((b:ℝ)-a)*a)/(b*a:ℝ) := by
      rw [abs_div,abs_of_pos (mul_pos h p)]
      apply div_le_div_of_nonneg_right _ (by positivity)
      apply (abs_sub _ _).trans
      rw [abs_mul,abs_mul,abs_of_pos p,abs_of_nonneg (sub_nonneg.mpr q)]
      exact add_le_add (mul_le_mul_of_nonneg_left t p.le)
        (mul_le_mul_of_nonneg_left g (sub_nonneg.mpr q))
    _ ≤ _ := by
      rw [div_le_div_iff₀ (by positivity) p]
      nlinarith only [mul_nonneg (sq_nonneg ((b:ℝ)-a)) p.le]

end
end CodexBPromedioSigno
#print axioms CodexBPromedioSigno.diferencia
