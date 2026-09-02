import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 755: formal spine for geometric inside/outside charts

This file formalizes only the generic laws reconstructed after blind search:
descent through fibres, relational composition, semantic spans, signed total
differentials, oriented cycle boundaries, a Plücker relation, and residual
metric energy.  Recognition counts and geometric realization remain in the
independent executable checker.
-/

namespace EnvLean.GeometricInsideOutside

section Descent

variable {X Y Z : Type*}

def FiberConstant (q : X → Y) (h : X → Z) : Prop :=
  ∀ ⦃x x' : X⦄, q x = q x' → h x = h x'

theorem factor_fiberConstant (q : X → Y) (h : X → Z) (k : Y → Z)
    (factor : h = k ∘ q) : FiberConstant q h := by
  intro x x' equality
  rw [factor]
  simp only [Function.comp_apply, equality]

theorem descend_of_section (q : X → Y) (h : X → Z) (lift : Y → X)
    (rightInverse : Function.RightInverse lift q)
    (constant : FiberConstant q h) :
    h = (h ∘ lift) ∘ q := by
  funext x
  simp only [Function.comp_apply]
  exact (constant (rightInverse (q x))).symm

def graphRel (q : X → Y) : Y → X → Prop :=
  fun y x => q x = y

theorem graphRel_recovers (q : X → Y) (x : X) : graphRel q (q x) x := by
  rfl

end Descent

section Relations

variable {A B C D S : Type*}

def relComp (r : A → B → Prop) (s : B → C → Prop) : A → C → Prop :=
  fun a c => ∃ b, r a b ∧ s b c

theorem relComp_assoc (r : A → B → Prop) (s : B → C → Prop)
    (t : C → D → Prop) :
    relComp (relComp r s) t = relComp r (relComp s t) := by
  funext a d
  apply propext
  constructor
  · rintro ⟨c, ⟨b, hab, hbc⟩, hcd⟩
    exact ⟨b, hab, ⟨c, hbc, hcd⟩⟩
  · rintro ⟨b, hab, ⟨c, hbc, hcd⟩⟩
    exact ⟨c, ⟨b, hab, hbc⟩, hcd⟩

def SemanticallyCommutes (r : A → B → Prop) (left : A → S)
    (right : B → S) : Prop :=
  ∀ ⦃a b⦄, r a b → left a = right b

theorem semanticSpan_comp
    (r : A → B → Prop) (s : B → C → Prop)
    (aSem : A → S) (bSem : B → S) (cSem : C → S)
    (hr : SemanticallyCommutes r aSem bSem)
    (hs : SemanticallyCommutes s bSem cSem) :
    SemanticallyCommutes (relComp r s) aSem cSem := by
  intro a c relation
  rcases relation with ⟨b, hab, hbc⟩
  exact (hr hab).trans (hs hbc)

end Relations

section DoubleComplex

variable {M : Type*} [AddCommGroup M]

/-- Coordinate form of the cancellation in
`D = ∂ + (-1)^p d` once both squares vanish and the two maps commute. -/
theorem signedTotalSquare (relativeSquare relativeInternal
    internalRelative internalSquare : M)
    (hRelative : relativeSquare = 0)
    (hInternal : internalSquare = 0)
    (hCommute : relativeInternal = internalRelative) :
    relativeSquare + relativeInternal - internalRelative - internalSquare = 0 := by
  rw [hRelative, hInternal, hCommute]
  simp

end DoubleComplex

section OrientedBoundaries

variable {R : Type*} [AddCommGroup R]

theorem orientedTriangleBoundary (a b c : R) :
    (b - a) + (c - b) + (a - c) = 0 := by
  abel

theorem orientedSquareBoundary (a b c d : R) :
    (b - a) + (c - b) + (d - c) + (a - d) = 0 := by
  abel

end OrientedBoundaries

section Pluecker

variable {R : Type*} [CommRing R]

def det2 (x₁ y₁ x₂ y₂ : R) : R := x₁ * y₂ - x₂ * y₁

theorem plueckerFour
    (x₁ y₁ x₂ y₂ x₃ y₃ x₄ y₄ : R) :
    det2 x₁ y₁ x₂ y₂ * det2 x₃ y₃ x₄ y₄
      - det2 x₁ y₁ x₃ y₃ * det2 x₂ y₂ x₄ y₄
      + det2 x₁ y₁ x₄ y₄ * det2 x₂ y₂ x₃ y₃ = 0 := by
  simp [det2]
  ring

theorem orthogonalSectionExcess (base residual : R)
    (orthogonal : base * residual = 0) :
    (base + residual) * (base + residual) - base * base =
      residual * residual := by
  calc
    (base + residual) * (base + residual) - base * base =
        2 * (base * residual) + residual * residual := by ring
    _ = residual * residual := by rw [orthogonal]; ring

end Pluecker

end EnvLean.GeometricInsideOutside
