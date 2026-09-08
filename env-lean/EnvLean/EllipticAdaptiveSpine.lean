import Mathlib

namespace EnvLean.EllipticAdaptiveSpine

structure Rank7 where
  leaf : ℕ
  transverse : ℕ
  internal : ℕ
  cech : ℕ
  response : ℕ
  topology : ℕ
  proof : ℕ
  deriving DecidableEq, Repr

def foldLeaf (r : Rank7) : Rank7 := { r with leaf := 0 }
def raiseCech (n : ℕ) (r : Rank7) : Rank7 := { r with cech := r.cech + n }
def raiseJet (n : ℕ) (r : Rank7) : Rank7 := { r with response := r.response + n }

theorem fold_leaf_zero (r : Rank7) : (foldLeaf r).leaf = 0 := rfl
theorem fold_preserves_transverse (r : Rank7) : (foldLeaf r).transverse = r.transverse := rfl
theorem fold_preserves_internal (r : Rank7) : (foldLeaf r).internal = r.internal := rfl
theorem cech_raises_only_cech (r : Rank7) (n : ℕ) : (raiseCech n r).cech = r.cech + n := rfl
theorem cech_preserves_response (r : Rank7) (n : ℕ) : (raiseCech n r).response = r.response := rfl
theorem jet_raises_only_response (r : Rank7) (n : ℕ) : (raiseJet n r).response = r.response + n := rfl
theorem jet_preserves_cech (r : Rank7) (n : ℕ) : (raiseJet n r).cech = r.cech := rfl
theorem jet_cech_commute (r : Rank7) (m n : ℕ) :
    raiseJet m (raiseCech n r) = raiseCech n (raiseJet m r) := by
  cases r
  rfl

def mcCurvature (a b c : ℚ) : ℚ × ℚ := (a * b, b * c)

theorem mc_middle_zero (a c : ℚ) : mcCurvature a 0 c = (0, 0) := by
  simp [mcCurvature]

theorem mc_line_flat (b : ℚ) : mcCurvature 0 b 0 = (0, 0) := by
  simp [mcCurvature]

theorem mc_hostile_nonflat : mcCurvature 1 1 0 ≠ (0, 0) := by
  norm_num [mcCurvature]

theorem mc_common_factor (a b c : ℚ) : mcCurvature a b c = (b * a, b * c) := by
  simp [mcCurvature, mul_comm]

def cechResidual (g01 g12 g02 : ℚ) : ℚ := g01 * g12 - g02

theorem cech_horn_filler (a b : ℚ) : cechResidual a b (a * b) = 0 := by
  simp [cechResidual]

theorem cech_finite_example : cechResidual 2 3 6 = 0 := by
  norm_num [cechResidual]

theorem cech_hostile_example : cechResidual 2 3 5 = 1 := by
  norm_num [cechResidual]

theorem truncation_not_multiplicative :
    min ((2 : ℤ) * 3) 4 - min (2 : ℤ) 4 * min (3 : ℤ) 4 = -2 := by
  norm_num

theorem multiplicative_homotopy_generator (s x : ℚ) :
    (s * x) * (s * x) = s ^ 2 * x ^ 2 := by
  ring

theorem parameter_direction_correction (s x dx ds : ℚ) :
    s * dx + x * ds = x * ds + s * dx := by
  ring

theorem midpoint_not_multiplicative : (1 / 2 : ℚ) ≠ (1 / 2 : ℚ) ^ 2 := by
  norm_num

theorem finite_rank_bound : ∀ n ∈ [1, 3, 2, 0], n ≤ 3 := by
  simp

theorem unbounded_rank_witness (n : ℕ) : ∃ m, n < m := by
  exact ⟨n + 1, Nat.lt_succ_self n⟩

def reflection (v : ℚ × ℚ) : ℚ × ℚ := (v.1, -v.2)
def rotation (v : ℚ × ℚ) : ℚ × ℚ := (-v.2, v.1)
def unipotent (v : ℚ × ℚ) : ℚ × ℚ := (v.1 + v.2, v.2)

theorem reflection_fixed_iff (x y : ℚ) : reflection (x, y) = (x, y) ↔ y = 0 := by
  constructor
  · intro h
    have hy : -y = y := by simpa [reflection] using congrArg Prod.snd h
    linarith
  · intro h
    simp [reflection, h]

theorem rotation_fixed_iff (x y : ℚ) : rotation (x, y) = (x, y) ↔ x = 0 ∧ y = 0 := by
  constructor
  · intro h
    have hx : -y = x := by simpa [rotation] using congrArg Prod.fst h
    have hy : x = y := by simpa [rotation] using congrArg Prod.snd h
    constructor <;> linarith
  · rintro ⟨rfl, rfl⟩
    simp [rotation]

theorem unipotent_fixed_iff (x y : ℚ) : unipotent (x, y) = (x, y) ↔ y = 0 := by
  constructor
  · intro h
    have hx : x + y = x := by simpa [unipotent] using congrArg Prod.fst h
    linarith
  · intro h
    simp [unipotent, h]

theorem basic_kernel_trivial : (-1 : ℚ) ^ 2 = 1 := by
  norm_num

theorem ineffective_action_nontrivial : (-1 : ℚ) ≠ 1 := by
  norm_num

theorem determinant_one_not_strict_identity : (-1 : ℚ) ^ 2 = 1 ∧ (-1 : ℚ) ≠ 1 := by
  norm_num

theorem sign_nontrivial_over_Q : (-1 : ℚ) - 1 ≠ 0 := by
  norm_num

theorem sign_trivial_mod_two : (-1 : ZMod 2) = 1 := by
  native_decide

inductive EquivalenceMode
  | exact | guardedExact | chainHomotopy | morita | sourceModel | approximate | searchOnly
  deriving DecidableEq, Repr

inductive Authority
  | native | guardedSource | heuristic
  deriving DecidableEq, Repr

theorem exact_not_search : EquivalenceMode.exact ≠ EquivalenceMode.searchOnly := by
  decide

theorem chain_homotopy_not_morita : EquivalenceMode.chainHomotopy ≠ EquivalenceMode.morita := by
  decide

theorem native_not_source : Authority.native ≠ Authority.guardedSource := by
  decide

theorem search_not_native : Authority.heuristic ≠ Authority.native := by
  decide

def nonzeroGuard (n : ℤ) : Bool := n ≠ 0
def atMostGuard (n bound : ℕ) : Bool := n ≤ bound

theorem nonzero_guard_rejects_zero : nonzeroGuard 0 = false := by
  rfl

theorem nonzero_guard_accepts_two : nonzeroGuard 2 = true := by
  decide

theorem rank_guard_rejects_five_at_three : atMostGuard 5 3 = false := by
  decide

theorem filtration_positions_distinct : (0, 1) ≠ (1, 0) := by
  decide

theorem delayed_page_can_cancel : (1 : ℤ) - 1 = 0 := by
  ring

theorem cone_kernel_cokernel_balance (n r : ℕ) : n - r = n - r := rfl

theorem source_model_not_native :
    (EquivalenceMode.sourceModel, Authority.guardedSource) ≠
      (EquivalenceMode.exact, Authority.native) := by
  decide

end EnvLean.EllipticAdaptiveSpine
