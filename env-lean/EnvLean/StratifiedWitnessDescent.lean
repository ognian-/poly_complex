import Mathlib.Tactic

set_option linter.style.header false

/-!
# Work 896: formal spine for stratified witness descent

This file proves the stable algebraic and logical core of Theory 58.  It does
not formalize analytic continuation, Fitting schemes, Grothendieck
fibrations, stable categories, or semantic realization of Work2 cells.
-/

namespace EnvLean.StratifiedWitnessDescent

section CompatibleRelations

variable {W₀ W₁ W₂ O₀ O₁ O₂ : Type*}

def Compatible
    (q₀ : W₀ → O₀) (q₁ : W₁ → O₁) (f : O₀ → O₁)
    (w₀ : W₀) (w₁ : W₁) : Prop :=
  q₁ w₁ = f (q₀ w₀)

theorem compatible_identity (q : W₀ → O₀) (w : W₀) :
    Compatible q q id w w := by
  rfl

theorem compatible_paste
    (q₀ : W₀ → O₀) (q₁ : W₁ → O₁) (q₂ : W₂ → O₂)
    (f : O₀ → O₁) (g : O₁ → O₂) (w₀ : W₀) (w₁ : W₁) (w₂ : W₂)
    (h₀₁ : Compatible q₀ q₁ f w₀ w₁)
    (h₁₂ : Compatible q₁ q₂ g w₁ w₂) :
    Compatible q₀ q₂ (g ∘ f) w₀ w₂ := by
  simp only [Compatible, Function.comp_apply] at *
  rw [h₁₂, h₀₁]

theorem pasted_lifts_are_direct_lifts
    (q₀ : W₀ → O₀) (q₁ : W₁ → O₁) (q₂ : W₂ → O₂)
    (f : O₀ → O₁) (g : O₁ → O₂) (w₀ : W₀) (w₂ : W₂)
    (h : ∃ w₁, Compatible q₀ q₁ f w₀ w₁ ∧
      Compatible q₁ q₂ g w₁ w₂) :
    Compatible q₀ q₂ (g ∘ f) w₀ w₂ := by
  obtain ⟨w₁, h₀₁, h₁₂⟩ := h
  exact compatible_paste q₀ q₁ q₂ f g w₀ w₁ w₂ h₀₁ h₁₂

theorem direct_lift_need_not_factor :
    let q₀ : Unit → Unit := id
    let q₁ : Empty → Unit := Empty.elim
    let q₂ : Unit → Unit := id
    Compatible q₀ q₂ id () () ∧
      ¬ ∃ w₁, Compatible q₀ q₁ id () w₁ ∧ Compatible q₁ q₂ id w₁ () := by
  simp [Compatible]

end CompatibleRelations

section FiniteRamification

def fibreAmbiguity (count : ℕ) : ℤ :=
  if count = 0 then 0 else (count : ℤ) - 1

def fibreVoid (count : ℕ) : ℤ :=
  if count = 0 then 1 else 0

theorem fibre_balance (count : ℕ) :
    fibreAmbiguity count - fibreVoid count = (count : ℤ) - 1 := by
  by_cases h : count = 0 <;> simp [fibreAmbiguity, fibreVoid, h]

def observerAmbiguity (counts : List ℕ) : ℤ :=
  (counts.map fibreAmbiguity).sum

def observerVoid (counts : List ℕ) : ℤ :=
  (counts.map fibreVoid).sum

theorem observer_balance (counts : List ℕ) :
    observerAmbiguity counts - observerVoid counts =
      (counts.map (fun count => (count : ℤ) - 1)).sum := by
  induction counts with
  | nil => simp [observerAmbiguity, observerVoid]
  | cons count counts ih =>
      change
        fibreAmbiguity count + observerAmbiguity counts -
            (fibreVoid count + observerVoid counts) =
          ((count : ℤ) - 1) +
            (counts.map (fun count => (count : ℤ) - 1)).sum
      calc
        _ = (fibreAmbiguity count - fibreVoid count) +
              (observerAmbiguity counts - observerVoid counts) := by ring
        _ = ((count : ℤ) - 1) +
              (counts.map (fun count => (count : ℤ) - 1)).sum := by
                rw [fibre_balance, ih]

theorem local_linearization_profile (count : ℕ) :
    let rank : ℤ := if count = 0 then 0 else 1
    let kernel := (count : ℤ) - rank
    let cokernel := 1 - rank
    kernel = fibreAmbiguity count ∧ cokernel = fibreVoid count := by
  by_cases h : count = 0 <;> simp [fibreAmbiguity, fibreVoid, h]

def signedDefect (source target : ℤ) : ℤ := source - target

theorem signedDefect_comp (source middle target : ℤ) :
    signedDefect source target =
      signedDefect source middle + signedDefect middle target := by
  simp [signedDefect]

theorem ambiguity_void_cancellation :
    ((0 : ℤ) - 1) + (1 - 0) = 0 := by
  norm_num

theorem equal_index_does_not_fix_homology :
    (2 : ℤ) - 1 = 2 - 1 ∧ ((1 : ℤ), (0 : ℤ)) ≠ (2, 1) := by
  norm_num

end FiniteRamification

section TorsorPullback

variable {G X B : Type*} [Group G]

structure TorsorFamily where
  base : X → B
  act : G → X → X
  act_one : ∀ x, act 1 x = x
  act_mul : ∀ g h x, act (g * h) x = act g (act h x)
  invariant : ∀ g x, base (act g x) = base x
  uniqueTransport : ∀ x y, base x = base y → ∃! g, act g x = y

def PullbackPoint (T : TorsorFamily (G := G) (X := X) (B := B))
    {B' : Type*} (f : B' → B) :=
  {pair : X × B' // T.base pair.1 = f pair.2}

def pullbackBase (T : TorsorFamily (G := G) (X := X) (B := B))
    {B' : Type*} {f : B' → B} (point : PullbackPoint T f) : B' :=
  point.1.2

def pullbackAct (T : TorsorFamily (G := G) (X := X) (B := B))
    {B' : Type*} {f : B' → B} (g : G) (point : PullbackPoint T f) :
    PullbackPoint T f :=
  ⟨(T.act g point.1.1, point.1.2), by
    rw [T.invariant]
    exact point.2⟩

theorem pullback_action_preserves_base
    (T : TorsorFamily (G := G) (X := X) (B := B))
    {B' : Type*} {f : B' → B} (g : G) (point : PullbackPoint T f) :
    pullbackBase T (pullbackAct T g point) = pullbackBase T point := by
  rfl

theorem pullback_action_one
    (T : TorsorFamily (G := G) (X := X) (B := B))
    {B' : Type*} {f : B' → B} (point : PullbackPoint T f) :
    pullbackAct T 1 point = point := by
  apply Subtype.ext
  apply Prod.ext
  · exact T.act_one point.1.1
  · rfl

theorem pullback_action_mul
    (T : TorsorFamily (G := G) (X := X) (B := B))
    {B' : Type*} {f : B' → B} (g h : G) (point : PullbackPoint T f) :
    pullbackAct T (g * h) point = pullbackAct T g (pullbackAct T h point) := by
  apply Subtype.ext
  apply Prod.ext
  · exact T.act_mul g h point.1.1
  · rfl

theorem pullback_unique_transport
    (T : TorsorFamily (G := G) (X := X) (B := B))
    {B' : Type*} {f : B' → B} (left right : PullbackPoint T f)
    (sameBase : pullbackBase T left = pullbackBase T right) :
    ∃! g, pullbackAct T g left = right := by
  have sameOldBase : T.base left.1.1 = T.base right.1.1 := by
    change left.1.2 = right.1.2 at sameBase
    calc
      T.base left.1.1 = f left.1.2 := left.2
      _ = f right.1.2 := congrArg f sameBase
      _ = T.base right.1.1 := right.2.symm
  obtain ⟨g, hg, unique⟩ := T.uniqueTransport left.1.1 right.1.1 sameOldBase
  refine ⟨g, ?_, ?_⟩
  · apply Subtype.ext
    apply Prod.ext
    · exact hg
    · exact sameBase
  · intro h gh
    apply unique h
    have pairEquality := congrArg (fun point : X × B' => point.1) (congrArg Subtype.val gh)
    exact pairEquality

end TorsorPullback

section CompositionCurvature

variable {R : Type*} [Ring R]

def triangleDefect (c₀₁ c₁₂ c₀₂ : R) : R := c₀₁ + c₁₂ - c₀₂

theorem triangleDefect_gaugeInvariant
    (c₀₁ c₁₂ c₀₂ b₀ b₁ b₂ : R) :
    triangleDefect (c₀₁ + b₁ - b₀) (c₁₂ + b₂ - b₁)
        (c₀₂ + b₂ - b₀) = triangleDefect c₀₁ c₁₂ c₀₂ := by
  simp [triangleDefect]
  noncomm_ring

theorem triangleDefect_zero_of_strict (c₀₁ c₁₂ : R) :
    triangleDefect c₀₁ c₁₂ (c₀₁ + c₁₂) = 0 := by
  simp [triangleDefect]

theorem nonzero_triangleDefect_control :
    triangleDefect (1 : ℤ) 1 0 = 2 := by
  norm_num [triangleDefect]

def commutator (a b : R) : R := a * b - b * a

theorem corner_commutator_receipt (p a b : R) (idempotent : p * p = p) :
    commutator (p * a * p) (p * b * p) - p * commutator a b * p =
      -p * a * (1 - p) * b * p + p * b * (1 - p) * a * p := by
  have first : (p * a * p) * (p * b * p) = p * a * p * b * p := by
    calc
      _ = p * a * (p * p) * b * p := by noncomm_ring
      _ = p * a * p * b * p := by rw [idempotent]
  have second : (p * b * p) * (p * a * p) = p * b * p * a * p := by
    calc
      _ = p * b * (p * p) * a * p := by noncomm_ring
      _ = p * b * p * a * p := by rw [idempotent]
  rw [commutator, first, second, commutator]
  noncomm_ring

end CompositionCurvature

section GradedAndCoefficientControls

variable {R : Type*} [CommRing R]

theorem graded_coordinate_cancel (scale : Rˣ) (order : ℕ) (u f : R) :
    ((↑(scale ^ order) : R) * u) *
        ((↑((scale⁻¹) ^ order) : R) * f) = u * f := by
  have inversePowers :
      (↑(scale ^ order) : R) * (↑((scale⁻¹) ^ order) : R) = 1 := by
    change (↑scale : R) ^ order * (↑(scale⁻¹) : R) ^ order = 1
    rw [← mul_pow]
    simp
  calc
    _ = ((↑(scale ^ order) : R) * (↑((scale⁻¹) ^ order) : R)) *
          (u * f) := by ring
    _ = u * f := by rw [inversePowers]; simp

theorem direct_sum_index (kernel cokernel : ℤ) :
    kernel - cokernel = -(cokernel - kernel) := by
  ring

theorem reduction_split_even_odd (a b : ℤ) :
    a + b = b + a := by
  ac_rfl

end GradedAndCoefficientControls

theorem specialization_can_kill_nonzero :
    (2 : ℤ) ≠ 0 ∧ (2 : ZMod 2) = 0 := by
  decide

theorem zero_divisor_kernel_control :
    (2 : ZMod 4) ≠ 0 ∧ (2 : ZMod 4) * 2 = 0 := by
  decide

theorem finite_prefix_not_faithful :
    (0 : Fin 8) ≠ 4 ∧ ((0 : ℕ) % 4 = 4 % 4) := by
  decide

section CellularReceipts

variable {R : Type*} [AddCommGroup R]

theorem oriented_triangle_boundary_zero (a b c : R) :
    (b - a) + (c - b) + (a - c) = 0 := by
  abel

theorem square_route_difference_zero (a b c d : R) :
    (b - a) + (d - b) - ((c - a) + (d - c)) = 0 := by
  abel

theorem filler_boundary_cancels_shell (shell fillerBoundary : R)
    (realized : fillerBoundary = shell) : shell - fillerBoundary = 0 := by
  simp [realized]

end CellularReceipts

section TypedBoundaries

inductive TransportSpecies where
  | strict
  | torsorRelation
  | partialLift
  | laxObstructed
  | stratified
  deriving DecidableEq

theorem transport_species_distinct :
    TransportSpecies.strict ≠ TransportSpecies.torsorRelation ∧
      TransportSpecies.partialLift ≠ TransportSpecies.laxObstructed ∧
      TransportSpecies.laxObstructed ≠ TransportSpecies.stratified := by
  decide

inductive ObstructionDegree where
  | components
  | loops
  | shells
  deriving DecidableEq

theorem obstruction_degrees_distinct :
    ObstructionDegree.components ≠ ObstructionDegree.loops ∧
      ObstructionDegree.loops ≠ ObstructionDegree.shells := by
  decide

structure WitnessPacket where
  semanticBase : ℕ
  witness : ℕ
  obstructionDegree : ObstructionDegree
  deriving DecidableEq

def forgetWitness (packet : WitnessPacket) : ℕ := packet.semanticBase

theorem forgetWitness_preserves_base (packet : WitnessPacket) :
    forgetWitness packet = packet.semanticBase := by
  rfl

theorem equal_base_does_not_fix_witness :
    let left : WitnessPacket := ⟨1, 0, .components⟩
    let right : WitnessPacket := ⟨1, 1, .loops⟩
    forgetWitness left = forgetWitness right ∧ left ≠ right := by
  decide

theorem formal_filler_not_semantic :
    let formalBoundaryMatches := true
    let semanticRealizationSupplied := false
    formalBoundaryMatches ∧ ¬ semanticRealizationSupplied := by
  decide

end TypedBoundaries

end EnvLean.StratifiedWitnessDescent
