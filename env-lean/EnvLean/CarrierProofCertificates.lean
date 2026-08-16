import EnvLean.ArithmeticMacroball

set_option linter.style.header false

/-!
# Work 81: locally replayable carrier certificates

This file keeps three trust classes disjoint.  A `RecognizedBall` records only
acceptance by a named backend; a `CertifiedBall` contains a locally replayed
positive transcript; and a `RejectedCarrier` contains a locally replayed
finite-permutation obstruction.  There are deliberately no coercions or
conversion helpers among those structures.

The finite checkers in this file do not, by themselves, prove that a carrier
is a PL three-ball.  Theorems with that conclusion receive named topology
adapters whose fields state the imported preservation and
simply-connected-boundary implications.  Search coverage and termination are
likewise proposition-valued interfaces, not inhabitants supplied here.
-/

namespace EnvLean.CarrierProofCertificates

open EnvLean.ArithmeticMacroball

/-! ## Exact immutable carrier snapshots -/

/-- A value snapshot of the whole finite Work-80 carrier.  It contains no
mutable reference and retains both the oriented boundary triangles and every
cone tetrahedron, including multiplicity and order. -/
structure CarrierSnapshot where
  boundaryTriangles : List OrientedTriangle
  tetrahedra : List ConeTetrahedron
deriving DecidableEq, Repr

def freezeMesh (mesh : TetrahedralMesh) : CarrierSnapshot :=
  { boundaryTriangles := mesh.boundaryTriangles
    tetrahedra := mesh.tetrahedra }

def thawSnapshot (snapshot : CarrierSnapshot) : TetrahedralMesh :=
  { boundaryTriangles := snapshot.boundaryTriangles
    tetrahedra := snapshot.tetrahedra }

@[simp] theorem thaw_freeze (mesh : TetrahedralMesh) :
    thawSnapshot (freezeMesh mesh) = mesh := by
  cases mesh
  rfl

@[simp] theorem freeze_thaw (snapshot : CarrierSnapshot) :
    freezeMesh (thawSnapshot snapshot) = snapshot := by
  cases snapshot
  rfl

theorem freezeMesh_injective : Function.Injective freezeMesh := by
  intro left right equality
  simpa only [thaw_freeze] using congrArg thawSnapshot equality

/-- The oriented boundary-chain data retained by the canonical cone route.
It is stronger than an untyped claim that two boundary sets have equal
cardinality. -/
structure OrientedBoundaryChainWitness
    (sphere : SemanticSphere) (carrier : CarrierSnapshot) where
  boundary_exact : carrier.boundaryTriangles = tau sphere.boundary
  tetrahedron_boundary_exact :
    carrier.tetrahedra.map ConeTetrahedron.boundaryTriangle =
      tau sphere.boundary

theorem canonicalConeBoundaryChain (sphere : SemanticSphere) :
    OrientedBoundaryChainWitness sphere
      (freezeMesh (canonicalConeMesh sphere.boundary)) :=
  { boundary_exact := rfl
    tetrahedron_boundary_exact := by
      change ((tau sphere.boundary).map (fun triangle =>
        ({ boundaryTriangle := triangle, apex := 0 } : ConeTetrahedron))).map
          ConeTetrahedron.boundaryTriangle = tau sphere.boundary
      rw [List.map_map]
      have functionEquality :
          ConeTetrahedron.boundaryTriangle ∘ (fun triangle =>
            ({ boundaryTriangle := triangle, apex := 0 } : ConeTetrahedron)) =
            id := by
        funext triangle
        rfl
      rw [functionEquality, List.map_id] }

/-! ## Three disjoint trust classes -/

def work61BackendName : String := "Regina"

def work61BackendVersion : String := "7.4.1"

def work61TrustStatement : String :=
  "opaque Work-61 complete S3 decision; no locally replayable proof transcript"

structure TrustedRecognitionBackend (Token : Type) where
  backendName : String
  backendVersion : String
  trustStatement : String
  accepts : CarrierSnapshot → Token → Bool

/-- Opaque acceptance by a pinned backend. -/
structure RecognizedBall {Token : Type}
    (backend : TrustedRecognitionBackend Token) where
  carrier : CarrierSnapshot
  token : Token
  backendPinned :
    backend.backendName = work61BackendName ∧
      backend.backendVersion = work61BackendVersion ∧
        backend.trustStatement = work61TrustStatement
  accepted : backend.accepts carrier token = true

/-! ## Construction-history replay -/

inductive CarrierMoveKind where
  | shelling
  | inverseShelling
  | bistellarOneFour
  | bistellarTwoThree
  | bistellarThreeTwo
  | bistellarFourOne
deriving DecidableEq, Repr

/-- Finite move data.  The support and replacement lists are data checked by
the replay kernel; they are not proofs of legality. -/
structure CarrierMove where
  kind : CarrierMoveKind
  support : List Nat
  replacement : List (List Nat)
deriving DecidableEq, Repr

/-- A local finite checker.  `applyMove` determines the next immutable
snapshot; support legality is checked before the move, then link and
oriented-boundary tests are rerun on the resulting snapshot. -/
structure LocalMoveKernel where
  canonicalTetrahedralBall : CarrierSnapshot
  applyMove : CarrierSnapshot → CarrierMove → Option CarrierSnapshot
  moveSupportLegal : CarrierSnapshot → CarrierMove → Bool
  allLocalLinksLegal : CarrierSnapshot → Bool
  orientedBoundaryLegal : CarrierSnapshot → Bool

def replayCheckedStep (kernel : LocalMoveKernel)
    (carrier : CarrierSnapshot) (move : CarrierMove) :
    Option CarrierSnapshot :=
  match kernel.applyMove carrier move with
  | none => none
  | some next =>
      if kernel.moveSupportLegal carrier move then
        if kernel.allLocalLinksLegal next then
          if kernel.orientedBoundaryLegal next then some next else none
        else none
      else none

def replayHistoryFrom (kernel : LocalMoveKernel) :
    CarrierSnapshot → List CarrierMove → Option CarrierSnapshot
  | carrier, [] => some carrier
  | carrier, move :: moves =>
      (replayCheckedStep kernel carrier move).bind fun next =>
        replayHistoryFrom kernel next moves

structure ConstructionHistoryCertificate where
  moves : List CarrierMove
deriving DecidableEq, Repr

def replayConstructionHistory (kernel : LocalMoveKernel)
    (carrier : CarrierSnapshot) (certificate : ConstructionHistoryCertificate) :
    Bool :=
  replayHistoryFrom kernel kernel.canonicalTetrahedralBall certificate.moves =
    some carrier

/-! ## Finite words and presentations -/

structure SignedLetter where
  generator : Nat
  inverse : Bool
deriving DecidableEq, Repr

abbrev Word := List SignedLetter

def SignedLetter.invert (letter : SignedLetter) : SignedLetter :=
  { generator := letter.generator, inverse := !letter.inverse }

@[simp] theorem SignedLetter.invert_invert (letter : SignedLetter) :
    letter.invert.invert = letter := by
  cases letter
  simp [SignedLetter.invert]

def invertWord (word : Word) : Word := word.reverse.map SignedLetter.invert

@[simp] theorem invertWord_nil : invertWord [] = [] := by
  rfl

@[simp] theorem invertWord_invertWord (word : Word) :
    invertWord (invertWord word) = word := by
  simp [invertWord, List.map_reverse, List.map_map, Function.comp_def]

structure FinitePresentation where
  generatorCount : Nat
  relators : List Word
deriving DecidableEq, Repr

def letterInRange (presentation : FinitePresentation)
    (letter : SignedLetter) : Bool :=
  letter.generator < presentation.generatorCount

def wordInRange (presentation : FinitePresentation) (word : Word) : Bool :=
  word.all (letterInRange presentation)

def presentationWellFormed (presentation : FinitePresentation) : Bool :=
  presentation.relators.all (wordInRange presentation)

/-! ## Concrete finite-permutation obstruction replay -/

/-- Forward and inverse tables are stored together, so inverse letters need
no untrusted search.  `valid` checks the two tables on every finite point. -/
structure FinitePermutation where
  degree : Nat
  forward : List Nat
  backward : List Nat
deriving DecidableEq, Repr

def FinitePermutation.valid (permutation : FinitePermutation) : Bool :=
  permutation.forward.length = permutation.degree &&
    permutation.backward.length = permutation.degree &&
    (List.range permutation.degree).all fun point =>
      match permutation.forward[point]?, permutation.backward[point]? with
      | some image, some preimage =>
          image < permutation.degree && preimage < permutation.degree &&
            permutation.backward[image]? = some point &&
            permutation.forward[preimage]? = some point
      | _, _ => false

def FinitePermutation.applyLetter (permutation : FinitePermutation)
    (letter : SignedLetter) (point : Nat) : Option Nat :=
  if letter.inverse then permutation.backward[point]?
  else permutation.forward[point]?

def evaluateWord (images : List FinitePermutation) (word : Word)
    (point : Nat) : Option Nat :=
  word.foldlM (fun current letter =>
    (images[letter.generator]?).bind fun permutation =>
      permutation.applyLetter letter current) point

def actsAsIdentity (degree : Nat) (images : List FinitePermutation)
    (word : Word) : Bool :=
  (List.range degree).all fun point => evaluateWord images word point = some point

structure FinitePermutationObstruction where
  degree : Nat
  images : List FinitePermutation
  separatedGenerator : Nat
  separatedPoint : Nat
deriving DecidableEq, Repr

def replayFinitePermutationObstruction (presentation : FinitePresentation)
    (certificate : FinitePermutationObstruction) : Bool :=
  presentationWellFormed presentation &&
    0 < certificate.degree &&
    certificate.images.length = presentation.generatorCount &&
    certificate.images.all fun image =>
      image.degree = certificate.degree && image.valid &&
    presentation.relators.all
      (actsAsIdentity certificate.degree certificate.images) &&
    certificate.separatedGenerator < presentation.generatorCount &&
    certificate.separatedPoint < certificate.degree &&
    match certificate.images[certificate.separatedGenerator]? with
    | none => false
    | some image =>
        image.applyLetter
          { generator := certificate.separatedGenerator, inverse := false }
          certificate.separatedPoint ≠ some certificate.separatedPoint

def swapTwo : FinitePermutation :=
  { degree := 2, forward := [1, 0], backward := [1, 0] }

theorem swapTwo_valid : swapTwo.valid = true := by
  decide

theorem swapTwo_generator_moves_zero :
    evaluateWord [swapTwo] [{ generator := 0, inverse := false }] 0 = some 1 := by
  decide

theorem swapTwo_square_is_identity :
    actsAsIdentity 2 [swapTwo]
      [{ generator := 0, inverse := false },
       { generator := 0, inverse := false }] = true := by
  decide

def identityTwo : FinitePermutation :=
  { degree := 2, forward := [0, 1], backward := [0, 1] }

theorem identityTwo_valid : identityTwo.valid = true := by
  decide

/-! ## Products of conjugates of relators -/

def freeReducePush (stack : Word) (letter : SignedLetter) : Word :=
  match stack with
  | [] => [letter]
  | previous :: rest =>
      if previous = letter.invert then rest else letter :: stack

/-- Deterministic free reduction.  The accumulator is kept in reverse order,
then reversed once at the end. -/
def freeReduce (word : Word) : Word :=
  (word.foldl freeReducePush []).reverse

structure RelatorConjugate where
  relatorIndex : Nat
  useInverse : Bool
  conjugator : Word
deriving DecidableEq, Repr

def expandRelatorConjugate (presentation : FinitePresentation)
    (factor : RelatorConjugate) : Option Word :=
  (presentation.relators[factor.relatorIndex]?).map fun relator =>
    let oriented := if factor.useInverse then invertWord relator else relator
    factor.conjugator ++ oriented ++ invertWord factor.conjugator

def expandRelatorProduct (presentation : FinitePresentation) :
    List RelatorConjugate → Option Word
  | [] => some []
  | factor :: factors => do
      let expanded ← expandRelatorConjugate presentation factor
      let rest ← expandRelatorProduct presentation factors
      pure (expanded ++ rest)

structure GeneratorTrivialityDerivation where
  generator : Nat
  factors : List RelatorConjugate
deriving DecidableEq, Repr

def replayGeneratorTriviality (presentation : FinitePresentation)
    (derivation : GeneratorTrivialityDerivation) : Bool :=
  derivation.generator < presentation.generatorCount &&
    derivation.factors.all fun factor =>
      factor.relatorIndex < presentation.relators.length &&
        wordInRange presentation factor.conjugator &&
    match expandRelatorProduct presentation derivation.factors with
    | none => false
    | some expansion =>
        decide (freeReduce expansion =
          [{ generator := derivation.generator, inverse := false }])

/-- There is one position-indexed derivation for every presentation
generator.  Thus a duplicate derivation cannot hide an omitted generator. -/
structure PresentationTrivialityCertificate where
  derivations : List GeneratorTrivialityDerivation
deriving DecidableEq, Repr

def replayPresentationTriviality (presentation : FinitePresentation)
    (certificate : PresentationTrivialityCertificate) : Bool :=
  presentationWellFormed presentation &&
    certificate.derivations.length = presentation.generatorCount &&
    (List.range presentation.generatorCount).all fun generator =>
      match certificate.derivations[generator]? with
      | none => false
      | some derivation =>
          derivation.generator = generator &&
            replayGeneratorTriviality presentation derivation

def orderTwoPresentation : FinitePresentation :=
  { generatorCount := 1
    relators :=
      [[{ generator := 0, inverse := false },
        { generator := 0, inverse := false }]] }

def malformedRelatorDerivation : GeneratorTrivialityDerivation :=
  { generator := 0
    factors := [{ relatorIndex := 1, useInverse := false, conjugator := [] }] }

theorem malformed_relator_index_rejected :
    replayGeneratorTriviality orderTwoPresentation
      malformedRelatorDerivation = false := by
  decide

def malformedInverseTable : FinitePermutation :=
  { degree := 2, forward := [1, 0], backward := [0, 1] }

theorem malformed_inverse_table_rejected :
    malformedInverseTable.valid = false := by
  decide

def orderTwoObstruction : FinitePermutationObstruction :=
  { degree := 2
    images := [swapTwo]
    separatedGenerator := 0
    separatedPoint := 0 }

theorem orderTwo_finite_quotient_replays :
    replayFinitePermutationObstruction orderTwoPresentation
      orderTwoObstruction = true := by
  decide

def generatorTrivialPresentation : FinitePresentation :=
  { generatorCount := 1
    relators := [[{ generator := 0, inverse := false }]] }

theorem relator_violation_rejected :
    replayFinitePermutationObstruction generatorTrivialPresentation
      orderTwoObstruction = false := by
  decide

def identityDoesNotSeparate : FinitePermutationObstruction :=
  { degree := 2
    images := [identityTwo]
    separatedGenerator := 0
    separatedPoint := 0 }

theorem identity_image_is_not_negative_certificate :
    replayFinitePermutationObstruction orderTwoPresentation
      identityDoesNotSeparate = false := by
  decide

def generatorTrivialityCertificate : PresentationTrivialityCertificate :=
  { derivations :=
      [{ generator := 0
         factors :=
           [{ relatorIndex := 0, useInverse := false, conjugator := [] }] }] }

theorem generator_relator_triviality_replays :
    replayPresentationTriviality generatorTrivialPresentation
      generatorTrivialityCertificate = true := by
  decide

/-! ## Independent homology, boundary, and presentation transcripts -/

structure IntegerMatrix where
  rowCount : Nat
  columnCount : Nat
  entries : List (List Int)
deriving DecidableEq, Repr

def IntegerMatrix.shapeValid (matrix : IntegerMatrix) : Bool :=
  matrix.entries.length = matrix.rowCount &&
    matrix.entries.all fun row => row.length = matrix.columnCount

/-- A Smith-style transcript retains the exact integer boundary matrices,
claimed reduced ranks, torsion factors, and elementary row/column operations.
The local algebra kernel replays those operations; none is accepted as a
proof merely because it is present. -/
structure ExactIntegralHomologyCertificate where
  boundaryMatrices : List IntegerMatrix
  reducedHomologyRanks : List Nat
  torsionFactors : List (List Int)
  rowOperations : List (List (Nat × Nat × Int))
  columnOperations : List (List (Nat × Nat × Int))
deriving DecidableEq, Repr

/-- Boundary-sphere data are separate from the homology transcript.  The
trees use finite triangle/edge indices, while the complete oriented triangle
list is copied exactly from the carrier snapshot. -/
structure ConnectedBoundarySphereCertificate where
  orientedTriangles : List OrientedTriangle
  primalSpanningTree : List (Nat × Nat)
  dualSpanningTree : List (Nat × Nat)
  orientedEulerCharacteristic : Int
deriving DecidableEq, Repr

/-- All locally computed carrier invariants are exposed through this named
kernel.  Its Boolean Smith and sphere routines remain parametric; their
mathematical soundness is a separate adapter below. -/
structure LocalAlgebraKernel where
  boundaryMatricesOf : CarrierSnapshot → List IntegerMatrix
  replaySmithReduction : ExactIntegralHomologyCertificate → Bool
  replayConnectedBoundary : ConnectedBoundarySphereCertificate → Bool
  presentationOf : CarrierSnapshot → FinitePresentation

def replayExactIntegralHomology (kernel : LocalAlgebraKernel)
    (carrier : CarrierSnapshot)
    (certificate : ExactIntegralHomologyCertificate) : Bool :=
  decide (certificate.boundaryMatrices = kernel.boundaryMatricesOf carrier) &&
    certificate.boundaryMatrices.all IntegerMatrix.shapeValid &&
    decide (certificate.reducedHomologyRanks = [1, 0, 0, 0]) &&
    decide (certificate.torsionFactors = [[], [], [], []]) &&
    kernel.replaySmithReduction certificate

def replayConnectedBoundarySphere (kernel : LocalAlgebraKernel)
    (carrier : CarrierSnapshot)
    (certificate : ConnectedBoundarySphereCertificate) : Bool :=
  decide (certificate.orientedTriangles = carrier.boundaryTriangles) &&
    decide (certificate.orientedEulerCharacteristic = 2) &&
    kernel.replayConnectedBoundary certificate

structure SimplyConnectedBoundaryCertificate where
  integralHomology : ExactIntegralHomologyCertificate
  connectedBoundary : ConnectedBoundarySphereCertificate
  presentation : FinitePresentation
  triviality : PresentationTrivialityCertificate
deriving DecidableEq, Repr

def replaySimplyConnectedBoundary (kernel : LocalAlgebraKernel)
    (carrier : CarrierSnapshot)
    (certificate : SimplyConnectedBoundaryCertificate) : Bool :=
  replayExactIntegralHomology kernel carrier certificate.integralHomology &&
    replayConnectedBoundarySphere kernel carrier certificate.connectedBoundary &&
    decide (certificate.presentation = kernel.presentationOf carrier) &&
    replayPresentationTriviality certificate.presentation certificate.triviality

/-! ## Positive certificates and exact replay -/

structure CanonicalConeCertificate where
  sphere : SemanticSphere

inductive PositiveCarrierCertificate where
  | canonicalCone (certificate : CanonicalConeCertificate)
  | constructionHistory (certificate : ConstructionHistoryCertificate)
  | simplyConnectedBoundary (certificate : SimplyConnectedBoundaryCertificate)

structure CertificateReplayEnvironment where
  moves : LocalMoveKernel
  algebra : LocalAlgebraKernel

def replayPositiveCertificate (environment : CertificateReplayEnvironment)
    (carrier : CarrierSnapshot) : PositiveCarrierCertificate → Bool
  | .canonicalCone certificate =>
      decide (carrier =
        freezeMesh (canonicalConeMesh certificate.sphere.boundary))
  | .constructionHistory certificate =>
      replayConstructionHistory environment.moves carrier certificate
  | .simplyConnectedBoundary certificate =>
      replaySimplyConnectedBoundary environment.algebra carrier certificate

/-- A locally replayed positive certificate.  It does not contain a Boolean
recognizer result or a PL-ball proof. -/
structure CertifiedBall (environment : CertificateReplayEnvironment) where
  carrier : CarrierSnapshot
  certificate : PositiveCarrierCertificate
  replayed : replayPositiveCertificate environment carrier certificate = true

/-- A locally replayed nontrivial finite-quotient obstruction for the
deterministic presentation of this exact carrier. -/
structure RejectedCarrier (environment : CertificateReplayEnvironment) where
  carrier : CarrierSnapshot
  certificate : FinitePermutationObstruction
  replayed :
    replayFinitePermutationObstruction
      (environment.algebra.presentationOf carrier) certificate = true

/-- Every Work-80 constructed macroball yields the canonical-cone transcript
for the exact frozen mesh.  The proof uses `constructionContract`; arbitrary
carrier evidence is not consulted. -/
def canonicalConeCertificateOfMacroball
    {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) : CanonicalConeCertificate :=
  { sphere := macroball.semanticSphere }

theorem replay_canonicalConeCertificateOfMacroball
    (environment : CertificateReplayEnvironment)
    {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    replayPositiveCertificate environment (freezeMesh macroball.mesh)
      (.canonicalCone (canonicalConeCertificateOfMacroball macroball)) = true := by
  simp [replayPositiveCertificate, canonicalConeCertificateOfMacroball,
    macroball.constructionContract]

def certifiedCanonicalConeOfMacroball
    (environment : CertificateReplayEnvironment)
    {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) : CertifiedBall environment :=
  { carrier := freezeMesh macroball.mesh
    certificate := .canonicalCone
      (canonicalConeCertificateOfMacroball macroball)
    replayed := replay_canonicalConeCertificateOfMacroball environment macroball }

/-! ## Named soundness and imported-topology adapters -/

/-- Predicates interpreted by the separately supplied mathematical adapters.
No predicate here is defined as `True`. -/
structure CarrierFactPredicates where
  IsPLBall : CarrierSnapshot → Prop
  HasIntegralHomologyOfPoint : CarrierSnapshot → Prop
  HasConnectedOrientedSphereBoundary : CarrierSnapshot → Prop
  PresentationModelsFundamentalGroup :
    CarrierSnapshot → FinitePresentation → Prop
  PresentedGroupIsTrivial : FinitePresentation → Prop

/-- Soundness of the locally replayed algebraic checkers.  This adapter does
not contain the 3-manifold implication. -/
structure LocalAlgebraSoundnessAdapter
    (kernel : LocalAlgebraKernel) (facts : CarrierFactPredicates) where
  homology_sound : ∀ carrier certificate,
    replayExactIntegralHomology kernel carrier certificate = true →
      facts.HasIntegralHomologyOfPoint carrier
  boundary_sound : ∀ carrier certificate,
    replayConnectedBoundarySphere kernel carrier certificate = true →
      facts.HasConnectedOrientedSphereBoundary carrier
  presentation_models : ∀ carrier,
    facts.PresentationModelsFundamentalGroup carrier
      (kernel.presentationOf carrier)
  triviality_sound : ∀ presentation certificate,
    replayPresentationTriviality presentation certificate = true →
      facts.PresentedGroupIsTrivial presentation
  finite_obstruction_sound : ∀ presentation certificate,
    replayFinitePermutationObstruction presentation certificate = true →
      ¬ facts.PresentedGroupIsTrivial presentation

/-- Imported canonical-cone theorem.  Its premise includes the complete
oriented boundary-chain witness, so an all-carrier conclusion is unavailable. -/
structure CanonicalConeBallAdapter (facts : CarrierFactPredicates) where
  canonicalCone_isPLBall : ∀ sphere carrier,
    carrier = freezeMesh (canonicalConeMesh sphere.boundary) →
      OrientedBoundaryChainWitness sphere carrier →
        facts.IsPLBall carrier

/-- Imported shelling/Pachner preservation theorem.  Every premise is a
concrete equality emitted by the parametric local move replay. -/
structure PachnerShellingPreservationAdapter
    (kernel : LocalMoveKernel) (facts : CarrierFactPredicates) where
  canonicalTetrahedralBall_isPLBall :
    facts.IsPLBall kernel.canonicalTetrahedralBall
  checkedMove_preserves : ∀ carrier move next,
    kernel.moveSupportLegal carrier move = true →
      kernel.applyMove carrier move = some next →
        kernel.allLocalLinksLegal next = true →
          kernel.orientedBoundaryLegal next = true →
          facts.IsPLBall carrier → facts.IsPLBall next

/-- Named imported 3-manifold implication.  This is the explicit
Poincare/Schoenflies seam converting locally checked hypotheses to `B^3`. -/
structure PoincareSchoenfliesBallAdapter
    (facts : CarrierFactPredicates) where
  checked_hypotheses_imply_PLBall : ∀ carrier presentation,
    facts.HasIntegralHomologyOfPoint carrier →
      facts.HasConnectedOrientedSphereBoundary carrier →
        facts.PresentationModelsFundamentalGroup carrier presentation →
          facts.PresentedGroupIsTrivial presentation →
            facts.IsPLBall carrier

/-- A PL three-ball has trivial fundamental group under the same deterministic
presentation model.  This is used only to interpret a negative certificate. -/
structure PLBallFundamentalGroupAdapter
    (facts : CarrierFactPredicates) where
  plBall_has_trivial_presentation : ∀ carrier presentation,
    facts.IsPLBall carrier →
      facts.PresentationModelsFundamentalGroup carrier presentation →
        facts.PresentedGroupIsTrivial presentation

structure ImportedTopologyAdapters
    (environment : CertificateReplayEnvironment)
    (facts : CarrierFactPredicates) where
  localAlgebra : LocalAlgebraSoundnessAdapter environment.algebra facts
  canonicalCone : CanonicalConeBallAdapter facts
  movePreservation :
    PachnerShellingPreservationAdapter environment.moves facts
  poincareSchoenflies : PoincareSchoenfliesBallAdapter facts
  ballFundamentalGroup : PLBallFundamentalGroupAdapter facts

theorem replayCheckedStep_eq_some_iff (kernel : LocalMoveKernel)
    (carrier : CarrierSnapshot) (move : CarrierMove)
    (next : CarrierSnapshot) :
    replayCheckedStep kernel carrier move = some next ↔
      kernel.applyMove carrier move = some next ∧
        kernel.moveSupportLegal carrier move = true ∧
          kernel.allLocalLinksLegal next = true ∧
            kernel.orientedBoundaryLegal next = true := by
  cases applyEquality : kernel.applyMove carrier move with
  | none => simp [replayCheckedStep, applyEquality]
  | some result =>
      by_cases resultEquality : result = next
      · subst result
        simp [replayCheckedStep, applyEquality]
      · simp [replayCheckedStep, applyEquality, resultEquality]

theorem replayHistoryFrom_isPLBall
    {kernel : LocalMoveKernel} {facts : CarrierFactPredicates}
    (adapter : PachnerShellingPreservationAdapter kernel facts)
    (carrier : CarrierSnapshot) (moves : List CarrierMove)
    (target : CarrierSnapshot)
    (carrierIsBall : facts.IsPLBall carrier)
    (replayed : replayHistoryFrom kernel carrier moves = some target) :
    facts.IsPLBall target := by
  induction moves generalizing carrier with
  | nil =>
      simp only [replayHistoryFrom, Option.some.injEq] at replayed
      subst target
      exact carrierIsBall
  | cons move moves inductionHypothesis =>
      simp only [replayHistoryFrom] at replayed
      cases stepEquality : replayCheckedStep kernel carrier move with
      | none => simp [stepEquality] at replayed
      | some next =>
          rw [stepEquality] at replayed
          simp only [Option.bind_some] at replayed
          have checks :=
            (replayCheckedStep_eq_some_iff kernel carrier move next).mp
              stepEquality
          exact inductionHypothesis next
            (adapter.checkedMove_preserves carrier move next
              checks.2.1 checks.1 checks.2.2.1 checks.2.2.2 carrierIsBall)
            replayed

theorem replayConstructionHistory_isPLBall
    {kernel : LocalMoveKernel} {facts : CarrierFactPredicates}
    (adapter : PachnerShellingPreservationAdapter kernel facts)
    (carrier : CarrierSnapshot)
    (certificate : ConstructionHistoryCertificate)
    (replayed : replayConstructionHistory kernel carrier certificate = true) :
    facts.IsPLBall carrier := by
  apply replayHistoryFrom_isPLBall adapter
    kernel.canonicalTetrahedralBall certificate.moves carrier
    adapter.canonicalTetrahedralBall_isPLBall
  simpa [replayConstructionHistory] using replayed

theorem macroballOrientedBoundaryChain
    {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    OrientedBoundaryChainWitness macroball.semanticSphere
      (freezeMesh macroball.mesh) := by
  rw [macroball.constructionContract]
  exact canonicalConeBoundaryChain macroball.semanticSphere

namespace CertifiedBall

theorem isPLBall
    {environment : CertificateReplayEnvironment}
    {facts : CarrierFactPredicates}
    (certified : CertifiedBall environment)
    (adapters : ImportedTopologyAdapters environment facts) :
    facts.IsPLBall certified.carrier := by
  cases certificateEquality : certified.certificate with
  | canonicalCone certificate =>
      have replayed :
          decide (certified.carrier =
            freezeMesh (canonicalConeMesh certificate.sphere.boundary)) = true := by
        simpa [replayPositiveCertificate, certificateEquality] using
          certified.replayed
      have exactCarrier :
          certified.carrier =
            freezeMesh (canonicalConeMesh certificate.sphere.boundary) :=
        of_decide_eq_true replayed
      exact adapters.canonicalCone.canonicalCone_isPLBall
        certificate.sphere certified.carrier exactCarrier (by
          rw [exactCarrier]
          exact canonicalConeBoundaryChain certificate.sphere)
  | constructionHistory certificate =>
      apply replayConstructionHistory_isPLBall adapters.movePreservation
        certified.carrier certificate
      simpa [replayPositiveCertificate, certificateEquality] using
        certified.replayed
  | simplyConnectedBoundary certificate =>
      have routeReplay :
          replaySimplyConnectedBoundary environment.algebra certified.carrier
            certificate = true := by
        simpa [replayPositiveCertificate, certificateEquality] using
          certified.replayed
      have parts :
          ((replayExactIntegralHomology environment.algebra certified.carrier
                certificate.integralHomology = true ∧
              replayConnectedBoundarySphere environment.algebra certified.carrier
                certificate.connectedBoundary = true) ∧
            certificate.presentation =
              environment.algebra.presentationOf certified.carrier) ∧
          replayPresentationTriviality certificate.presentation
            certificate.triviality = true := by
        simpa [replaySimplyConnectedBoundary, Bool.and_eq_true] using routeReplay
      have presentationEquality :
          certificate.presentation =
            environment.algebra.presentationOf certified.carrier := parts.1.2
      have homology := adapters.localAlgebra.homology_sound
        certified.carrier certificate.integralHomology parts.1.1.1
      have boundary := adapters.localAlgebra.boundary_sound
        certified.carrier certificate.connectedBoundary parts.1.1.2
      have triviality := adapters.localAlgebra.triviality_sound
        certificate.presentation certificate.triviality parts.2
      have models : facts.PresentationModelsFundamentalGroup certified.carrier
          certificate.presentation := by
        rw [presentationEquality]
        exact adapters.localAlgebra.presentation_models certified.carrier
      exact adapters.poincareSchoenflies.checked_hypotheses_imply_PLBall
        certified.carrier certificate.presentation homology boundary models
          triviality

theorem canonicalConeMacroball_isPLBall
    (environment : CertificateReplayEnvironment)
    (facts : CarrierFactPredicates)
    (adapters : ImportedTopologyAdapters environment facts)
    {Evidence : TetrahedralMesh → Prop}
    (macroball : ConstructedMacroball Evidence) :
    facts.IsPLBall (freezeMesh macroball.mesh) := by
  exact (certifiedCanonicalConeOfMacroball environment macroball).isPLBall adapters

end CertifiedBall

namespace RejectedCarrier

theorem notPLBall
    {environment : CertificateReplayEnvironment}
    {facts : CarrierFactPredicates}
    (rejected : RejectedCarrier environment)
    (adapters : ImportedTopologyAdapters environment facts) :
    ¬ facts.IsPLBall rejected.carrier := by
  intro carrierIsBall
  let presentation := environment.algebra.presentationOf rejected.carrier
  have models : facts.PresentationModelsFundamentalGroup rejected.carrier
      presentation :=
    adapters.localAlgebra.presentation_models rejected.carrier
  have triviality : facts.PresentedGroupIsTrivial presentation :=
    adapters.ballFundamentalGroup.plBall_has_trivial_presentation
      rejected.carrier presentation carrierIsBall models
  have nontriviality : ¬ facts.PresentedGroupIsTrivial presentation :=
    adapters.localAlgebra.finite_obstruction_sound presentation
      rejected.certificate rejected.replayed
  exact nontriviality triviality

end RejectedCarrier

/-! ## Dovetailed search contracts: deliberately uninhabited here -/

abbrev CertificateSearchOutcome :=
  PositiveCarrierCertificate ⊕ FinitePermutationObstruction

structure DovetailCertificateSearch
    (environment : CertificateReplayEnvironment) where
  run : CarrierSnapshot → Nat → Option CertificateSearchOutcome

def searchOutcomeReplays (environment : CertificateReplayEnvironment)
    (carrier : CarrierSnapshot) : CertificateSearchOutcome → Bool
  | .inl positive =>
      replayPositiveCertificate environment carrier positive
  | .inr negative =>
      replayFinitePermutationObstruction
        (environment.algebra.presentationOf carrier) negative

/-- Extensional positive-certificate coverage for the exact advertised PL-ball
predicate. -/
def PositiveCertificateCoverage (environment : CertificateReplayEnvironment)
    (facts : CarrierFactPredicates) : Prop :=
  ∀ carrier, facts.IsPLBall carrier →
    ∃ certificate,
      replayPositiveCertificate environment carrier certificate = true

/-- Extensional finite-obstruction coverage for carriers outside that same
PL-ball predicate.  In particular, Work 81 does not claim that finite
quotients separate every non-ball. -/
def NegativeCertificateCoverage (environment : CertificateReplayEnvironment)
    (facts : CarrierFactPredicates) : Prop :=
  ∀ carrier, ¬ facts.IsPLBall carrier →
    ∃ certificate,
      replayFinitePermutationObstruction
        (environment.algebra.presentationOf carrier) certificate = true

/-- Both positive and negative extensional coverage.  Work 81 defines this
obligation but does not inhabit either conjunct. -/
def CertificateCoverage (environment : CertificateReplayEnvironment)
    (facts : CarrierFactPredicates) : Prop :=
  PositiveCertificateCoverage environment facts ∧
    NegativeCertificateCoverage environment facts

/-- Totality of each bounded call is visible directly in the type of `run`.
This proposition names that much weaker fact and is not the eventual-search
claim below. -/
def BoundedSearchTotal (environment : CertificateReplayEnvironment)
    (search : DovetailCertificateSearch environment) : Prop :=
  ∀ carrier fuel, ∃ boundedResult,
    search.run carrier fuel = boundedResult

/-- The genuinely unbounded claim: some finite dovetail stage eventually
finds an outcome that independently replays.  This is not proved here. -/
def DovetailEventuallyFindsReplay
    (environment : CertificateReplayEnvironment)
    (search : DovetailCertificateSearch environment) : Prop :=
  ∀ carrier, ∃ fuel outcome,
    search.run carrier fuel = some outcome ∧
      searchOutcomeReplays environment carrier outcome = true

/-- Audit 4's requested termination name denotes eventual discovery by the
unbounded dovetail, not the already-total evaluation of one bounded call. -/
def DovetailTerminates (environment : CertificateReplayEnvironment)
    (search : DovetailCertificateSearch environment) : Prop :=
  DovetailEventuallyFindsReplay environment search

/-- The advertised total certified recognizer requires both independent
obligations.  This is a definition of the target, not a theorem or debt
inhabitant. -/
def CertifiedRecognizerTotal (environment : CertificateReplayEnvironment)
    (facts : CarrierFactPredicates)
    (search : DovetailCertificateSearch environment) : Prop :=
  CertificateCoverage environment facts ∧
    DovetailTerminates environment search

end EnvLean.CarrierProofCertificates

#print axioms EnvLean.CarrierProofCertificates.thaw_freeze
#print axioms EnvLean.CarrierProofCertificates.canonicalConeBoundaryChain
#print axioms EnvLean.CarrierProofCertificates.replayCheckedStep_eq_some_iff
#print axioms EnvLean.CarrierProofCertificates.replayHistoryFrom_isPLBall
#print axioms EnvLean.CarrierProofCertificates.replayConstructionHistory_isPLBall
#print axioms EnvLean.CarrierProofCertificates.replay_canonicalConeCertificateOfMacroball
#print axioms EnvLean.CarrierProofCertificates.CertifiedBall.isPLBall
#print axioms EnvLean.CarrierProofCertificates.CertifiedBall.canonicalConeMacroball_isPLBall
#print axioms EnvLean.CarrierProofCertificates.RejectedCarrier.notPLBall
#print axioms EnvLean.CarrierProofCertificates.orderTwo_finite_quotient_replays
#print axioms EnvLean.CarrierProofCertificates.generator_relator_triviality_replays
