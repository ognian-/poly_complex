import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 1087: correction cocycles and additive extensions

This file independently formalizes the anonymous Work 1086 candidate.  It
does not formalize Frobenius--Witt cotangent complexes, perfectoid rings, or
the source papers.
-/

namespace EnvLean.CorrectionCocycleExtension

def IsCorrectionCocycle {A M : Type*} [Add A] [Add M]
    (C : A → A → M) : Prop :=
  ∀ a b c, C a b + C (a + b) c = C b c + C a (b + c)

def IsNormalized {A M : Type*} [Zero A] [Zero M]
    (C : A → A → M) : Prop :=
  (∀ a, C 0 a = 0) ∧ (∀ a, C a 0 = 0)

def IsSymmetric {A M : Type*} (C : A → A → M) : Prop :=
  ∀ a b, C a b = C b a

def correctedAdd {A M : Type*} [Add A] [AddGroup M]
    (C : A → A → M) (u v : A × M) : A × M :=
  (u.1 + v.1, u.2 + v.2 - C u.1 v.1)

def directAdd {A M : Type*} [Add A] [Add M]
    (u v : A × M) : A × M :=
  (u.1 + v.1, u.2 + v.2)

theorem correctedAdd_associative_of_cocycle
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (C : A → A → M) (hC : IsCorrectionCocycle C) :
    ∀ u v w, correctedAdd C (correctedAdd C u v) w =
      correctedAdd C u (correctedAdd C v w) := by
  intro u v w
  apply Prod.ext
  · simp [correctedAdd, add_assoc]
  · have hneg :
        -C u.1 v.1 - C (u.1 + v.1) w.1 =
          -C v.1 w.1 - C u.1 (v.1 + w.1) := by
      have h := hC u.1 v.1 w.1
      calc
        -C u.1 v.1 - C (u.1 + v.1) w.1 =
            -(C u.1 v.1 + C (u.1 + v.1) w.1) := by abel
        _ = -(C v.1 w.1 + C u.1 (v.1 + w.1)) := by rw [h]
        _ = -C v.1 w.1 - C u.1 (v.1 + w.1) := by abel
    change (u.2 + v.2 - C u.1 v.1) + w.2 - C (u.1 + v.1) w.1 =
      u.2 + (v.2 + w.2 - C v.1 w.1) - C u.1 (v.1 + w.1)
    calc
      (u.2 + v.2 - C u.1 v.1) + w.2 - C (u.1 + v.1) w.1 =
          u.2 + v.2 + w.2 + (-C u.1 v.1 - C (u.1 + v.1) w.1) := by abel
      _ = u.2 + v.2 + w.2 + (-C v.1 w.1 - C u.1 (v.1 + w.1)) := by rw [hneg]
      _ = u.2 + (v.2 + w.2 - C v.1 w.1) - C u.1 (v.1 + w.1) := by abel

theorem cocycle_of_correctedAdd_associative
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (C : A → A → M)
    (h : ∀ u v w, correctedAdd C (correctedAdd C u v) w =
      correctedAdd C u (correctedAdd C v w)) :
    IsCorrectionCocycle C := by
  intro a b c
  have hs := congrArg Prod.snd (h (a, 0) (b, 0) (c, 0))
  simp only [correctedAdd, add_zero, zero_add] at hs
  have hneg :
      -(C a b + C (a + b) c) = -(C b c + C a (b + c)) := by
    calc
      -(C a b + C (a + b) c) = -C a b - C (a + b) c := by abel
      _ = -C b c - C a (b + c) := by simpa using hs
      _ = -(C b c + C a (b + c)) := by abel
  exact neg_injective hneg

theorem correctedAdd_associative_iff_cocycle
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (C : A → A → M) :
    (∀ u v w, correctedAdd C (correctedAdd C u v) w =
      correctedAdd C u (correctedAdd C v w)) ↔ IsCorrectionCocycle C := by
  exact ⟨cocycle_of_correctedAdd_associative C,
    correctedAdd_associative_of_cocycle C⟩

theorem correctedAdd_left_identity_iff
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (C : A → A → M) :
    (∀ u, correctedAdd C (0, 0) u = u) ↔ (∀ a, C 0 a = 0) := by
  constructor
  · intro h a
    have hs := congrArg Prod.snd (h (a, 0))
    simp [correctedAdd] at hs
    exact hs
  · intro h u
    apply Prod.ext <;> simp [correctedAdd, h]

theorem correctedAdd_right_identity_iff
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (C : A → A → M) :
    (∀ u, correctedAdd C u (0, 0) = u) ↔ (∀ a, C a 0 = 0) := by
  constructor
  · intro h a
    have hs := congrArg Prod.snd (h (a, 0))
    simp [correctedAdd] at hs
    exact hs
  · intro h u
    apply Prod.ext <;> simp [correctedAdd, h]

theorem correctedAdd_zero_iff_normalized
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (C : A → A → M) :
    ((∀ u, correctedAdd C (0, 0) u = u) ∧
      (∀ u, correctedAdd C u (0, 0) = u)) ↔ IsNormalized C := by
  rw [IsNormalized, correctedAdd_left_identity_iff,
    correctedAdd_right_identity_iff]

theorem correctedAdd_commutative_iff_symmetric
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (C : A → A → M) :
    (∀ u v, correctedAdd C u v = correctedAdd C v u) ↔ IsSymmetric C := by
  constructor
  · intro h a b
    have hs := congrArg Prod.snd (h (a, 0) (b, 0))
    simp only [correctedAdd, add_zero] at hs
    exact neg_injective (by simpa only [zero_sub] using hs)
  · intro h u v
    apply Prod.ext
    · simp [correctedAdd, add_comm]
    · simp only [correctedAdd]
      rw [h u.1 v.1]
      abel

def coboundary {A M : Type*} [Add A] [AddGroup M]
    (q : A → M) (a b : A) : M :=
  q (a + b) - q a - q b

theorem coboundary_is_cocycle
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (q : A → M) : IsCorrectionCocycle (coboundary q) := by
  intro a b c
  simp only [coboundary]
  rw [add_assoc a b c]
  abel

def gauge {A M : Type*} [Add M] (q : A → M) (u : A × M) : A × M :=
  (u.1, u.2 + q u.1)

def ungauge {A M : Type*} [AddGroup M] (q : A → M) (u : A × M) : A × M :=
  (u.1, u.2 - q u.1)

theorem gauge_intertwines_coboundary
    {A M : Type*} [AddCommGroup A] [AddCommGroup M]
    (q : A → M) (u v : A × M) :
    gauge q (correctedAdd (coboundary q) u v) =
      directAdd (gauge q u) (gauge q v) := by
  apply Prod.ext
  · simp [gauge, correctedAdd, directAdd]
  · simp only [gauge, correctedAdd, directAdd, coboundary]
    abel

theorem ungauge_gauge
    {A M : Type*} [AddCommGroup M]
    (q : A → M) (u : A × M) : ungauge q (gauge q u) = u := by
  apply Prod.ext <;> simp [ungauge, gauge]

theorem gauge_ungauge
    {A M : Type*} [AddCommGroup M]
    (q : A → M) (u : A × M) : gauge q (ungauge q u) = u := by
  apply Prod.ext <;> simp [ungauge, gauge]

def p3Correction (a b : ℤ) : ℤ := a * b * (a + b)

theorem p3Correction_is_cocycle : IsCorrectionCocycle p3Correction := by
  intro a b c
  simp only [p3Correction]
  ring

theorem p3Correction_minus_orientation_fails :
    p3Correction 0 1 - p3Correction (0 + 1) 1 ≠
      p3Correction 1 1 - p3Correction 0 (1 + 1) := by
  norm_num [p3Correction]

def p2Correction (a b : ZMod 2) : ZMod 2 := a * b

theorem p2Correction_not_coboundary (q : ZMod 2 → ZMod 2) :
    ¬ ∀ a b, p2Correction a b = coboundary q a b := by
  intro h
  have h00 := h 0 0
  have h11 := h 1 1
  norm_num [p2Correction, coboundary] at h00 h11
  have htwo : (2 : ZMod 2) = 0 := by decide
  have hdouble (x : ZMod 2) : x + x = 0 := by
    calc
      x + x = (2 : ZMod 2) * x := by ring
      _ = 0 := by rw [htwo]; simp
  rw [htwo, ← h00] at h11
  have : (1 : ZMod 2) = 0 := by
    calc
      1 = 0 - q 1 - q 1 := h11
      _ = -(q 1 + q 1) := by abel
      _ = 0 := by rw [hdouble]; simp
  exact one_ne_zero this

end EnvLean.CorrectionCocycleExtension
