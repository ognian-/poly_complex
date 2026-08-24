import Mathlib

set_option linter.style.header false

/-!
# Work 110: additive defect-wallet arithmetic

This module formalizes only the additive arithmetic behind a correction
wallet.  For an oriented edge with source potential `p`, target potential
`q`, and defect `p - q`, the target wallet is the source wallet plus that
defect.  The resulting augmented total `potential + wallet` is unchanged.
The finite-path theorem telescopes these updates in every additive
commutative group.

The final section instantiates the construction on the exact four-coordinate
Work-54 module with basis `1, a, b, ab`.  It records the path

`T0 -> T1 -> T3 -> T9`

and the wallet profile

`0, 1-b, 1-a, 0`.

This file does **not** construct a geometric wallet port, a collared carrier
lift, or an empty-wallet reduction.  Those are separate geometric
obligations; the theorems below establish only the exact additive identities
that such a port would have to realize.
-/

namespace EnvLean.DefectWallet

/-! ## General additive defect and wallet calculus -/

section AdditiveWallet

variable {A : Type*} [AddCommGroup A]

/-- The oriented defect convention used by Work 110:
`source potential - target potential`. -/
def defect (sourcePotential targetPotential : A) : A :=
  sourcePotential - targetPotential

/-- The scalar total carried by an object together with its correction
wallet. -/
def augmentedTotal (potential wallet : A) : A :=
  potential + wallet

/-- Exact data for one augmented oriented edge.  This is algebraic data only;
it contains no geometric carrier or port. -/
structure DefectWalletEdge (A : Type*) [AddCommGroup A] where
  sourcePotential : A
  targetPotential : A
  sourceWallet : A
  targetWallet : A
  walletUpdate :
    targetWallet = sourceWallet + defect sourcePotential targetPotential

/-- One exact wallet update preserves the augmented total. -/
theorem edge_augmentedTotal_preserved (edge : DefectWalletEdge A) :
    augmentedTotal edge.targetPotential edge.targetWallet =
      augmentedTotal edge.sourcePotential edge.sourceWallet := by
  rw [edge.walletUpdate]
  simp only [augmentedTotal, defect]
  abel

/-- Oriented defects telescope along every finite potential sequence. -/
theorem defect_sum_telescopes (potential : ℕ → A) (length : ℕ) :
    (∑ index ∈ Finset.range length,
      defect (potential index) (potential (index + 1))) =
        defect (potential 0) (potential length) := by
  induction length with
  | zero => simp [defect]
  | succ length inductionHypothesis =>
      rw [Finset.sum_range_succ, inductionHypothesis]
      simp only [defect]
      abel

/-- Stepwise wallet updates telescope to the endpoint defect. -/
theorem wallet_telescopes
    (potential wallet : ℕ → A)
    (length : ℕ)
    (updates : ∀ index, index < length →
      wallet (index + 1) =
        wallet index + defect (potential index) (potential (index + 1))) :
    wallet length =
      wallet 0 + defect (potential 0) (potential length) := by
  induction length with
  | zero => simp [defect]
  | succ length inductionHypothesis =>
      have previousUpdates : ∀ index, index < length →
          wallet (index + 1) =
            wallet index + defect (potential index) (potential (index + 1)) := by
        intro index bound
        exact updates index (Nat.lt_trans bound (Nat.lt_succ_self length))
      have previous := inductionHypothesis previousUpdates
      calc
        wallet (Nat.succ length) =
            wallet length +
              defect (potential length) (potential (Nat.succ length)) := by
                simpa [Nat.succ_eq_add_one] using
                  updates length (Nat.lt_succ_self length)
        _ = (wallet 0 + defect (potential 0) (potential length)) +
              defect (potential length) (potential (Nat.succ length)) := by
                rw [previous]
        _ = wallet 0 +
              defect (potential 0) (potential (Nat.succ length)) := by
                simp only [defect]
                abel

/-- Consequently, the augmented total at the end of any wallet-updated path
equals its initial augmented total. -/
theorem path_augmentedTotal_preserved
    (potential wallet : ℕ → A)
    (length : ℕ)
    (updates : ∀ index, index < length →
      wallet (index + 1) =
        wallet index + defect (potential index) (potential (index + 1))) :
    augmentedTotal (potential length) (wallet length) =
      augmentedTotal (potential 0) (wallet 0) := by
  rw [wallet_telescopes potential wallet length updates]
  simp only [augmentedTotal, defect]
  abel

end AdditiveWallet

/-! ## Defect grading of an arbitrary category -/

section CategoryDefect

universe u v

open CategoryTheory

variable {C : Type u} [CategoryTheory.Category.{v} C]
variable {A : Type v} [AddCommGroup A]

/-- The potential difference grades every arrow of any category whose objects
carry values in an additive commutative group.  The arrow argument records
the categorical endpoints; the grade depends only on their potentials. -/
def categoryDefect
    (potential : C → A) {source target : C} (_arrow : source ⟶ target) : A :=
  potential source - potential target

/-- Identity arrows have zero defect. -/
theorem categoryDefect_id (potential : C → A) (object : C) :
    categoryDefect potential (𝟙 object) = 0 := by
  simp [categoryDefect]

/-- Defect is an additive one-cocycle under categorical composition. -/
theorem categoryDefect_comp
    (potential : C → A)
    {source middle target : C}
    (first : source ⟶ middle) (second : middle ⟶ target) :
    categoryDefect potential (first ≫ second) =
      categoryDefect potential first + categoryDefect potential second := by
  simp only [categoryDefect]
  abel

/-- Reversing an isomorphism negates its defect. -/
theorem categoryDefect_iso_inverse
    (potential : C → A) {source target : C} (arrow : source ≅ target) :
    categoryDefect potential arrow.inv =
      -categoryDefect potential arrow.hom := by
  simp only [categoryDefect]
  abel

/-- Transport a wallet along one category arrow by adding its defect. -/
def transportWallet
    (potential : C → A) {source target : C}
    (arrow : source ⟶ target) (wallet : A) : A :=
  wallet + categoryDefect potential arrow

/-- Wallet transport preserves identity arrows. -/
theorem transportWallet_id
    (potential : C → A) (object : C) (wallet : A) :
    transportWallet potential (𝟙 object) wallet = wallet := by
  simp [transportWallet, categoryDefect]

/-- Wallet transport respects categorical composition. -/
theorem transportWallet_comp
    (potential : C → A)
    {source middle target : C}
    (first : source ⟶ middle) (second : middle ⟶ target) (wallet : A) :
    transportWallet potential second
        (transportWallet potential first wallet) =
      transportWallet potential (first ≫ second) wallet := by
  simp only [transportWallet, categoryDefect]
  abel

/-- Potential plus wallet is invariant under category-level wallet
transport. -/
theorem category_augmentedTotal_preserved
    (potential : C → A) {source target : C}
    (arrow : source ⟶ target) (wallet : A) :
    augmentedTotal (potential target)
        (transportWallet potential arrow wallet) =
      augmentedTotal (potential source) wallet := by
  simp only [augmentedTotal, transportWallet, categoryDefect]
  abel

end CategoryDefect

/-! ## Exact Work-54 `Poly4` pilot -/

/-- Coefficients in the ordered basis `1, a, b, ab`. -/
abbrev Poly4 := Fin 4 → ℤ

namespace Poly4

/-- Construct a `Poly4` value from its `1, a, b, ab` coefficients. -/
def ofCoefficients
    (constantCoefficient aCoefficient bCoefficient abCoefficient : ℤ) :
    Poly4 :=
  ![constantCoefficient, aCoefficient, bCoefficient, abCoefficient]

def one : Poly4 := ofCoefficients 1 0 0 0
def a : Poly4 := ofCoefficients 0 1 0 0
def b : Poly4 := ofCoefficients 0 0 1 0
def ab : Poly4 := ofCoefficients 0 0 0 1

end Poly4

/-- The four named carriers in the exact Work-54 three-flip path. -/
inductive Work54State where
  | T0
  | T1
  | T3
  | T9
deriving DecidableEq, Repr

namespace Work54

/-- The common endpoint polynomial `1 + a + b + ab`. -/
def commonPotential : Poly4 :=
  Poly4.one + Poly4.a + Poly4.b + Poly4.ab

/-- Exact potential values of the four Work-54 states. -/
def potential : Work54State → Poly4
  | .T0 => commonPotential
  | .T1 => commonPotential - (Poly4.one - Poly4.b)
  | .T3 => commonPotential - (Poly4.one - Poly4.a)
  | .T9 => commonPotential

/-- Exact Work-54 wallet profile `0, 1-b, 1-a, 0`. -/
def wallet : Work54State → Poly4
  | .T0 => 0
  | .T1 => Poly4.one - Poly4.b
  | .T3 => Poly4.one - Poly4.a
  | .T9 => 0

/-- The named potential profile, displayed without any geometric claim. -/
theorem potential_profile :
    potential .T0 = commonPotential ∧
    potential .T1 = commonPotential - (Poly4.one - Poly4.b) ∧
    potential .T3 = commonPotential - (Poly4.one - Poly4.a) ∧
    potential .T9 = commonPotential := by
  simp [potential]

/-- Coefficient expansion of the exact potential profile in the basis
`1, a, b, ab`. -/
theorem potential_coefficient_profile :
    potential .T0 = Poly4.ofCoefficients 1 1 1 1 ∧
    potential .T1 = Poly4.ofCoefficients 0 1 2 1 ∧
    potential .T3 = Poly4.ofCoefficients 0 2 1 1 ∧
    potential .T9 = Poly4.ofCoefficients 1 1 1 1 := by
  native_decide

/-- The exact wallet profile is `0, 1-b, 1-a, 0`. -/
theorem wallet_profile :
    wallet .T0 = 0 ∧
    wallet .T1 = Poly4.one - Poly4.b ∧
    wallet .T3 = Poly4.one - Poly4.a ∧
    wallet .T9 = 0 := by
  simp [wallet]

/-- The first flip updates the wallet from `0` to `1-b`. -/
theorem step_T0_T1 :
    wallet .T1 = wallet .T0 + defect (potential .T0) (potential .T1) := by
  simp only [wallet, potential, defect]
  abel

/-- The middle flip updates the wallet from `1-b` to `1-a`. -/
theorem step_T1_T3 :
    wallet .T3 = wallet .T1 + defect (potential .T1) (potential .T3) := by
  simp only [wallet, potential, defect]
  abel

/-- The final flip updates the wallet from `1-a` back to zero. -/
theorem step_T3_T9 :
    wallet .T9 = wallet .T3 + defect (potential .T3) (potential .T9) := by
  simp only [wallet, potential, defect]
  abel

/-- The three oriented defects are respectively `1-b`, `b-a`, and `a-1`. -/
theorem defect_profile :
    defect (potential .T0) (potential .T1) = Poly4.one - Poly4.b ∧
    defect (potential .T1) (potential .T3) = Poly4.b - Poly4.a ∧
    defect (potential .T3) (potential .T9) = Poly4.a - Poly4.one := by
  simp only [potential, defect]
  constructor
  · abel
  constructor <;> abel

/-- Every named Work-54 state has the common augmented total. -/
theorem augmented_total (state : Work54State) :
    augmentedTotal (potential state) (wallet state) = commonPotential := by
  cases state <;> simp only [potential, wallet, augmentedTotal] <;> abel

/-- Natural-number indexing of the exact four-state path.  Values after index
three stay at `T9`; the theorems below use precisely indices zero through
three. -/
def stateAt : ℕ → Work54State
  | 0 => .T0
  | 1 => .T1
  | 2 => .T3
  | _ => .T9

def potentialAt (index : ℕ) : Poly4 := potential (stateAt index)
def walletAt (index : ℕ) : Poly4 := wallet (stateAt index)

/-- All three Work-54 edges satisfy the general wallet-update equation. -/
theorem step_updates (index : ℕ) (bound : index < 3) :
    walletAt (index + 1) =
      walletAt index + defect (potentialAt index) (potentialAt (index + 1)) := by
  have alternatives : index = 0 ∨ index = 1 ∨ index = 2 := by
    omega
  rcases alternatives with rfl | rfl | rfl
  · simpa [walletAt, potentialAt, stateAt] using step_T0_T1
  · simpa [walletAt, potentialAt, stateAt] using step_T1_T3
  · simpa [walletAt, potentialAt, stateAt] using step_T3_T9

/-- The exact Work-54 wallet profile is the endpoint telescope predicted by
the general theorem. -/
theorem wallet_telescope :
    walletAt 3 = walletAt 0 + defect (potentialAt 0) (potentialAt 3) := by
  apply EnvLean.DefectWallet.wallet_telescopes potentialAt walletAt 3
  intro index bound
  exact step_updates index bound

/-- The sum of the three Work-54 defects is zero. -/
theorem total_defect_zero :
    (∑ index ∈ Finset.range 3,
      defect (potentialAt index) (potentialAt (index + 1))) = 0 := by
  rw [EnvLean.DefectWallet.defect_sum_telescopes]
  simp [potentialAt, stateAt, potential, defect]

/-- Applying the general path theorem gives equality of the endpoint
augmented totals. -/
theorem augmented_path_total :
    augmentedTotal (potentialAt 3) (walletAt 3) =
      augmentedTotal (potentialAt 0) (walletAt 0) := by
  apply EnvLean.DefectWallet.path_augmentedTotal_preserved
  intro index bound
  exact step_updates index bound

end Work54

/-! ## Explicit scope boundary -/

/-- Machine-readable scope statement: these algebraic proofs do not provide
the geometric port required by the Work-110 acceptance contract. -/
def geometricPortNonclaim : String :=
  "additive telescoping only; no geometric wallet port or collared lift is constructed"

theorem geometricPortNonclaim_exact :
    geometricPortNonclaim =
      "additive telescoping only; no geometric wallet port or collared lift is constructed" := by
  rfl

end EnvLean.DefectWallet
