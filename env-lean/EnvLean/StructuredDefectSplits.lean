import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Structured defect splits

A product coordinate for a release map supplies sections and identifies every
fiber with one defect type.  The factor and coefficient examples below are
explicit coordinates; the theorem does not manufacture or canonically choose
such a coordinate for an arbitrary surjection.
-/

namespace EnvLean.StructuredDefectSplits

open Function

variable {A S D : Type*}

structure ProductCoordinate (q : A → S) (D : Type*) where
  equiv : A ≃ S × D
  release_eq : ∀ a, (equiv a).1 = q a

def sectionAt (q : A → S) (split : ProductCoordinate q D) (d : D) : S → A :=
  fun s => split.equiv.symm (s, d)

theorem sectionAt_rightInverse (q : A → S) (split : ProductCoordinate q D)
    (d : D) : RightInverse (sectionAt q split d) q := by
  intro s
  calc
    q (sectionAt q split d s) =
        (split.equiv (sectionAt q split d s)).1 :=
      (split.release_eq (sectionAt q split d s)).symm
    _ = s := by simp [sectionAt]

theorem sectionAt_injective (q : A → S) (split : ProductCoordinate q D)
    (d : D) : Injective (sectionAt q split d) :=
  (sectionAt_rightInverse q split d).injective

/-- A supplied product coordinate, unlike a mere section, identifies every
fiber with the same defect type. -/
def fiberEquivDefect (q : A → S) (split : ProductCoordinate q D) (s : S) :
    {a : A // q a = s} ≃ D where
  toFun a := (split.equiv a.1).2
  invFun d := ⟨sectionAt q split d s, sectionAt_rightInverse q split d s⟩
  left_inv a := by
    apply Subtype.ext
    apply split.equiv.injective
    have hpair : split.equiv a.1 = (s, (split.equiv a.1).2) := by
      apply Prod.ext
      · exact (split.release_eq a.1).trans a.2
      · rfl
    simpa [sectionAt] using hpair.symm
  right_inv d := by
    simp [sectionAt]

abbrev F3 := ZMod 3

@[ext] structure FreshInput where
  xLeft : F3
  y : F3
  xRight : F3
  z : F3
deriving DecidableEq

@[ext] structure NamedBase where
  x : F3
  y : F3
  z : F3
deriving DecidableEq

def factorForward (r : FreshInput) : NamedBase × F3 :=
  (⟨r.xLeft, r.y, r.z⟩, r.xRight - r.xLeft)

def factorInverse (p : NamedBase × F3) : FreshInput :=
  ⟨p.1.x, p.1.y, p.1.x + p.2, p.1.z⟩

/-- Ordered fresh occurrences split into the left-anchored named base and
their additive difference. -/
def factorEquiv : FreshInput ≃ NamedBase × F3 where
  toFun := factorForward
  invFun := factorInverse
  left_inv r := by
    ext <;> simp [factorForward, factorInverse]
  right_inv p := by
    rcases p with ⟨base, defect⟩
    ext <;> simp [factorForward, factorInverse]

def factorRelease (r : FreshInput) : NamedBase :=
  ⟨r.xLeft, r.y, r.z⟩

def factorProductCoordinate : ProductCoordinate factorRelease F3 where
  equiv := factorEquiv
  release_eq _ := rfl

/-- The correction subtracted from the raw fresh output is exactly what
restores the named distributivity output. -/
theorem factor_corrected_output (r : FreshInput) :
    r.xLeft * r.y + r.xRight * r.z -
        (r.xRight - r.xLeft) * r.z = r.xLeft * (r.y + r.z) := by
  ring

abbrev F2 := ZMod 2

@[ext] structure Tail3 where
  b1 : F2
  b2 : F2
  b3 : F2
deriving DecidableEq

@[ext] structure Bits4 where
  b0 : F2
  b1 : F2
  b2 : F2
  b3 : F2
deriving DecidableEq

def bit4Equiv : Bits4 ≃ F2 × Tail3 where
  toFun v := (v.b0, ⟨v.b1, v.b2, v.b3⟩)
  invFun p := ⟨p.1, p.2.b1, p.2.b2, p.2.b3⟩
  left_inv v := by ext <;> rfl
  right_inv p := by rcases p with ⟨head, tail⟩; ext <;> rfl

@[ext] structure Tail2 where
  b1 : F2
  b2 : F2
deriving DecidableEq

@[ext] structure Bits3 where
  b0 : F2
  b1 : F2
  b2 : F2
deriving DecidableEq

def bit3Equiv : Bits3 ≃ F2 × Tail2 where
  toFun v := (v.b0, ⟨v.b1, v.b2⟩)
  invFun p := ⟨p.1, p.2.b1, p.2.b2⟩
  left_inv v := by ext <;> rfl
  right_inv p := by rcases p with ⟨head, tail⟩; ext <;> rfl

end EnvLean.StructuredDefectSplits
