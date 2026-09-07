import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 1866: finite cyclotomic transfer-residual spine

This file formalizes only finite algebraic and combinatorial statements.  It
does not formalize THH, prismatic or syntomic cohomology, perfectoid spaces,
continuous Iwasawa duality, or source-paper comparison theorems.
-/

namespace EnvLean.CyclotomicTransferResidual

abbrev A := ZMod 27
abbrev R := A × A

def rzero : R := (0, 0)
def rone : R := (1, 0)
def rzeta : R := (0, 1)
def rpi : R := (1, -1)

def radd (x y : R) : R := (x.1 + y.1, x.2 + y.2)
def rmul (x y : R) : R :=
  (x.1 * y.1 - x.2 * y.2,
   x.1 * y.2 + x.2 * y.1 - x.2 * y.2)
def rconj (x : R) : R := (x.1 - x.2, -x.2)
def rtrace (x : R) : A := 2 * x.1 - x.2
def rnorm (x : R) : A := x.1 ^ 2 - x.1 * x.2 + x.2 ^ 2

theorem trace_additive (x y : R) :
    rtrace (radd x y) = rtrace x + rtrace y := by
  simp [rtrace, radd]
  ring

theorem norm_multiplicative (x y : R) :
    rnorm (rmul x y) = rnorm x * rnorm y := by
  simp [rnorm, rmul]
  ring

theorem conjugation_involutive (x : R) : rconj (rconj x) = x := by
  rcases x with ⟨a, b⟩
  simp [rconj]

theorem conjugate_product_is_norm (x : R) :
    rmul x (rconj x) = (rnorm x, 0) := by
  rcases x with ⟨a, b⟩
  apply Prod.ext <;> simp [rmul, rconj, rnorm] <;> ring

theorem zeta_cube : rmul (rmul rzeta rzeta) rzeta = rone := by
  native_decide

theorem norm_zeta_action (x : R) : rnorm (rmul rzeta x) = rnorm x := by
  rcases x with ⟨a, b⟩
  simp [rnorm, rmul, rzeta]
  ring

theorem trace_zeta_not_invariant :
    rtrace (rmul rzeta rone) ≠ rtrace rone := by
  native_decide

theorem pi_squared : rmul rpi rpi = (0, -3) := by
  native_decide

def unitPred (x : R) : Bool := (rnorm x).val % 3 != 0

def unitFinset : Finset R := Finset.univ.filter fun x => unitPred x

def normFibre (target : A) : Finset R :=
  unitFinset.filter fun x => rnorm x = target

theorem unit_count : unitFinset.card = 486 := by
  native_decide

theorem norm_fibre_one_count : (normFibre 1).card = 54 := by
  native_decide

theorem nine_uniform_norm_fibres :
    (normFibre 1).card = 54 ∧ (normFibre 4).card = 54 ∧
    (normFibre 7).card = 54 ∧ (normFibre 10).card = 54 ∧
    (normFibre 13).card = 54 ∧ (normFibre 16).card = 54 ∧
    (normFibre 19).card = 54 ∧ (normFibre 22).card = 54 ∧
    (normFibre 25).card = 54 := by
  native_decide

def tau62 (upper : Fin 6 → A) (i : Fin 2) : A :=
  upper ⟨3 * i.val, by omega⟩

def phi26 (lower : Fin 2 → A) (j : Fin 6) : A :=
  if h : j.val % 3 = 0 then
    lower ⟨j.val / 3, by omega⟩
  else 0

theorem tau_phi_retraction (lower : Fin 2 → A) :
    tau62 (phi26 lower) = lower := by
  funext i
  fin_cases i <;> simp [tau62, phi26]

theorem phi_tau_projection_witness :
    phi26 (tau62 fun _ => 1) ⟨1, by omega⟩ = 0 := by
  native_decide

theorem nilpotent_geometric_inverse
    {S : Type*} [CommRing S] (lambda p : S) (hp : p ^ 3 = 0) :
    (1 - lambda * p) * (1 + lambda * p + (lambda * p) ^ 2) = 1 := by
  calc
    (1 - lambda * p) * (1 + lambda * p + (lambda * p) ^ 2)
        = 1 - lambda ^ 3 * p ^ 3 := by ring
    _ = 1 := by simp [hp]

def scalarKernel (lambda : A) : Finset A :=
  Finset.univ.filter fun x => (1 - lambda) * x = 0

theorem twist_four_kernel_count : (scalarKernel 4).card = 3 := by
  native_decide

theorem twist_ten_kernel_count : (scalarKernel 10).card = 9 := by
  native_decide

theorem ramification_factorization_count : 3 * 2 * 81 = 486 := by
  norm_num

theorem norm_residual_factorization_count : 3 * 2 * 9 = 54 := by
  norm_num

theorem depth_three_tau_residual_rank : 2 * (3 ^ 3 - 1) = 52 := by
  norm_num

theorem filled_comparison_cylinder_betti
    (length : ℕ) (positive : 0 < length) :
    3 * length - (2 * length - 1) - length = 1 := by
  omega

theorem punctured_comparison_cylinder_betti
    (length : ℕ) (positive : 0 < length) :
    3 * length - (2 * length - 1) - (length - 1) = 2 := by
  omega

inductive DescentMode where
  | functional
  | relational
  deriving DecidableEq

theorem norm_and_trace_descent_modes_distinct :
    DescentMode.functional ≠ DescentMode.relational := by
  decide

inductive RelativeRank where
  | ramification
  | valuation
  | tower
  | cohomological
  | proof
  deriving DecidableEq

theorem ramification_and_cohomological_ranks_distinct :
    RelativeRank.ramification ≠ RelativeRank.cohomological := by
  decide

inductive Authority where
  | heuristic
  | nativeProof
  | sourcedGuarded
  deriving DecidableEq

theorem heuristic_is_not_native_authority :
    Authority.heuristic ≠ Authority.nativeProof := by
  decide

theorem sourced_is_not_native_authority :
    Authority.sourcedGuarded ≠ Authority.nativeProof := by
  decide

end EnvLean.CyclotomicTransferResidual
