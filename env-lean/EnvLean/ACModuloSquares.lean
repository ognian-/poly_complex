import EnvLean.ACProofPresentation

set_option linter.style.header false

/-! # Work 93: boundaries are not fillers

This module supplies a small typed language for paths and square boundaries in
the Work-92 presentation.  A `Filler boundary` is a separate type.  In
particular, constructing two paths with common endpoints never constructs a
filler.  The two generic Peiffer boundaries below are genuinely schematic in
two arbitrary `S` steps and arbitrary terms, for both binary constructors.

The forward equation relation retains Work 92's exact directed two-cycle, so
the normalization and diconvergence premises required by an unrestricted
coherent-completion theorem remain unavailable.
-/

namespace EnvLean.ACModuloSquares

open ACRewrite
open ACRewrite.Term
open ACCompletion
open ACProofPresentation

universe u

/-- Proof paths retain equation and modulo-rewrite edges separately. -/
inductive ProofPath {σ : Type u} : Term σ → Term σ → Type (u + 1) where
  | refl (term : Term σ) : ProofPath term term
  | equation {source target : Term σ} :
      ETop source target → ProofPath source target
  | rewrite {source target : Term σ} :
      SStep source target → ProofPath source target
  | trans {source middle target : Term σ} :
      ProofPath source middle → ProofPath middle target →
      ProofPath source target

/-- Two checked paths with literally equal source and target form a boundary. -/
structure SquareBoundary {σ : Type u} (source target : Term σ) : Type (u + 1) where
  upper : ProofPath source target
  lower : ProofPath source target

/-- A filler is extra generating data indexed by its exact boundary. -/
structure Filler {σ : Type u} {source target : Term σ}
    (boundary : SquareBoundary source target) : Type (u + 1) where
  identifier : String

/-- Whisker an `S` step into the left child of an addition. -/
def whiskerAddLeft {σ : Type*} {a a' : Term σ}
    (step : SStep a a') (b : Term σ) :
    SStep (.add a b) (.add a' b) :=
  step.whisker (.addLeft .hole b)

/-- Whisker an `S` step into the right child of an addition. -/
def whiskerAddRight {σ : Type*} (a : Term σ) {b b' : Term σ}
    (step : SStep b b') :
    SStep (.add a b) (.add a b') :=
  step.whisker (.addRight a .hole)

/-- Whisker an `S` step into the left child of a multiplication. -/
def whiskerMulLeft {σ : Type*} {a a' : Term σ}
    (step : SStep a a') (b : Term σ) :
    SStep (.mul a b) (.mul a' b) :=
  step.whisker (.mulLeft .hole b)

/-- Whisker an `S` step into the right child of a multiplication. -/
def whiskerMulRight {σ : Type*} (a : Term σ) {b b' : Term σ}
    (step : SStep b b') :
    SStep (.mul a b) (.mul a b') :=
  step.whisker (.mulRight a .hole)

/-- The universal sibling Peiffer boundary.  This is a boundary construction,
not a declaration that a Peiffer filler has been adjoined. -/
def peifferBoundary {σ : Type*} {a a' b b' : Term σ}
    (left : SStep a a') (right : SStep b b') :
    SquareBoundary (.add a b) (.add a' b') where
  upper := .trans
    (.rewrite (whiskerAddLeft left b))
    (.rewrite (whiskerAddRight a' right))
  lower := .trans
    (.rewrite (whiskerAddRight a right))
    (.rewrite (whiskerAddLeft left b'))

/-- The universal multiplicative sibling Peiffer boundary.  As in the
additive case, this constructs the two-route boundary but supplies no filler. -/
def mulPeifferBoundary {σ : Type*} {a a' b b' : Term σ}
    (left : SStep a a') (right : SStep b b') :
    SquareBoundary (.mul a b) (.mul a' b') where
  upper := .trans
    (.rewrite (whiskerMulLeft left b))
    (.rewrite (whiskerMulRight a' right))
  lower := .trans
    (.rewrite (whiskerMulRight a right))
    (.rewrite (whiskerMulLeft left b'))

/-- The three Peiffer families deliberately left outside the exact sibling
cut.  A residual contains requirements only: there is no filler field that
could accidentally promote it to established coherence. -/
inductive PeifferResidualKind where
  | arbitraryOuterContext
  | etopConjugation
  | resourceNaturality
deriving DecidableEq, Repr

structure PeifferResidual where
  kind : PeifferResidualKind
  requiredData : List String
  requiredDataNonempty : requiredData ≠ []

def peifferResiduals : List PeifferResidual :=
  [ { kind := .arbitraryOuterContext
      requiredData :=
        ["typed whiskering of complete two-route boundaries",
         "occurrence completeness over arbitrary finite outer contexts"]
      requiredDataNonempty := by simp },
    { kind := .etopConjugation
      requiredData :=
        ["explicit Etop prefixes and suffixes on all four sides",
         "completeness modulo the nonnormalizing equation action"]
      requiredDataNonempty := by simp },
    { kind := .resourceNaturality
      requiredData :=
        ["typed copy erase and swap paths",
         "naturality cells for contextual rewrite and equation actions"]
      requiredDataNonempty := by simp } ]

@[simp] theorem peifferResiduals_length : peifferResiduals.length = 3 := by
  rfl

/-- Equation paths also have a universal sibling interchange boundary. -/
def equationInterchangeBoundary {σ : Type*} {a a' b b' : Term σ}
    (left : ETop a a') (right : ETop b b') :
    SquareBoundary (.add a b) (.add a' b') where
  upper := .trans
    (.equation (ETop.addCongr left (.refl b)))
    (.equation (ETop.addCongr (.refl a') right))
  lower := .trans
    (.equation (ETop.addCongr (.refl a) right))
    (.equation (ETop.addCongr left (.refl b')))

/-- The selected Work-72 cellular boundary in its exact edge order. -/
def work72PrimitiveBoundary : Fin 3 → Int
  | ⟨0, _⟩ => 1
  | ⟨1, _⟩ => -1
  | ⟨2, _⟩ => -1

/-- Its explicit bounded filler is separately typed. -/
structure CellularFiller (boundary : Fin 3 → Int) where
  identifier : String
  attachedBoundary : Fin 3 → Int
  replay : attachedBoundary = boundary

def work72BoundedFiller : CellularFiller work72PrimitiveBoundary where
  identifier := "Gamma_AZ,comm.bounded"
  attachedBoundary := work72PrimitiveBoundary
  replay := rfl

@[simp] theorem work72_boundary_coordinates :
    (work72PrimitiveBoundary 0, work72PrimitiveBoundary 1,
      work72PrimitiveBoundary 2) = (1, -1, -1) := by
  rfl

/-- Doubling the primitive column is not the same integral attachment. -/
theorem doubled_boundary_ne_primitive :
    (fun index => 2 * work72PrimitiveBoundary index) ≠
      work72PrimitiveBoundary := by
  intro equality
  have atZero := congrFun equality (0 : Fin 3)
  norm_num [work72PrimitiveBoundary] at atZero

/-- The exact failed premise is re-exported where a completion theorem would
consume it.  Symmetric `E^top` compilation cannot inhabit this premise. -/
theorem orientedE_normalization_prerequisite_unavailable
    {σ : Type*} (a b : Term σ) :
    ¬ WellFounded
      (fun (target source : Term σ) => (PAC σ).E source target) := by
  exact orientedE_not_wellFounded a b

#print axioms peifferBoundary
#print axioms mulPeifferBoundary
#print axioms peifferResiduals_length
#print axioms equationInterchangeBoundary
#print axioms doubled_boundary_ne_primitive
#print axioms orientedE_normalization_prerequisite_unavailable

end EnvLean.ACModuloSquares
