import EnvLean.GeometricKernelReduction

set_option linter.style.header false

/-!
# Work 113: tree--cotree Morse-localized classification

The executable side constructs and replays the cellular matrices, a perfect
tree--cotree matching, integral chain maps `p` and `i`, and an integral chain
homotopy `h`.  This file proves the structural mathematics used to interpret
those certificates:

* a stored strict topological ranking excludes directed Hasse cycles;
* the tree/cotree cell counts force critical vector `(1,0,1)`;
* transfer along the included fundamental generator preserves its pairing;
* the genuine `Relation.EqvGen` object-component quotient of the generated
  contraction relation is equivalent to the literal image of semantic `Phi`.

Choices index constructors of a Type-valued generator and free zigzag syntax,
so they remain explicit path terms.  `EqvGen` is precisely the
proof-irrelevant component truncation (proved below); no category laws or
path quotient are supplied.  The component theorem therefore asserts
nothing about hom-sets, path equality, coherence, or reflection to literal
`v3.1` geometry.
-/

namespace EnvLean.MorseLocalizedClassification

open EnvLean.GeometricKernelReduction
open EnvLean.GeometricKernelContracts
open EnvLean.ArithmeticMacroball

universe u v

/-! ## A replayable acyclicity boundary -/

/-- A finite certificate may prove acyclicity by assigning a natural rank
that decreases along every directed Hasse edge.  The Python certificate stores
the corresponding complete topological order. -/
structure StrictRankCertificate (Cell : Type u) (step : Cell → Cell → Prop) where
  rank : Cell → Nat
  decreases : ∀ {source target}, step source target → rank target < rank source

theorem transGen_rank_decreases
    {Cell : Type u} {step : Cell → Cell → Prop}
    (certificate : StrictRankCertificate Cell step)
    {source target : Cell}
    (path : Relation.TransGen step source target) :
    certificate.rank target < certificate.rank source := by
  induction path with
  | single oneStep =>
      exact certificate.decreases oneStep
  | tail _ oneStep inductionHypothesis =>
      exact Nat.lt_trans (certificate.decreases oneStep) inductionHypothesis

/-- A strict ranking rules out every nonempty directed Hasse cycle. -/
theorem strictRank_no_directed_cycle
    {Cell : Type u} {step : Cell → Cell → Prop}
    (certificate : StrictRankCertificate Cell step) :
    ∀ cell, ¬ Relation.TransGen step cell cell := by
  intro cell cycle
  exact (Nat.lt_irrefl (certificate.rank cell))
    (transGen_rank_decreases certificate cycle)

/-! ## Tree--cotree counts -/

/-- The count shadow of one verified rooted primal tree and complementary
dual tree.  The executable certificate additionally stores every parent edge,
depth, matching pair, and the full Hasse topological order. -/
structure TreeCotreeCounts where
  vertices : Nat
  edges : Nat
  faces : Nat
  vertexPairs : Nat
  facePairs : Nat
  primalTreeCount : vertices = vertexPairs + 1
  dualTreeCount : faces = facePairs + 1
  edgePartition : edges = vertexPairs + facePairs

def TreeCotreeCounts.criticalVector (counts : TreeCotreeCounts) :
    Nat × Nat × Nat :=
  (counts.vertices - counts.vertexPairs,
    counts.edges - counts.vertexPairs - counts.facePairs,
    counts.faces - counts.facePairs)

/-- A spanning tree and complementary dual tree leave exactly one vertex, no
edge, and one face unmatched. -/
theorem treeCotree_criticalVector_eq_101 (counts : TreeCotreeCounts) :
    counts.criticalVector = (1, 0, 1) := by
  rcases counts with
    ⟨vertices, edges, faces, vertexPairs, facePairs,
      primalTreeCount, dualTreeCount, edgePartition⟩
  subst vertices
  subst faces
  subst edges
  simp [TreeCotreeCounts.criticalVector]

/-! ## Pairing transfer through the certified SDR -/

/-- If the inclusion sends the sole critical two-generator to the source
fundamental cycle, the pulled-back cochain has exactly the original pairing.
This is the abstract identity instantiated by the exact integral matrices. -/
theorem transferredPairing_eq
    {SourceTwo : Type u} {CriticalTwo : Type v} {R : Type*}
    (mu : SourceTwo → R)
    (inclusionTwo : CriticalTwo → SourceTwo)
    (sourceCycle : SourceTwo)
    (criticalCycle : CriticalTwo)
    (includesFundamentalCycle : inclusionTwo criticalCycle = sourceCycle) :
    (mu ∘ inclusionTwo) criticalCycle = mu sourceCycle := by
  simp [Function.comp_apply, includesFundamentalCycle]

/-- The formal shadow of the replayed integral deformation retract.  Its
fields are conclusions checked from matrices in Python, not assumptions used
to admit arbitrary geometric arrows. -/
structure DecoratedMorseSDR (Weight : Type u) where
  sourceWeight : Weight
  targetWeight : Weight
  projectionInclusionIdentity : Prop
  identityMinusInclusionProjectionHomotopicToZero : Prop
  projectionInclusionProof : projectionInclusionIdentity
  homotopyProof : identityMinusInclusionProjectionHomotopicToZero
  transferredPairing : sourceWeight = targetWeight

theorem DecoratedMorseSDR.weight_eq
    {Weight : Type u} (sdr : DecoratedMorseSDR Weight) :
    sdr.sourceWeight = sdr.targetWeight :=
  sdr.transferredPairing

/-! ## The explicitly generated localization relation -/

/-- `Base` is the exact admitted Work-80 domain.  `coefficient` is Work 86's
canonical coefficient table (whose polynomial replay is semantic `Phi`).
Every base object carries a nonempty type of replayed tree--cotree choices.
Different elements of that type remain different generator terms. -/
structure AdmittedFamily (Base : Type u) (Coefficient : Type v) where
  coefficient : Base → Coefficient
  Choice : Base → Type
  choiceExists : ∀ object, Nonempty (Choice object)

/-- Only coefficient values actually realized by admitted base objects occur
as normal objects.  Thus the target of the component equivalence is `im(Phi)`,
not an unjustified whole polynomial ring. -/
abbrev ImageCoefficient
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :=
  Set.range family.coefficient

def realizedCoefficient
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) (object : Base) :
    ImageCoefficient family :=
  ⟨family.coefficient object, ⟨object, rfl⟩⟩

inductive PolyMorseObject
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) where
  | original (object : Base)
  | normal (coefficient : ImageCoefficient family)

def imageCoefficient
    {Base : Type u} {Coefficient : Type v}
    {family : AdmittedFamily Base Coefficient} :
    PolyMorseObject family → ImageCoefficient family
  | .original object => ⟨family.coefficient object, ⟨object, rfl⟩⟩
  | .normal coefficient => coefficient

def objectWeight
    {Base : Type u} {Coefficient : Type v}
    {family : AdmittedFamily Base Coefficient} :
    PolyMorseObject family → Coefficient :=
  fun object => (imageCoefficient object).1

/-- The sole directed generator is a certified contraction.  The choice is a
field of the constructor, so two choices remain distinct generating terms.
Reverse path terms are supplied separately by `PolyMorseZigzag`; `EqvGen`
retains only their object-connectivity shadow. -/
inductive PolyMorseGenerator
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :
    PolyMorseObject family → PolyMorseObject family → Type (max u v) where
  | contraction (object : Base) (choice : family.Choice object) :
      PolyMorseGenerator family
        (.original object)
        (.normal (realizedCoefficient family object))

/-- The free typed zigzag presentation generated by contractions and their
formal reverse steps.  Unlike `MorseStep`/`EqvGen`, this lives in `Type` and
therefore retains the actual tree--cotree choice in every edge term.  No path
equations or groupoid coherence are imposed here. -/
inductive PolyMorseZigzag
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :
    PolyMorseObject family → PolyMorseObject family → Type (max u v) where
  | nil (object : PolyMorseObject family) :
      PolyMorseZigzag family object object
  | contract (object : Base) (choice : family.Choice object) :
      PolyMorseZigzag family
        (.original object)
        (.normal (realizedCoefficient family object))
  | expand (object : Base) (choice : family.Choice object) :
      PolyMorseZigzag family
        (.normal (realizedCoefficient family object))
        (.original object)
  | trans {source middle target : PolyMorseObject family}
      (left : PolyMorseZigzag family source middle)
      (right : PolyMorseZigzag family middle target) :
      PolyMorseZigzag family source target

noncomputable def PolyMorseZigzag.reverse
    {Base : Type u} {Coefficient : Type v}
    {family : AdmittedFamily Base Coefficient}
    {source target : PolyMorseObject family}
    (path : PolyMorseZigzag family source target) :
    PolyMorseZigzag family target source := by
  induction path with
  | nil object => exact .nil object
  | contract object choice => exact .expand object choice
  | expand object choice => exact .contract object choice
  | trans left right leftHypothesis rightHypothesis =>
      exact .trans rightHypothesis leftHypothesis

def MorseStep
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :
    PolyMorseObject family → PolyMorseObject family → Prop :=
  fun source target => Nonempty (PolyMorseGenerator family source target)

abbrev MorseConnected
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :=
  Relation.EqvGen (MorseStep family)

abbrev MorseComponent
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :=
  Quotient (Relation.EqvGen.setoid (MorseStep family))

theorem contractionStep
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (object : Base) (choice : family.Choice object) :
    MorseStep family
      (.original object) (.normal (realizedCoefficient family object)) :=
  ⟨PolyMorseGenerator.contraction object choice⟩

/-- Forgetting the edge terms of a typed zigzag gives exactly its `pi0`
connectivity witness.  This is the deliberate truncation boundary: choices
remain visible in `PolyMorseZigzag`, while `MorseConnected` remembers only
existence of a path. -/
theorem PolyMorseZigzag.toConnected
    {Base : Type u} {Coefficient : Type v}
    {family : AdmittedFamily Base Coefficient}
    {source target : PolyMorseObject family}
    (path : PolyMorseZigzag family source target) :
    MorseConnected family source target := by
  induction path with
  | nil object =>
      exact Relation.EqvGen.refl object
  | contract object choice =>
      exact Relation.EqvGen.rel _ _ (contractionStep family object choice)
  | expand object choice =>
      exact Relation.EqvGen.symm _ _
        (Relation.EqvGen.rel _ _ (contractionStep family object choice))
  | trans left right leftHypothesis rightHypothesis =>
      exact Relation.EqvGen.trans _ _ _ leftHypothesis rightHypothesis

theorem connected_iff_nonempty_typedZigzag
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (source target : PolyMorseObject family) :
    MorseConnected family source target ↔
      Nonempty (PolyMorseZigzag family source target) := by
  constructor
  · intro connected
    induction connected with
    | rel source target step =>
        rcases step with ⟨generator⟩
        cases generator with
        | contraction object choice =>
            exact ⟨.contract object choice⟩
    | refl object =>
        exact ⟨.nil object⟩
    | symm source target path inductionHypothesis =>
        rcases inductionHypothesis with ⟨typedPath⟩
        exact ⟨typedPath.reverse⟩
    | trans source middle target left right
        leftHypothesis rightHypothesis =>
        rcases leftHypothesis with ⟨leftPath⟩
        rcases rightHypothesis with ⟨rightPath⟩
        exact ⟨.trans leftPath rightPath⟩
  · rintro ⟨path⟩
    exact path.toConnected

def componentClass
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (object : PolyMorseObject family) : MorseComponent family :=
  Quotient.mk _ object

theorem generator_preserves_imageCoefficient
    {Base : Type u} {Coefficient : Type v}
    {family : AdmittedFamily Base Coefficient}
    {source target : PolyMorseObject family}
    (generator : PolyMorseGenerator family source target) :
    imageCoefficient source = imageCoefficient target := by
  cases generator
  rfl

theorem step_preserves_imageCoefficient
    {Base : Type u} {Coefficient : Type v}
    {family : AdmittedFamily Base Coefficient}
    {source target : PolyMorseObject family}
    (step : MorseStep family source target) :
    imageCoefficient source = imageCoefficient target := by
  rcases step with ⟨generator⟩
  exact generator_preserves_imageCoefficient generator

theorem connected_preserves_imageCoefficient
    {Base : Type u} {Coefficient : Type v}
    {family : AdmittedFamily Base Coefficient}
    {source target : PolyMorseObject family}
    (connected : MorseConnected family source target) :
    imageCoefficient source = imageCoefficient target := by
  induction connected with
  | rel source target oneStep =>
      exact step_preserves_imageCoefficient oneStep
  | refl => rfl
  | symm source target path inductionHypothesis =>
      exact inductionHypothesis.symm
  | trans source middle target left right leftHypothesis rightHypothesis =>
      exact leftHypothesis.trans rightHypothesis

theorem connected_preserves_weight
    {Base : Type u} {Coefficient : Type v}
    {family : AdmittedFamily Base Coefficient}
    {source target : PolyMorseObject family}
    (connected : MorseConnected family source target) :
    objectWeight source = objectWeight target := by
  exact congrArg Subtype.val (connected_preserves_imageCoefficient connected)

theorem normalizationConnected
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (object : PolyMorseObject family) :
    MorseConnected family object (.normal (imageCoefficient object)) := by
  cases object with
  | original base =>
      rcases family.choiceExists base with ⟨choice⟩
      let source : PolyMorseObject family := PolyMorseObject.original base
      let target : PolyMorseObject family :=
        PolyMorseObject.normal (realizedCoefficient family base)
      exact Relation.EqvGen.rel
        source target
        (contractionStep family base choice)
  | normal coefficient =>
      exact Relation.EqvGen.refl (PolyMorseObject.normal coefficient)

/-- Completeness and soundness for every object of the generated domain,
including realized critical normals. -/
theorem localized_connected_iff_imageCoefficient_eq
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (source target : PolyMorseObject family) :
    MorseConnected family source target ↔
      imageCoefficient source = imageCoefficient target := by
  constructor
  · exact connected_preserves_imageCoefficient
  · intro equality
    have sourcePath := normalizationConnected family source
    have targetPath := normalizationConnected family target
    rw [equality] at sourcePath
    exact Relation.EqvGen.trans
      source (.normal (imageCoefficient target)) target
      sourcePath
      (Relation.EqvGen.symm
        target (.normal (imageCoefficient target)) targetPath)

theorem localized_connected_iff_weight_eq
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (source target : PolyMorseObject family) :
    MorseConnected family source target ↔
      objectWeight source = objectWeight target := by
  rw [localized_connected_iff_imageCoefficient_eq]
  constructor
  · intro equality
    exact congrArg Subtype.val equality
  · intro equality
    exact Subtype.ext equality

def componentImage
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :
    MorseComponent family → ImageCoefficient family :=
  Quotient.lift imageCoefficient (by
    intro source target connected
    exact connected_preserves_imageCoefficient connected)

/-- The genuine quotient of the generated localization is exactly the image
of the coefficient map.  This derives injectivity with `Quotient.exact`/
`Quotient.sound`; it does not assume component separation. -/
noncomputable def componentEquivImage
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient) :
    MorseComponent family ≃ ImageCoefficient family where
  toFun := componentImage family
  invFun := fun coefficient => componentClass family (.normal coefficient)
  left_inv := by
    intro component
    refine Quotient.inductionOn component ?_
    intro object
    apply Quotient.sound
    exact (normalizationConnected family object).symm
  right_inv := by
    intro coefficient
    rfl

/-- Restricting the equivalence to original objects gives the promised
`Phi`-classification statement. -/
theorem original_components_classified_by_coefficient
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (left right : Base) :
    componentClass family (.original left) =
      componentClass family (.original right) ↔
      family.coefficient left = family.coefficient right := by
  constructor
  · intro sameComponent
    exact connected_preserves_weight (Quotient.exact sameComponent)
  · intro sameCoefficient
    apply Quotient.sound
    exact (localized_connected_iff_weight_eq family
      (.original left) (.original right)).2 sameCoefficient

/-! ## Choices are visible, not silently coherent -/

/-- The literal typed comparison zigzag `rho(q)^{-1}; rho(q')`.  Its two
choice arguments occur in the returned term; no theorem identifies it with
`nil`, with another comparison, or with a morphism in a quotient groupoid. -/
def choiceComparisonZigzag
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (object : Base)
    (leftChoice rightChoice : family.Choice object) :
    PolyMorseZigzag family
      (.normal (realizedCoefficient family object))
      (.normal (realizedCoefficient family object)) :=
  .trans (.expand object leftChoice) (.contract object rightChoice)

/-- The proof-irrelevant component shadow of `choiceComparisonZigzag`. -/
theorem choiceComparisonLoop
    {Base : Type u} {Coefficient : Type v}
    (family : AdmittedFamily Base Coefficient)
    (object : Base)
    (leftChoice rightChoice : family.Choice object) :
    MorseConnected family
      (.normal (realizedCoefficient family object))
      (.normal (realizedCoefficient family object)) := by
  exact (choiceComparisonZigzag family object leftChoice rightChoice).toConnected

/-- A fixed-point-free automorphism rules out an automorphism-natural choice
of a root vertex.  Work 113 instantiates this with the all-zero tetrahedral
double transposition. -/
theorem no_automorphism_natural_root
    {Vertex : Type u}
    (automorphism : Equiv.Perm Vertex)
    (fixedPointFree : ∀ vertex, automorphism vertex ≠ vertex) :
    ¬ ∃ root, automorphism root = root := by
  intro naturalRoot
  rcases naturalRoot with ⟨root, fixed⟩
  exact fixedPointFree root fixed

/-! ## Work-86 coefficient specialization -/

abbrev Work86CoefficientTable := OccurrenceMonomial →₀ ℤ

/-- A Work-86 coefficient table is definitionally a finitely supported
integer function on multisets.  Reindexing its domain by multiset counting
gives the usual monomial-basis presentation of the semantic polynomial ring. -/
noncomputable def coefficientTableEquivPolynomial :
    Work86CoefficientTable ≃+ SemanticPolynomial :=
  (Finsupp.domCongr Multiset.toFinsupp.toEquiv).trans
    AddMonoidAlgebra.coeffAddEquiv.symm

theorem multisetProductX_eq_monomial (monomial : OccurrenceMonomial) :
    Multiset.prod
        (Multiset.map
          (fun atom : SemanticVariable =>
            (MvPolynomial.X atom : SemanticPolynomial)) monomial) =
      MvPolynomial.monomial monomial.toFinsupp 1 := by
  induction monomial using Multiset.induction_on with
  | empty => simp [Multiset.toFinsupp_zero]
  | @cons atom monomial inductionHypothesis =>
      rw [Multiset.map_cons, Multiset.prod_cons, inductionHypothesis]
      simp only [MvPolynomial.X, MvPolynomial.monomial_mul, one_mul]
      congr 1
      rw [show atom ::ₘ monomial = ({atom} : Multiset SemanticVariable) + monomial by
        rfl, Multiset.toFinsupp_add, Multiset.toFinsupp_singleton]

theorem replayCollectedPolynomial_eq_coefficientTableEquiv
    (coefficients : Work86CoefficientTable) :
    replayCollectedPolynomial coefficients =
      coefficientTableEquivPolynomial coefficients := by
  classical
  induction coefficients using Finsupp.induction with
  | zero =>
      simp [replayCollectedPolynomial, coefficientTableEquivPolynomial]
  | @single_add monomial coefficient coefficients notInSupport
      coefficientNonzero inductionHypothesis =>
      rw [map_add, map_add, inductionHypothesis]
      simp [replayCollectedPolynomial, coefficientTableEquivPolynomial,
        multisetProductX_eq_monomial, Finsupp.domCongr_apply]
      change MvPolynomial.C coefficient *
          MvPolynomial.monomial monomial.toFinsupp 1 =
        MvPolynomial.monomial monomial.toFinsupp coefficient
      rw [MvPolynomial.C_mul_monomial, mul_one]

/-- Hence replay to the semantic polynomial ring is injective.  This is the
load-bearing converse that turns coefficient classification into literal
`Phi` classification, rather than merely a map to a common evaluator. -/
theorem replayCollectedPolynomial_injective :
    Function.Injective replayCollectedPolynomial := by
  intro left right equality
  rw [replayCollectedPolynomial_eq_coefficientTableEquiv,
    replayCollectedPolynomial_eq_coefficientTableEquiv] at equality
  exact coefficientTableEquivPolynomial.injective equality

/-- This names the precise formal codomain used by the executable normal
object.  `replayCollectedPolynomial` converts it to semantic `Phi`; no SymPy
equality is used as a rewrite path. -/
noncomputable def work86Family
    (Base : Type u)
    (occurrences : Base → List EnvLean.ArithmeticMacroball.RawSignedOccurrence)
    (Choice : Base → Type)
    (choiceExists : ∀ object, Nonempty (Choice object)) :
    AdmittedFamily Base Work86CoefficientTable where
  coefficient := fun object => collectCoefficients (occurrences object)
  Choice := Choice
  choiceExists := choiceExists

/-- On actual semantic boundaries, equality of the Work-86 coefficient table
is equivalent—not merely sufficient—to equality of semantic `Phi`. -/
theorem coefficientTable_eq_iff_semanticPhi_eq
    (left right : RawSemanticBoundary) :
    collectCoefficients (occurrenceList left) =
        collectCoefficients (occurrenceList right) ↔
      EnvLean.ArithmeticMacroball.semanticPhi left =
        EnvLean.ArithmeticMacroball.semanticPhi right := by
  constructor
  · intro equality
    have replayEquality := congrArg replayCollectedPolynomial equality
    simpa only [replay_occurrenceList_eq_semanticPhi] using replayEquality
  · intro equality
    apply replayCollectedPolynomial_injective
    simpa only [replay_occurrenceList_eq_semanticPhi] using equality

/-- The exact Work-80 semantic-sphere specialization of `work86Family`.
Regularity and orientation are carried by `SemanticSphere`, rather than
silently quantified over arbitrary raw boundaries. -/
noncomputable def semanticSphereWork86Family
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    AdmittedFamily SemanticSphere Work86CoefficientTable :=
  work86Family SemanticSphere
    (fun sphere => occurrenceList sphere.boundary) Choice choiceExists

abbrev SemanticPhiImage := Set.range spherePhi

/-- Replay transports every realized coefficient table to the corresponding
realized semantic polynomial. -/
noncomputable def semanticSphereCoefficientImageToPhiImage
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    ImageCoefficient (semanticSphereWork86Family Choice choiceExists) →
      SemanticPhiImage :=
  fun coefficient =>
    ⟨replayCollectedPolynomial coefficient.1, by
      rcases coefficient.2 with ⟨sphere, equality⟩
      change collectCoefficients (occurrenceList sphere.boundary) =
        coefficient.1 at equality
      refine ⟨sphere, ?_⟩
      rw [spherePhi, ← replay_occurrenceList_eq_semanticPhi]
      exact congrArg replayCollectedPolynomial equality⟩

theorem semanticSphereCoefficientImageToPhiImage_injective
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.Injective
      (semanticSphereCoefficientImageToPhiImage Choice choiceExists) := by
  intro left right equality
  apply Subtype.ext
  apply replayCollectedPolynomial_injective
  exact congrArg Subtype.val equality

theorem semanticSphereCoefficientImageToPhiImage_surjective
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    Function.Surjective
      (semanticSphereCoefficientImageToPhiImage Choice choiceExists) := by
  intro polynomial
  rcases polynomial.2 with ⟨sphere, equality⟩
  refine ⟨realizedCoefficient
    (semanticSphereWork86Family Choice choiceExists) sphere, ?_⟩
  apply Subtype.ext
  change replayCollectedPolynomial
      (collectCoefficients (occurrenceList sphere.boundary)) = polynomial.1
  rw [replay_occurrenceList_eq_semanticPhi]
  exact equality

/-- The realized Work-86 table image is canonically equivalent to the literal
image of semantic `Phi` on admitted Work-80 spheres. -/
noncomputable def semanticSphereCoefficientImageEquivPhiImage
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    ImageCoefficient (semanticSphereWork86Family Choice choiceExists) ≃
      SemanticPhiImage :=
  Equiv.ofBijective
    (semanticSphereCoefficientImageToPhiImage Choice choiceExists)
    ⟨semanticSphereCoefficientImageToPhiImage_injective Choice choiceExists,
      semanticSphereCoefficientImageToPhiImage_surjective Choice choiceExists⟩

/-- The advertised global component theorem in its literal codomain:
`pi0` of the generated Morse localization is equivalent to `im(Phi)`. -/
noncomputable def semanticSphereComponentEquivPhiImage
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere)) :
    MorseComponent (semanticSphereWork86Family Choice choiceExists) ≃
      SemanticPhiImage :=
  (componentEquivImage
    (semanticSphereWork86Family Choice choiceExists)).trans
      (semanticSphereCoefficientImageEquivPhiImage Choice choiceExists)

/-- The original-object component theorem specialized all the way to semantic
boundaries and semantic `Phi`; no arbitrary occurrence map remains. -/
theorem semanticSphere_original_components_classified_by_semanticPhi
    (Choice : SemanticSphere → Type)
    (choiceExists : ∀ sphere, Nonempty (Choice sphere))
    (left right : SemanticSphere) :
    componentClass (semanticSphereWork86Family Choice choiceExists) (.original left) =
        componentClass (semanticSphereWork86Family Choice choiceExists) (.original right) ↔
      spherePhi left = spherePhi right := by
  rw [original_components_classified_by_coefficient]
  exact coefficientTable_eq_iff_semanticPhi_eq left.boundary right.boundary

end EnvLean.MorseLocalizedClassification

#print axioms
  EnvLean.MorseLocalizedClassification.strictRank_no_directed_cycle
#print axioms
  EnvLean.MorseLocalizedClassification.treeCotree_criticalVector_eq_101
#print axioms EnvLean.MorseLocalizedClassification.transferredPairing_eq
#print axioms
  EnvLean.MorseLocalizedClassification.localized_connected_iff_weight_eq
#print axioms
  EnvLean.MorseLocalizedClassification.componentEquivImage
#print axioms
  EnvLean.MorseLocalizedClassification.original_components_classified_by_coefficient
#print axioms
  EnvLean.MorseLocalizedClassification.connected_iff_nonempty_typedZigzag
#print axioms
  EnvLean.MorseLocalizedClassification.replayCollectedPolynomial_injective
#print axioms
  EnvLean.MorseLocalizedClassification.semanticSphereComponentEquivPhiImage
#print axioms
  EnvLean.MorseLocalizedClassification.semanticSphere_original_components_classified_by_semanticPhi
#print axioms
  EnvLean.MorseLocalizedClassification.no_automorphism_natural_root
