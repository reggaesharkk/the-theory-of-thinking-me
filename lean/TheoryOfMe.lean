import Lean

/-! A small core-Lean certificate. The complete Mathlib project is pinned in
lean-toolchain and lakefile.toml; this file deliberately needs only Lean core,
so it can be checked without downloading Mathlib. -/

def nominalPolynomial (r : Int) : Int := 4470 * r * r - 3291 * r - 360

theorem nominal_polynomial_at_zero_negative : nominalPolynomial 0 < 0 := by
  decide

theorem nominal_polynomial_at_one_positive : nominalPolynomial 1 > 0 := by
  decide

theorem distributive_four_term_identity (a b c d : Nat) :
    (a + b) * (c + d) = a * c + a * d + b * c + b * d := by
  calc
    (a + b) * (c + d) = a * (c + d) + b * (c + d) := Nat.add_mul _ _ _
    _ = (a * c + a * d) + (b * c + b * d) := by rw [Nat.mul_add, Nat.mul_add]
    _ = (a * c + a * d + b * c) + b * d :=
      (Nat.add_assoc (a * c + a * d) (b * c) (b * d)).symm
    _ = a * c + a * d + b * c + b * d := rfl

#print axioms nominal_polynomial_at_zero_negative
#print axioms nominal_polynomial_at_one_positive
#print axioms distributive_four_term_identity
