import EnvLean.GeometricKernelReduction

set_option linter.style.header false

/-!
# Work 112: literal fibred disposition

This file isolates the path-induction argument used after the concrete
`v3.1` generator inventory has been checked on the executable side.  Unlike
the first draft, preservation is not an admission premise: `V31SemanticStep`
has exactly the six recursively registered constructors, and preservation of
both the active spectrum `H` and the activity-free spectrum `P` is proved by
cases on those constructors.

No bounded-incidence premise is used.  In particular, this is independent of
Work 111's conditional `BoundedFacePersistence` obstruction.
-/

namespace EnvLean.LiteralFibredDisposition

universe u v

/-- Finite paths in the supplied literal one-step relation. -/
abbrev LiteralPath {Object : Type u} (step : Object → Object → Prop) :=
  Relation.ReflTransGen step

/-- Work 80's exact degree-to-base-valence formula. -/
def occurrenceFaceValence (degree : Nat) : Nat := degree + 4

/-! ## The triangular-replacement discharge -/

/-- The exact semantic information needed by the cutoff-four projection. -/
structure FaceSummary where
  valence : Nat
  active : Bool
deriving DecidableEq

/-- Long active valences, retaining multiplicity and performing no signed
coefficient cancellation. -/
def longActiveSpectrum : List FaceSummary → Multiset Nat
  | [] => 0
  | face :: faces =>
      if 4 ≤ face.valence ∧ face.active = true then
        {face.valence} + longActiveSpectrum faces
      else
        longActiveSpectrum faces

/-- Long valences with no activity filter: the semantic polygon spectrum
`P`. -/
def longPolygonSpectrum : List FaceSummary → Multiset Nat
  | [] => 0
  | face :: faces =>
      if 4 ≤ face.valence then
        {face.valence} + longPolygonSpectrum faces
      else
        longPolygonSpectrum faces

theorem longActiveSpectrum_append (left right : List FaceSummary) :
    longActiveSpectrum (left ++ right) =
      longActiveSpectrum left + longActiveSpectrum right := by
  induction left with
  | nil => simp [longActiveSpectrum]
  | cons face faces inductionHypothesis =>
      simp only [List.cons_append, longActiveSpectrum]
      split <;> simp_all

theorem longPolygonSpectrum_append (left right : List FaceSummary) :
    longPolygonSpectrum (left ++ right) =
      longPolygonSpectrum left + longPolygonSpectrum right := by
  induction left with
  | nil => simp [longPolygonSpectrum]
  | cons face faces inductionHypothesis =>
      simp only [List.cons_append, longPolygonSpectrum]
      split <;> simp_all

/-- A list of genuinely triangular semantic faces contributes nothing to
the cutoff-four spectrum. -/
theorem triangular_longActiveSpectrum_zero
    (faces : List FaceSummary)
    (triangular : ∀ face ∈ faces, face.valence < 4) :
    longActiveSpectrum faces = 0 := by
  induction faces with
  | nil => simp [longActiveSpectrum]
  | cons face faces inductionHypothesis =>
      have faceShort : face.valence < 4 := triangular face (by simp)
      have tailTriangular : ∀ row ∈ faces, row.valence < 4 := by
        intro row membership
        exact triangular row (by simp [membership])
      have notLong : ¬ 4 ≤ face.valence := Nat.not_le_of_lt faceShort
      simp [longActiveSpectrum, notLong,
        inductionHypothesis tailTriangular]

theorem triangular_longPolygonSpectrum_zero
    (faces : List FaceSummary)
    (triangular : ∀ face ∈ faces, face.valence < 4) :
    longPolygonSpectrum faces = 0 := by
  induction faces with
  | nil => simp [longPolygonSpectrum]
  | cons face faces inductionHypothesis =>
      have faceShort : face.valence < 4 := triangular face (by simp)
      have tailTriangular : ∀ row ∈ faces, row.valence < 4 := by
        intro row membership
        exact triangular row (by simp [membership])
      have notLong : ¬ 4 ≤ face.valence := Nat.not_le_of_lt faceShort
      simp [longPolygonSpectrum, notLong,
        inductionHypothesis tailTriangular]

/-- The local theorem instantiated by the executable Work-109/110 census:
replacing only triangular changed faces while retaining the context literally
preserves the long-active spectrum. -/
theorem triangularReplacement_preserves_longActiveSpectrum
    (sourceChanged targetChanged sourceContext targetContext :
      List FaceSummary)
    (sourceTriangular :
      ∀ face ∈ sourceChanged, face.valence < 4)
    (targetTriangular :
      ∀ face ∈ targetChanged, face.valence < 4)
    (literalContext : sourceContext = targetContext) :
    longActiveSpectrum (sourceChanged ++ sourceContext) =
      longActiveSpectrum (targetChanged ++ targetContext) := by
  rw [longActiveSpectrum_append, longActiveSpectrum_append,
    triangular_longActiveSpectrum_zero sourceChanged sourceTriangular,
    triangular_longActiveSpectrum_zero targetChanged targetTriangular,
    zero_add, zero_add, literalContext]

/-- The same triangular-replacement theorem without an activity filter. -/
theorem triangularReplacement_preserves_longPolygonSpectrum
    (sourceChanged targetChanged sourceContext targetContext :
      List FaceSummary)
    (sourceTriangular :
      ∀ face ∈ sourceChanged, face.valence < 4)
    (targetTriangular :
      ∀ face ∈ targetChanged, face.valence < 4)
    (literalContext : sourceContext = targetContext) :
    longPolygonSpectrum (sourceChanged ++ sourceContext) =
      longPolygonSpectrum (targetChanged ++ targetContext) := by
  rw [longPolygonSpectrum_append, longPolygonSpectrum_append,
    triangular_longPolygonSpectrum_zero sourceChanged sourceTriangular,
    triangular_longPolygonSpectrum_zero targetChanged targetTriangular,
    zero_add, zero_add, literalContext]

theorem longActiveSpectrum_eq_of_perm
    {source target : List FaceSummary}
    (permutation : source.Perm target) :
    longActiveSpectrum source = longActiveSpectrum target := by
  induction permutation with
  | nil => rfl
  | cons face _ inductionHypothesis =>
      simp only [longActiveSpectrum]
      split <;> simp_all
  | swap first second tail =>
      by_cases firstIncluded : 4 ≤ first.valence ∧ first.active = true
      <;> by_cases secondIncluded : 4 ≤ second.valence ∧ second.active = true
      <;> simp [longActiveSpectrum, firstIncluded, secondIncluded,
        Multiset.cons_swap]
  | trans _ _ leftHypothesis rightHypothesis =>
      exact leftHypothesis.trans rightHypothesis

theorem longPolygonSpectrum_eq_of_perm
    {source target : List FaceSummary}
    (permutation : source.Perm target) :
    longPolygonSpectrum source = longPolygonSpectrum target := by
  induction permutation with
  | nil => rfl
  | cons face _ inductionHypothesis =>
      simp only [longPolygonSpectrum]
      split <;> simp_all
  | swap first second tail =>
      by_cases firstIncluded : 4 ≤ first.valence
      <;> by_cases secondIncluded : 4 ≤ second.valence
      <;> simp [longPolygonSpectrum, firstIncluded, secondIncluded,
        Multiset.cons_swap]
  | trans _ _ leftHypothesis rightHypothesis =>
      exact leftHypothesis.trans rightHypothesis

/-! ## The exact six-family semantic shadow

The executable side maps every admitted typed payload to one of these six
constructors.  Constructor premises are geometric decomposition data
(identity, a total face permutation, triangular endpoints, or triangular
replacement in one literal context), never the desired spectrum equality.
-/

inductive V31SemanticStep :
    List FaceSummary → List FaceSummary → Prop where
  | vertical (faces : List FaceSummary) :
      V31SemanticStep faces faces
  | v2Ground
      (source target : List FaceSummary)
      (sourceTriangular : ∀ face ∈ source, face.valence < 4)
      (targetTriangular : ∀ face ∈ target, face.valence < 4) :
      V31SemanticStep source target
  | structural
      {source target : List FaceSummary}
      (faceBijection : source.Perm target) :
      V31SemanticStep source target
  | zeroPachner
      (sourceChanged targetChanged context : List FaceSummary)
      (sourceTriangular :
        ∀ face ∈ sourceChanged, face.valence < 4)
      (targetTriangular :
        ∀ face ∈ targetChanged, face.valence < 4) :
      V31SemanticStep
        (sourceChanged ++ context) (targetChanged ++ context)
  | tetraReindex
      (source target : List FaceSummary)
      (sourceTriangular : ∀ face ∈ source, face.valence < 4)
      (targetTriangular : ∀ face ∈ target, face.valence < 4) :
      V31SemanticStep source target
  | walletCompound
      (sourceChanged targetChanged context : List FaceSummary)
      (sourceTriangular :
        ∀ face ∈ sourceChanged, face.valence < 4)
      (targetTriangular :
        ∀ face ∈ targetChanged, face.valence < 4) :
      V31SemanticStep
        (sourceChanged ++ context) (targetChanged ++ context)

/-- `H` preservation is a conclusion of six-family dispatch. -/
theorem v31SemanticStep_preserves_longActiveSpectrum
    {source target : List FaceSummary}
    (step : V31SemanticStep source target) :
    longActiveSpectrum source = longActiveSpectrum target := by
  cases step with
  | vertical => rfl
  | v2Ground source target sourceTriangular targetTriangular =>
      rw [triangular_longActiveSpectrum_zero source sourceTriangular,
        triangular_longActiveSpectrum_zero target targetTriangular]
  | structural faceBijection =>
      exact longActiveSpectrum_eq_of_perm faceBijection
  | zeroPachner sourceChanged targetChanged context
      sourceTriangular targetTriangular =>
      exact triangularReplacement_preserves_longActiveSpectrum
        sourceChanged targetChanged context context
        sourceTriangular targetTriangular rfl
  | tetraReindex source target sourceTriangular targetTriangular =>
      rw [triangular_longActiveSpectrum_zero source sourceTriangular,
        triangular_longActiveSpectrum_zero target targetTriangular]
  | walletCompound sourceChanged targetChanged context
      sourceTriangular targetTriangular =>
      exact triangularReplacement_preserves_longActiveSpectrum
        sourceChanged targetChanged context context
        sourceTriangular targetTriangular rfl

/-- `P` preservation is independently a conclusion of six-family dispatch. -/
theorem v31SemanticStep_preserves_longPolygonSpectrum
    {source target : List FaceSummary}
    (step : V31SemanticStep source target) :
    longPolygonSpectrum source = longPolygonSpectrum target := by
  cases step with
  | vertical => rfl
  | v2Ground source target sourceTriangular targetTriangular =>
      rw [triangular_longPolygonSpectrum_zero source sourceTriangular,
        triangular_longPolygonSpectrum_zero target targetTriangular]
  | structural faceBijection =>
      exact longPolygonSpectrum_eq_of_perm faceBijection
  | zeroPachner sourceChanged targetChanged context
      sourceTriangular targetTriangular =>
      exact triangularReplacement_preserves_longPolygonSpectrum
        sourceChanged targetChanged context context
        sourceTriangular targetTriangular rfl
  | tetraReindex source target sourceTriangular targetTriangular =>
      rw [triangular_longPolygonSpectrum_zero source sourceTriangular,
        triangular_longPolygonSpectrum_zero target targetTriangular]
  | walletCompound sourceChanged targetChanged context
      sourceTriangular targetTriangular =>
      exact triangularReplacement_preserves_longPolygonSpectrum
        sourceChanged targetChanged context context
        sourceTriangular targetTriangular rfl

/-- One supplied relation preserves one supplied object invariant. -/
def SpectrumPreserving
    {Object : Type u} {Spectrum : Type v}
    (step : Object → Object → Prop)
    (spectrum : Object → Spectrum) : Prop :=
  ∀ {source target}, step source target →
    spectrum source = spectrum target

theorem v31SemanticStep_preserves_H :
    SpectrumPreserving V31SemanticStep longActiveSpectrum := by
  intro source target step
  exact v31SemanticStep_preserves_longActiveSpectrum step

theorem v31SemanticStep_preserves_P :
    SpectrumPreserving V31SemanticStep longPolygonSpectrum := by
  intro source target step
  exact v31SemanticStep_preserves_longPolygonSpectrum step

/-- Spectrum preservation closes under every finite reflexive-transitive
path, including the empty path. -/
theorem spectrum_eq_of_path
    {Object : Type u} {Spectrum : Type v}
    (step : Object → Object → Prop)
    (spectrum : Object → Spectrum)
    (preserves : SpectrumPreserving step spectrum)
    {source target : Object}
    (path : LiteralPath step source target) :
    spectrum source = spectrum target := by
  induction path with
  | refl => rfl
  | tail path oneStep inductionHypothesis =>
      exact inductionHypothesis.trans (preserves oneStep)

/-- Distinct spectra obstruct a path in either an infinite or a finite
presentation; no search bound is involved. -/
theorem no_path_of_spectrum_ne
    {Object : Type u} {Spectrum : Type v}
    (step : Object → Object → Prop)
    (spectrum : Object → Spectrum)
    (preserves : SpectrumPreserving step spectrum)
    {source target : Object}
    (different : spectrum source ≠ spectrum target) :
    ¬ LiteralPath step source target := by
  intro path
  exact different (spectrum_eq_of_path step spectrum preserves path)

/-- The long-active-valence spectrum of
`G([+x^degree,-x^degree])`: two base macrofaces, each of valence
`degree + 4`. -/
def cancellationValenceSpectrum (degree : Nat) : Multiset Nat :=
  { occurrenceFaceValence degree, occurrenceFaceValence degree }

@[simp] theorem cancellationValenceSpectrum_ne_zero (degree : Nat) :
    cancellationValenceSpectrum degree ≠ 0 := by
  simp [cancellationValenceSpectrum]

/-- Different degrees have different two-face valence spectra. -/
theorem cancellationValenceSpectrum_injective :
    Function.Injective cancellationValenceSpectrum := by
  intro left right equality
  have sumEquality := congrArg Multiset.sum equality
  simp [cancellationValenceSpectrum, occurrenceFaceValence] at sumEquality
  omega

/-- Every member of the cancellation family is separated from literal
empty once the executable generator audit supplies spectrum preservation. -/
theorem no_cancellationFamily_source_reaches_empty
    {Object : Type u}
    (step : Object → Object → Prop)
    (spectrum : Object → Multiset Nat)
    (preserves : SpectrumPreserving step spectrum)
    (source : Nat → Object)
    (empty : Object)
    (sourceSpectrum : ∀ degree,
      spectrum (source degree) = cancellationValenceSpectrum degree)
    (emptySpectrum : spectrum empty = 0) :
    ∀ degree, ¬ LiteralPath step (source degree) empty := by
  intro degree
  apply no_path_of_spectrum_ne step spectrum preserves
  rw [sourceSpectrum degree, emptySpectrum]
  exact cancellationValenceSpectrum_ne_zero degree

/-- The degree-indexed cancellation objects are pairwise path-separated. -/
theorem cancellationFamily_pairwise_separated
    {Object : Type u}
    (step : Object → Object → Prop)
    (spectrum : Object → Multiset Nat)
    (preserves : SpectrumPreserving step spectrum)
    (source : Nat → Object)
    (sourceSpectrum : ∀ degree,
      spectrum (source degree) = cancellationValenceSpectrum degree) :
    ∀ {left right}, left ≠ right →
      ¬ LiteralPath step (source left) (source right) := by
  intro left right differentDegree
  apply no_path_of_spectrum_ne step spectrum preserves
  rw [sourceSpectrum left, sourceSpectrum right]
  exact fun spectrumEquality => differentDegree
    (cancellationValenceSpectrum_injective spectrumEquality)

/-! ## Independent all-zero prism family -/

/-- An `n`-gonal prism has `n` quadrilateral side faces and two `n`-gonal
caps.  At `n=4` all six entries are four, as the multiset formula requires. -/
def prismLongValenceSpectrum (sideCount : Nat) : Multiset Nat :=
  Multiset.replicate sideCount 4 + {sideCount, sideCount}

@[simp] theorem prismLongValenceSpectrum_ne_zero (sideCount : Nat) :
    prismLongValenceSpectrum sideCount ≠ 0 := by
  simp [prismLongValenceSpectrum]

/-- Cardinality `n+2` already separates different prism spectra. -/
theorem prismLongValenceSpectrum_injective :
    Function.Injective prismLongValenceSpectrum := by
  intro left right equality
  have cardEquality := congrArg Multiset.card equality
  simp [prismLongValenceSpectrum] at cardEquality
  omega

theorem no_prismFamily_source_reaches_empty
    {Object : Type u}
    (step : Object → Object → Prop)
    (spectrum : Object → Multiset Nat)
    (preserves : SpectrumPreserving step spectrum)
    (source : Nat → Object)
    (empty : Object)
    (sourceSpectrum : ∀ sideCount,
      spectrum (source sideCount) = prismLongValenceSpectrum sideCount)
    (emptySpectrum : spectrum empty = 0) :
    ∀ sideCount, ¬ LiteralPath step (source sideCount) empty := by
  intro sideCount
  apply no_path_of_spectrum_ne step spectrum preserves
  rw [sourceSpectrum sideCount, emptySpectrum]
  exact prismLongValenceSpectrum_ne_zero sideCount

theorem prismFamily_pairwise_separated
    {Object : Type u}
    (step : Object → Object → Prop)
    (spectrum : Object → Multiset Nat)
    (preserves : SpectrumPreserving step spectrum)
    (source : Nat → Object)
    (sourceSpectrum : ∀ sideCount,
      spectrum (source sideCount) = prismLongValenceSpectrum sideCount) :
    ∀ {left right}, left ≠ right →
      ¬ LiteralPath step (source left) (source right) := by
  intro left right differentSideCount
  apply no_path_of_spectrum_ne step spectrum preserves
  rw [sourceSpectrum left, sourceSpectrum right]
  exact fun spectrumEquality => differentSideCount
    (prismLongValenceSpectrum_injective spectrumEquality)

/-! ## The literal zigzag component quotient

Path components of a category are the equivalence closure of its directed
one-step relation.  Using `EqvGen` avoids silently assuming inverse closure:
forward and backward cells, reflexivity, and concatenation are built into the
actual quotient relation.
-/

/-- The genuine zigzag component type of a literal one-step relation. -/
abbrev LiteralComponent
    {Object : Type u} (step : Object → Object → Prop) :=
  Quotient (Relation.EqvGen.setoid step)

/-- Send an object to its literal zigzag path component. -/
def literalComponentClass
    {Object : Type u} (step : Object → Object → Prop)
    (object : Object) : LiteralComponent step :=
  Quotient.mk _ object

/-- A one-step invariant also survives the full equivalence closure, including
backward traversal. -/
theorem spectrum_eq_of_eqvGen
    {Object : Type u} {Spectrum : Type v}
    (step : Object → Object → Prop)
    (spectrum : Object → Spectrum)
    (preserves : SpectrumPreserving step spectrum)
    {source target : Object}
    (connected : Relation.EqvGen step source target) :
    spectrum source = spectrum target := by
  induction connected with
  | rel source target oneStep => exact preserves oneStep
  | refl => rfl
  | symm source target path inductionHypothesis =>
      exact inductionHypothesis.symm
  | trans source middle target left right leftHypothesis rightHypothesis =>
      exact leftHypothesis.trans rightHypothesis

theorem component_eq_implies_spectrum_eq
    {Object : Type u} {Spectrum : Type v}
    (step : Object → Object → Prop)
    (spectrum : Object → Spectrum)
    (preserves : SpectrumPreserving step spectrum)
    {source target : Object}
    (sameComponent :
      literalComponentClass step source = literalComponentClass step target) :
    spectrum source = spectrum target := by
  exact spectrum_eq_of_eqvGen step spectrum preserves
    (Quotient.exact sameComponent)

theorem no_component_eq_of_spectrum_ne
    {Object : Type u} {Spectrum : Type v}
    (step : Object → Object → Prop)
    (spectrum : Object → Spectrum)
    (preserves : SpectrumPreserving step spectrum)
    {source target : Object}
    (different : spectrum source ≠ spectrum target) :
    literalComponentClass step source ≠ literalComponentClass step target := by
  intro sameComponent
  exact different
    (component_eq_implies_spectrum_eq step spectrum preserves sameComponent)

/-- Hence the degree-indexed cancellation family injects into the actual
zigzag component quotient.  Component separation is derived here from the
one-step invariant; it is not an assumption. -/
theorem cancellationFamily_component_injection
    {Object : Type u}
    (step : Object → Object → Prop)
    (spectrum : Object → Multiset Nat)
    (preserves : SpectrumPreserving step spectrum)
    (source : Nat → Object)
    (sourceSpectrum : ∀ degree,
      spectrum (source degree) = cancellationValenceSpectrum degree) :
    Function.Injective
      (fun degree => literalComponentClass step (source degree)) := by
  intro left right equalComponents
  apply cancellationValenceSpectrum_injective
  rw [← sourceSpectrum left, ← sourceSpectrum right]
  exact component_eq_implies_spectrum_eq
    step spectrum preserves equalComponents

end EnvLean.LiteralFibredDisposition
