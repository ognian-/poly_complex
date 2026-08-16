import EnvLean.UAPoly
import EnvLean.GeometricKernel
import EnvLean.GeometricFDT

set_option linter.style.header false

/-!
# Work 97: set-level geometric UAPoly disposition

The exact Work-85 move components and the Work-48 evaluator-kernel quotient
are different quotients.  A sound frozen aggregate adapter makes `Phi`
constant on every finite move path, hence gives a map from the component set
to the implemented image of `Phi`.  Work 88's `K0` and `G(empty)` endpoints
are different component classes with the same image, so this geometric map is
not injective.

The scalar quotient equivalence remains intact.  The three geometric Work-94
coherence/FDT verdicts are also retained as independent `open` tags: neither
direction of inference between `pi0` and proof-path coherence is used.
-/

namespace EnvLean.GeometricUAPoly

universe u

open EnvLean.ArithmeticMacroball
open EnvLean.GeometricKernel
open EnvLean.GeometricKernelContracts

/-! ## Exact sound path quotient -/

/-- The exact Work-85 one-step relation, its embedding into Work 88's broader
profile-preserving obstruction relation, inverse closure, and semantic
soundness.  Python supplies the executable certified adapter; Lean keeps that
bridge explicit rather than postulating its inhabitance. -/
structure ExactMTotalAdapter (GBall : Type u) where
  frozen : FrozenAggregateAdapter GBall
  step : GBall → GBall → Prop
  stepSymm : ∀ {source target}, step source target → step target source
  stepToFrozen : ∀ {source target}, step source target →
    FrozenAggregateStep frozen source target
  stepSound : ∀ {source target},
    step source target →
      semanticPhi (frozen.boundary source) =
        semanticPhi (frozen.boundary target)

theorem frozenAggregateStep_symm {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall)
    {source target : GBall}
    (step : FrozenAggregateStep adapter source target) :
    FrozenAggregateStep adapter target source := by
  cases step with
  | vertical literalBoundary =>
      exact FrozenAggregateStep.vertical _ _ literalBoundary.symm
  | structural profileEquality =>
      exact FrozenAggregateStep.structural _ _ profileEquality.symm

theorem frozenAggregatePath_symm {GBall : Type u}
    (adapter : FrozenAggregateAdapter GBall)
    {source target : GBall}
    (path : FrozenAggregatePath adapter source target) :
    FrozenAggregatePath adapter target source := by
  induction path with
  | refl => exact .refl
  | tail path step inductionHypothesis =>
      exact (Relation.ReflTransGen.single
        (frozenAggregateStep_symm adapter step)).trans inductionHypothesis

abbrev ExactMTotalPath {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) :=
  Relation.ReflTransGen adapter.step

theorem exactMTotalPath_symm {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall)
    {source target : GBall}
    (path : ExactMTotalPath adapter source target) :
    ExactMTotalPath adapter target source := by
  induction path with
  | refl => exact .refl
  | tail path step inductionHypothesis =>
      exact (Relation.ReflTransGen.single
        (adapter.stepSymm step)).trans inductionHypothesis

theorem exactMTotalPath_to_frozen {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall)
    {source target : GBall}
    (path : ExactMTotalPath adapter source target) :
    FrozenAggregatePath adapter.frozen source target := by
  induction path with
  | refl => exact .refl
  | tail path step inductionHypothesis =>
      exact inductionHypothesis.tail (adapter.stepToFrozen step)

theorem exactMTotalPath_phi {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall)
    {source target : GBall}
    (path : ExactMTotalPath adapter source target) :
    semanticPhi (adapter.frozen.boundary source) =
      semanticPhi (adapter.frozen.boundary target) := by
  induction path with
  | refl => rfl
  | tail path step inductionHypothesis =>
      exact inductionHypothesis.trans (adapter.stepSound step)

/-- The actual set-level `pi0` relation: arbitrary finite paths in the exact
declared presentation.  Symmetry uses the inverse-closed Work-85 occurrence
family, exposed by `ExactMTotalAdapter.stepSymm`. -/
def componentSetoid {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) : Setoid GBall where
  r := ExactMTotalPath adapter
  iseqv := {
    refl := fun _ => .refl
    symm := fun path => exactMTotalPath_symm adapter path
    trans := fun left right => left.trans right
  }

abbrev GeometricPi0 {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) :=
  Quotient (componentSetoid adapter)

/-- The implemented semantic image on exactly the declared certified class. -/
abbrev ImplementedPhiImage {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) :=
  { value : SemanticPolynomial //
      ∃ ball : GBall, semanticPhi (adapter.frozen.boundary ball) = value }

noncomputable def phiImageValue {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) (ball : GBall) :
    ImplementedPhiImage adapter :=
  ⟨semanticPhi (adapter.frozen.boundary ball), ball, rfl⟩

/-- Soundness, and only soundness, descends `Phi` to component classes. -/
noncomputable def componentPhi {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) :
    GeometricPi0 adapter → ImplementedPhiImage adapter :=
  Quotient.lift (phiImageValue adapter) (by
    intro source target path
    apply Subtype.ext
    exact exactMTotalPath_phi adapter path)

theorem componentPhi_mk {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) (ball : GBall) :
    componentPhi adapter (Quotient.mk (componentSetoid adapter) ball) =
      phiImageValue adapter ball := by
  rfl

/-- Surjectivity is definitional because the codomain is the implemented
image.  It supplies no injectivity. -/
theorem componentPhi_surjective {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) :
    Function.Surjective (componentPhi adapter) := by
  rintro ⟨value, ball, equality⟩
  refine ⟨Quotient.mk (componentSetoid adapter) ball, ?_⟩
  apply Subtype.ext
  exact equality

/-! ## The direct Work-88 noninjectivity witness -/

noncomputable def k0Component {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) : GeometricPi0 adapter :=
  Quotient.mk (componentSetoid adapter) adapter.frozen.k0

noncomputable def gEmptyComponent {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) : GeometricPi0 adapter :=
  Quotient.mk (componentSetoid adapter) adapter.frozen.gEmpty

theorem k0Component_ne_gEmptyComponent {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) :
    k0Component adapter ≠ gEmptyComponent adapter := by
  intro equality
  have exactPath : ExactMTotalPath adapter
      adapter.frozen.k0 adapter.frozen.gEmpty := Quotient.exact equality
  have path := exactMTotalPath_to_frozen adapter exactPath
  exact no_frozenAggregatePath_K0_to_GEmpty adapter.frozen path

theorem componentPhi_k0_eq_gEmpty {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) :
    componentPhi adapter (k0Component adapter) =
      componentPhi adapter (gEmptyComponent adapter) := by
  apply Subtype.ext
  exact adapter_endpoints_equal_Phi adapter.frozen

/-- The selected Work-97 branch: the component-to-semantics map is directly
noninjective for frozen `M_total`.  This does not quantify over every finite
local presentation. -/
theorem componentPhi_not_injective {GBall : Type u}
    (adapter : ExactMTotalAdapter GBall) :
    ¬ Function.Injective (componentPhi adapter) := by
  intro injective
  exact k0Component_ne_gEmptyComponent adapter
    (injective (componentPhi_k0_eq_gEmpty adapter))

/-! ## Scalar comparison and independent coherence tags -/

/-- Work 67's scalar semantic-kernel equivalence is unaffected by the
geometric counterexample. -/
noncomputable def scalarSemanticKernelEquiv (n m : Nat) :=
  EnvLean.UAPoly.Scalar.semanticKernelEquiv n m

inductive GeometricQuotientVerdict where
  | provedInjective
  | refutedForMTotal
  | conditional
deriving DecidableEq, Repr

def selectedGeometricQuotientVerdict : GeometricQuotientVerdict :=
  .refutedForMTotal

@[simp] theorem selectedGeometricQuotientVerdict_exact :
    selectedGeometricQuotientVerdict = .refutedForMTotal := by
  rfl

/-- The local three-way disposition is the exact image of the imported
Work-88 branch, rather than an independently selected tag. -/
def kernelVerdictToGeometricQuotientVerdict :
    EnvLean.GeometricKernel.GeometricKernelVerdict → GeometricQuotientVerdict
  | .positive => .provedInjective
  | .negativeForMTotal => .refutedForMTotal
  | .open => .conditional

@[simp] theorem selectedGeometricBranch_agrees_with_Work88 :
    kernelVerdictToGeometricQuotientVerdict
        EnvLean.GeometricKernel.selectedVerdict =
      selectedGeometricQuotientVerdict := by
  rw [EnvLean.GeometricKernel.selectedVerdict_exact]
  rfl

/-- The typed comparison needed by Work 97: scalar evaluator-kernel
bijectivity survives, while the exact geometric component map is
noninjective.  The conjunction supplies no coercion between the two domains. -/
theorem scalar_bijective_and_geometric_noninjective
    {GBall : Type u} (adapter : ExactMTotalAdapter GBall) (n m : Nat) :
    Function.Bijective (scalarSemanticKernelEquiv n m) ∧
      ¬ Function.Injective (componentPhi adapter) := by
  exact ⟨(scalarSemanticKernelEquiv n m).bijective,
    componentPhi_not_injective adapter⟩

/-- A normal-form section for a separately typed syntax supplies no reflection
theorem for exact geometric move components. -/
def normalFormSectionImpliesGeometricInjectivity : Bool := false

@[simp] theorem normalFormSectionImpliesGeometricInjectivity_exact :
    normalFormSectionImpliesGeometricInjectivity = false := by
  rfl

/-- The stronger all-finite-locality branch was not proved. -/
def negativeForAllFiniteLocality : Bool := false

@[simp] theorem negativeForAllFiniteLocality_exact :
    negativeForAllFiniteLocality = false := by
  rfl

@[simp] theorem geometricWork94_statuses_exact :
    EnvLean.GeometricFDT.geometricDoubleCoherenceDisposition.verdict =
        .open_ ∧
      EnvLean.GeometricFDT.geometricGlobularCoherenceDisposition.verdict =
        .open_ ∧
      EnvLean.GeometricFDT.geometricFiniteDerivationTypeDisposition.verdict =
        .open_ := by
  exact ⟨EnvLean.GeometricFDT.geometric_double_status_open,
    EnvLean.GeometricFDT.geometric_globular_status_open,
    EnvLean.GeometricFDT.geometric_fdt_status_open⟩

/-- A `pi0` counterexample has no converse implication to path coherence. -/
theorem pi0_noninjectivity_does_not_supply_coherence
    (pi0Noninjective : Prop) :
    pi0Noninjective →
      EnvLean.GeometricFDT.geometricDoubleCoherenceDisposition.verdict =
          .open_ ∧
        EnvLean.GeometricFDT.geometricGlobularCoherenceDisposition.verdict =
          .open_ ∧
        EnvLean.GeometricFDT.geometricFiniteDerivationTypeDisposition.verdict =
          .open_ := by
  intro _
  exact geometricWork94_statuses_exact

end EnvLean.GeometricUAPoly

#print axioms EnvLean.GeometricUAPoly.exactMTotalPath_phi
#print axioms EnvLean.GeometricUAPoly.componentPhi_surjective
#print axioms EnvLean.GeometricUAPoly.k0Component_ne_gEmptyComponent
#print axioms EnvLean.GeometricUAPoly.componentPhi_not_injective
#print axioms EnvLean.GeometricUAPoly.scalarSemanticKernelEquiv
#print axioms EnvLean.GeometricUAPoly.selectedGeometricQuotientVerdict_exact
#print axioms EnvLean.GeometricUAPoly.selectedGeometricBranch_agrees_with_Work88
#print axioms EnvLean.GeometricUAPoly.scalar_bijective_and_geometric_noninjective
#print axioms EnvLean.GeometricUAPoly.normalFormSectionImpliesGeometricInjectivity_exact
#print axioms EnvLean.GeometricUAPoly.geometricWork94_statuses_exact
