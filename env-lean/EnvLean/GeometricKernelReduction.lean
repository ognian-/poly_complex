import EnvLean.GeometricKernelGadgets

set_option linter.style.header false

/-!
# Work 86: structural normalization and the first frozen obstruction

The algebraic part of this file presents the kernel of coefficient collection
on finite signed occurrence lists by four literal local rewrites.  The
geometric part is deliberately weaker: it records an exact raw-boundary
invariant separating two objects in the zero fibre.  It does not manufacture
a boundary projection for the Work-82 carrier syntax.
-/

namespace EnvLean.GeometricKernelReduction

universe u v w x

open EnvLean.GeometricKernelContracts
open EnvLean.ArithmeticMacroball
open EnvLean.GeometricPresentation
open EnvLean.GeometricKernelGadgets

/-! ## Signed occurrence collection -/

/-- Commutative monomials are multisets of semantic variables. -/
abbrev OccurrenceMonomial := Multiset SemanticVariable

def occurrenceMonomial (occurrence : RawSignedOccurrence) :
    OccurrenceMonomial :=
  occurrence.atoms

def occurrenceSymbol (occurrence : RawSignedOccurrence) :
    Orientation × OccurrenceMonomial :=
  (occurrence.sign, occurrenceMonomial occurrence)

noncomputable def occurrenceBasis (occurrence : RawSignedOccurrence) :
    OccurrenceMonomial →₀ ℤ :=
  Finsupp.single (occurrenceMonomial occurrence)
    occurrence.sign.coefficient

/-- Exact coefficient collection, before replaying the polynomial evaluator. -/
noncomputable def collectCoefficients (occurrences : List RawSignedOccurrence) :
    OccurrenceMonomial →₀ ℤ :=
  (occurrences.map occurrenceBasis).sum

@[simp] theorem collectCoefficients_nil :
    collectCoefficients [] = 0 := by
  rfl

@[simp] theorem collectCoefficients_cons
    (occurrence : RawSignedOccurrence)
    (occurrences : List RawSignedOccurrence) :
    collectCoefficients (occurrence :: occurrences) =
      occurrenceBasis occurrence + collectCoefficients occurrences := by
  rfl

@[simp] theorem collectCoefficients_append
    (left right : List RawSignedOccurrence) :
    collectCoefficients (left ++ right) =
      collectCoefficients left + collectCoefficients right := by
  induction left with
  | nil => simp
  | cons occurrence left inductionHypothesis =>
      simp [inductionHypothesis, add_assoc]

theorem occurrenceBasis_opposite
    {left right : RawSignedOccurrence}
    (opposite : right.sign = left.sign.reverse)
    (sameMonomial : occurrenceMonomial right = occurrenceMonomial left) :
    occurrenceBasis right = -occurrenceBasis left := by
  cases left with
  | mk leftSign leftAtoms =>
      cases right with
      | mk rightSign rightAtoms =>
          change rightSign = leftSign.reverse at opposite
          change (↑rightAtoms : OccurrenceMonomial) = ↑leftAtoms at sameMonomial
          subst rightSign
          change Finsupp.single (↑rightAtoms : OccurrenceMonomial)
              leftSign.reverse.coefficient =
            -Finsupp.single (↑leftAtoms : OccurrenceMonomial)
              leftSign.coefficient
          rw [sameMonomial]
          cases leftSign <;>
            simp [Orientation.reverse, Orientation.coefficient]

/-! ## The four literal occurrence rewrites -/

/-- The occurrence calculus has exactly four constructors.  Each constructor
is displayed in arbitrary list context, but changes only adjacent data. -/
inductive OccurrenceStep :
    List RawSignedOccurrence → List RawSignedOccurrence → Prop where
  | adjacentFactorSwap
      (before after : List RawSignedOccurrence)
      (sign : Orientation) (atomPrefix : List SemanticVariable)
      (left right : SemanticVariable) (atomSuffix : List SemanticVariable) :
      OccurrenceStep
        (before ++
          { sign := sign
            atoms := atomPrefix ++ left :: right :: atomSuffix } :: after)
        (before ++
          { sign := sign
            atoms := atomPrefix ++ right :: left :: atomSuffix } :: after)
  | adjacentOccurrenceSwap
      (before after : List RawSignedOccurrence)
      (left right : RawSignedOccurrence) :
      OccurrenceStep
        (before ++ left :: right :: after)
        (before ++ right :: left :: after)
  | oppositeCancel
      (before after : List RawSignedOccurrence)
      (left right : RawSignedOccurrence)
      (opposite : right.sign = left.sign.reverse)
      (sameAtoms : right.atoms = left.atoms) :
      OccurrenceStep (before ++ left :: right :: after) (before ++ after)
  | oppositeBirth
      (before after : List RawSignedOccurrence)
      (left right : RawSignedOccurrence)
      (opposite : right.sign = left.sign.reverse)
      (sameAtoms : right.atoms = left.atoms) :
      OccurrenceStep (before ++ after) (before ++ left :: right :: after)

abbrev OccurrenceConnected := Relation.ReflTransGen OccurrenceStep

theorem occurrenceStep_collect
    {left right : List RawSignedOccurrence}
    (step : OccurrenceStep left right) :
    collectCoefficients left = collectCoefficients right := by
  cases step with
  | adjacentFactorSwap before after sign atomPrefix left right atomSuffix =>
      have factorPermutation :
          (atomPrefix ++ left :: right :: atomSuffix).Perm
            (atomPrefix ++ right :: left :: atomSuffix) :=
        List.Perm.append_left atomPrefix
          (List.Perm.swap left right atomSuffix).symm
      have monomialEquality :
          (↑(atomPrefix ++ left :: right :: atomSuffix) :
              OccurrenceMonomial) =
            ↑(atomPrefix ++ right :: left :: atomSuffix) :=
        Quot.sound factorPermutation
      simp [occurrenceBasis, occurrenceMonomial, monomialEquality]
  | adjacentOccurrenceSwap before after left right =>
      simp [add_assoc, add_left_comm, add_comm]
  | oppositeCancel before after left right opposite sameAtoms =>
      have sameMonomial : occurrenceMonomial right = occurrenceMonomial left := by
        simp [occurrenceMonomial, sameAtoms]
      have basisOpposite := occurrenceBasis_opposite opposite sameMonomial
      simp [basisOpposite]
  | oppositeBirth before after left right opposite sameAtoms =>
      have sameMonomial : occurrenceMonomial right = occurrenceMonomial left := by
        simp [occurrenceMonomial, sameAtoms]
      have basisOpposite := occurrenceBasis_opposite opposite sameMonomial
      simp [basisOpposite]

theorem occurrenceConnected_collect
    {left right : List RawSignedOccurrence}
    (path : OccurrenceConnected left right) :
    collectCoefficients left = collectCoefficients right := by
  induction path with
  | refl => rfl
  | tail path step inductionHypothesis =>
      exact inductionHypothesis.trans (occurrenceStep_collect step)

theorem occurrenceStep_symmetric
    {left right : List RawSignedOccurrence}
    (step : OccurrenceStep left right) : OccurrenceStep right left := by
  cases step with
  | adjacentFactorSwap before after sign atomPrefix left right atomSuffix =>
      exact .adjacentFactorSwap before after sign atomPrefix right left atomSuffix
  | adjacentOccurrenceSwap before after left right =>
      exact .adjacentOccurrenceSwap before after right left
  | oppositeCancel before after left right opposite sameAtoms =>
      exact .oppositeBirth before after left right opposite sameAtoms
  | oppositeBirth before after left right opposite sameAtoms =>
      exact .oppositeCancel before after left right opposite sameAtoms

theorem occurrenceConnected_symmetric
    {left right : List RawSignedOccurrence}
    (path : OccurrenceConnected left right) :
    OccurrenceConnected right left := by
  induction path with
  | refl => exact .refl
  | tail path step inductionHypothesis =>
      exact (Relation.ReflTransGen.single
        (occurrenceStep_symmetric step)).trans inductionHypothesis

/-! ## Completeness of the occurrence calculus -/

def signedCount (sign : Orientation) (monomial : OccurrenceMonomial)
    (occurrences : List RawSignedOccurrence) : Nat :=
  (occurrences.map occurrenceSymbol).count (sign, monomial)

theorem collectCoefficients_apply
    (occurrences : List RawSignedOccurrence) (monomial : OccurrenceMonomial) :
    collectCoefficients occurrences monomial =
      (signedCount .positive monomial occurrences : ℤ) -
        signedCount .negative monomial occurrences := by
  induction occurrences with
  | nil => simp [signedCount]
  | cons occurrence occurrences inductionHypothesis =>
      cases occurrence with
      | mk sign atoms =>
          rw [collectCoefficients_cons, Finsupp.add_apply,
            inductionHypothesis]
          by_cases same : (↑atoms : OccurrenceMonomial) = monomial
          · cases sign <;>
              simp [occurrenceBasis, occurrenceMonomial, occurrenceSymbol,
                signedCount, Orientation.coefficient, same] <;> ring
          · cases sign <;>
              simp [occurrenceBasis, occurrenceMonomial, occurrenceSymbol,
                signedCount, Orientation.coefficient, same]

theorem occurrenceStep_cons
    (head : RawSignedOccurrence)
    {left right : List RawSignedOccurrence}
    (step : OccurrenceStep left right) :
    OccurrenceStep (head :: left) (head :: right) := by
  cases step with
  | adjacentFactorSwap before after sign atomPrefix left right atomSuffix =>
      simpa only [List.cons_append] using
        OccurrenceStep.adjacentFactorSwap (head :: before) after sign
          atomPrefix left right atomSuffix
  | adjacentOccurrenceSwap before after left right =>
      simpa only [List.cons_append] using
        OccurrenceStep.adjacentOccurrenceSwap (head :: before) after left right
  | oppositeCancel before after left right opposite sameAtoms =>
      simpa only [List.cons_append] using
        OccurrenceStep.oppositeCancel (head :: before) after left right
          opposite sameAtoms
  | oppositeBirth before after left right opposite sameAtoms =>
      simpa only [List.cons_append] using
        OccurrenceStep.oppositeBirth (head :: before) after left right
          opposite sameAtoms

theorem occurrenceConnected_cons
    (head : RawSignedOccurrence)
    {left right : List RawSignedOccurrence}
    (path : OccurrenceConnected left right) :
    OccurrenceConnected (head :: left) (head :: right) := by
  induction path with
  | refl => exact .refl
  | tail path step inductionHypothesis =>
      exact .tail inductionHypothesis (occurrenceStep_cons head step)

theorem occurrencePerm_connected
    {left right : List RawSignedOccurrence} (permutation : left.Perm right) :
    OccurrenceConnected left right := by
  induction permutation with
  | nil => exact .refl
  | cons head permutation inductionHypothesis =>
      exact occurrenceConnected_cons head inductionHypothesis
  | swap left right occurrences =>
      exact Relation.ReflTransGen.single
        (.adjacentOccurrenceSwap [] occurrences right left)
  | trans first second firstPath secondPath =>
      exact firstPath.trans secondPath

/-- A permutation of one factor word is generated by literal adjacent factor
swaps, even when the occurrence is embedded in arbitrary list context. -/
theorem factorPerm_connected
    (before after : List RawSignedOccurrence) (sign : Orientation)
    (atomPrefix : List SemanticVariable)
    {left right : List SemanticVariable} (permutation : left.Perm right) :
    OccurrenceConnected
      (before ++
        { sign := sign, atoms := atomPrefix ++ left } :: after)
      (before ++
        { sign := sign, atoms := atomPrefix ++ right } :: after) := by
  induction permutation generalizing atomPrefix with
  | nil => exact .refl
  | cons head permutation inductionHypothesis =>
      simpa [List.append_assoc] using
        inductionHypothesis (atomPrefix := atomPrefix ++ [head])
  | swap left right atoms =>
      exact Relation.ReflTransGen.single
        (.adjacentFactorSwap before after sign atomPrefix right left atoms)
  | trans first second firstPath secondPath =>
      exact (firstPath atomPrefix).trans (secondPath atomPrefix)

theorem exists_opposite_in_tail_of_collect_cons_zero
    (head : RawSignedOccurrence) (tail : List RawSignedOccurrence)
    (collected : collectCoefficients (head :: tail) = 0) :
    ∃ opposite ∈ tail,
      opposite.sign = head.sign.reverse ∧
        occurrenceMonomial opposite = occurrenceMonomial head := by
  have coefficientZero :
      collectCoefficients (head :: tail) (occurrenceMonomial head) = 0 := by
    rw [collected]
    rfl
  rw [collectCoefficients_apply] at coefficientZero
  cases head with
  | mk sign atoms =>
      cases sign with
      | positive =>
          have negativeCountPositive :
              0 < signedCount .negative (↑atoms) tail := by
            simp [signedCount, occurrenceSymbol, occurrenceMonomial]
              at coefficientZero
            have integerPositive :
                (0 : ℤ) <
                  (tail.map occurrenceSymbol).count
                    (Orientation.negative, (↑atoms : OccurrenceMonomial)) := by
              omega
            exact_mod_cast integerPositive
          have symbolMember :
              (Orientation.negative, (↑atoms : OccurrenceMonomial)) ∈
                tail.map occurrenceSymbol :=
            List.count_pos_iff.mp negativeCountPositive
          rcases List.mem_map.mp symbolMember with
            ⟨opposite, oppositeMember, symbolEquality⟩
          refine ⟨opposite, oppositeMember, ?_, ?_⟩
          · simpa [occurrenceSymbol, Orientation.reverse] using
              congrArg Prod.fst symbolEquality
          · simpa [occurrenceSymbol, occurrenceMonomial] using
              congrArg Prod.snd symbolEquality
      | negative =>
          have positiveCountPositive :
              0 < signedCount .positive (↑atoms) tail := by
            simp [signedCount, occurrenceSymbol, occurrenceMonomial]
              at coefficientZero
            have integerPositive :
                (0 : ℤ) <
                  (tail.map occurrenceSymbol).count
                    (Orientation.positive, (↑atoms : OccurrenceMonomial)) := by
              omega
            exact_mod_cast integerPositive
          have symbolMember :
              (Orientation.positive, (↑atoms : OccurrenceMonomial)) ∈
                tail.map occurrenceSymbol :=
            List.count_pos_iff.mp positiveCountPositive
          rcases List.mem_map.mp symbolMember with
            ⟨opposite, oppositeMember, symbolEquality⟩
          refine ⟨opposite, oppositeMember, ?_, ?_⟩
          · simpa [occurrenceSymbol, Orientation.reverse] using
              congrArg Prod.fst symbolEquality
          · simpa [occurrenceSymbol, occurrenceMonomial] using
              congrArg Prod.snd symbolEquality

theorem zeroCollected_connected_empty
    (occurrences : List RawSignedOccurrence)
    (collected : collectCoefficients occurrences = 0) :
    OccurrenceConnected occurrences [] := by
  induction lengthEquation : occurrences.length using Nat.strong_induction_on
      generalizing occurrences with
  | _ length inductionHypothesis =>
    subst lengthEquation
    cases occurrences with
    | nil => exact .refl
    | cons head tail =>
      obtain ⟨opposite, oppositeMember, oppositeSign, sameMonomial⟩ :=
        exists_opposite_in_tail_of_collect_cons_zero head tail collected
      have tailPermutation :
          tail.Perm (opposite :: tail.erase opposite) :=
        List.perm_cons_erase oppositeMember
      have moveToAdjacent :
          OccurrenceConnected (head :: tail)
            (head :: opposite :: tail.erase opposite) :=
        occurrenceConnected_cons head
          (occurrencePerm_connected tailPermutation)
      have atomPermutation : opposite.atoms.Perm head.atoms := by
        change (↑opposite.atoms : OccurrenceMonomial) = ↑head.atoms
          at sameMonomial
        exact Quotient.exact sameMonomial
      let alignedOpposite : RawSignedOccurrence :=
        { sign := opposite.sign, atoms := head.atoms }
      have alignFactors :
          OccurrenceConnected (head :: opposite :: tail.erase opposite)
            (head :: alignedOpposite :: tail.erase opposite) := by
        simpa [alignedOpposite] using
          factorPerm_connected [head] (tail.erase opposite) opposite.sign []
            atomPermutation
      have cancelAdjacent :
          OccurrenceConnected (head :: alignedOpposite :: tail.erase opposite)
            (tail.erase opposite) :=
        Relation.ReflTransGen.single
          (.oppositeCancel [] (tail.erase opposite) head alignedOpposite
            (by simpa [alignedOpposite] using oppositeSign) rfl)
      have reduceOnce :
          OccurrenceConnected (head :: tail) (tail.erase opposite) :=
        (moveToAdjacent.trans alignFactors).trans cancelAdjacent
      have remainderCollected :
          collectCoefficients (tail.erase opposite) = 0 := by
        rw [← occurrenceConnected_collect reduceOnce, collected]
      have remainderShorter :
          (tail.erase opposite).length < (head :: tail).length := by
        rw [List.length_erase_of_mem oppositeMember]
        simp only [List.length_cons]
        omega
      exact reduceOnce.trans
        (inductionHypothesis (tail.erase opposite).length remainderShorter
          (tail.erase opposite) remainderCollected rfl)

def inverseOccurrences :
    List RawSignedOccurrence → List RawSignedOccurrence
  | [] => []
  | occurrence :: occurrences =>
      inverseOccurrences occurrences ++ [occurrence.negate]

@[simp] theorem occurrenceBasis_negate (occurrence : RawSignedOccurrence) :
    occurrenceBasis occurrence.negate = -occurrenceBasis occurrence := by
  apply occurrenceBasis_opposite
  · rfl
  · rfl

@[simp] theorem collectCoefficients_inverse
    (occurrences : List RawSignedOccurrence) :
    collectCoefficients (inverseOccurrences occurrences) =
      -collectCoefficients occurrences := by
  induction occurrences with
  | nil => rfl
  | cons occurrence occurrences inductionHypothesis =>
      simp [inverseOccurrences, inductionHypothesis]

theorem occurrenceStep_append_right
    (suffix : List RawSignedOccurrence)
    {left right : List RawSignedOccurrence}
    (step : OccurrenceStep left right) :
    OccurrenceStep (left ++ suffix) (right ++ suffix) := by
  cases step with
  | adjacentFactorSwap before after sign atomPrefix left right atomSuffix =>
      simpa only [List.append_assoc, List.cons_append] using
        OccurrenceStep.adjacentFactorSwap before (after ++ suffix) sign
          atomPrefix left right atomSuffix
  | adjacentOccurrenceSwap before after left right =>
      simpa only [List.append_assoc, List.cons_append] using
        OccurrenceStep.adjacentOccurrenceSwap before (after ++ suffix)
          left right
  | oppositeCancel before after left right opposite sameMonomial =>
      simpa only [List.append_assoc, List.cons_append] using
        OccurrenceStep.oppositeCancel before (after ++ suffix) left right
          opposite sameMonomial
  | oppositeBirth before after left right opposite sameMonomial =>
      simpa only [List.append_assoc, List.cons_append] using
        OccurrenceStep.oppositeBirth before (after ++ suffix) left right
          opposite sameMonomial

theorem occurrenceConnected_append_right
    (suffix : List RawSignedOccurrence)
    {left right : List RawSignedOccurrence}
    (path : OccurrenceConnected left right) :
    OccurrenceConnected (left ++ suffix) (right ++ suffix) := by
  induction path with
  | refl => exact .refl
  | tail path step inductionHypothesis =>
      exact .tail inductionHypothesis (occurrenceStep_append_right suffix step)

/-- Birth the inverse word and its matching word by nested adjacent births. -/
theorem birth_inverse_suffix
    (base occurrences : List RawSignedOccurrence) :
    OccurrenceConnected base
      (base ++ inverseOccurrences occurrences ++ occurrences) := by
  induction occurrences with
  | nil => simpa [inverseOccurrences] using (Relation.ReflTransGen.refl :
      OccurrenceConnected base base)
  | cons occurrence occurrences inductionHypothesis =>
      have birthStep :
          OccurrenceStep
            (base ++ inverseOccurrences occurrences ++ occurrences)
            (base ++ inverseOccurrences occurrences ++
              occurrence.negate :: occurrence :: occurrences) := by
        apply OccurrenceStep.oppositeBirth
        · exact (Orientation.reverse_reverse occurrence.sign).symm
        · rfl
      have path := inductionHypothesis.trans
        (Relation.ReflTransGen.single birthStep)
      simpa [inverseOccurrences, List.append_assoc] using path

theorem occurrenceConnected_of_collectCoefficients_eq
    {left right : List RawSignedOccurrence}
    (collected : collectCoefficients left = collectCoefficients right) :
    OccurrenceConnected left right := by
  have zeroCollected :
      collectCoefficients (left ++ inverseOccurrences right) = 0 := by
    rw [collectCoefficients_append, collectCoefficients_inverse, collected]
    exact add_neg_cancel _
  have reduce := zeroCollected_connected_empty
    (left ++ inverseOccurrences right) zeroCollected
  have reduceWithRight := occurrenceConnected_append_right right reduce
  exact (birth_inverse_suffix left right).trans (by
    simpa only [List.nil_append, List.append_assoc] using reduceWithRight)

theorem occurrenceConnected_iff_collectCoefficients_eq
    (left right : List RawSignedOccurrence) :
    OccurrenceConnected left right ↔
      collectCoefficients left = collectCoefficients right := by
  constructor
  · exact occurrenceConnected_collect
  · exact occurrenceConnected_of_collectCoefficients_eq

/-! ## Explicit normal form and polynomial replay -/

def canonicalAtomList (monomial : OccurrenceMonomial) :
    List SemanticVariable :=
  monomial.sort (fun left right => left ≤ right)

@[simp] theorem canonicalAtomList_monomial
    (monomial : OccurrenceMonomial) :
    (↑(canonicalAtomList monomial) : OccurrenceMonomial) = monomial := by
  exact Multiset.sort_eq monomial (fun left right => left ≤ right)

def coefficientBlock (monomial : OccurrenceMonomial) (coefficient : ℤ) :
    List RawSignedOccurrence :=
  if 0 ≤ coefficient then
    List.replicate coefficient.natAbs
      { sign := .positive, atoms := canonicalAtomList monomial }
  else
    List.replicate coefficient.natAbs
      { sign := .negative, atoms := canonicalAtomList monomial }

@[simp] theorem collectCoefficients_replicate
    (multiplicity : Nat) (occurrence : RawSignedOccurrence) :
    collectCoefficients (List.replicate multiplicity occurrence) =
      multiplicity • occurrenceBasis occurrence := by
  induction multiplicity with
  | zero => simp
  | succ multiplicity inductionHypothesis =>
      simp [List.replicate_succ, inductionHypothesis, succ_nsmul, add_comm]

theorem collectCoefficients_coefficientBlock
    (monomial : OccurrenceMonomial) (coefficient : ℤ) :
    collectCoefficients (coefficientBlock monomial coefficient) =
      Finsupp.single monomial coefficient := by
  by_cases nonnegative : 0 ≤ coefficient
  · ext other
    by_cases same : monomial = other
    · subst other
      simp [coefficientBlock, nonnegative, occurrenceBasis,
        occurrenceMonomial, canonicalAtomList_monomial,
        Int.natAbs_of_nonneg nonnegative, Orientation.coefficient]
    · simp [coefficientBlock, nonnegative, occurrenceBasis,
        occurrenceMonomial, canonicalAtomList_monomial, same]
  · have nonpositive : coefficient ≤ 0 := le_of_lt (lt_of_not_ge nonnegative)
    ext other
    by_cases same : monomial = other
    · subst other
      simp [coefficientBlock, nonnegative, occurrenceBasis,
        occurrenceMonomial, canonicalAtomList_monomial,
        Int.ofNat_natAbs_of_nonpos nonpositive, Orientation.coefficient]
    · simp [coefficientBlock, nonnegative, occurrenceBasis,
        occurrenceMonomial, canonicalAtomList_monomial, same]

def occurrenceMonomialLE (left right : OccurrenceMonomial) : Prop :=
  canonicalAtomList left ≤ canonicalAtomList right

instance occurrenceMonomialLE_decidable : DecidableRel occurrenceMonomialLE := by
  intro left right
  unfold occurrenceMonomialLE
  infer_instance

instance occurrenceMonomialLE_total : Std.Total occurrenceMonomialLE :=
  ⟨fun left right => le_total (canonicalAtomList left) (canonicalAtomList right)⟩

instance occurrenceMonomialLE_trans :
    IsTrans OccurrenceMonomial occurrenceMonomialLE :=
  ⟨fun _ _ _ => le_trans⟩

instance occurrenceMonomialLE_antisymm :
    Std.Antisymm occurrenceMonomialLE :=
  ⟨fun left right leftRight rightLeft => by
    have listEquality : canonicalAtomList left = canonicalAtomList right :=
      le_antisymm leftRight rightLeft
    rw [← canonicalAtomList_monomial left,
      ← canonicalAtomList_monomial right, listEquality]⟩

noncomputable def coefficientNormalForm
    (coefficients : OccurrenceMonomial →₀ ℤ) :
    List RawSignedOccurrence :=
  (coefficients.support.sort occurrenceMonomialLE).flatMap
    fun monomial => coefficientBlock monomial (coefficients monomial)

theorem collectCoefficients_flatMap_blocks
    (coefficients : OccurrenceMonomial →₀ ℤ)
    (monomials : List OccurrenceMonomial) :
    collectCoefficients
        (monomials.flatMap
          fun monomial => coefficientBlock monomial (coefficients monomial)) =
      (monomials.map
        fun monomial => Finsupp.single monomial (coefficients monomial)).sum := by
  induction monomials with
  | nil => rfl
  | cons monomial monomials inductionHypothesis =>
      simp [inductionHypothesis, collectCoefficients_coefficientBlock]

theorem collectCoefficients_coefficientNormalForm
    (coefficients : OccurrenceMonomial →₀ ℤ) :
    collectCoefficients (coefficientNormalForm coefficients) = coefficients := by
  rw [coefficientNormalForm, collectCoefficients_flatMap_blocks]
  calc
    (coefficients.support.sort occurrenceMonomialLE |>.map
        fun monomial => Finsupp.single monomial (coefficients monomial)).sum =
        coefficients.support.sum
          (fun monomial => Finsupp.single monomial
            (coefficients monomial)) := by
      rw [← Multiset.sum_coe, ← Multiset.map_coe, Finset.sort_eq]
      rw [Finset.sum]
    _ = coefficients := Finsupp.sum_single coefficients

/-- Canonical normalization sorts factors and monomial support, then expands
each nonzero integer coefficient with one sign and no cancellable pair. -/
noncomputable def normalize (occurrences : List RawSignedOccurrence) :
    List RawSignedOccurrence :=
  coefficientNormalForm (collectCoefficients occurrences)

@[simp] theorem normalize_collect
    (occurrences : List RawSignedOccurrence) :
    collectCoefficients (normalize occurrences) =
      collectCoefficients occurrences := by
  exact collectCoefficients_coefficientNormalForm _

theorem normalize_path (occurrences : List RawSignedOccurrence) :
    OccurrenceConnected occurrences (normalize occurrences) :=
  occurrenceConnected_of_collectCoefficients_eq (normalize_collect occurrences).symm

/-- Linear replay of the collected monomial coefficients into the original
commutative polynomial ring. -/
noncomputable def replayCollectedPolynomial :
    (OccurrenceMonomial →₀ ℤ) →ₗ[ℤ] SemanticPolynomial :=
  Finsupp.lift SemanticPolynomial ℤ OccurrenceMonomial fun monomial =>
    Multiset.prod
      (Multiset.map
        (fun atom : SemanticVariable =>
          (MvPolynomial.X atom : SemanticPolynomial)) monomial)

theorem replayCollectedPolynomial_occurrenceBasis
    (occurrence : RawSignedOccurrence) :
    replayCollectedPolynomial (occurrenceBasis occurrence) =
      rawOccurrencePolynomial occurrence := by
  cases occurrence with
  | mk sign atoms =>
      cases sign with
      | positive =>
        simp [replayCollectedPolynomial, occurrenceBasis, occurrenceMonomial,
          rawOccurrencePolynomial, RawSignedOccurrence.toOccurrence,
          semanticOccurrencePolynomial, SignedOccurrence.polynomial,
          SignedOccurrence.monomial, Orientation.coefficient]
      | negative =>
        rw [show occurrenceBasis
              { sign := Orientation.negative, atoms := atoms } =
              -occurrenceBasis
                { sign := Orientation.positive, atoms := atoms } by
              simp [occurrenceBasis, occurrenceMonomial,
                Orientation.coefficient], map_neg]
        simp [replayCollectedPolynomial, occurrenceBasis, occurrenceMonomial,
          rawOccurrencePolynomial, RawSignedOccurrence.toOccurrence,
          semanticOccurrencePolynomial, SignedOccurrence.polynomial,
          SignedOccurrence.monomial, Orientation.coefficient]

theorem replay_collectCoefficients
    (occurrences : List RawSignedOccurrence) :
    replayCollectedPolynomial (collectCoefficients occurrences) =
      collectRawOccurrences occurrences := by
  induction occurrences with
  | nil => simp [collectRawOccurrences]
  | cons occurrence occurrences inductionHypothesis =>
      simp [collectRawOccurrences, inductionHypothesis,
        replayCollectedPolynomial_occurrenceBasis]

theorem replay_occurrenceList_eq_semanticPhi
    (boundary : RawSemanticBoundary) :
    replayCollectedPolynomial
        (collectCoefficients (occurrenceList boundary)) =
      semanticPhi boundary := by
  rw [replay_collectCoefficients, collect_occurrenceList_eq_semanticPhi]

/-! ## An exact zero-fibre boundary obstruction -/

/-- Counts incidences carrying the three constant labels.  Variable-labelled
incidences are deliberately outside this diagnostic. -/
structure ConstantIncidenceProfile where
  zero : Nat
  one : Nat
  negOne : Nat
deriving DecidableEq, Repr

def boundaryIncidenceLabels (boundary : RawSemanticBoundary) :
    List SemanticAtomicLabel :=
  boundary.faces.flatMap polygonLabels

def constantIncidenceProfile (boundary : RawSemanticBoundary) :
    ConstantIncidenceProfile :=
  { zero := (boundaryIncidenceLabels boundary).count .zero
    one := (boundaryIncidenceLabels boundary).count .one
    negOne := (boundaryIncidenceLabels boundary).count .negOne }

def allZeroVertex (name : Nat) : SemanticVertex :=
  { name := name, label := .zero }

/-- The tetrahedral face-incidence pattern with all twelve incidences labelled
zero.  It is distinct from the Work-80 canonical zero boundary, whose same
twelve incidences split six zero and six unit labels. -/
def allZeroTetraBoundary : RawSemanticBoundary :=
  { faces :=
      [ { faceName := 0
          vertices := [allZeroVertex 1, allZeroVertex 2, allZeroVertex 3]
          orientation := .forward },
        { faceName := 1
          vertices := [allZeroVertex 0, allZeroVertex 3, allZeroVertex 2]
          orientation := .forward },
        { faceName := 2
          vertices := [allZeroVertex 0, allZeroVertex 1, allZeroVertex 3]
          orientation := .forward },
        { faceName := 3
          vertices := [allZeroVertex 0, allZeroVertex 2, allZeroVertex 1]
          orientation := .forward } ] }

theorem allZeroTetraBoundary_profile_exact :
    constantIncidenceProfile allZeroTetraBoundary =
      { zero := 12, one := 0, negOne := 0 } := by
  rfl

theorem canonicalZeroBoundary_profile_exact :
    constantIncidenceProfile canonicalZeroBoundary =
      { zero := 6, one := 6, negOne := 0 } := by
  rfl

@[simp] theorem occurrenceList_allZeroTetraBoundary :
    occurrenceList allZeroTetraBoundary = [] := by
  rfl

@[simp] theorem semanticPhi_allZeroTetraBoundary :
    semanticPhi allZeroTetraBoundary = 0 := by
  rw [← collect_occurrenceList_eq_semanticPhi]
  rfl

theorem zero_fibre_replay :
    occurrenceList allZeroTetraBoundary = [] ∧
      occurrenceList canonicalZeroBoundary = [] ∧
      semanticPhi allZeroTetraBoundary = 0 ∧
      semanticPhi canonicalZeroBoundary = 0 := by
  simp

/-! ## The frozen raw-boundary relation -/

structure OrientedBoundaryReindexing where
  vertexNames : Nat ≃ Nat
  faceNames : Nat ≃ Nat

def OrientedBoundaryReindexing.vertex
    (reindexing : OrientedBoundaryReindexing)
    (vertex : SemanticVertex) : SemanticVertex :=
  { name := reindexing.vertexNames vertex.name
    label := vertex.label }

def OrientedBoundaryReindexing.polygon
    (reindexing : OrientedBoundaryReindexing)
    (polygon : OrientedPolygon) : OrientedPolygon :=
  { faceName := reindexing.faceNames polygon.faceName
    vertices := polygon.vertices.map reindexing.vertex
    orientation := polygon.orientation }

def OrientedBoundaryReindexing.boundary
    (reindexing : OrientedBoundaryReindexing)
    (boundary : RawSemanticBoundary) : RawSemanticBoundary :=
  { faces := boundary.faces.map reindexing.polygon }

@[simp] theorem polygonLabels_reindexed
    (reindexing : OrientedBoundaryReindexing)
    (polygon : OrientedPolygon) :
    polygonLabels (reindexing.polygon polygon) = polygonLabels polygon := by
  simp [polygonLabels, OrientedBoundaryReindexing.polygon,
    OrientedBoundaryReindexing.vertex]

@[simp] theorem boundaryIncidenceLabels_reindexed
    (reindexing : OrientedBoundaryReindexing)
    (boundary : RawSemanticBoundary) :
    boundaryIncidenceLabels (reindexing.boundary boundary) =
      boundaryIncidenceLabels boundary := by
  rcases boundary with ⟨faces⟩
  induction faces with
  | nil => rfl
  | cons polygon faces inductionHypothesis =>
      change (faces.map reindexing.polygon).flatMap polygonLabels =
        faces.flatMap polygonLabels at inductionHypothesis
      simp [boundaryIncidenceLabels, OrientedBoundaryReindexing.boundary,
        inductionHypothesis, polygonLabels_reindexed]

@[simp] theorem constantIncidenceProfile_reindexed
    (reindexing : OrientedBoundaryReindexing)
    (boundary : RawSemanticBoundary) :
    constantIncidenceProfile (reindexing.boundary boundary) =
      constantIncidenceProfile boundary := by
  simp [constantIncidenceProfile]

/-- A vertical carrier move has no effect after taking its literal outer raw
boundary.  This record does not assert that Work-82 syntax has such a
projection. -/
structure LiteralBoundaryVerticalStep
    (source target : RawSemanticBoundary) where
  literalBoundary : source = target

/-- The frozen relation seen directly on raw arithmetic boundaries. -/
inductive FrozenBoundaryStep :
    RawSemanticBoundary → RawSemanticBoundary → Prop where
  | vertical
      {source target : RawSemanticBoundary}
      (step : LiteralBoundaryVerticalStep source target) :
      FrozenBoundaryStep source target
  | reindex
      (source : RawSemanticBoundary)
      (reindexing : OrientedBoundaryReindexing) :
      FrozenBoundaryStep source (reindexing.boundary source)

abbrev FrozenBoundaryPath := Relation.ReflTransGen FrozenBoundaryStep

theorem frozenBoundaryStep_profile
    {source target : RawSemanticBoundary}
    (step : FrozenBoundaryStep source target) :
    constantIncidenceProfile source = constantIncidenceProfile target := by
  cases step with
  | vertical step => rw [step.literalBoundary]
  | reindex reindexing =>
      exact (constantIncidenceProfile_reindexed reindexing _).symm

theorem frozenBoundaryPath_profile
    {source target : RawSemanticBoundary}
    (path : FrozenBoundaryPath source target) :
    constantIncidenceProfile source = constantIncidenceProfile target := by
  induction path with
  | refl => rfl
  | tail path step inductionHypothesis =>
      exact inductionHypothesis.trans (frozenBoundaryStep_profile step)

theorem no_frozenBoundaryPath_allZero_to_canonicalZero :
    ¬ FrozenBoundaryPath allZeroTetraBoundary canonicalZeroBoundary := by
  intro path
  have profileEquality := frozenBoundaryPath_profile path
  rw [allZeroTetraBoundary_profile_exact,
    canonicalZeroBoundary_profile_exact] at profileEquality
  cases profileEquality

/-! ## The exact failed positive reduction -/

def U (boundary : RawSemanticBoundary) : List RawSignedOccurrence :=
  occurrenceList boundary

def rawG (implementation : FormalZeroPortSectionImplementation)
    (occurrences : List RawSignedOccurrence) : RawSemanticBoundary :=
  (G implementation occurrences).sphere.boundary

@[simp] theorem U_allZeroTetraBoundary : U allZeroTetraBoundary = [] := by
  rfl

@[simp] theorem rawG_empty
    (implementation : FormalZeroPortSectionImplementation) :
    rawG implementation [] = canonicalZeroBoundary := by
  rfl

theorem no_frozenBoundaryPath_K0_to_GU
    (implementation : FormalZeroPortSectionImplementation) :
    ¬ FrozenBoundaryPath allZeroTetraBoundary
      (rawG implementation (U allZeroTetraBoundary)) := by
  simpa using no_frozenBoundaryPath_allZero_to_canonicalZero

/-- `K₀` refutes the universal positive normalization statement.  This is
not a claim that every boundary is disconnected from its reconstruction. -/
theorem K0_refutes_universal_frozen_normalization
    (implementation : FormalZeroPortSectionImplementation) :
    ¬ (∀ boundary : RawSemanticBoundary,
      FrozenBoundaryPath boundary (rawG implementation (U boundary))) := by
  intro universalPath
  exact no_frozenBoundaryPath_K0_to_GU implementation
    (universalPath allZeroTetraBoundary)

/-- The canonical zero object itself has the expected reflexive path, making
the scope of the preceding counterexample explicit. -/
theorem canonicalZero_has_frozen_normalization_path
    (implementation : FormalZeroPortSectionImplementation) :
    FrozenBoundaryPath canonicalZeroBoundary
      (rawG implementation (U canonicalZeroBoundary)) := by
  simpa [U] using
    (Relation.ReflTransGen.refl :
      FrozenBoundaryPath canonicalZeroBoundary canonicalZeroBoundary)

/-! Work 85 proves only these indexing facts at the final computad boundary.
No boundary-profile preservation theorem is inferred from them. -/

theorem work85_exact_schema_counts
    {Frame : Type u} {CellKind : Type v} {IncidenceKind : Type w}
    {PortKind : Type x}
    {measurement : LocalityMeasurement CellKind IncidenceKind PortKind}
    {rules : SymbolicRuleSystem}
    {evaluatePatch : SemanticLocalPatch CellKind IncidenceKind PortKind →
      SemanticPolynomial}
    {serializer : FullCandidateRegistrySerializer Frame CellKind IncidenceKind
      PortKind measurement rules evaluatePatch}
    {engine : DigestEngine}
    {frozen : FrozenCandidateRegistry serializer engine}
    {extraction : LiteralBoundaryExtraction CellKind IncidenceKind PortKind}
    {audits : FrozenEndpointAudits frozen.snapshot extraction}
    {vertical : BoundWork82VerticalFamily
      (framedSemantic (Frame := Frame) evaluatePatch)}
    (parameters : FinalComputadParameters audits vertical) :
    parameters.indexing.horizontalSchemas.count = 0 ∧
      parameters.indexing.verticalSchemas.count = 4 := by
  exact ⟨FinalComputadParameters.horizontal_schema_index_count_zero parameters,
    FinalComputadParameters.vertical_schema_index_count_four parameters⟩

/-!
`Work82CarrierSyntaxRealization` replays semantic polynomials but contains no
raw-boundary projection.  Consequently the frozen profile theorem above is
not promoted to an unconditional invariant of arbitrary final-computad
paths.  Such a promotion would require a separately named boundary-faithful
realization hypothesis.
-/

end EnvLean.GeometricKernelReduction

#print axioms
  EnvLean.GeometricKernelReduction.occurrenceConnected_iff_collectCoefficients_eq
#print axioms EnvLean.GeometricKernelReduction.normalize_path
#print axioms EnvLean.GeometricKernelReduction.replay_collectCoefficients
#print axioms
  EnvLean.GeometricKernelReduction.replay_occurrenceList_eq_semanticPhi
#print axioms
  EnvLean.GeometricKernelReduction.allZeroTetraBoundary_profile_exact
#print axioms
  EnvLean.GeometricKernelReduction.canonicalZeroBoundary_profile_exact
#print axioms EnvLean.GeometricKernelReduction.zero_fibre_replay
#print axioms EnvLean.GeometricKernelReduction.frozenBoundaryPath_profile
#print axioms
  EnvLean.GeometricKernelReduction.no_frozenBoundaryPath_allZero_to_canonicalZero
#print axioms
  EnvLean.GeometricKernelReduction.K0_refutes_universal_frozen_normalization
#print axioms
  EnvLean.GeometricKernelReduction.canonicalZero_has_frozen_normalization_path
#print axioms EnvLean.GeometricKernelReduction.work85_exact_schema_counts
