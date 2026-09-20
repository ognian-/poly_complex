import Mathlib

set_option linter.style.header false

/-! # Structural interfaces and authority firewall -/

namespace EnvLean.StructuralInterfaces219

inductive PortSort where
  | emlTerm | branchChoice | gammaParameters | observerDefect
  | traceMeasure | planarAction | nativeCompletion
  deriving DecidableEq, Repr

structure NodeContract where
  node : String
  ports : Finset PortSort
  authority : String

def exposes (contract : NodeContract) (port : PortSort) : Prop :=
  port ∈ contract.ports

def observerDefectContract : NodeContract :=
  ⟨"ObserverDefectBikernel", {.observerDefect}, "explicit-node-contract"⟩

theorem observer_defect_not_gamma :
    ¬ exposes observerDefectContract .gammaParameters := by
  simp [exposes, observerDefectContract]

structure CheckedTransform (α β : Type*) where
  transform : α → β
  postcondition : β → Prop
  checker : β → Bool
  sound : ∀ output, checker output = true → postcondition output

theorem checked_discharge {α β : Type*} (T : CheckedTransform α β) (input : α)
    (h : T.checker (T.transform input) = true) :
    T.postcondition (T.transform input) :=
  T.sound _ h

inductive Authority where
  | proposal | scopedChecked | theorem
  deriving DecidableEq, Repr

def checkerAuthority : Authority := .scopedChecked

theorem checker_does_not_self_promote : checkerAuthority ≠ .theorem := by decide

end EnvLean.StructuralInterfaces219

#print axioms EnvLean.StructuralInterfaces219.observer_defect_not_gamma
#print axioms EnvLean.StructuralInterfaces219.checked_discharge
#print axioms EnvLean.StructuralInterfaces219.checker_does_not_self_promote
