import EnvLean.GeometricKernelReduction

set_option linter.style.header false

/-!
# Work 111: occurrence-wallet lifting boundary

The Work-86 occurrence calculus is complete, but using that theorem in a
geometric wallet requires a map of every occurrence step to a path of actual
wallet cells.  The first part of this file packages that implication without
assuming such cells exist.  In particular, the realization has an exact
decoder, so the constant-empty realization is excluded.

The second part records the finite-locality obstruction met by the current
Work-80 face-atomic occurrence section.  A degree-`n` monomial is represented
by one active polygon with `n + 4` vertices.  Under the explicit closed-face
incidence premise, a bounded step cannot touch a protected face whose valence
exceeds its changed-incidence bound.  The property is preserved along paths,
so an all-degree opposite-pair discharge cannot exist for one uniform finite
bound.  This is a conditional theorem about the stated locality interface,
not an axiom-free construction of geometric Pachner steps.
-/

namespace EnvLean.OccurrenceWalletObstruction

open EnvLean.ArithmeticMacroball
open EnvLean.GeometricKernelReduction

/-! ## Noncircular occurrence-to-wallet adapter -/

universe u v w

/-- Paths in a supplied geometric wallet relation. -/
abbrev WalletPath {Wallet : Type v}
    (walletStep : Wallet → Wallet → Prop) :=
  Relation.ReflTransGen walletStep

/-- A faithful realization of raw ordered occurrence words as wallets.

The decoder rules out a vacuous realization sending every word to the empty
wallet.  The scalar equation is useful bookkeeping, but it is deliberately
not used to manufacture any wallet edge. -/
structure OccurrenceWalletRealization
    (Context : Type u) (Wallet : Type v) where
  realize : Context → List RawSignedOccurrence → Wallet
  canonicalEmpty : Context → Wallet
  decode : Context → Wallet → List RawSignedOccurrence
  decode_realize : ∀ context occurrences,
    decode context (realize context occurrences) = occurrences
  realize_nil : ∀ context, realize context [] = canonicalEmpty context
  walletPhi : Wallet → SemanticPolynomial
  phi_realize : ∀ context occurrences,
    walletPhi (realize context occurrences) =
      replayCollectedPolynomial (collectCoefficients occurrences)

/-- The exact missing datum: every one of the four Work-86 constructors must
have a path in the *supplied* wallet relation in every context. -/
def LiftsOccurrenceRules
    {Context : Type u} {Wallet : Type v}
    (realization : OccurrenceWalletRealization Context Wallet)
    (walletStep : Wallet → Wallet → Prop) : Prop :=
  ∀ context {source target}, OccurrenceStep source target →
    WalletPath walletStep
      (realization.realize context source)
      (realization.realize context target)

/-- A supplied lift of the four generators maps every Work-86 occurrence
path to a wallet path. -/
theorem map_occurrenceConnected
    {Context : Type u} {Wallet : Type v}
    (realization : OccurrenceWalletRealization Context Wallet)
    (walletStep : Wallet → Wallet → Prop)
    (lift : LiftsOccurrenceRules realization walletStep)
    (context : Context) {source target : List RawSignedOccurrence}
    (path : OccurrenceConnected source target) :
    WalletPath walletStep
      (realization.realize context source)
      (realization.realize context target) := by
  induction path with
  | refl => exact .refl
  | tail path step inductionHypothesis =>
      exact inductionHypothesis.trans (lift context step)

/-- Once—not before—the four geometric lifts are supplied, Work 86 gives a
literal path from every collection-zero wallet to its declared empty wallet.
No geometric-kernel theorem is invoked. -/
theorem collectionZero_wallet_reduces_canonicalEmpty
    {Context : Type u} {Wallet : Type v}
    (realization : OccurrenceWalletRealization Context Wallet)
    (walletStep : Wallet → Wallet → Prop)
    (lift : LiftsOccurrenceRules realization walletStep)
    (context : Context) (occurrences : List RawSignedOccurrence)
    (collected : collectCoefficients occurrences = 0) :
    WalletPath walletStep
      (realization.realize context occurrences)
      (realization.canonicalEmpty context) := by
  rw [← realization.realize_nil context]
  exact map_occurrenceConnected realization walletStep lift context
    (zeroCollected_connected_empty occurrences collected)

/-! ## The two distinct section semantics -/

/-- Canonical bag semantics forgets face order and factor order but retains
sign and multiplicity.  This is the semantic quotient implemented by the
executable Python `G`; it is not the faithful raw Lean section below. -/
abbrev CanonicalOccurrence :=
  EnvLean.GeometricKernelContracts.Orientation × OccurrenceMonomial

def canonicalWord (occurrences : List RawSignedOccurrence) :
    Multiset CanonicalOccurrence :=
  ↑(occurrences.map occurrenceSymbol)

/-- Adjacent factor transposition is equality after canonical-bag erasure. -/
theorem canonicalWord_adjacentFactorSwap
    (before after : List RawSignedOccurrence)
    (sign : EnvLean.GeometricKernelContracts.Orientation)
    (atomPrefix : List EnvLean.GeometricKernelContracts.SemanticVariable)
    (left right : EnvLean.GeometricKernelContracts.SemanticVariable)
    (atomSuffix : List EnvLean.GeometricKernelContracts.SemanticVariable) :
    canonicalWord
        (before ++
          { sign := sign
            atoms := atomPrefix ++ left :: right :: atomSuffix } :: after) =
      canonicalWord
        (before ++
          { sign := sign
            atoms := atomPrefix ++ right :: left :: atomSuffix } :: after) := by
  have factorPermutation :
      (atomPrefix ++ left :: right :: atomSuffix).Perm
        (atomPrefix ++ right :: left :: atomSuffix) :=
    List.Perm.append_left atomPrefix
      (List.Perm.swap left right atomSuffix).symm
  have monomialEquality :
      (↑(atomPrefix ++ left :: right :: atomSuffix) : OccurrenceMonomial) =
        ↑(atomPrefix ++ right :: left :: atomSuffix) :=
    Quot.sound factorPermutation
  simp [canonicalWord, occurrenceSymbol, occurrenceMonomial,
    monomialEquality]

/-- Adjacent occurrence transposition is equality after canonical-bag
erasure. -/
theorem canonicalWord_adjacentOccurrenceSwap
    (before after : List RawSignedOccurrence)
    (left right : RawSignedOccurrence) :
    canonicalWord (before ++ left :: right :: after) =
      canonicalWord (before ++ right :: left :: after) := by
  apply Quot.sound
  simp only [List.map_append, List.map_cons]
  exact List.Perm.append_left (before.map occurrenceSymbol)
    (List.Perm.swap (occurrenceSymbol left) (occurrenceSymbol right)
      (after.map occurrenceSymbol)).symm

/-- In contrast, the formal Lean section retains the raw list exactly.  Its
topological implementation remains the named Work-80 input. -/
theorem faithfulRawSection_decodes_exactly
    (implementation : FormalZeroPortSectionImplementation)
    (occurrences : List RawSignedOccurrence) :
    occurrenceList (G implementation occurrences).sphere.boundary =
      occurrences :=
  occurrenceList_G_of_coverageWitness implementation occurrences

/-! ## Closed-face bounded-incidence obstruction -/

/-- The active monomial face valence in the Work-80 encoding. -/
def occurrenceFaceValence (degree : Nat) : Nat := degree + 4

/-- The adversarial degree selected against a proposed uniform bound. -/
def challengeDegree (bound : Nat) : Nat := bound + 1

@[simp] theorem challengeFace_exceeds_bound (bound : Nat) :
    bound < occurrenceFaceValence (challengeDegree bound) := by
  simp only [occurrenceFaceValence, challengeDegree]
  omega

/-- The abstract arithmetic obstruction is literally realized by the
Work-80 monomial base face. -/
theorem work80_challenge_base_exceeds_bound
    (bound : Nat) (occurrence : RawSignedOccurrence)
    (degree : occurrence.atoms.length = challengeDegree bound) :
    bound < (monomialBaseFace occurrence).vertices.length := by
  rw [monomial_base_degree_quantified (challengeDegree bound) occurrence degree]
  exact challengeFace_exceeds_bound bound

/-- A face token is protected when it is present, active, and too large for
the declared changed-incidence bound. -/
def FaceProtected
    {Object : Type u} {Face : Type w}
    (carries : Object → Face → Prop)
    (active : Object → Face → Prop)
    (valence : Face → Nat) (bound : Nat)
    (object : Object) (face : Face) : Prop :=
  carries object face ∧ active object face ∧ bound < valence face

/-- This is an additional face-persistence premise, not a consequence proved
from the executable Work-79 finite AST: an oversized active face cannot be
changed, deleted, subdivided, or redecorated by one bounded step. -/
def BoundedFacePersistence
    {Object : Type u} {Face : Type w}
    (step : Object → Object → Prop)
    (carries : Object → Face → Prop)
    (active : Object → Face → Prop)
    (valence : Face → Nat) (bound : Nat) : Prop :=
  ∀ {source target face}, step source target →
    FaceProtected carries active valence bound source face →
      FaceProtected carries active valence bound target face

/-- Protected-face persistence composes along every finite path. -/
theorem faceProtected_path
    {Object : Type u} {Face : Type w}
    (step : Object → Object → Prop)
    (carries : Object → Face → Prop)
    (active : Object → Face → Prop)
    (valence : Face → Nat) (bound : Nat)
    (persistent : BoundedFacePersistence step carries active valence bound)
    {source target : Object} {face : Face}
    (path : Relation.ReflTransGen step source target)
    (guardedFace : FaceProtected carries active valence bound source face) :
    FaceProtected carries active valence bound target face := by
  induction path with
  | refl => exact guardedFace
  | tail path oneStep inductionHypothesis =>
      exact persistent oneStep inductionHypothesis

/-- A path cannot reach an object from which a protected source face is
literally absent. -/
theorem no_path_to_faceAbsent
    {Object : Type u} {Face : Type w}
    (step : Object → Object → Prop)
    (carries : Object → Face → Prop)
    (active : Object → Face → Prop)
    (valence : Face → Nat) (bound : Nat)
    (persistent : BoundedFacePersistence step carries active valence bound)
    {source target : Object} {face : Face}
    (guardedFace : FaceProtected carries active valence bound source face)
    (targetAbsent : ¬ carries target face) :
    ¬ Relation.ReflTransGen step source target := by
  intro path
  exact targetAbsent
    (faceProtected_path step carries active valence bound persistent path
      guardedFace).1

/-- No one uniform closed-face incidence bound can discharge an occurrence
pair in every degree.  `source n` is the intended `G([+x^n,-x^n])`, `empty`
is `G([])`, and `face n` tracks either original active base face. -/
theorem no_uniform_bounded_oppositePair_discharge
    {Object : Type u} {Face : Type w}
    (step : Object → Object → Prop)
    (carries : Object → Face → Prop)
    (active : Object → Face → Prop)
    (valence : Face → Nat) (bound : Nat)
    (source : Nat → Object) (empty : Object) (face : Nat → Face)
    (sourceCarries : ∀ degree, carries (source degree) (face degree))
    (sourceActive : ∀ degree, active (source degree) (face degree))
    (sourceValence : ∀ degree,
      valence (face degree) = occurrenceFaceValence degree)
    (emptyAbsent : ∀ degree, ¬ carries empty (face degree))
    (persistent : BoundedFacePersistence step carries active valence bound) :
    ¬ ∀ degree, Relation.ReflTransGen step (source degree) empty := by
  intro universalDischarge
  let degree := challengeDegree bound
  have guardedFace :
      FaceProtected carries active valence bound
        (source degree) (face degree) := by
    refine ⟨sourceCarries degree, sourceActive degree, ?_⟩
    rw [sourceValence degree]
    exact challengeFace_exceeds_bound bound
  exact no_path_to_faceAbsent step carries active valence bound persistent
    guardedFace (emptyAbsent degree) (universalDischarge degree)

end EnvLean.OccurrenceWalletObstruction

#print axioms
  EnvLean.OccurrenceWalletObstruction.collectionZero_wallet_reduces_canonicalEmpty
#print axioms
  EnvLean.OccurrenceWalletObstruction.canonicalWord_adjacentFactorSwap
#print axioms
  EnvLean.OccurrenceWalletObstruction.faithfulRawSection_decodes_exactly
#print axioms
  EnvLean.OccurrenceWalletObstruction.no_uniform_bounded_oppositePair_discharge
