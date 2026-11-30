module

import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Additional exact identities and algebraic uniqueness lemma using the pinned Mathlib. -/

noncomputable def nominalPolynomialR (r : ℝ) : ℝ :=
  (447 : ℝ) / 400 * r ^ 2 - (3291 : ℝ) / 4000 * r - (9 : ℝ) / 100

noncomputable def nominalPsiR (r : ℝ) : ℝ := r / (r + (3 : ℝ) / 10)

noncomputable def nominalGammaR (r : ℝ) : ℝ :=
  ((11 : ℝ) / 20 * nominalPsiR r + (1 : ℝ) / 4) / ((9 : ℝ) / 20)

theorem nominal_polynomial_at_zero_negative_real : nominalPolynomialR 0 < 0 := by
  norm_num [nominalPolynomialR]

theorem nominal_polynomial_at_one_positive_real : nominalPolynomialR 1 > 0 := by
  norm_num [nominalPolynomialR]

theorem nominal_equilibrium_elimination_identity (r : ℝ) (hr : 0 ≤ r) :
    (9 : ℝ) / 20 * (r + (3 : ℝ) / 10) *
      ((6 : ℝ) / 5 * nominalGammaR r * (1 - r) - (7 : ℝ) / 20 * r) =
        -nominalPolynomialR r := by
  have hdenom : r + (3 : ℝ) / 10 ≠ 0 := by linarith
  unfold nominalGammaR nominalPsiR nominalPolynomialR
  field_simp [hdenom]
  ring

def quadraticR (A B C r : ℝ) : ℝ := A * r ^ 2 + B * r + C

theorem quadratic_has_at_most_one_nonnegative_root
    (A B C r s : ℝ) (hA : 0 < A) (hC : C < 0)
    (hr : 0 ≤ r) (hs : 0 ≤ s)
    (hpr : quadraticR A B C r = 0) (hps : quadraticR A B C s = 0) : r = s := by
  by_contra hne
  have hfactor : (r - s) * (A * (r + s) + B) = 0 := by
    unfold quadraticR at hpr hps
    nlinarith
  rcases mul_eq_zero.mp hfactor with hroot | hsum
  · exact hne (sub_eq_zero.mp hroot)
  · have hsum_mul : (A * (r + s) + B) * r = 0 := by rw [hsum]; ring
    have hprod : C = A * r * s := by
      unfold quadraticR at hpr
      nlinarith [hpr, hsum_mul]
    have hnonneg : 0 ≤ A * r * s := mul_nonneg (mul_nonneg (le_of_lt hA) hr) hs
    linarith

#print axioms nominal_polynomial_at_zero_negative_real
#print axioms nominal_polynomial_at_one_positive_real
#print axioms nominal_equilibrium_elimination_identity
#print axioms quadratic_has_at_most_one_nonnegative_root
