module

import Mathlib.Basic.Real.Basic
import Mathlib.Topology.MetricSpace.Basic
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

theorem schur_scalar_slope_identity
    (beta q k qprime kprime T : ℝ)
    (hq : q ≠ 0)
    (hk : k = T / q)
    (hkprime : kprime = (q - T * qprime) / q ^ 2) :
    beta * (k * qprime - 1) = -beta * q * kprime := by
  rw [hk, hkprime]
  field_simp [hq]
  ring

theorem fast_block_principal_minors_positive
    (u v g p z e : ℝ)
    (hu : 0 < u) (hv : 0 < v) (hg : 0 < g)
    (hp : 0 ≤ p) (hz : 0 ≤ z) (he : 0 ≤ e)
    (hcycle : p * z * e < u * v * g) :
    0 ≤ p ∧ 0 ≤ z ∧ 0 ≤ e ∧
      0 < u * v ∧ 0 < u * g ∧ 0 < v * g ∧
        0 < u * v * g - p * z * e := by
  refine ⟨hp, hz, he, mul_pos hu hv, mul_pos hu hg, mul_pos hv hg, ?_⟩
  linarith

def reconstructionClosure {U Y : Type} (observe : U → Y) (select : Y → U) (u : U) : U :=
  select (observe u)

theorem reconstruction_observation_preserving
    {U Y : Type} (observe : U → Y) (select : Y → U)
    (consistent : ∀ y, observe (select y) = y) (u : U) :
    observe (reconstructionClosure observe select u) = observe u := by
  exact consistent (observe u)

theorem reconstruction_idempotent_of_consistent
    {U Y : Type} (observe : U → Y) (select : Y → U)
    (consistent : ∀ y, observe (select y) = y) (u : U) :
    reconstructionClosure observe select
      (reconstructionClosure observe select u) =
      reconstructionClosure observe select u := by
  unfold reconstructionClosure
  rw [consistent (observe u)]

theorem metric_two_target_lower_bound
    {U : Type} [PseudoMetricSpace U] (u v w : U) :
    dist u v / 2 ≤ max (dist u w) (dist v w) := by
  have htriangle : dist u v ≤ dist u w + dist v w := by
    calc
      dist u v ≤ dist u w + dist w v := dist_triangle u w v
      _ = dist u w + dist v w := by rw [dist_comm w v]
  have hu : dist u w ≤ max (dist u w) (dist v w) := le_max_left _ _
  have hv : dist v w ≤ max (dist u w) (dist v w) := le_max_right _ _
  nlinarith

theorem indistinguishable_reconstruction_lower_bound
    {U Y : Type} [PseudoMetricSpace U] (observe : U → Y) (select : Y → U)
    (u v : U) (same_observation : observe u = observe v) :
    dist u v / 2 ≤ max
      (dist u (reconstructionClosure observe select u))
      (dist v (reconstructionClosure observe select v)) := by
  have same_reconstruction :
      reconstructionClosure observe select v =
        reconstructionClosure observe select u := by
    simp [reconstructionClosure, same_observation]
  rw [same_reconstruction]
  exact metric_two_target_lower_bound u v
    (reconstructionClosure observe select u)

/-! Boundary inequalities for the four-state endogenous candidate model.
The technology equation uses the algebraically equivalent (Tmax - T) / Tmax
form, which avoids placing a division in the upper-face calculation. -/

def endogenousRRate (a b T gamma R : ℝ) : ℝ :=
  a * gamma * T * (1 - R) - b * R

def endogenousPsiRate (c d R psi : ℝ) : ℝ :=
  c * R * (1 - psi) - d * psi

def endogenousGammaRate (e f g psi T gamma : ℝ) : ℝ :=
  e * psi + f * T - g * gamma

noncomputable def endogenousTechRate (alpha beta Tmax R psi T u : ℝ) : ℝ :=
  alpha * R * psi * (Tmax - T) / Tmax - beta * T + u

theorem endogenous_R_lower_face_inward
    (a T gamma : ℝ) (ha : 0 ≤ a) (hT : 0 ≤ T) (hgamma : 0 ≤ gamma) :
    0 ≤ endogenousRRate a 0 T gamma 0 := by
  have h1 : 0 ≤ a * gamma := mul_nonneg ha hgamma
  have h2 : 0 ≤ a * gamma * T := mul_nonneg h1 hT
  unfold endogenousRRate
  nlinarith

theorem endogenous_R_upper_face_inward
    (a b T gamma : ℝ) (hb : 0 < b) :
    endogenousRRate a b T gamma 1 < 0 := by
  unfold endogenousRRate
  norm_num
  exact hb

theorem endogenous_Psi_lower_face_inward
    (c R : ℝ) (hc : 0 ≤ c) (hR : 0 ≤ R) :
    0 ≤ endogenousPsiRate c 0 R 0 := by
  unfold endogenousPsiRate
  have h : 0 ≤ c * R := mul_nonneg hc hR
  nlinarith

theorem endogenous_Psi_upper_face_inward
    (c d R : ℝ) (hd : 0 < d) :
    endogenousPsiRate c d R 1 < 0 := by
  unfold endogenousPsiRate
  norm_num
  exact hd

theorem endogenous_Gamma_lower_face_inward
    (e f _g psi T : ℝ)
    (he : 0 ≤ e) (hf : 0 ≤ f) (hpsi : 0 ≤ psi) (hT : 0 ≤ T) :
    0 ≤ endogenousGammaRate e f _g psi T 0 := by
  unfold endogenousGammaRate
  have h1 : 0 ≤ e * psi := mul_nonneg he hpsi
  have h2 : 0 ≤ f * T := mul_nonneg hf hT
  linarith

theorem endogenous_Gamma_upper_face_inward
    (e f g psi T Tmax M : ℝ)
    (he : 0 ≤ e) (hf : 0 ≤ f) (hpsi : psi ≤ 1) (hT : T ≤ Tmax)
    (hbound : e + f * Tmax ≤ g * M) :
    endogenousGammaRate e f g psi T M ≤ 0 := by
  unfold endogenousGammaRate
  have hepsi : e * psi ≤ e := by nlinarith
  have hfT : f * T ≤ f * Tmax := mul_le_mul_of_nonneg_left hT hf
  linarith

theorem endogenous_T_lower_face_inward
    (alpha beta Tmax R psi u : ℝ)
    (halpha : 0 ≤ alpha) (hTmax : 0 < Tmax)
    (hR : 0 ≤ R) (hpsi : 0 ≤ psi) (hu : 0 ≤ u) :
    0 ≤ endogenousTechRate alpha beta Tmax R psi 0 u := by
  have h1 : 0 ≤ alpha * R := mul_nonneg halpha hR
  have h2 : 0 ≤ alpha * R * psi := mul_nonneg h1 hpsi
  have hcancel : alpha * R * psi * Tmax / Tmax = alpha * R * psi := by
    field_simp [ne_of_gt hTmax]
  unfold endogenousTechRate
  simpa [hcancel] using add_nonneg h2 hu

theorem endogenous_T_upper_face_inward
    (alpha beta Tmax R psi u : ℝ)
    (hTmax : 0 < Tmax) (hu : u ≤ beta * Tmax) :
    endogenousTechRate alpha beta Tmax R psi Tmax u ≤ 0 := by
  have hneq : Tmax ≠ 0 := ne_of_gt hTmax
  have hzero : alpha * R * psi * (Tmax - Tmax) / Tmax = 0 := by simp [hneq]
  unfold endogenousTechRate
  rw [hzero]
  simp
  linarith

#print axioms nominal_polynomial_at_zero_negative_real
#print axioms nominal_polynomial_at_one_positive_real
#print axioms nominal_equilibrium_elimination_identity
#print axioms quadratic_has_at_most_one_nonnegative_root
#print axioms schur_scalar_slope_identity
#print axioms fast_block_principal_minors_positive
#print axioms reconstruction_observation_preserving
#print axioms reconstruction_idempotent_of_consistent
#print axioms metric_two_target_lower_bound
#print axioms indistinguishable_reconstruction_lower_bound
#print axioms endogenous_R_lower_face_inward
#print axioms endogenous_R_upper_face_inward
#print axioms endogenous_Psi_lower_face_inward
#print axioms endogenous_Psi_upper_face_inward
#print axioms endogenous_Gamma_lower_face_inward
#print axioms endogenous_Gamma_upper_face_inward
#print axioms endogenous_T_lower_face_inward
#print axioms endogenous_T_upper_face_inward
