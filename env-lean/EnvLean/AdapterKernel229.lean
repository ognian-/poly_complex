import EnvLean.ObserverRelative228
import Mathlib

set_option linter.style.header false

/-! # Stable algebraic adapter kernels for Theory229 -/

namespace EnvLean.AdapterKernel229

structure Vec4 where
  x0 : ℚ
  x1 : ℚ
  x2 : ℚ
  x3 : ℚ
  deriving DecidableEq

def relativeBoundary (a b : ℚ) : Vec4 := ⟨0, a, a, b⟩

def relativeWitness : Vec4 := ⟨0, -1, 1, 0⟩

/-- The pointed relative Hochschild witness is not in the boundary span. -/
theorem relative_witness_not_boundary (a b : ℚ) :
    relativeWitness ≠ relativeBoundary a b := by
  intro h
  have h₁ := congrArg Vec4.x1 h
  have h₂ := congrArg Vec4.x2 h
  norm_num [relativeWitness, relativeBoundary] at h₁ h₂
  linarith

/-- Different traces on one quotient fibre obstruct descent. -/
theorem normalizer_trace_cannot_descend {α β : Type*}
    (q : α → β) (k₁ k₂ : α) (trace : α → ℤ)
    (hk : q k₁ = q k₂) (h₁ : trace k₁ = 9) (h₂ : trace k₂ = 81) :
    ¬ EnvLean.ObserverRelative228.FactorsThrough q trace := by
  apply EnvLean.ObserverRelative228.escape_counterobserver hk
  omega

structure Triple where
  x : ℚ
  y : ℚ
  z : ℚ
  deriving DecidableEq

def karoubi (v : Triple) : Triple :=
  ⟨v.x, v.y, -v.x - v.y - v.z⟩

def harmonicProjector (v : Triple) : Triple :=
  ⟨v.x, v.y, -(v.x + v.y) / 2⟩

def greenOperator (v : Triple) : Triple :=
  ⟨0, 0, (v.x + v.y) / 4 + v.z / 2⟩

def subTriple (a b : Triple) : Triple :=
  ⟨a.x - b.x, a.y - b.y, a.z - b.z⟩

theorem harmonic_projector_idempotent (v : Triple) :
    harmonicProjector (harmonicProjector v) = harmonicProjector v := by
  cases v
  simp [harmonicProjector]

theorem harmonic_projector_karoubi (v : Triple) :
    harmonicProjector (karoubi v) = harmonicProjector v ∧
    karoubi (harmonicProjector v) = harmonicProjector v := by
  cases v
  constructor <;> simp [harmonicProjector, karoubi] <;> ring

theorem green_inverse_on_complement (v : Triple) :
    subTriple (greenOperator v) (karoubi (greenOperator v)) =
      subTriple v (harmonicProjector v) ∧
    greenOperator (subTriple v (karoubi v)) =
      subTriple v (harmonicProjector v) := by
  cases v
  constructor <;> simp [subTriple, greenOperator, karoubi, harmonicProjector] <;> ring

def rotate (v : ℚ × ℚ) : ℚ × ℚ := (-v.2, v.1)

def shear (v : ℚ × ℚ) : ℚ × ℚ := (v.1 + v.2, v.2)

theorem rotate_four (v : ℚ × ℚ) :
    rotate (rotate (rotate (rotate v))) = v := by
  rcases v with ⟨x, y⟩
  simp [rotate]

theorem shear_four_witness :
    shear (shear (shear (shear (0, 1)))) = (4, 1) := by
  norm_num [shear]

theorem shear_four_not_identity :
    shear (shear (shear (shear (0, 1)))) ≠ (0, 1) := by
  norm_num [shear]

/-- The quadratic Cech difference has kernel exactly the base coordinate. -/
theorem quadratic_cech_equalizer (a b : ℚ)
    (h : (⟨0, -b, b, 0⟩ : Vec4) = ⟨0, 0, 0, 0⟩) : b = 0 := by
  have h₁ := congrArg Vec4.x1 h
  norm_num at h₁
  linarith

end EnvLean.AdapterKernel229

#print axioms EnvLean.AdapterKernel229.relative_witness_not_boundary
#print axioms EnvLean.AdapterKernel229.normalizer_trace_cannot_descend
#print axioms EnvLean.AdapterKernel229.harmonic_projector_idempotent
#print axioms EnvLean.AdapterKernel229.harmonic_projector_karoubi
#print axioms EnvLean.AdapterKernel229.green_inverse_on_complement
#print axioms EnvLean.AdapterKernel229.rotate_four
#print axioms EnvLean.AdapterKernel229.shear_four_witness
#print axioms EnvLean.AdapterKernel229.shear_four_not_identity
#print axioms EnvLean.AdapterKernel229.quadratic_cech_equalizer
