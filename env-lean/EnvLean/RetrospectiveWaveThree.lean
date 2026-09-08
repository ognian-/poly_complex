import Mathlib

namespace EnvLean.RetrospectiveWaveThree

/-! Stable mechanisms isolated by Retrospective Reopening Wave III.
Finite enumerations, analytic evaluations, and source-registry searches remain
in their sealed external certificates. -/

theorem jointlyConservative_comp
    {X Y Z A B : Type}
    (F : X → Y) (G : Y → Z) (r : X → A) (s : Y → B)
    (hF : Function.Injective (fun x => (F x, r x)))
    (hG : Function.Injective (fun y => (G y, s y))) :
    Function.Injective (fun x => ((G (F x), s (F x)), r x)) := by
  intro x y h
  have houter : (G (F x), s (F x)) = (G (F y), s (F y)) :=
    congrArg Prod.fst h
  have hresidual : r x = r y := congrArg Prod.snd h
  have hshadow : G (F x) = G (F y) := congrArg Prod.fst houter
  have htransport : s (F x) = s (F y) := congrArg Prod.snd houter
  apply hF
  apply Prod.ext
  · apply hG
    exact Prod.ext hshadow htransport
  · exact hresidual

theorem transition_cocycle
    {A : Type} [AddCommGroup A] (x₀ x₁ x₂ : A) :
    (x₁ - x₀) + (x₂ - x₁) = x₂ - x₀ := by
  abel

theorem transition_truncation
    {A B : Type} [AddCommGroup A] [AddCommGroup B]
    (truncate : A →+ B) (left right : A) :
    truncate (right - left) = truncate right - truncate left := by
  exact map_sub truncate right left

theorem preimage_preserves_intersection
    {X Y : Type} (f : X → Y) (left right : Set Y) :
    f ⁻¹' (left ∩ right) = (f ⁻¹' left) ∩ (f ⁻¹' right) := by
  ext x
  simp

theorem witness_preimages_compose
    {X Y Z : Type} (f : X → Y) (g : Y → Z) (witnesses : Set Z) :
    f ⁻¹' (g ⁻¹' witnesses) = (g ∘ f) ⁻¹' witnesses := by
  rfl

theorem surjective_preimage_reflects_sets
    {X Y : Type} (f : X → Y) (hf : Function.Surjective f) :
    Function.Injective (fun witnesses : Set Y => f ⁻¹' witnesses) := by
  intro left right h
  ext y
  obtain ⟨x, rfl⟩ := hf y
  have hx := Set.ext_iff.mp h x
  simpa using hx

def innerDeck (step : ℤ) (address : ℤ × ℤ) : ℤ × ℤ :=
  (address.1 + step, address.2)

def outerDeck (step : ℤ) (address : ℤ × ℤ) : ℤ × ℤ :=
  (address.1, address.2 + step)

theorem addressed_deck_rectangle
    (innerStep outerStep : ℤ) (address : ℤ × ℤ) :
    innerDeck innerStep (outerDeck outerStep address) =
      outerDeck outerStep (innerDeck innerStep address) := by
  simp [innerDeck, outerDeck]

theorem codiagonal_forgets_an_address :
    ¬ Function.Injective (fun address : ℤ × ℤ => address.1 + address.2) := by
  intro h
  have collision :
      (fun address : ℤ × ℤ => address.1 + address.2) (1, -1) =
        (fun address : ℤ × ℤ => address.1 + address.2) (0, 0) := by
    norm_num
  have falseEquality := h collision
  norm_num at falseEquality

theorem bgp_virtual_rank_index (source target rank : ℤ) :
    (target - rank) - (source - rank) = target - source := by
  ring

def koszulTriple {R : Type} [CommRing R] (a b c : R) : R :=
  c * (b * a - a * b) - b * (c * a - a * c) +
    a * (c * b - b * c)

theorem koszul_four_boundary_closes
    {R : Type} [CommRing R] (a b c d : R) :
    d * koszulTriple a b c - c * koszulTriple a b d +
      b * koszulTriple a c d - a * koszulTriple b c d = 0 := by
  simp [koszulTriple]
  ring

theorem mixed_two_jet_reflection
    {R : Type} [CommRing R] (epsilon coupling : R) :
    epsilon * (-coupling) = -(epsilon * coupling) := by
  ring

structure SameCarrierCell (Carrier Left Right : Type) where
  carrier : Carrier
  leftObserver : Left
  rightObserver : Right

theorem sameCarrierCell_ext
    {Carrier Left Right : Type}
    {first second : SameCarrierCell Carrier Left Right}
    (hc : first.carrier = second.carrier)
    (hl : first.leftObserver = second.leftObserver)
    (hr : first.rightObserver = second.rightObserver) :
    first = second := by
  cases first
  cases second
  simp_all

structure NestedDependencyCell (Carrier First Second : Type)
    (derive : First → Second) where
  carrier : Carrier
  firstObserver : First
  secondObserver : Second
  dependency : secondObserver = derive firstObserver

theorem nested_dependency_is_rank_skipping
    {Carrier First Second : Type} {derive : First → Second}
    (cell : NestedDependencyCell Carrier First Second derive) :
    cell.secondObserver = derive cell.firstObserver := by
  exact cell.dependency

inductive ReviewAuthority
  | heuristic
  | guardedInstance
  | globalTheorem
  deriving DecidableEq, Repr

theorem heuristic_cannot_self_promote :
    ReviewAuthority.heuristic ≠ ReviewAuthority.guardedInstance := by
  decide

theorem wave_three_prepublication_work_count : 2091 - 2069 + 1 = 23 := by
  norm_num

end EnvLean.RetrospectiveWaveThree
