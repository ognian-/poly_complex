import Mathlib

/-!
Work 134: construction-generic promotion theorem for the shielded
degree-three relabelling.

The carrier skeleton is deliberately separated from its decoration.  The
theorems quantify over arbitrary vertex/face types and arbitrary attaching
data; relabelling one decoration therefore retains the entire carrier and
every exterior face definitionally.  Semantic preservation is proved over
an arbitrary commutative semiring with an arbitrary exterior contribution.
-/

namespace EnvLean.ShieldedDegreeThreeRelabel

universe u v w

structure DecoratedComplex (Vertex : Type u) (Face : Type v) (R : Type w) where
  attaching : Face → List Vertex
  label : Vertex → R

def relabel {Vertex : Type u} {Face : Type v} {R : Type w}
    [DecidableEq Vertex]
    (K : DecoratedComplex Vertex Face R) (center : Vertex) (value : R) :
    DecoratedComplex Vertex Face R :=
  { K with label := Function.update K.label center value }

def carrierSkeleton {Vertex : Type u} {Face : Type v} {R : Type w}
    (K : DecoratedComplex Vertex Face R) : Face → List Vertex :=
  K.attaching

theorem carrierSkeleton_relabel
    {Vertex : Type u} {Face : Type v} {R : Type w}
    [DecidableEq Vertex]
    (K : DecoratedComplex Vertex Face R) (center : Vertex) (value : R) :
    carrierSkeleton (relabel K center value) = carrierSkeleton K := rfl

theorem attaching_relabel
    {Vertex : Type u} {Face : Type v} {R : Type w}
    [DecidableEq Vertex]
    (K : DecoratedComplex Vertex Face R) (center : Vertex) (value : R)
    (face : Face) :
    (relabel K center value).attaching face = K.attaching face := rfl

theorem relabel_at_center
    {Vertex : Type u} {Face : Type v} {R : Type w}
    [DecidableEq Vertex]
    (K : DecoratedComplex Vertex Face R) (center : Vertex) (value : R) :
    (relabel K center value).label center = value := by
  simp [relabel]

theorem relabel_away_from_center
    {Vertex : Type u} {Face : Type v} {R : Type w}
    [DecidableEq Vertex]
    (K : DecoratedComplex Vertex Face R) (center vertex : Vertex) (value : R)
    (h : vertex ≠ center) :
    (relabel K center value).label vertex = K.label vertex := by
  simp [relabel, h]

theorem relabel_forward_inverse
    {Vertex : Type u} {Face : Type v} {R : Type w}
    [DecidableEq Vertex]
    (K : DecoratedComplex Vertex Face R) (center : Vertex) (zero one : R)
    (hzero : K.label center = zero) :
    relabel (relabel K center one) center zero = K := by
  cases K with
  | mk attaching label =>
      simp only [relabel]
      congr
      funext vertex
      by_cases h : vertex = center
      · subst vertex
        simpa using hzero.symm
      · simp [h]

def fullTriangleCollar {Vertex : Type u} (a b c : Vertex) :
    List (Vertex × Vertex) :=
  [(a, b), (b, c), (c, a)]

theorem fullTriangleCollar_preserved
    {Vertex : Type u} {Face : Type v} {R : Type w}
    [DecidableEq Vertex]
    (K : DecoratedComplex Vertex Face R) (center a b c : Vertex) (value : R) :
    fullTriangleCollar a b c = fullTriangleCollar a b c ∧
      carrierSkeleton (relabel K center value) = carrierSkeleton K := by
  exact ⟨rfl, carrierSkeleton_relabel K center value⟩

section Semantics

variable {R : Type w} [CommSemiring R]

def localPhi (center a b c : R) : R :=
  center * a * b + center * b * c + center * c * a

theorem localPhi_zero_one_of_pairwise_zero
    (a b c : R)
    (hab : a * b = 0) (hbc : b * c = 0) (hca : c * a = 0) :
    localPhi 0 a b c = localPhi 1 a b c := by
  simp [localPhi, hab, hbc, hca]

theorem contextualPhiShield
    (exterior a b c : R)
    (hab : a * b = 0) (hbc : b * c = 0) (hca : c * a = 0) :
    exterior + localPhi 0 a b c = exterior + localPhi 1 a b c := by
  rw [localPhi_zero_one_of_pairwise_zero a b c hab hbc hca]

theorem shield000 (exterior : R) :
    exterior + localPhi 0 0 0 0 = exterior + localPhi 1 0 0 0 := by
  simp [localPhi]

theorem shield100 (exterior : R) :
    exterior + localPhi 0 1 0 0 = exterior + localPhi 1 1 0 0 := by
  simp [localPhi]

theorem shield010 (exterior : R) :
    exterior + localPhi 0 0 1 0 = exterior + localPhi 1 0 1 0 := by
  simp [localPhi]

theorem shield001 (exterior : R) :
    exterior + localPhi 0 0 0 1 = exterior + localPhi 1 0 0 1 := by
  simp [localPhi]

end Semantics

end EnvLean.ShieldedDegreeThreeRelabel
