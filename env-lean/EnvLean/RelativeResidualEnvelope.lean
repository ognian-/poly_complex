import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 1045: the finite residual-envelope spine

This file formalizes the additive theorem reconstructed after blind search:
four independently typed residuals can be retained in a finite biproduct-like
product, their projections are separating, and simultaneous vanishing is
coordinatewise vanishing.  A block energy is zero exactly when every
positive component energy is zero.

It does not identify the four residual species, formalize analytic EML
continuation, construct higher cells, or prove perfectoid/Kähler descent.
-/

namespace EnvLean.RelativeResidualEnvelope

/-- A finite residual envelope.  The four type parameters deliberately remain
distinct even when some realizations happen to use the same abelian group. -/
abbrev Envelope (A B C D : Type*) := A × (B × (C × D))

def pack {A B C D : Type*} (a : A) (b : B) (c : C) (d : D) :
    Envelope A B C D :=
  (a, (b, (c, d)))

def project₁ {A B C D : Type*} (x : Envelope A B C D) : A := x.1
def project₂ {A B C D : Type*} (x : Envelope A B C D) : B := x.2.1
def project₃ {A B C D : Type*} (x : Envelope A B C D) : C := x.2.2.1
def project₄ {A B C D : Type*} (x : Envelope A B C D) : D := x.2.2.2

@[simp] theorem project₁_pack {A B C D : Type*} (a : A) (b : B) (c : C) (d : D) :
    project₁ (pack a b c d) = a := rfl

@[simp] theorem project₂_pack {A B C D : Type*} (a : A) (b : B) (c : C) (d : D) :
    project₂ (pack a b c d) = b := rfl

@[simp] theorem project₃_pack {A B C D : Type*} (a : A) (b : B) (c : C) (d : D) :
    project₃ (pack a b c d) = c := rfl

@[simp] theorem project₄_pack {A B C D : Type*} (a : A) (b : B) (c : C) (d : D) :
    project₄ (pack a b c d) = d := rfl

/-- The four projections jointly reconstruct the envelope. -/
theorem projections_reconstruct {A B C D : Type*} (x : Envelope A B C D) :
    pack (project₁ x) (project₂ x) (project₃ x) (project₄ x) = x := by
  rcases x with ⟨a, b, c, d⟩
  rfl

/-- Hence the projections are jointly separating. -/
theorem projections_separate {A B C D : Type*} {x y : Envelope A B C D}
    (h₁ : project₁ x = project₁ y) (h₂ : project₂ x = project₂ y)
    (h₃ : project₃ x = project₃ y) (h₄ : project₄ x = project₄ y) : x = y := by
  rw [← projections_reconstruct x, ← projections_reconstruct y]
  simp [h₁, h₂, h₃, h₄]

section Zero

variable {A B C D X : Type*} [Zero A] [Zero B] [Zero C] [Zero D]

/-- The zero of the finite envelope is detected coordinatewise. -/
theorem pack_eq_zero_iff (a : A) (b : B) (c : C) (d : D) :
    pack a b c d = 0 ↔ a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  simp [pack]

/-- A joint obstruction is data in every coordinate, not a scalar sum. -/
def jointResidual (f : X → A) (g : X → B) (h : X → C) (k : X → D) (x : X) :
    Envelope A B C D :=
  pack (f x) (g x) (h x) (k x)

/-- Simultaneous gluing succeeds exactly when all four independent residuals
vanish. -/
theorem jointResidual_eq_zero_iff (f : X → A) (g : X → B) (h : X → C)
    (k : X → D) (x : X) :
    jointResidual f g h k x = 0 ↔
      f x = 0 ∧ g x = 0 ∧ h x = 0 ∧ k x = 0 := by
  exact pack_eq_zero_iff (f x) (g x) (h x) (k x)

omit [Zero A] in
/-- The first coordinate injection is recovered by its own projection. -/
theorem first_injection_retract (a : A) :
    project₁ (pack a (0 : B) (0 : C) (0 : D)) = a := rfl

omit [Zero A] in
/-- Another projection sees no first-coordinate residual. -/
theorem second_separates_first (a : A) :
    project₂ (pack a (0 : B) (0 : C) (0 : D)) = 0 := rfl

end Zero

section Energy

variable {A B C D : Type*}

def blockEnergy (eA : A → ℝ) (eB : B → ℝ) (eC : C → ℝ) (eD : D → ℝ)
    (x : Envelope A B C D) : ℝ :=
  eA (project₁ x) + eB (project₂ x) + eC (project₃ x) + eD (project₄ x)

/-- Positive component metrics keep the residual coordinates separated: the
block energy vanishes exactly at the joint zero. -/
theorem blockEnergy_eq_zero_iff [Zero A] [Zero B] [Zero C] [Zero D]
    (eA : A → ℝ) (eB : B → ℝ) (eC : C → ℝ) (eD : D → ℝ)
    (hA : ∀ a, 0 ≤ eA a) (hB : ∀ b, 0 ≤ eB b)
    (hC : ∀ c, 0 ≤ eC c) (hD : ∀ d, 0 ≤ eD d)
    (zA : ∀ a, eA a = 0 ↔ a = 0) (zB : ∀ b, eB b = 0 ↔ b = 0)
    (zC : ∀ c, eC c = 0 ↔ c = 0) (zD : ∀ d, eD d = 0 ↔ d = 0)
    (a : A) (b : B) (c : C) (d : D) :
    blockEnergy eA eB eC eD (pack a b c d) = 0 ↔
      a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  constructor
  · intro h
    have ha : eA a = 0 := by
      dsimp [blockEnergy, pack, project₁, project₂, project₃, project₄] at h
      nlinarith [hA a, hB b, hC c, hD d]
    have hb : eB b = 0 := by
      dsimp [blockEnergy, pack, project₁, project₂, project₃, project₄] at h
      nlinarith [hA a, hB b, hC c, hD d]
    have hc : eC c = 0 := by
      dsimp [blockEnergy, pack, project₁, project₂, project₃, project₄] at h
      nlinarith [hA a, hB b, hC c, hD d]
    have hd : eD d = 0 := by
      dsimp [blockEnergy, pack, project₁, project₂, project₃, project₄] at h
      nlinarith [hA a, hB b, hC c, hD d]
    exact ⟨(zA a).mp ha, (zB b).mp hb, (zC c).mp hc, (zD d).mp hd⟩
  · rintro ⟨rfl, rfl, rfl, rfl⟩
    simp [blockEnergy, (zA 0).mpr rfl, (zB 0).mpr rfl,
      (zC 0).mpr rfl, (zD 0).mpr rfl]

end Energy

end EnvLean.RelativeResidualEnvelope

#print axioms EnvLean.RelativeResidualEnvelope.projections_separate
#print axioms EnvLean.RelativeResidualEnvelope.jointResidual_eq_zero_iff
#print axioms EnvLean.RelativeResidualEnvelope.blockEnergy_eq_zero_iff
