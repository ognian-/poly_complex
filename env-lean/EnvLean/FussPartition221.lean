import Mathlib

set_option linter.style.header false

/-! # Reusable exact kernels for the Theory221 Fuss partition carrier -/

namespace EnvLean.FussPartition221

structure InverseEncoding (A B : Type*) where
  encode : A → B
  decode : B → A
  decode_encode : Function.LeftInverse decode encode
  encode_decode : Function.RightInverse decode encode

theorem encode_injective {A B : Type*} (packet : InverseEncoding A B) :
    Function.Injective packet.encode :=
  packet.decode_encode.injective

theorem decode_injective {A B : Type*} (packet : InverseEncoding A B) :
    Function.Injective packet.decode :=
  packet.encode_decode.injective

theorem encode_surjective {A B : Type*} (packet : InverseEncoding A B) :
    Function.Surjective packet.encode :=
  packet.encode_decode.surjective

def ternaryFussPrefix : List ℕ := [1, 1, 3, 12, 55, 273]

theorem ternary_Fuss_prefix_length : ternaryFussPrefix.length = 6 := rfl
theorem ternary_Fuss_degree_four : ternaryFussPrefix[4]? = some 55 := rfl
theorem ternary_Fuss_degree_five : ternaryFussPrefix[5]? = some 273 := rfl
theorem checked_carrier_total : ternaryFussPrefix.sum = 345 := by decide

def fullTernaryBalance (internal leaves : ℕ) : ℤ :=
  2 * (internal : ℤ) - (leaves : ℤ)

theorem full_tree_balance (n : ℕ) : fullTernaryBalance n (2 * n + 1) = -1 := by
  simp [fullTernaryBalance]

theorem truncated_tree_balance (n : ℕ) : fullTernaryBalance n (2 * n) = 0 := by
  simp [fullTernaryBalance]

structure RootCutResidual where
  boundarySize : ℕ
  oldCut : Fin boundarySize
  newCut : Fin boundarySize

def cutChanged (packet : RootCutResidual) : Bool :=
  decide (packet.oldCut ≠ packet.newCut)

theorem cut_unchanged_iff (packet : RootCutResidual) :
    cutChanged packet = false ↔ packet.oldCut = packet.newCut := by
  simp [cutChanged]

end EnvLean.FussPartition221

#print axioms EnvLean.FussPartition221.encode_injective
#print axioms EnvLean.FussPartition221.decode_injective
#print axioms EnvLean.FussPartition221.checked_carrier_total
#print axioms EnvLean.FussPartition221.full_tree_balance
#print axioms EnvLean.FussPartition221.cut_unchanged_iff
