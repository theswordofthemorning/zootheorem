import CodexBPromedioSigno
namespace CodexBAlternancia
open CodexBPromedioSigno Filter Topology Finset
noncomputable section
variable {f g : ℕ → ℝ} {a b : ℕ}
theorem estrecha (u : ∀ n, |f n|≤1) {k : ℕ} (p : 0<k)
    (l : 0<b) (e : b≤a) (q : k*a≤(k+1)*b) (n : ℕ) (v : 0<n) :
    |media f (a*n)-media f (b*n)|≤2/(k:ℝ) := by
  apply (diferencia u (Nat.mul_pos l v) (Nat.mul_le_mul_right n e)).trans
  have t : (k:ℝ)*(a*n:ℕ)≤(k+1:ℝ)*(b*n:ℕ) := by
    exact_mod_cast (show k*(a*n)≤(k+1)*(b*n) by
      rw [←Nat.mul_assoc,←Nat.mul_assoc];exact Nat.mul_le_mul_right n q)
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  linarith

end
end CodexBAlternancia
#print axioms CodexBAlternancia.estrecha
