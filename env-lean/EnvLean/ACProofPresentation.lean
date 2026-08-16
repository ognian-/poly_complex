import EnvLean.ACCompletion

set_option linter.style.header false

/-! # Work 92: a proof-producing presentation modulo AC

This file keeps raw binary terms and proof paths.  `ETop` is the groupoidal
congruence closure of the four displayed equation generators, while `SStep`
stores a literal `ETop ; Step ; ETop` decomposition.  We prove that `ETop` is
exactly the legacy `AC` relation and that every symbolic `SStep`, including
all substitutions and binary contexts already represented by `Step`, strictly
decreases the Work-51 weight.

The forward equation relation remains `ACCompletion.EGen`.  Its schematic
commutativity two-cycle is re-exported below, so no oriented-E termination,
convergence, coherent completion, or finite-derivation-type theorem is claimed.
-/

namespace EnvLean.ACProofPresentation

open ACRewrite
open ACRewrite.Term
open ACCompletion

/-- A simultaneous raw substitution on variables. -/
abbrev Substitution (σ τ : Type*) := σ → Term τ

/-- Apply a simultaneous substitution without quotienting by AC. -/
def applySubstitution {σ τ : Type*} (f : Substitution σ τ) : Term σ → Term τ
  | .var x => f x
  | .zero => .zero
  | .one => .one
  | .add a b => .add (applySubstitution f a) (applySubstitution f b)
  | .mul a b => .mul (applySubstitution f a) (applySubstitution f b)

/-- The four primary schemas are stable under every raw substitution. -/
theorem Root.substitute {σ τ : Type*} (f : Substitution σ τ)
    {a b : Term σ} (h : Root a b) :
    Root (applySubstitution f a) (applySubstitution f b) := by
  cases h <;> simp only [applySubstitution] <;> constructor

/-- A typed direction in a raw binary occurrence address. -/
inductive Slot where
  | left
  | right
deriving DecidableEq, Repr

/-- Raw occurrence addresses retain the binary tree, rather than an AC class. -/
abbrev Address := List Slot

/-- Lookup at a raw occurrence address. -/
def subterm? {σ : Type*} : Term σ → Address → Option (Term σ)
  | term, [] => some term
  | .add a _, .left :: rest => subterm? a rest
  | .add _ b, .right :: rest => subterm? b rest
  | .mul a _, .left :: rest => subterm? a rest
  | .mul _ b, .right :: rest => subterm? b rest
  | _, _ :: _ => none

/-- Typed one-hole raw binary contexts. -/
inductive Context (σ : Type*) where
  | hole
  | addLeft (context : Context σ) (right : Term σ)
  | addRight (left : Term σ) (context : Context σ)
  | mulLeft (context : Context σ) (right : Term σ)
  | mulRight (left : Term σ) (context : Context σ)
deriving DecidableEq, Repr

namespace Context

/-- Fill the unique hole of a raw context. -/
def fill {σ : Type*} : Context σ → Term σ → Term σ
  | .hole, term => term
  | .addLeft context right, term => .add (fill context term) right
  | .addRight left context, term => .add left (fill context term)
  | .mulLeft context right, term => .mul (fill context term) right
  | .mulRight left context, term => .mul left (fill context term)

/-- The literal binary address of the hole. -/
def address {σ : Type*} : Context σ → Address
  | .hole => []
  | .addLeft context _ => .left :: address context
  | .addRight _ context => .right :: address context
  | .mulLeft context _ => .left :: address context
  | .mulRight _ context => .right :: address context

/-- Extracting at a context's address recovers the term placed in its hole. -/
theorem subterm_fill {σ : Type*} (context : Context σ) (term : Term σ) :
    subterm? (fill context term) (address context) = some term := by
  induction context with
  | hole => simp [fill, address, subterm?]
  | addLeft context right ih => exact ih
  | addRight left context ih => exact ih
  | mulLeft context right ih => exact ih
  | mulRight left context ih => exact ih

/-- Contextual whiskering for the primary rewrite relation. -/
theorem whiskerStep {σ : Type*} (context : Context σ)
    {a b : Term σ} (h : Step a b) : Step (fill context a) (fill context b) := by
  induction context with
  | hole => exact h
  | addLeft context right ih => exact .add_left ih right
  | addRight left context ih => exact .add_right left ih
  | mulLeft context right ih => exact .mul_left ih right
  | mulRight left context ih => exact .mul_right left ih

end Context

/-- A small structural grading retained alongside the termination weight. -/
structure Grade where
  variableCount : ℕ
  leafCount : ℕ
  constructorCount : ℕ
  terminationWeight : ℕ
deriving DecidableEq, Repr

/-- Compute the raw structural grading. -/
def grade {σ : Type*} : Term σ → Grade
  | .var _ => ⟨1, 1, 0, 2⟩
  | .zero => ⟨0, 1, 0, 2⟩
  | .one => ⟨0, 1, 0, 2⟩
  | .add a b =>
      let ga := grade a
      let gb := grade b
      ⟨ga.variableCount + gb.variableCount, ga.leafCount + gb.leafCount,
       ga.constructorCount + gb.constructorCount + 1,
       ga.terminationWeight + gb.terminationWeight + 1⟩
  | .mul a b =>
      let ga := grade a
      let gb := grade b
      ⟨ga.variableCount + gb.variableCount, ga.leafCount + gb.leafCount,
       ga.constructorCount + gb.constructorCount + 1,
       ga.terminationWeight * gb.terminationWeight⟩

/-- The stored grade agrees with the Work-51 termination interpretation. -/
theorem grade_weight {σ : Type*} (term : Term σ) :
    (grade term).terminationWeight = weight term := by
  induction term with
  | var x => rfl
  | zero => rfl
  | one => rfl
  | add a b ha hb => simp [grade, weight, ha, hb]
  | mul a b ha hb => simp [grade, weight, ha, hb]

/-- Typed structural cells needed to translate nonlinear or erasing term
rules into a polygraphic circuit. -/
inductive ResourceCell where
  | copy
  | erase
  | swap
deriving DecidableEq, Repr

/-- Names of the exact four primary schemas. -/
inductive PrimaryName where
  | AZ
  | MO
  | MZ
  | D
deriving DecidableEq, Repr

/-- Variable multiplicities derived from the displayed left- and right-hand
sides, in the fixed coordinate order `(x,y,z)`. -/
def resourceMultiplicities : PrimaryName → (ℕ × ℕ × ℕ) × (ℕ × ℕ × ℕ)
  | .AZ => ((1, 0, 0), (1, 0, 0))
  | .MO => ((1, 0, 0), (1, 0, 0))
  | .MZ => ((1, 0, 0), (0, 0, 0))
  | .D => ((1, 1, 1), (2, 1, 1))

/-- The typed resource plan integrated into each primary translation. -/
def resourcePlan : PrimaryName → List ResourceCell
  | .AZ => []
  | .MO => []
  | .MZ => [.erase]
  | .D => [.copy, .swap]

/-- The resource table is the literal four-row translation, not a post-hoc
string annotation. -/
theorem resourcePlan_exact (rule : PrimaryName) :
    (resourceMultiplicities rule, resourcePlan rule) = match rule with
      | .AZ => (((1, 0, 0), (1, 0, 0)), [])
      | .MO => (((1, 0, 0), (1, 0, 0)), [])
      | .MZ => (((1, 0, 0), (0, 0, 0)), [.erase])
      | .D => (((1, 1, 1), (2, 1, 1)), [.copy, .swap]) := by
  cases rule <;> rfl

/-- Groupoidal, transitive, and contextual closure of the four oriented
equation generators.  `ofGen` does not add an inverse orientation; symmetry is
recorded by its own proof constructor. -/
inductive ETop {σ : Type*} : Term σ → Term σ → Prop where
  | refl (a : Term σ) : ETop a a
  | ofGen {a b : Term σ} : EGen a b → ETop a b
  | symm {a b : Term σ} : ETop a b → ETop b a
  | trans {a b c : Term σ} : ETop a b → ETop b c → ETop a c
  | addCongr {a a' b b' : Term σ} : ETop a a' → ETop b b' →
      ETop (.add a b) (.add a' b')
  | mulCongr {a a' b b' : Term σ} : ETop a a' → ETop b b' →
      ETop (.mul a b) (.mul a' b')

namespace ETop

/-- Every equation generator is one legacy AC generator. -/
theorem gen_to_AC {σ : Type*} {a b : Term σ} (h : EGen a b) : AC a b := by
  cases h with
  | addAssoc a b c => exact .add_assoc a b c
  | addComm a b => exact .add_comm a b
  | mulAssoc a b c => exact .mul_assoc a b c
  | mulComm a b => exact .mul_comm a b

/-- Soundness of every typed `ETop` proof path for legacy AC. -/
theorem to_AC {σ : Type*} {a b : Term σ} (h : ETop a b) : AC a b := by
  induction h with
  | refl a => exact .refl a
  | ofGen h => exact gen_to_AC h
  | symm h ih => exact .symm ih
  | trans h₁ h₂ ih₁ ih₂ => exact .trans ih₁ ih₂
  | addCongr h₁ h₂ ih₁ ih₂ => exact .add_congr ih₁ ih₂
  | mulCongr h₁ h₂ ih₁ ih₂ => exact .mul_congr ih₁ ih₂

/-- Completeness: every proof in the legacy AC congruence compiles to an
explicit path in the groupoidal closure of the four displayed generators. -/
theorem of_AC {σ : Type*} {a b : Term σ} (h : AC a b) : ETop a b := by
  induction h with
  | refl a => exact .refl a
  | symm h ih => exact .symm ih
  | trans h₁ h₂ ih₁ ih₂ => exact .trans ih₁ ih₂
  | add_congr h₁ h₂ ih₁ ih₂ => exact .addCongr ih₁ ih₂
  | mul_congr h₁ h₂ ih₁ ih₂ => exact .mulCongr ih₁ ih₂
  | add_assoc a b c => exact .ofGen (.addAssoc a b c)
  | add_comm a b => exact .ofGen (.addComm a b)
  | mul_assoc a b c => exact .ofGen (.mulAssoc a b c)
  | mul_comm a b => exact .ofGen (.mulComm a b)

/-- The new proof-path relation presents exactly the four old AC equations. -/
theorem iff_AC {σ : Type*} {a b : Term σ} : ETop a b ↔ AC a b := by
  exact ⟨to_AC, of_AC⟩

/-- Equation paths preserve the termination weight. -/
theorem weight_eq {σ : Type*} {a b : Term σ} (h : ETop a b) :
    weight a = weight b := by
  exact AC.weight_eq (to_AC h)

/-- Typed context whiskering for equation paths. -/
theorem whisker {σ : Type*} (context : Context σ)
    {a b : Term σ} (h : ETop a b) :
    ETop (context.fill a) (context.fill b) := by
  induction context with
  | hole => exact h
  | addLeft context right ih => exact .addCongr ih (.refl right)
  | addRight left context ih => exact .addCongr (.refl left) ih
  | mulLeft context right ih => exact .mulCongr ih (.refl right)
  | mulRight left context ih => exact .mulCongr (.refl left) ih

end ETop

/-- One proof-producing modulo step, literally `E^top ; Step ; E^top`. -/
structure SStep {σ : Type*} (source target : Term σ) where
  primarySource : Term σ
  primaryTarget : Term σ
  pre : ETop source primarySource
  primary : Step primarySource primaryTarget
  post : ETop primaryTarget target

/-- The relation presented by proof-producing modulo steps. -/
def SRel {σ : Type*} (source target : Term σ) : Prop :=
  Nonempty (SStep source target)

/-- The ambient `E^top-R-E^top` family, kept separately named so the inclusion
cannot be confused with the legacy endpoint quotient. -/
def ERE {σ : Type*} (source target : Term σ) : Prop :=
  ∃ primarySource primaryTarget,
    ETop source primarySource ∧ Step primarySource primaryTarget ∧
      ETop primaryTarget target

/-- Every primary contextual rewrite is an S-step with empty equation paths. -/
theorem step_subset_s {σ : Type*} {source target : Term σ}
    (h : Step source target) : SRel source target := by
  exact ⟨⟨source, target, .refl source, h, .refl target⟩⟩

/-- In particular every one of the exact four root rules lies in S. -/
theorem root_subset_s {σ : Type*} {source target : Term σ}
    (h : Root source target) : SRel source target := by
  exact step_subset_s (.root h)

/-- Every S edge exposes its checked `E^top-R-E^top` decomposition. -/
theorem s_subset_ere {σ : Type*} {source target : Term σ}
    (h : SRel source target) : ERE source target := by
  rcases h with ⟨step⟩
  exact ⟨step.primarySource, step.primaryTarget,
    step.pre, step.primary, step.post⟩

/-- Conversely the displayed decomposition constructs the typed S record. -/
theorem ere_subset_s {σ : Type*} {source target : Term σ}
    (h : ERE source target) : SRel source target := by
  rcases h with ⟨primarySource, primaryTarget, pre, primary, post⟩
  exact ⟨⟨primarySource, primaryTarget, pre, primary, post⟩⟩

/-- Every raw symbolic S-step strictly decreases weight. -/
theorem SStep.decreases {σ : Type*} {source target : Term σ}
    (h : SStep source target) : weight target < weight source := by
  calc
    weight target = weight h.primaryTarget := (ETop.weight_eq h.post).symm
    _ < weight h.primarySource := Step.decreases h.primary
    _ = weight source := (ETop.weight_eq h.pre).symm

/-- Relation-level form of symbolic S termination. -/
theorem SRel.decreases {σ : Type*} {source target : Term σ}
    (h : SRel source target) : weight target < weight source := by
  rcases h with ⟨step⟩
  exact step.decreases

/-- Global well-foundedness for all raw substitutions and contexts represented
by S, not a ground or bounded computation. -/
theorem sRel_wellFounded {σ : Type*} :
    WellFounded (fun (target source : Term σ) => SRel source target) := by
  refine Subrelation.wf ?_ (measure (fun term : Term σ => weight term)).wf
  intro target source h
  exact SRel.decreases h

/-- Whiskering preserves a complete proof-producing S decomposition. -/
def SStep.whisker {σ : Type*} (context : Context σ)
    {source target : Term σ} (h : SStep source target) :
    SStep (context.fill source) (context.fill target) :=
  ⟨context.fill h.primarySource, context.fill h.primaryTarget,
   ETop.whisker context h.pre, Context.whiskerStep context h.primary,
   ETop.whisker context h.post⟩

/-- Minimal typed carrier for `P_AC = (R,E,S)`.  Context closure of `R` is
`Step`; `S` stores the proof-producing modulo decomposition. -/
structure PolygraphModulo (σ : Type*) where
  R : Term σ → Term σ → Prop
  E : Term σ → Term σ → Prop
  S : Term σ → Term σ → Prop
  resources : PrimaryName → List ResourceCell

/-- The Work-92 presentation. -/
def PAC (σ : Type*) : PolygraphModulo σ where
  R := Root
  E := EGen
  S := SRel
  resources := resourcePlan

/-- The literal forward E orientation still has its exact symbolic two-cycle. -/
theorem orientedE_twoCycle {σ : Type*} (a b : Term σ) :
    (PAC σ).E (.add a b) (.add b a) ∧
      (PAC σ).E (.add b a) (.add a b) := by
  exact EGen.addComm_twoCycle a b

/-- Consequently the displayed forward E orientation is not well-founded. -/
theorem orientedE_not_wellFounded {σ : Type*} (a b : Term σ) :
    ¬ WellFounded (fun (target source : Term σ) => (PAC σ).E source target) := by
  exact eGen_not_wellFounded a b

#print axioms ETop.iff_AC
#print axioms sRel_wellFounded
#print axioms orientedE_not_wellFounded
#print axioms resourcePlan_exact

end EnvLean.ACProofPresentation
