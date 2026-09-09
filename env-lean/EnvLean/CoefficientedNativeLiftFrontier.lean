import Mathlib

namespace EnvLean.CoefficientedNativeLiftFrontier

/-! Stable finite algebra from Works 2149--2179.  Geometric realization,
stack equivalence, analytic continuation, and nonlinear Work2 effectivity
remain outside this file. -/

def LiftFibre {U V : Type*} (A : U → V) (b : V) : Set U := {u | A u = b}

theorem liftFibre_nonempty_iff_range {U V : Type*} (A : U → V) (b : V) :
    (LiftFibre A b).Nonempty ↔ b ∈ Set.range A := by
  constructor <;> rintro ⟨u, hu⟩ <;> exact ⟨u, hu⟩

theorem lifts_differ_by_kernel {U V : Type*} [AddCommGroup U] [AddCommGroup V]
    (A : U →+ V) {b : V} {x y : U} (hx : x ∈ LiftFibre A b)
    (hy : y ∈ LiftFibre A b) : x - y ∈ A.ker := by
  change A (x - y) = 0
  rw [map_sub, hx, hy, sub_self]

theorem kernel_translates_lift {U V : Type*} [AddCommGroup U] [AddCommGroup V]
    (A : U →+ V) {b : V} {x k : U} (hx : x ∈ LiftFibre A b)
    (hk : k ∈ A.ker) : x + k ∈ LiftFibre A b := by
  change A (x + k) = b
  rw [map_add, hx, hk, add_zero]

theorem identity_lift_unique {U : Type*} (b x : U) :
    x ∈ LiftFibre id b ↔ x = b := by
  rfl

def bgpSum : ℤ × ℤ →+ ℤ where
  toFun p := p.1 + p.2
  map_zero' := by simp
  map_add' := by intro x y; simp; ring

theorem bgp_sum_surjective (b : ℤ) : ∃ x, x ∈ LiftFibre bgpSum b := by
  exact ⟨(b, 0), by simp [LiftFibre, bgpSum]⟩

theorem bgp_sum_kernel_shape (x : ℤ × ℤ) :
    x ∈ bgpSum.ker ↔ x.2 = -x.1 := by
  change x.1 + x.2 = 0 ↔ _
  omega

def swapPair (x : ℤ × ℤ) : ℤ × ℤ := (x.2, x.1)

theorem bgp_kernel_line_is_sign (a : ℤ) :
    swapPair (a, -a) = - (a, -a) := by
  ext <;> simp [swapPair]

theorem double_map_one_has_no_integral_lift : ¬ ∃ x : ℤ, 2 * x = 1 := by
  omega

def p1Boundary (e : ℤ) : ℤ × ℤ := (e, -e)
def p1Projection (x : ℤ × ℤ) : ℤ := x.1 + x.2
def p1Inclusion (x : ℤ) : ℤ × ℤ := (x, 0)
def p1Homotopy (x : ℤ × ℤ) : ℤ := -x.2

theorem p1_projection_inclusion (x : ℤ) :
    p1Projection (p1Inclusion x) = x := by
  simp [p1Projection, p1Inclusion]

theorem p1_contraction_degree_zero (x : ℤ × ℤ) :
    x - p1Inclusion (p1Projection x) = p1Boundary (p1Homotopy x) := by
  rcases x with ⟨a, b⟩
  simp [p1Inclusion, p1Projection, p1Boundary, p1Homotopy]

theorem p1_contraction_degree_one (e : ℤ) :
    p1Homotopy (p1Boundary e) = e := by
  simp [p1Homotopy, p1Boundary]

structure ZTriple where
  x : ℤ
  y : ℤ
  z : ℤ
  deriving DecidableEq, Repr

def vBoundary (e : ℤ × ℤ) : ZTriple := ⟨-e.1 - e.2, e.1, e.2⟩
def exceptionalQZero (x : ℤ × ℤ) : ZTriple := ⟨0, x.1, x.2⟩
def exceptionalQOne (e : ℤ) : ℤ × ℤ := (e, -e)

theorem exceptional_comparison_is_chain_map (e : ℤ) :
    vBoundary (exceptionalQOne e) = exceptionalQZero (p1Boundary e) := by
  unfold vBoundary exceptionalQOne exceptionalQZero p1Boundary
  congr 1
  ring

theorem cellular_stokes_edge (a b e : ℤ) :
    a * e + b * (-e) = (a - b) * e := by
  ring

def triangleCurvature (t01 t12 t02 v : ℤ) : ℤ :=
  (t12 * t01 - t02) * v

theorem flat_triangle_curvature_zero (t01 t12 v : ℤ) :
    triangleCurvature t01 t12 (t12 * t01) v = 0 := by
  simp [triangleCurvature]

theorem nonflat_triangle_curvature_one :
    triangleCurvature 2 3 5 1 = 1 := by
  norm_num [triangleCurvature]

def totalSquare (h0 v1 v0 h1 x : ℤ) : ℤ :=
  (-h0 * v1 + v0 * h1) * x

theorem total_square_from_commutation (h0 v1 v0 h1 x : ℤ)
    (hcomm : h0 * v1 = v0 * h1) : totalSquare h0 v1 v0 h1 x = 0 := by
  simp [totalSquare, hcomm]

theorem hostile_total_square_one : totalSquare 1 1 1 2 1 = 1 := by
  norm_num [totalSquare]

def coefficientDimension : ℤ × ℤ →+ ℤ := bgpSum

theorem coefficient_dimension_kernel (x : ℤ × ℤ) :
    x ∈ coefficientDimension.ker ↔ x.2 = -x.1 := by
  exact bgp_sum_kernel_shape x

theorem coefficient_sign_residual_nonzero :
    (1, -1) ∈ coefficientDimension.ker ∧ (1, -1) ≠ (0, 0) := by
  constructor
  · exact (coefficient_dimension_kernel (1, -1)).2 (by norm_num)
  · norm_num

inductive MuTwo | one | epsilon deriving DecidableEq, Repr
inductive SignPoint | zero | positive | negative deriving DecidableEq, Repr

def signAction : MuTwo → SignPoint → SignPoint
  | .one, x => x
  | .epsilon, .zero => .zero
  | .epsilon, .positive => .negative
  | .epsilon, .negative => .positive

def trivialAction (_ : MuTwo) (x : SignPoint) : SignPoint := x

theorem sign_action_origin_fixed (g : MuTwo) :
    signAction g .zero = .zero := by
  cases g <;> rfl

theorem sign_action_nonzero_not_fixed :
    signAction .epsilon .positive ≠ .positive := by
  decide

theorem trivial_action_nonzero_fixed :
    trivialAction .epsilon .positive = .positive := by
  rfl

def rectA (u : ZTriple) : ℤ × ℤ := (u.x + u.z, u.y + u.z)
def rectB (u : ZTriple) : ℤ × ℤ := (2 * u.x + 2 * u.z, 3 * u.y + 3 * u.z)
def kernelDirection : ZTriple := ⟨-1, -1, 1⟩

theorem rectangular_A_kernel (u : ZTriple) :
    rectA u = (0, 0) ↔ u.x = -u.z ∧ u.y = -u.z := by
  constructor
  · intro h
    have hx : u.x + u.z = 0 := congrArg Prod.fst h
    have hy : u.y + u.z = 0 := congrArg Prod.snd h
    omega
  · rintro ⟨hx, hy⟩
    apply Prod.ext <;> simp [rectA, hx, hy]

theorem rectangular_B_kernel (u : ZTriple) :
    rectB u = (0, 0) ↔ u.x = -u.z ∧ u.y = -u.z := by
  constructor
  · intro h
    have hx : 2 * u.x + 2 * u.z = 0 := congrArg Prod.fst h
    have hy : 3 * u.y + 3 * u.z = 0 := congrArg Prod.snd h
    omega
  · rintro ⟨hx, hy⟩
    apply Prod.ext <;> simp [rectB, hx, hy]

theorem rectangular_A_direction : rectA kernelDirection = (0, 0) := by
  norm_num [rectA, kernelDirection]

theorem rectangular_B_direction : rectB kernelDirection = (0, 0) := by
  norm_num [rectB, kernelDirection]

structure NTriple where
  x : ℕ
  y : ℕ
  z : ℕ
  deriving DecidableEq, Repr

theorem A_target_two_factorizations (u : NTriple)
    (hx : u.x + u.z = 2) (hy : u.y + u.z = 2) :
    u = ⟨2, 2, 0⟩ ∨ u = ⟨1, 1, 1⟩ ∨ u = ⟨0, 0, 2⟩ := by
  rcases u with ⟨x, y, z⟩
  simp only [NTriple.mk.injEq] at hx hy ⊢
  omega

theorem B_target_four_six_factorizations (u : NTriple)
    (hx : 2 * u.x + 2 * u.z = 4) (hy : 3 * u.y + 3 * u.z = 6) :
    u = ⟨2, 2, 0⟩ ∨ u = ⟨1, 1, 1⟩ ∨ u = ⟨0, 0, 2⟩ := by
  rcases u with ⟨x, y, z⟩
  simp only [NTriple.mk.injEq] at hx hy ⊢
  omega

theorem B_target_one_inaccessible (x z : ℤ) : 2 * x + 2 * z ≠ 1 := by
  omega

def det2 (a b c d : ℤ) : ℤ := a * d - b * c

theorem determinant_two_cone_index : det2 1 1 1 (-1) = -2 := by
  norm_num [det2]

theorem rectangular_response_minor_six :
    det2 2 0 0 3 = 6 := by
  norm_num [det2]

theorem square_monomial_jacobian_formula
    {R : Type*} [CommRing R] (x y : R) :
    (2 * x * y) * (3 * y ^ 2) - (x ^ 2) * 0 = 6 * x * y ^ 3 := by
  ring

theorem rectangular_minor_xy
    {R : Type*} [CommRing R] (x y z : R) :
    (2 * x * z ^ 2) * (3 * y ^ 2 * z ^ 3) = 6 * x * y ^ 2 * z ^ 5 := by
  ring

theorem six_vanishes_in_characteristic_two : (6 : ZMod 2) = 0 := by
  decide

theorem six_vanishes_in_characteristic_three : (6 : ZMod 3) = 0 := by
  decide

theorem smith_prime_shadows :
    Nat.gcd 6 8 = 2 ∧ Nat.gcd 6 27 = 3 ∧ Nat.gcd 6 25 = 1 := by
  native_decide

theorem finite_fubini {α β R : Type*} [Fintype α] [Fintype β]
    [AddCommMonoid R] (f : α → β → R) :
    (∑ a, ∑ b, f a b) = ∑ p : α × β, f p.1 p.2 := by
  rw [Fintype.sum_prod_type]

theorem semantic_transfer_on_cycles {M R : Type*} [AddCommGroup M]
    [AddCommGroup R] (d h ip : M →+ M) (phi : M →+ R) (x : M)
    (homotopy : ∀ y, y - ip y = d (h y) + h (d y))
    (cycle : d x = 0) (cocycle : ∀ y, phi (d y) = 0) :
    phi x = phi (ip x) := by
  have hz : phi (x - ip x) = 0 := by
    rw [homotopy, map_add, cocycle]
    simp [cycle]
  simpa using sub_eq_zero.mp (by simpa using hz)

def c5EdgeB (a b : Fin 5) : Bool :=
  (((a.val + 1) % 5 == b.val) || ((b.val + 1) % 5 == a.val))

def c5AutB (σ : Equiv.Perm (Fin 5)) : Bool :=
  decide (∀ a b : Fin 5, c5EdgeB a b = c5EdgeB (σ a) (σ b))

def c5AutCount : ℕ :=
  (Finset.univ.filter fun σ : Equiv.Perm (Fin 5) => c5AutB σ = true).card

theorem c5_differential_support_has_ten_automorphisms : c5AutCount = 10 := by
  native_decide

end EnvLean.CoefficientedNativeLiftFrontier
