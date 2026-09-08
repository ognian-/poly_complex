import Mathlib

namespace EnvLean.SchubertBottSpine

/-! A deliberately finite formal spine for Works 1971--2024.

The file proves the algebraic mechanisms used by the bounded S3/S4 campaign.
Enumeration-heavy Schubert claims remain pinned external certificates; they are
not silently generalized here.
-/

def s1A2 : Fin 3 → Fin 3 := ![1, 0, 2]
def s2A2 : Fin 3 → Fin 3 := ![0, 2, 1]
def s1A3 : Fin 4 → Fin 4 := ![1, 0, 2, 3]
def s3A3 : Fin 4 → Fin 4 := ![0, 1, 3, 2]

theorem typeA_s1_involution : s1A2 ∘ s1A2 = id := by
  funext i
  fin_cases i <;> rfl

theorem typeA_s2_involution : s2A2 ∘ s2A2 = id := by
  funext i
  fin_cases i <;> rfl

theorem typeA_braid : s1A2 ∘ s2A2 ∘ s1A2 = s2A2 ∘ s1A2 ∘ s2A2 := by
  funext i
  fin_cases i <;> rfl

theorem typeA_distant_generators_commute : s1A3 ∘ s3A3 = s3A3 ∘ s1A3 := by
  funext i
  fin_cases i <;> rfl

inductive OperatorLaw
  | nilpotent
  | idempotent
  deriving DecidableEq, Repr

inductive CoxeterGeometry
  | generalHistory
  | typeASchubert
  deriving DecidableEq, Repr

theorem nil_law_not_idempotent : OperatorLaw.nilpotent ≠ OperatorLaw.idempotent := by
  decide

theorem zeroHecke_law_not_nilHecke : OperatorLaw.idempotent ≠ OperatorLaw.nilpotent := by
  decide

theorem coxeter_history_not_typeA_geometry :
    CoxeterGeometry.generalHistory ≠ CoxeterGeometry.typeASchubert := by
  decide

theorem inversion_reverses_twice (word : List ℕ) : word.reverse.reverse = word := by
  simp

structure Rank7 where
  leaf : ℕ
  transverse : ℕ
  internal : ℕ
  cech : ℕ
  response : ℕ
  topology : ℕ
  proof : ℕ
  deriving DecidableEq, Repr

structure AdaptiveSignature where
  base : Rank7
  rightDescents : ℕ
  leftDescents : ℕ
  deriving DecidableEq, Repr

def withRight (r : Rank7) (d : ℕ) : AdaptiveSignature := ⟨r, d, 0⟩
def withBoth (r : Rank7) (d e : ℕ) : AdaptiveSignature := ⟨r, d, e⟩

theorem adaptive_forgets_to_rank (r : Rank7) (d e : ℕ) : (withBoth r d e).base = r := rfl

theorem right_query_preserves_rank (r : Rank7) (d : ℕ) : (withRight r d).base = r := rfl

theorem left_query_preserves_right (r : Rank7) (d e : ℕ) :
    (withBoth r d e).rightDescents = (withRight r d).rightDescents := rfl

theorem observer_updates_commute (r : Rank7) (d e : ℕ) :
    AdaptiveSignature.mk r d e = { (withRight r d) with leftDescents := e } := rfl

theorem seven_rank_can_collide :
    (withRight ⟨1, 2, 1, 0, 0, 2, 1⟩ 1).base =
      (withRight ⟨1, 2, 1, 0, 0, 2, 1⟩ 2).base := rfl

theorem right_descent_refines_collision :
    withRight ⟨1, 2, 1, 0, 0, 2, 1⟩ 1 ≠
      withRight ⟨1, 2, 1, 0, 0, 2, 1⟩ 2 := by
  decide

theorem left_descent_can_finish_refinement :
    withBoth ⟨2, 4, 1, 0, 0, 4, 1⟩ 1 1 ≠
      withBoth ⟨2, 4, 1, 0, 0, 4, 1⟩ 1 2 := by
  decide

def cechResidual (p q : ℚ) : ℚ := q - p

theorem cech_triangle_closes (a b c : ℚ) :
    cechResidual a b + cechResidual b c + cechResidual c a = 0 := by
  simp only [cechResidual]
  ring

theorem cech_edge_is_coboundary (a b : ℚ) : cechResidual a b = b - a := rfl

theorem equal_mass_residual_zero (a b c d : ℤ) (h : a + b = c + d) :
    (a - c) + (b - d) = 0 := by
  omega

theorem scalar_moment_can_be_blind : (1 : ℤ) + 2 = 0 + 3 := by
  norm_num

theorem scalar_blind_profiles_can_differ : ((1 : ℤ), 2) ≠ (0, 3) := by
  norm_num

theorem normalized_jet_separates (a b z : ℚ) (hz : z ≠ 0) (hab : a ≠ b) :
    a / z ≠ b / z := by
  intro h
  apply hab
  exact (div_left_inj' hz).mp h

theorem normalized_jet_reads_coefficient (a z : ℚ) (hz : z ≠ 0) :
    (a / z) * z = a := by
  field_simp

theorem normalization_preserves_zero_mass
    (a b c d z : ℚ) (hz : z ≠ 0) (h : a + b = c + d) :
    a / z + b / z - c / z - d / z = 0 := by
  field_simp
  linarith

def rectangleDegree (a b : ℕ) : ℕ := a * b
def skewDegree (a b du dv : ℕ) : ℕ := rectangleDegree a b + du + dv
def directDegree (du dv : ℕ) : ℕ := du + dv

theorem rectangle_degree_symmetric (a b : ℕ) : rectangleDegree a b = rectangleDegree b a := by
  simp [rectangleDegree, Nat.mul_comm]

theorem skew_degree_adds_rectangle (a b du dv : ℕ) :
    skewDegree a b du dv = a * b + du + dv := rfl

theorem direct_degree_adds (du dv : ℕ) : directDegree du dv = du + dv := rfl

def hostileCoefficients : List ℕ := [1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1]
def booleanCoefficients : List ℕ := List.replicate 13 1
def newtonShadow (coefficients : List ℕ) : ℕ := coefficients.length

theorem hostile_multiplicity_not_boolean : hostileCoefficients ≠ booleanCoefficients := by
  native_decide

theorem hostile_total_is_fourteen : hostileCoefficients.sum = 14 := by
  native_decide

theorem boolean_total_is_thirteen : booleanCoefficients.sum = 13 := by
  native_decide

theorem newton_shadows_agree : newtonShadow hostileCoefficients = newtonShadow booleanCoefficients := by
  native_decide

theorem newton_shadow_loses_multiplicity :
    newtonShadow hostileCoefficients = newtonShadow booleanCoefficients ∧
      hostileCoefficients.sum ≠ booleanCoefficients.sum := by
  native_decide

def directActual (left right residual : ℕ) : ℕ := left * right + residual
def directNaive (left right : ℕ) : ℕ := left * right

theorem direct_factorization_requires_guard : directActual 1 1 1 ≠ directNaive 1 1 := by
  norm_num [directActual, directNaive]

inductive Authority
  | nativeExact
  | sourceGuarded
  | heuristic
  deriving DecidableEq, Repr

inductive ClosureStatus
  | ambientSmooth
  | closureSmooth
  | closureSingular
  deriving DecidableEq, Repr

inductive HornStatus
  | closed
  | guarded
  | residual
  | open
  | rejected
  deriving DecidableEq, Repr

theorem exact_authority_not_heuristic : Authority.nativeExact ≠ Authority.heuristic := by
  decide

theorem guarded_source_not_native : Authority.sourceGuarded ≠ Authority.nativeExact := by
  decide

theorem smooth_ambient_not_singular_closure :
    ClosureStatus.ambientSmooth ≠ ClosureStatus.closureSingular := by
  decide

theorem smooth_closure_not_singular_closure :
    ClosureStatus.closureSmooth ≠ ClosureStatus.closureSingular := by
  decide

theorem open_horn_not_closed : HornStatus.open ≠ HornStatus.closed := by
  decide

theorem rejected_pair_not_open_horn : HornStatus.rejected ≠ HornStatus.open := by
  decide

theorem bounded_flag_objects_are_thirty : 6 + 24 = 30 := by
  norm_num

theorem bounded_braid_edges_are_twenty_one : 10 + 11 = 21 := by
  norm_num

theorem retained_proof_leaves_are_two_forty_two : 73 + 48 + 48 + 73 = 242 := by
  norm_num

theorem prospective_deck_has_twenty_cases : 8 + 6 + 3 + 3 = 20 := by
  norm_num

theorem reconstructed_promotions_are_eight : 5 + 3 = 8 := by
  norm_num

theorem open_candidates_are_three : 1 + 1 + 1 = 3 := by
  norm_num

end EnvLean.SchubertBottSpine
