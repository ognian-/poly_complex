import Mathlib

/- Literal period adapter for the periodic 3-by-3-by-3-by-3 cubical receiver.
   The geometric identification with the repository carrier is separately pinned.
   No analytic, native compiler, or topological equivalence is asserted. -/
namespace Theory401NativePeriod

abbrev Vertex := Fin 4 → ZMod 3

def address (v : Vertex) (slot : Fin 4) : Fin 324 :=
  ⟨4 * (27 * (v 0).val + 9 * (v 1).val + 3 * (v 2).val + (v 3).val) + slot.val, by
    have h0 := ZMod.val_lt (v 0)
    have h1 := ZMod.val_lt (v 1)
    have h2 := ZMod.val_lt (v 2)
    have h3 := ZMod.val_lt (v 3)
    have hs := slot.isLt
    omega⟩

/-- The four slots are (012),(013),(023),(123), in the Python receiver order. -/
def coordinateVertex (slot : Fin 4) (a b c : ZMod 3) : Vertex :=
  match slot.val with
  | 0 => ![a,b,c,0]
  | 1 => ![a,b,0,c]
  | 2 => ![a,0,b,c]
  | _ => ![0,a,b,c]

def translationInvariant (f : Fin 324 → ℤ) : Prop :=
  ∀ (v g : Vertex) (slot : Fin 4), f (address (v+g) slot) = f (address v slot)

theorem invariant_constant (f : Fin 324 → ℤ) (h : translationInvariant f)
    (v : Vertex) (slot : Fin 4) : f (address v slot) = f (address 0 slot) := by
  simpa using h 0 v slot

/-- Evaluation on the literal 27-face coordinate three-cycle. -/
def compactPeriod (f : Fin 324 → ℤ) (slot : Fin 4) : ℤ :=
  ∑ a : ZMod 3, ∑ b : ZMod 3, ∑ c : ZMod 3,
    f (address (coordinateVertex slot a b c) slot)

theorem actual_native_period_multiple_27 (f : Fin 324 → ℤ)
    (h : translationInvariant f) (slot : Fin 4) :
    compactPeriod f slot = 27 * f (address 0 slot) := by
  simp only [compactPeriod, invariant_constant f h]
  norm_num
  <;> ring

theorem actual_native_period_not_one (f : Fin 324 → ℤ)
    (h : translationInvariant f) (slot : Fin 4) : compactPeriod f slot ≠ 1 := by
  have he := actual_native_period_multiple_27 f h slot
  omega

theorem no_invariant_integer_period_one
    (f : Fin 324 → ℤ) (slot : Fin 4) (hperiod : compactPeriod f slot = 1) :
    ¬ translationInvariant f := by
  intro h
  exact actual_native_period_not_one f h slot hperiod

#print axioms actual_native_period_multiple_27
#print axioms actual_native_period_not_one
end Theory401NativePeriod
