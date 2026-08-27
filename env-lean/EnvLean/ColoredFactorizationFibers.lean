import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false
set_option linter.unnecessarySeqFocus false

/-!
# Colored occurrence and factorization fibers

This file contains the generic formal claims used by the six bounded Work-144
panels.  It keeps four distinctions explicit.

* A colored occurrence degree is not a dimensional `RankRef`.
* A one-operation AC theory can interpret commutativity and associativity,
  while arithmetic distributivity still requires two separately typed
  operations.  Collapsing both operations to addition already fails over
  `ZMod 3`.
* Disjoint colors retain a Boolean cube.  On the three edges of a triangle,
  three proposal colors have only five quotient outcomes, so the three-color
  cube and the three terminal parallel squares are absent.
* Forgetting colors preserves incidence boundaries but need not be injective.
  The displayed coupled-triangle matrices give the exact bounded chain-map
  equations and the surviving colored one-cycles.

The last section records the generic ordered-quadratic identity and the exact
finite obstruction to a global root-selection function over `ZMod 3`.
Nothing here constructs ETP semantic arrows for the circuit, occurrence,
compiler, or quadratic panels; no comparison two-cell, all-arity colored
theorem, scheme cover, etaleness, or braid monodromy is asserted.
-/

namespace EnvLean.ColoredFactorizationFibers

/-! ## Grading separation -/

inductive DimensionalRankKind where
  | geometric
  | rewrite
  | representation
  | chainLinearization
deriving DecidableEq, Repr

structure RankRef where
  kind : DimensionalRankKind
  level : Nat
deriving DecidableEq, Repr

inductive OccurrenceRankKind where
  | occurrenceFold
deriving DecidableEq, Repr

structure OccurrenceDegree where
  kind : OccurrenceRankKind
  level : Nat
deriving DecidableEq, Repr

/-- A common wrapper may mention both gradings without identifying them. -/
inductive Grading where
  | dimensional : RankRef → Grading
  | occurrence : OccurrenceDegree → Grading
deriving DecidableEq, Repr

/-- An occurrence-fold degree is constructor-disjoint from every dimensional
rank, even when their displayed natural levels agree. -/
theorem occurrenceDegree_ne_rankRef
    (occurrence : OccurrenceDegree) (rank : RankRef) :
    Grading.occurrence occurrence ≠ Grading.dimensional rank := by
  intro equality
  cases equality

/-! ## One-operation AC laws versus two-operation distributivity -/

/-- E43 in a one-operation signature. -/
def E43 {A : Type*} (operation : A → A → A) : Prop :=
  ∀ left right, operation left right = operation right left

/-- E4512 in a one-operation signature. -/
def E4512 {A : Type*} (operation : A → A → A) : Prop :=
  ∀ first second third,
    operation first (operation second third) =
      operation (operation first second) third

/-- Arithmetic left distributivity names two operation symbols. -/
def LeftDistributive {A : Type*}
    (addition multiplication : A → A → A) : Prop :=
  ∀ first second third,
    multiplication first (addition second third) =
      addition (multiplication first second) (multiplication first third)

theorem addition_satisfies_E43 {A : Type*} [AddCommSemigroup A] :
    E43 (fun left right : A => left + right) := by
  intro left right
  exact add_comm left right

theorem addition_satisfies_E4512 {A : Type*} [AddSemigroup A] :
    E4512 (fun left right : A => left + right) := by
  intro first second third
  exact (add_assoc first second third).symm

theorem semiring_leftDistributive {A : Type*} [Semiring A] :
    LeftDistributive
      (fun left right : A => left + right)
      (fun left right : A => left * right) := by
  intro first second third
  exact mul_add first second third

abbrev F3 := ZMod 3

/-- The one-operation collapse `add = mul` is not distributive on `F3`.
The witness is `(first,second,third)=(1,0,0)`. -/
theorem f3_collapsed_addition_not_distributive :
    ¬ LeftDistributive
      (fun left right : F3 => left + right)
      (fun left right : F3 => left + right) := by
  intro collapsed
  have contradiction := collapsed 1 0 0
  exact (by decide : (1 : F3) ≠ 2) contradiction

/-! ## Disjoint and coupled color outcomes -/

inductive FourColor where
  | x
  | log
  | y
  | add
deriving DecidableEq, Repr

/-- For disjoint occurrence pairs, executing a set of colors retains exactly
that set.  This is the abstract state coordinate used by the four-cube. -/
def disjointOutcome (selected : Finset FourColor) : Finset FourColor :=
  selected

theorem disjointOutcome_injective : Function.Injective disjointOutcome := by
  intro left right equality
  exact equality

theorem fourColor_subset_count :
    2 ^ 4 = 16 := by
  norm_num

/-- The standard cubical ranks count a state together with its pending axes. -/
def fourCubeRanks : List Nat :=
  (List.range 5).map (fun degree =>
    Nat.choose 4 degree * 2 ^ (4 - degree))

theorem fourCubeRanks_exact : fourCubeRanks = [16, 32, 24, 8, 1] := by
  decide

inductive TriangleColor where
  | c12
  | c13
  | c23
deriving DecidableEq, Repr

inductive TriangleState where
  | separate
  | merged12
  | merged13
  | merged23
  | mergedAll
deriving DecidableEq, Repr

/-- Execute a subset of the three fixed triangle-edge colors.  Any two edges
already connect all three occurrences, so every subset of size at least two
has the same quotient state. -/
def triangleOutcome (selected : Finset TriangleColor) : TriangleState :=
  if selected = ∅ then .separate
  else if selected = {.c12} then .merged12
  else if selected = {.c13} then .merged13
  else if selected = {.c23} then .merged23
  else .mergedAll

def triangleSubsets : List (Finset TriangleColor) :=
  [∅, {.c12}, {.c13}, {.c23},
    {.c12, .c13}, {.c12, .c23}, {.c13, .c23},
    {.c12, .c13, .c23}]

def triangleOutcomeList : List TriangleState :=
  (triangleSubsets.map triangleOutcome).eraseDups

theorem triangle_subset_count : triangleSubsets.length = 8 := by
  decide

theorem triangle_outcome_count : triangleOutcomeList.length = 5 := by
  decide

/-- Each two-color restriction still has all four Boolean outcomes. -/
theorem triangle_pair_c12_c13_independent :
    [triangleOutcome ∅,
      triangleOutcome {.c12},
      triangleOutcome {.c13},
      triangleOutcome {.c12, .c13}].Nodup := by
  decide

theorem triangle_pair_c12_c23_independent :
    [triangleOutcome ∅,
      triangleOutcome {.c12},
      triangleOutcome {.c23},
      triangleOutcome {.c12, .c23}].Nodup := by
  decide

theorem triangle_pair_c13_c23_independent :
    [triangleOutcome ∅,
      triangleOutcome {.c13},
      triangleOutcome {.c23},
      triangleOutcome {.c13, .c23}].Nodup := by
  decide

/-- The full three-color outcome map is not injective, hence it is not a
three-cube chart. -/
theorem triangleOutcome_not_injective :
    ¬ Function.Injective triangleOutcome := by
  intro injective
  have sameOutcome :
      triangleOutcome {.c12, .c13} =
        triangleOutcome {.c12, .c23} := by
    decide
  have sameSubset := injective sameOutcome
  exact (by decide :
    ({.c12, .c13} : Finset TriangleColor) ≠ {.c12, .c23}) sameSubset

/-- After color `12` is executed, colors `13` and `23` are parallel: their
end quotient state agrees although the colors remain distinct. -/
theorem triangle_terminal_parallel :
    triangleOutcome {.c12, .c13} =
      triangleOutcome {.c12, .c23} := by
  decide

theorem triangle_parallel_colors_distinct :
    TriangleColor.c13 ≠ TriangleColor.c23 := by
  decide

/-! ## Forgetting edge colors and incidence boundaries -/

structure NeutralEdge (Vertex : Type*) where
  source : Vertex
  target : Vertex
deriving DecidableEq, Repr

structure ColoredEdge (Color Vertex : Type*) where
  color : Color
  source : Vertex
  target : Vertex
deriving DecidableEq, Repr

def forgetColor {Color Vertex : Type*} :
    ColoredEdge Color Vertex → NeutralEdge Vertex
  | edge => ⟨edge.source, edge.target⟩

noncomputable def endpointBoundary {Vertex : Type*} [DecidableEq Vertex]
    (edge : NeutralEdge Vertex) : Vertex →₀ Int :=
  Finsupp.single edge.target 1 - Finsupp.single edge.source 1

noncomputable def coloredEndpointBoundary {Color Vertex : Type*} [DecidableEq Vertex]
    (edge : ColoredEdge Color Vertex) : Vertex →₀ Int :=
  Finsupp.single edge.target 1 - Finsupp.single edge.source 1

/-- Color forgetting is a chain-map equation on every oriented edge basis
element. -/
theorem endpointBoundary_forgetColor
    {Color Vertex : Type*} [DecidableEq Vertex]
    (edge : ColoredEdge Color Vertex) :
    endpointBoundary (forgetColor edge) = coloredEndpointBoundary edge :=
  rfl

/-- Distinct parallel colors prove that forgetting color need not be
injective, even though it preserves the endpoint boundary. -/
theorem forgetColor_not_injective_of_two_colors
    {Color Vertex : Type*} {first second : Color}
    (different : first ≠ second) (source target : Vertex) :
    ¬ Function.Injective
      (forgetColor : ColoredEdge Color Vertex → NeutralEdge Vertex) := by
  intro injective
  let firstEdge : ColoredEdge Color Vertex := ⟨first, source, target⟩
  let secondEdge : ColoredEdge Color Vertex := ⟨second, source, target⟩
  have forgottenEqual : forgetColor firstEdge = forgetColor secondEdge := rfl
  have edgeEqual := injective forgottenEqual
  exact different (congrArg ColoredEdge.color edgeEqual)

/-! ## Exact coupled-triangle chain-map control -/

abbrev IntegralVector (rank : Nat) := Fin rank → Int

/-- The exact colored triangle incidence map `C₁ → C₀` in the Python basis. -/
def coloredD1 (value : IntegralVector 9) : IntegralVector 5 :=
  ![value 0 + value 1 + value 2 + value 3 + value 4 + value 5,
    -value 0 - value 1 + value 6,
    -value 2 - value 3 + value 7,
    -value 4 - value 5 + value 8,
    -value 6 - value 7 - value 8]

/-- The three pairwise colored squares, with no three-color generator. -/
def coloredD2 (value : IntegralVector 3) : IntegralVector 9 :=
  ![value 0, value 1, -value 0, value 2, -value 1, -value 2,
    value 0 + value 1, -value 0 + value 2, -value 1 - value 2]

def neutralD1 (value : IntegralVector 6) : IntegralVector 5 :=
  ![value 0 + value 1 + value 2,
    -value 0 + value 3,
    -value 1 + value 4,
    -value 2 + value 5,
    -value 3 - value 4 - value 5]

def neutralD2 (value : IntegralVector 3) : IntegralVector 6 :=
  ![value 0 + value 1,
    -value 0 + value 2,
    -value 1 - value 2,
    value 0 + value 1,
    -value 0 + value 2,
    -value 1 - value 2]

/-- The degree-one color-forgetting matrix adds each terminal parallel pair
and is the identity on the three edges at the discrete state. -/
def forgetTriangleOne (value : IntegralVector 9) : IntegralVector 6 :=
  ![value 0 + value 1, value 2 + value 3, value 4 + value 5,
    value 6, value 7, value 8]

theorem colored_boundary_square_zero (value : IntegralVector 3) :
    coloredD1 (coloredD2 value) = 0 := by
  funext index
  fin_cases index <;> simp [coloredD1, coloredD2] <;> ring

theorem neutral_boundary_square_zero (value : IntegralVector 3) :
    neutralD1 (neutralD2 value) = 0 := by
  funext index
  fin_cases index <;> simp [neutralD1, neutralD2] <;> ring

theorem forgetTriangleOne_commutes_d1 (value : IntegralVector 9) :
    neutralD1 (forgetTriangleOne value) = coloredD1 value := by
  funext index
  fin_cases index <;>
    simp [neutralD1, forgetTriangleOne, coloredD1] <;> ring

theorem forgetTriangleOne_commutes_d2 (value : IntegralVector 3) :
    forgetTriangleOne (coloredD2 value) = neutralD2 value := by
  funext index
  fin_cases index <;>
    simp [forgetTriangleOne, coloredD2, neutralD2] <;> ring

def triangleTopCombination : IntegralVector 3 := ![1, -1, 1]

def coloredTopBoundary : IntegralVector 9 :=
  ![1, -1, -1, 1, 1, -1, 0, 0, 0]

def coloredH1A : IntegralVector 9 :=
  ![1, -1, 0, 0, 0, 0, 0, 0, 0]

def coloredH1B : IntegralVector 9 :=
  ![0, 0, 1, -1, 0, 0, 0, 0, 0]

def coloredH1C : IntegralVector 9 :=
  ![0, 0, 0, 0, 1, -1, 0, 0, 0]

theorem triangleTopCombination_boundary :
    coloredD2 triangleTopCombination = coloredTopBoundary := by
  decide

theorem coloredTopBoundary_relation :
    coloredTopBoundary = coloredH1A - coloredH1B + coloredH1C := by
  decide

theorem coloredH1A_closed : coloredD1 coloredH1A = 0 := by
  decide

theorem coloredH1B_closed : coloredD1 coloredH1B = 0 := by
  decide

theorem coloredH1C_closed : coloredD1 coloredH1C = 0 := by
  decide

/-- The colored relation is nonzero before forgetting colors. -/
theorem coloredTopBoundary_nonzero : coloredTopBoundary ≠ 0 := by
  decide

/-- The same relation vanishes after the three terminal parallel pairs are
identified by color forgetting. -/
theorem forgottenTopBoundary_zero :
    forgetTriangleOne coloredTopBoundary = 0 := by
  decide

/-! ## Representation factorization, without a target-to-target arrow -/

/-- A source-to-target compiler which factors through a guarded syntax.
There is deliberately no field supplying an endomorphism of the target. -/
structure RepresentationFactorization
    (Source Guarded Target : Type*) where
  direct : Source → Target
  guard : Source → Guarded
  expand : Guarded → Target
  factorizes : ∀ source, direct source = expand (guard source)

namespace RepresentationFactorization

variable {Source Guarded Target : Type*}
    (factorization : RepresentationFactorization Source Guarded Target)

def factorized (source : Source) : Target :=
  factorization.expand (factorization.guard source)

theorem direct_eq_factorized (source : Source) :
    factorization.direct source = factorization.factorized source :=
  factorization.factorizes source

end RepresentationFactorization

/-! ## Ordered quadratic relation over `ZMod 3` -/

/-- Coefficients `(sum, product)` of an ordered root pair. -/
def quadraticCoefficient (roots : F3 × F3) : F3 × F3 :=
  (roots.1 + roots.2, roots.1 * roots.2)

/-- The factor identity is ring-theoretic and does not choose roots. -/
theorem ordered_quadratic_identity {R : Type*} [CommRing R]
    (left right value : R) :
    (value - left) * (value - right) =
      value * value - (left + right) * value + left * right := by
  ring

def quadraticFiberCard (coefficients : F3 × F3) : Nat :=
  ((Finset.univ : Finset (F3 × F3)).filter
    (fun roots => quadraticCoefficient roots = coefficients)).card

theorem ordered_root_pair_count :
    Fintype.card (F3 × F3) = 9 := by
  decide

theorem quadratic_image_count :
    ((Finset.univ : Finset (F3 × F3)).image quadraticCoefficient).card = 6 := by
  decide

theorem quadratic_zero_fiber_count :
    ((Finset.univ : Finset (F3 × F3)).filter
      (fun coefficients => quadraticFiberCard coefficients = 0)).card = 3 := by
  decide

theorem quadratic_singleton_fiber_count :
    ((Finset.univ : Finset (F3 × F3)).filter
      (fun coefficients => quadraticFiberCard coefficients = 1)).card = 3 := by
  decide

theorem quadratic_double_fiber_count :
    ((Finset.univ : Finset (F3 × F3)).filter
      (fun coefficients => quadraticFiberCard coefficients = 2)).card = 3 := by
  decide

theorem zmod3_quadratic_nonsplit :
    ¬ ∃ roots : F3 × F3, quadraticCoefficient roots = (0, 1) := by
  decide

/-- Because `(sum,product)=(0,1)` has no ordered roots, the finite relation
has no global selected-root section. -/
theorem no_global_selected_root :
    ¬ ∃ selection : F3 × F3 → F3 × F3,
      ∀ coefficients, quadraticCoefficient (selection coefficients) = coefficients := by
  rintro ⟨selection, sectionEquation⟩
  apply zmod3_quadratic_nonsplit
  exact ⟨selection (0, 1), sectionEquation (0, 1)⟩

end EnvLean.ColoredFactorizationFibers
