import EnvLean.GroupRankFactorization

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Work 130: a bounded representation atlas

This module records the exact common spine earned by Works 124--129.  Its
main coordinate calculation is coefficient-independent: for an arbitrary
additive commutative group, the diagonal three-term chain is contractible and
has explicit one- and two-cell globular coordinates.  Only the displayed
inverse coordinate maps are asserted; no categorical chain equivalence or
decomposition is inferred.

The semantic comparison of the EML and direct-five compilers is deliberately
a cospan through their common seven-operation source.  There is no syntax or
representation arrow between the two targets.  Likewise, the Boolean/F₂
adapter does not create a unital coefficient-ring map or transfer from the F₃
pilot, and none of the algebraic statements below supplies geometric carrier
cells or a `Phi` lift.
-/

namespace EnvLean.DimensionalEquational.RepresentationAtlas

open GroupRankFactorization AlternativeBinaryBases

noncomputable section

/-! ## A coefficient-independent contractible chain -/

section ContractibleChain

variable {A : Type*} [AddCommGroup A]

/-- The diagonal degree-two differential `c ↦ (c,c)`. -/
def atlasD2 (filler : A) : A × A := (filler, filler)

/-- The degree-one differential `(u,v) ↦ -u+v`. -/
def atlasD1 (edge : A × A) : A := -edge.1 + edge.2

/-- Degree-zero part of the explicit contraction. -/
def atlasH0 (object : A) : A × A := (0, object)

/-- Degree-one part of the explicit contraction. -/
def atlasH1 (edge : A × A) : A := edge.1

theorem atlas_boundary_square_zero (filler : A) :
    atlasD1 (atlasD2 filler) = 0 := by
  simp [atlasD1, atlasD2]

theorem atlas_contraction_degree_zero (object : A) :
    atlasD1 (atlasH0 object) = object := by
  simp [atlasD1, atlasH0]

theorem atlas_contraction_degree_one (edge : A × A) :
    atlasD2 (atlasH1 edge) + atlasH0 (atlasD1 edge) = edge := by
  rcases edge with ⟨first, second⟩
  ext <;> simp [atlasD2, atlasD1, atlasH0, atlasH1]

omit [AddCommGroup A] in
theorem atlas_contraction_degree_two (filler : A) :
    atlasH1 (atlasD2 filler) = filler := by
  rfl

/-! ### Exact one-cell coordinates -/

/-- Based chain coordinates `(a,u,v)` for a one-cell. -/
@[ext]
structure ChainOneCoordinates (A : Type*) where
  anchor : A
  first : A
  second : A

/-- Globular coordinates `(a,b,p)` for the same one-cell. -/
@[ext]
structure GlobularOneCoordinates (A : Type*) where
  source : A
  target : A
  parameter : A

/-- The boundary formula sends `(a,u,v)` to `(a,a-u+v,u)`. -/
def chainOneToGlobular (cell : ChainOneCoordinates A) :
    GlobularOneCoordinates A where
  source := cell.anchor
  target := cell.anchor - cell.first + cell.second
  parameter := cell.first

/-- The exact inverse sends `(a,b,p)` to `(a,p,b-a+p)`. -/
def globularOneToChain (cell : GlobularOneCoordinates A) :
    ChainOneCoordinates A where
  anchor := cell.source
  first := cell.parameter
  second := cell.target - cell.source + cell.parameter

theorem globularOneToChain_chainOneToGlobular
    (cell : ChainOneCoordinates A) :
    globularOneToChain (chainOneToGlobular cell) = cell := by
  rcases cell with ⟨anchor, first, second⟩
  ext <;> simp [globularOneToChain, chainOneToGlobular]
  abel

theorem chainOneToGlobular_globularOneToChain
    (cell : GlobularOneCoordinates A) :
    chainOneToGlobular (globularOneToChain cell) = cell := by
  rcases cell with ⟨source, target, parameter⟩
  ext <;> simp [globularOneToChain, chainOneToGlobular]

/-- The one-cell change of coordinates is an exact equivalence. -/
def chainOneGlobularEquiv :
    ChainOneCoordinates A ≃ GlobularOneCoordinates A where
  toFun := chainOneToGlobular
  invFun := globularOneToChain
  left_inv := globularOneToChain_chainOneToGlobular
  right_inv := chainOneToGlobular_globularOneToChain

/-- Source in the based-chain presentation. -/
def chainOneSource (cell : ChainOneCoordinates A) : A := cell.anchor

/-- Target is obtained by adding the chain boundary to the anchor. -/
def chainOneTarget (cell : ChainOneCoordinates A) : A :=
  cell.anchor + atlasD1 (cell.first, cell.second)

theorem chainOne_source_becomes_globular_projection
    (cell : ChainOneCoordinates A) :
    (chainOneToGlobular cell).source = chainOneSource cell := rfl

theorem chainOne_target_becomes_globular_projection
    (cell : ChainOneCoordinates A) :
    (chainOneToGlobular cell).target = chainOneTarget cell := by
  simp [chainOneToGlobular, chainOneTarget, atlasD1]
  abel

/-! ### Exact two-cell coordinates -/

/-- Based chain coordinates `(a,u,v,c)` for a two-cell. -/
@[ext]
structure ChainTwoCoordinates (A : Type*) where
  anchor : A
  first : A
  second : A
  filler : A

/-- Globular coordinates `(a,b,p,q)` for the same two-cell. -/
@[ext]
structure GlobularTwoCoordinates (A : Type*) where
  source : A
  target : A
  lower : A
  upper : A

/-- The boundary formula sends `(a,u,v,c)` to
`(a,a-u+v,u,u+c)`. -/
def chainTwoToGlobular (cell : ChainTwoCoordinates A) :
    GlobularTwoCoordinates A where
  source := cell.anchor
  target := cell.anchor - cell.first + cell.second
  lower := cell.first
  upper := cell.first + cell.filler

/-- The exact inverse sends `(a,b,p,q)` to
`(a,p,b-a+p,q-p)`. -/
def globularTwoToChain (cell : GlobularTwoCoordinates A) :
    ChainTwoCoordinates A where
  anchor := cell.source
  first := cell.lower
  second := cell.target - cell.source + cell.lower
  filler := cell.upper - cell.lower

theorem globularTwoToChain_chainTwoToGlobular
    (cell : ChainTwoCoordinates A) :
    globularTwoToChain (chainTwoToGlobular cell) = cell := by
  rcases cell with ⟨anchor, first, second, filler⟩
  ext <;> simp [globularTwoToChain, chainTwoToGlobular]
  abel

theorem chainTwoToGlobular_globularTwoToChain
    (cell : GlobularTwoCoordinates A) :
    chainTwoToGlobular (globularTwoToChain cell) = cell := by
  rcases cell with ⟨source, target, lower, upper⟩
  ext <;> simp [globularTwoToChain, chainTwoToGlobular]

/-- The two-cell change of coordinates is an exact equivalence. -/
def chainTwoGlobularEquiv :
    ChainTwoCoordinates A ≃ GlobularTwoCoordinates A where
  toFun := chainTwoToGlobular
  invFun := globularTwoToChain
  left_inv := globularTwoToChain_chainTwoToGlobular
  right_inv := chainTwoToGlobular_globularTwoToChain

/-- The source one-cell of a chain-coordinate two-cell. -/
def chainTwoSource (cell : ChainTwoCoordinates A) : ChainOneCoordinates A where
  anchor := cell.anchor
  first := cell.first
  second := cell.second

/-- Its target one-cell is translated by the diagonal differential. -/
def chainTwoTarget (cell : ChainTwoCoordinates A) : ChainOneCoordinates A where
  anchor := cell.anchor
  first := cell.first + cell.filler
  second := cell.second + cell.filler

/-- Lower globular projection `(a,b,p,q) ↦ (a,b,p)`. -/
def globularTwoLower (cell : GlobularTwoCoordinates A) :
    GlobularOneCoordinates A where
  source := cell.source
  target := cell.target
  parameter := cell.lower

/-- Upper globular projection `(a,b,p,q) ↦ (a,b,q)`. -/
def globularTwoUpper (cell : GlobularTwoCoordinates A) :
    GlobularOneCoordinates A where
  source := cell.source
  target := cell.target
  parameter := cell.upper

theorem chainTwo_source_becomes_globular_projection
    (cell : ChainTwoCoordinates A) :
    chainOneToGlobular (chainTwoSource cell) =
      globularTwoLower (chainTwoToGlobular cell) := by
  rfl

theorem chainTwo_target_becomes_globular_projection
    (cell : ChainTwoCoordinates A) :
    chainOneToGlobular (chainTwoTarget cell) =
      globularTwoUpper (chainTwoToGlobular cell) := by
  rcases cell with ⟨anchor, first, second, filler⟩
  ext <;> simp [chainOneToGlobular, chainTwoTarget, globularTwoUpper,
    chainTwoToGlobular]
  abel

end ContractibleChain

/-! ## The exact Boolean/F₂ adapter -/

/-- The two-element presentations are exactly equivalent as sets. -/
def boolF2Equiv : Bool ≃ ZMod 2 :=
  finTwoEquiv.symm.trans (ZMod.finEquiv 2).toEquiv

/-- Boolean false/true represented by zero/one in `F₂`. -/
def boolToF2 : Bool → ZMod 2 := boolF2Equiv

/-- The inverse Boolean representative of an `F₂` element. -/
def f2ToBool : ZMod 2 → Bool := boolF2Equiv.symm

theorem f2ToBool_boolToF2 (value : Bool) :
    f2ToBool (boolToF2 value) = value :=
  boolF2Equiv.symm_apply_apply value

theorem boolToF2_f2ToBool (value : ZMod 2) :
    boolToF2 (f2ToBool value) = value :=
  boolF2Equiv.apply_symm_apply value

@[simp] theorem boolToF2_false : boolToF2 false = 0 := rfl

@[simp] theorem boolToF2_true : boolToF2 true = 1 := rfl

/-- Boolean XOR is exactly addition under the displayed `F₂` adapter. -/
theorem boolToF2_xor_add (left right : Bool) :
    boolToF2 (Bool.xor left right) = boolToF2 left + boolToF2 right := by
  cases left <;> cases right <;> rfl

/-- Consequently, the Work-128 sign XOR lands in the same `F₂` operation
used by the Work-124 characteristic-two fixture. -/
theorem sign_multiplication_f2_add (left right : SignReal) :
    boolToF2 (signBit (signMultiplication left right)) =
      boolToF2 (signBit left) + boolToF2 (signBit right) := by
  rw [signBit_multiplication_xor, boolToF2_xor_add]

/-- There is no unital coefficient-ring map from the Work-129 `F₃` pilot to
`F₂`; the adapter above is not a cross-field transfer. -/
theorem no_f3_to_f2_ring_hom : IsEmpty (F3 →+* ZMod 2) := by
  constructor
  intro hom
  have source : (1 : F3) + 1 + 1 = 0 := by decide
  have contradiction : (1 : ZMod 2) + 1 + 1 = 0 := by
    simpa only [map_add, map_one, map_zero] using congrArg hom source
  exact (by decide : (1 : ZMod 2) + 1 + 1 ≠ 0) contradiction

/-! ## The additive heap and the generic collection kernel -/

section AdditiveHeap

variable {A B : Type*} [AddCommGroup A] [AddCommGroup B]

/-- The additive heap operation `H(C,P,Q)=C-P+Q`. -/
def additiveHeap (center previous next : A) : A :=
  center - previous + next

theorem additiveHeap_malcev_left (center previous : A) :
    additiveHeap center previous previous = center := by
  simp [additiveHeap]

theorem additiveHeap_malcev_right (previous next : A) :
    additiveHeap previous previous next = next := by
  simp [additiveHeap]

theorem additiveHeap_para_associative
    (a b c d e : A) :
    additiveHeap (additiveHeap a b c) d e =
      additiveHeap a b (additiveHeap c d e) := by
  simp [additiveHeap]
  abel

/-- Every additive collection map preserves the heap operation. -/
theorem additiveHeap_collect (collect : A →+ B)
    (center previous next : A) :
    collect (additiveHeap center previous next) =
      additiveHeap (collect center) (collect previous) (collect next) := by
  simp [additiveHeap]

/-- Replacing `previous` by `next` preserves the collected value of the
center exactly when the signed difference lies in the collection kernel.
This theorem is generic additive algebra; only a separately certified
endpoint adapter may identify such a value with `Phi`, and no geometric move
realizing the kernel element is constructed here. -/
theorem additiveHeap_collect_preserved_iff_difference_mem_kernel
    (collect : A →+ B) (center previous next : A) :
    collect (additiveHeap center previous next) = collect center ↔
      next - previous ∈ collect.ker := by
  rw [AddMonoidHom.mem_ker]
  constructor
  · intro equality
    have expanded : collect center - collect previous + collect next =
        collect center := by
      simpa [additiveHeap] using equality
    calc
      collect (next - previous) = collect next - collect previous := by simp
      _ = (collect center - collect previous + collect next) -
          collect center := by abel
      _ = collect center - collect center := by rw [expanded]
      _ = 0 := sub_self _
  · intro kernel
    have difference : collect next - collect previous = 0 := by
      simpa using kernel
    calc
      collect (additiveHeap center previous next) =
          collect center - collect previous + collect next := by
        simp [additiveHeap]
      _ = collect center + (collect next - collect previous) := by abel
      _ = collect center := by rw [difference, add_zero]

/-- The based-chain target is exactly the additive heap update.  This is the
common algebraic seam between the globular coordinates and the face-word
group-completion calculation; it asserts no carrier realization. -/
theorem chainOneTarget_eq_additiveHeap (cell : ChainOneCoordinates A) :
    chainOneTarget cell =
      additiveHeap cell.anchor cell.first cell.second := by
  simp [chainOneTarget, atlasD1, additiveHeap]
  abel

/-- Therefore an additive collection map gives equal collected endpoints
exactly when the one-cell displacement lies in its kernel. -/
theorem chainOneTarget_collect_iff_difference_mem_kernel
    (collect : A →+ B) (cell : ChainOneCoordinates A) :
    collect (chainOneTarget cell) = collect cell.anchor ↔
      cell.second - cell.first ∈ collect.ker := by
  rw [chainOneTarget_eq_additiveHeap]
  exact additiveHeap_collect_preserved_iff_difference_mem_kernel
    collect cell.anchor cell.first cell.second

end AdditiveHeap

/-! ## A strong semantic cospan, not a target-to-target arrow -/

/-- Exact source-mediated semantic evidence for the two Work-127/128
compilers.  The structure intentionally contains no map between target
syntaxes. -/
structure StrongSemanticCospan {n : ℕ} (valuation : Fin n → ℝ)
    (term : SafeEMLCompiler.ElementaryTerm n) : Prop where
  emlDomain :
    SafeEMLCompiler.EMLTerm.Dom valuation
        (SafeEMLCompiler.compileExpanded term) ↔
      SafeEMLCompiler.ElementaryTerm.Dom valuation term
  direct5Domain :
    Direct5Term.Dom valuation (compileDirect5 term) ↔
      SafeEMLCompiler.ElementaryTerm.Dom valuation term
  emlEvaluator : SafeEMLCompiler.ElementaryTerm.Dom valuation term →
    SafeEMLCompiler.EMLTerm.eval valuation
        (SafeEMLCompiler.compileExpanded term) =
      SafeEMLCompiler.ElementaryTerm.eval valuation term
  direct5Evaluator : SafeEMLCompiler.ElementaryTerm.Dom valuation term →
    Direct5Term.eval valuation (compileDirect5 term) =
      SafeEMLCompiler.ElementaryTerm.eval valuation term

/-- Every source term and valuation supplies the exact cospan. -/
theorem compilerStrongSemanticCospan {n : ℕ} (valuation : Fin n → ℝ)
    (term : SafeEMLCompiler.ElementaryTerm n) :
    StrongSemanticCospan valuation term where
  emlDomain := SafeEMLCompiler.compiler_domain_square valuation term
  direct5Domain := direct5_compiler_domain_square valuation term
  emlEvaluator := SafeEMLCompiler.compiler_evaluator_square valuation term
  direct5Evaluator := direct5_compiler_evaluator_square valuation term

/-- The two compiled targets have the same maximal real domain, derived
through the common source domain. -/
theorem compiler_targets_maximal_domains_iff {n : ℕ}
    (valuation : Fin n → ℝ) (term : SafeEMLCompiler.ElementaryTerm n) :
    SafeEMLCompiler.EMLTerm.Dom valuation
        (SafeEMLCompiler.compileExpanded term) ↔
      Direct5Term.Dom valuation (compileDirect5 term) := by
  exact (SafeEMLCompiler.compiler_domain_square valuation term).trans
    (direct5_compiler_domain_square valuation term).symm

/-- On that domain, both targets evaluate equally, again through the source
evaluator rather than a translation between target terms. -/
theorem compiler_targets_evaluators_agree {n : ℕ}
    (valuation : Fin n → ℝ) (term : SafeEMLCompiler.ElementaryTerm n)
    (defined : SafeEMLCompiler.ElementaryTerm.Dom valuation term) :
    SafeEMLCompiler.EMLTerm.eval valuation
        (SafeEMLCompiler.compileExpanded term) =
      Direct5Term.eval valuation (compileDirect5 term) := by
  calc
    SafeEMLCompiler.EMLTerm.eval valuation
        (SafeEMLCompiler.compileExpanded term) =
        SafeEMLCompiler.ElementaryTerm.eval valuation term :=
      SafeEMLCompiler.compiler_evaluator_square valuation term defined
    _ = Direct5Term.eval valuation (compileDirect5 term) :=
      (direct5_compiler_evaluator_square valuation term defined).symm

/-- No EML-to-direct-five syntax arrow is part of this atlas. -/
def emlToDirect5SyntaxArrowEvidence (n : ℕ) :
    Option (SafeEMLCompiler.EMLTerm n → Direct5Term n) := none

/-- In particular, the semantic cospan is not promoted to a representation
arrow between the two target languages. -/
def emlToDirect5RepresentationArrowEvidence : Option Unit := none

theorem emlToDirect5SyntaxArrowEvidence_is_absent (n : ℕ) :
    emlToDirect5SyntaxArrowEvidence n = none := rfl

theorem emlToDirect5RepresentationArrowEvidence_is_absent :
    emlToDirect5RepresentationArrowEvidence = none := rfl

/-! ## Pointed right division and its signature boundary -/

/-- The literal operation symbols: one nullary point and one binary right
division. -/
inductive PointedDivisionSymbol where
  | unit
  | rightDivision
deriving DecidableEq, Repr

def pointedDivisionArity : PointedDivisionSymbol → ℕ
  | .unit => 0
  | .rightDivision => 2

theorem pointedDivision_arities_are_zero_and_two :
    pointedDivisionArity .unit = 0 ∧
      pointedDivisionArity .rightDivision = 2 := by
  decide

/-- Raw pointed-right-division data.  This signature stores no associativity,
unit, or inverse laws by itself. -/
structure PointedRightDivisionData (G : Type*) where
  point : G
  rightDivision : G → G → G

namespace PointedRightDivisionData

variable {G : Type*}

/-- Candidate inverse reconstructed using only the point and division. -/
def reconstructedInverse (data : PointedRightDivisionData G) (x : G) : G :=
  data.rightDivision data.point x

/-- Candidate product reconstructed using two division nodes and the point. -/
def reconstructedProduct (data : PointedRightDivisionData G) (x y : G) : G :=
  data.rightDivision x (data.rightDivision data.point y)

/-- The canonical pointed-division reduct of a group. -/
def ofGroup [Group G] : PointedRightDivisionData G where
  point := 1
  rightDivision := groupDivision

variable [Group G]

theorem ofGroup_reconstructedInverse (x : G) :
    (ofGroup : PointedRightDivisionData G).reconstructedInverse x = x⁻¹ := by
  exact groupInverseFromDivision_eq x

theorem ofGroup_reconstructedProduct (x y : G) :
    (ofGroup : PointedRightDivisionData G).reconstructedProduct x y = x * y := by
  exact groupProductFromDivision_eq x y

/-- Reconstructing product and inverse and then forming right division returns
the original canonical division operation. -/
theorem ofGroup_rightDivision_roundtrip (x y : G) :
    (ofGroup : PointedRightDivisionData G).reconstructedProduct x
        ((ofGroup : PointedRightDivisionData G).reconstructedInverse y) =
      (ofGroup : PointedRightDivisionData G).rightDivision x y := by
  change groupProductFromDivision x (groupInverseFromDivision y) =
    groupDivision x y
  rw [groupProductFromDivision_eq, groupInverseFromDivision_eq]
  rfl

end PointedRightDivisionData

/-! ## Literal grading separation and absent geometric evidence -/

/-- The atlas comparison itself is one representation-level coordinate
arrow. -/
def atlasRepresentationRank : LiteralRank where
  kind := .representation
  degree := 1

/-- The three chain degrees retain the chain-linearization constructor. -/
def atlasChainRanks : Fin 3 → LiteralRank
  | ⟨degree, _⟩ => ⟨.chainLinearization, degree⟩

/-- A simplicial or cell index may be a plain grading without being any
literal rank at all. -/
structure PlainGrading where
  degree : ℕ
deriving DecidableEq, Repr

def atlasPlainGradings : Fin 3 → PlainGrading
  | ⟨degree, _⟩ => ⟨degree⟩

theorem atlas_rank_kinds_are_literal_and_separate :
    atlasRepresentationRank.kind = .representation ∧
      (atlasChainRanks 0).kind = .chainLinearization ∧
      atlasRepresentationRank.kind ≠ (atlasChainRanks 0).kind := by
  decide

/-- No coefficient transfer turns the generic chain theorem into an
identification of the Work-124 `F₂` and Work-129 `F₃` fixtures. -/
def coefficientTransferEvidence : Option Unit := none

/-- No conversion of chain degree or plain grading into representation rank
is asserted. -/
def rankTransferEvidence : Option Unit := none

/-- No geometric carrier is constructed by this representation atlas. -/
def geometricCarrierEvidence : Option Unit := none

/-- No geometric morphism realizes any of the algebraic coordinate arrows. -/
def geometricMorphismEvidence : Option Unit := none

/-- No lift of semantic `Phi` to the representation coordinates is present. -/
def phiLiftingEvidence : Option Unit := none

theorem coefficientTransferEvidence_is_absent :
    coefficientTransferEvidence = none := rfl

theorem rankTransferEvidence_is_absent : rankTransferEvidence = none := rfl

theorem geometricCarrierEvidence_is_absent :
    geometricCarrierEvidence = none := rfl

theorem geometricMorphismEvidence_is_absent :
    geometricMorphismEvidence = none := rfl

theorem phiLiftingEvidence_is_absent : phiLiftingEvidence = none := rfl

/-! ## Focused release-surface axiom audit -/

#print axioms atlas_boundary_square_zero
#print axioms atlas_contraction_degree_one
#print axioms globularOneToChain_chainOneToGlobular
#print axioms chainOneToGlobular_globularOneToChain
#print axioms chainOne_target_becomes_globular_projection
#print axioms globularTwoToChain_chainTwoToGlobular
#print axioms chainTwoToGlobular_globularTwoToChain
#print axioms chainTwo_source_becomes_globular_projection
#print axioms chainTwo_target_becomes_globular_projection
#print axioms boolToF2_f2ToBool
#print axioms boolToF2_xor_add
#print axioms sign_multiplication_f2_add
#print axioms no_f3_to_f2_ring_hom
#print axioms additiveHeap_para_associative
#print axioms additiveHeap_collect
#print axioms additiveHeap_collect_preserved_iff_difference_mem_kernel
#print axioms chainOneTarget_eq_additiveHeap
#print axioms chainOneTarget_collect_iff_difference_mem_kernel
#print axioms compilerStrongSemanticCospan
#print axioms compiler_targets_maximal_domains_iff
#print axioms compiler_targets_evaluators_agree
#print axioms emlToDirect5SyntaxArrowEvidence_is_absent
#print axioms pointedDivision_arities_are_zero_and_two
#print axioms PointedRightDivisionData.ofGroup_reconstructedInverse
#print axioms PointedRightDivisionData.ofGroup_reconstructedProduct
#print axioms PointedRightDivisionData.ofGroup_rightDivision_roundtrip
#print axioms atlas_rank_kinds_are_literal_and_separate
#print axioms coefficientTransferEvidence_is_absent
#print axioms rankTransferEvidence_is_absent
#print axioms geometricCarrierEvidence_is_absent
#print axioms geometricMorphismEvidence_is_absent
#print axioms phiLiftingEvidence_is_absent

end

end EnvLean.DimensionalEquational.RepresentationAtlas
