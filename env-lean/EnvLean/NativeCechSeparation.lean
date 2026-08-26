import EnvLean.TypedTwoQuotient
import Mathlib.CategoryTheory.Groupoid.Discrete
import Mathlib.CategoryTheory.InducedCategory

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Native quotients and formal Čech completion remain separate

This file records three generic facts used by the Work-139 comparison.

* A semantic functor from a path groupoid to a discrete category determines
  the kernel-pair groupoid of its object map.  The functor to that thin
  groupoid respects every *supplied* typed two-cell and therefore descends
  through Work 120's declared-cell quotient.
* On one fixed semantic fibre, finitely supported chains of ordered Čech
  simplices admit the explicit prepend-a-root contraction.  Consequently a
  closed chain has a formal filler in the Čech completion.
* Equality after passage to the thin semantic groupoid does not construct a
  primitive native two-cell.  The empty typed presentation is the formal
  countermodel, even though every pair of parallel arrows has equal semantic
  image.

The first construction is categorical and one-truncated.  The second is an
augmented sparse chain model.  No theorem identifies either object with a
native cellular complex, and no completeness of a declared presentation is
assumed unless `GeneratedParallelComplete` is supplied explicitly.
-/

namespace EnvLean.NativeCechSeparation

open CategoryTheory
open EnvLean.TypedTwoQuotient

universe u v w x

/-! ## The semantic kernel-pair groupoid and quotient descent -/

/--
The groupoid of the kernel pair of the object map of `semantic`.

Its objects are the objects of `C`.  A morphism from `X` to `Y` is a morphism
in the discrete category from `semantic.obj X` to `semantic.obj Y`, so it is
inhabited exactly when the two semantic objects are equal and is then unique.
The nerve of this groupoid is the Čech nerve of the object map.
-/
abbrev SemanticKernel
    {C : Type u} [Groupoid.{v} C] {Semantics : Type x}
    (semantic : C ⥤ Discrete Semantics) :=
  InducedCategory (Discrete Semantics) semantic.obj

/-- The canonical functor from semantic paths to their kernel-pair arrows. -/
def semanticKernelFunctor
    {C : Type u} [Groupoid.{v} C] {Semantics : Type x}
    (semantic : C ⥤ Discrete Semantics) :
    C ⥤ SemanticKernel semantic where
  obj object := object
  map arrow := InducedCategory.homMk (semantic.map arrow)
  map_id object := by
    apply InducedCategory.hom_ext
    simp
  map_comp left right := by
    apply InducedCategory.hom_ext
    simp

/-- The semantic kernel-pair groupoid is thin. -/
instance semanticKernel_isThin
    {C : Type u} [Groupoid.{v} C] {Semantics : Type x}
    (semantic : C ⥤ Discrete Semantics) :
    Quiver.IsThin (SemanticKernel semantic) :=
  fun _ _ =>
    ⟨fun left right =>
      InducedCategory.hom_ext (Subsingleton.elim left.hom right.hom)⟩

/--
Every supplied native cell has equal image in the thin semantic kernel.
Thinness proves soundness of the image; it does not supply the native cell.
-/
theorem semanticKernelRespectsCells
    {C : Type u} [Groupoid.{v} C]
    (presentation : TypedTwoPresentation.{u, v, w} C)
    {Semantics : Type x} (semantic : C ⥤ Discrete Semantics) :
    RespectsCells presentation (semanticKernelFunctor semantic) :=
  RespectsCells.of_map_parallel presentation (semanticKernelFunctor semantic)
    (fun _ _ => Subsingleton.elim _ _)

/--
The exact Work-120 descent from the declared path quotient to the semantic
kernel-pair groupoid.
-/
def pathQuotientToSemanticKernel
    {C : Type u} [Groupoid.{v} C]
    (presentation : TypedTwoPresentation.{u, v, w} C)
    {Semantics : Type x} (semantic : C ⥤ Discrete Semantics) :
    TwoQuotient presentation ⥤ SemanticKernel semantic :=
  descend presentation (semanticKernelFunctor semantic)
    (semanticKernelRespectsCells presentation semantic)

/-- The quotient-to-kernel comparison factors the original semantic path map. -/
theorem pathQuotientToSemanticKernel_spec
    {C : Type u} [Groupoid.{v} C]
    (presentation : TypedTwoPresentation.{u, v, w} C)
    {Semantics : Type x} (semantic : C ⥤ Discrete Semantics) :
    twoQuotientFunctor presentation ⋙
        pathQuotientToSemanticKernel presentation semantic =
      semanticKernelFunctor semantic :=
  descend_spec presentation (semanticKernelFunctor semantic)
    (semanticKernelRespectsCells presentation semantic)

/--
The separately named completeness hypothesis saying that the supplied cells,
after equivalence and contextual closure, identify every pair of parallel
source arrows.  Work 120 does not provide this hypothesis automatically.
-/
def GeneratedParallelComplete
    {C : Type u} [Groupoid.{v} C]
    (presentation : TypedTwoPresentation.{u, v, w} C) : Prop :=
  ∀ {X Y : C} (left right : X ⟶ Y),
    Relation.EqvGen
      (@HomRel.CompClosure C _ presentation.homRel X Y) left right

/-- Under explicit generated completeness, all parallel arrows have equal quotient images. -/
theorem quotient_maps_equal_of_generatedParallelComplete
    {C : Type u} [Groupoid.{v} C]
    (presentation : TypedTwoPresentation.{u, v, w} C)
    (complete : GeneratedParallelComplete presentation)
    {X Y : C} (left right : X ⟶ Y) :
    (twoQuotientFunctor presentation).map left =
      (twoQuotientFunctor presentation).map right :=
  (quotient_map_eq_iff_generated presentation left right).2
    (complete left right)

/-! ## A sparse augmented Čech complex and its root contraction -/

section SparseCech

variable {Vertex : Type u} [DecidableEq Vertex]

/-- An augmented ordered Čech simplex is a finite list of fibre points. -/
abbrev CechSimplex (Vertex : Type u) := List Vertex

/--
Sparse integral Čech chains.  `Finsupp` ensures that every chain has finite
support even when the semantic fibre itself is infinite.

This is the augmented unnormalised ordered-tuple model: the empty list is the
augmentation generator and a list of length `n+1` is an `n`-simplex.
-/
abbrev SparseCechChain (Vertex : Type u) [DecidableEq Vertex] :=
  CechSimplex Vertex →₀ ℤ

/-- Prepend the selected fibre root to every simplex in a sparse chain. -/
noncomputable def prependRoot (root : Vertex) :
    SparseCechChain Vertex →ₗ[ℤ] SparseCechChain Vertex :=
  Finsupp.lift (SparseCechChain Vertex) ℤ (CechSimplex Vertex)
    (fun simplex => Finsupp.single (root :: simplex) 1)

theorem prependRoot_single (root : Vertex) (simplex : CechSimplex Vertex)
    (coefficient : ℤ) :
    prependRoot root
        (Finsupp.single simplex coefficient : SparseCechChain Vertex) =
      Finsupp.single (root :: simplex) coefficient := by
  have scaling :
      (Finsupp.single simplex coefficient : SparseCechChain Vertex) =
        coefficient • Finsupp.single simplex (1 : ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [scaling, map_smul]
  show coefficient •
      (Finsupp.lift (SparseCechChain Vertex) ℤ (CechSimplex Vertex) _)
        (Finsupp.single simplex 1) = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp
  · simp

/-- The augmented alternating boundary, written in cone-recursive form. -/
noncomputable def cechSimplexBoundary :
    CechSimplex Vertex → SparseCechChain Vertex
  | [] => 0
  | vertex :: rest =>
      Finsupp.single rest 1 - prependRoot vertex (cechSimplexBoundary rest)

/-- Linear extension of the augmented Čech boundary. -/
noncomputable def cechBoundary :
    SparseCechChain Vertex →ₗ[ℤ] SparseCechChain Vertex :=
  Finsupp.lift (SparseCechChain Vertex) ℤ (CechSimplex Vertex)
    cechSimplexBoundary

theorem cechBoundary_single (simplex : CechSimplex Vertex)
    (coefficient : ℤ) :
    cechBoundary
        (Finsupp.single simplex coefficient : SparseCechChain Vertex) =
      coefficient • cechSimplexBoundary simplex := by
  have scaling :
      (Finsupp.single simplex coefficient : SparseCechChain Vertex) =
        coefficient • Finsupp.single simplex (1 : ℤ) := by
    rw [Finsupp.smul_single, smul_eq_mul, mul_one]
  rw [scaling, map_smul]
  show coefficient •
      (Finsupp.lift (SparseCechChain Vertex) ℤ (CechSimplex Vertex) _)
        (Finsupp.single simplex 1) = _
  rw [Finsupp.lift_apply, Finsupp.sum_single_index]
  · simp
  · simp

theorem cechBoundary_single_one (simplex : CechSimplex Vertex) :
    cechBoundary
        (Finsupp.single simplex (1 : ℤ) : SparseCechChain Vertex) =
      cechSimplexBoundary simplex := by
  simpa using cechBoundary_single simplex (1 : ℤ)

/-- The cone identity on one sparse basis simplex. -/
theorem cechBoundary_prependRoot_single (root : Vertex)
    (simplex : CechSimplex Vertex) (coefficient : ℤ) :
    cechBoundary
        (prependRoot root
          (Finsupp.single simplex coefficient : SparseCechChain Vertex)) =
      Finsupp.single simplex coefficient -
        prependRoot root
          (cechBoundary
            (Finsupp.single simplex coefficient : SparseCechChain Vertex)) := by
  rw [prependRoot_single, cechBoundary_single, cechBoundary_single,
    cechSimplexBoundary, smul_sub, Finsupp.smul_single, smul_eq_mul,
    mul_one, (prependRoot root).map_smul]

/-- The prepend-root cone identity on every sparse Čech chain. -/
theorem cechBoundary_prependRoot (root : Vertex)
    (chain : SparseCechChain Vertex) :
    cechBoundary (prependRoot root chain) =
      chain - prependRoot root (cechBoundary chain) := by
  induction chain using Finsupp.induction with
  | zero => rw [map_zero, map_zero, map_zero, sub_zero]
  | single_add simplex coefficient chain' _ _ inductionHypothesis =>
      have prepend_add :
          prependRoot root
              (Finsupp.single simplex coefficient + chain') =
            prependRoot root (Finsupp.single simplex coefficient) +
              prependRoot root chain' :=
        (prependRoot root).map_add _ _
      have boundary_prepend_add :
          cechBoundary
              (prependRoot root (Finsupp.single simplex coefficient) +
                prependRoot root chain') =
            cechBoundary
                (prependRoot root (Finsupp.single simplex coefficient)) +
              cechBoundary (prependRoot root chain') :=
        cechBoundary.map_add _ _
      have boundary_add :
          cechBoundary (Finsupp.single simplex coefficient + chain') =
            cechBoundary (Finsupp.single simplex coefficient) +
              cechBoundary chain' :=
        cechBoundary.map_add _ _
      have prepend_boundary_add :
          prependRoot root
              (cechBoundary (Finsupp.single simplex coefficient) +
                cechBoundary chain') =
            prependRoot root
                (cechBoundary (Finsupp.single simplex coefficient)) +
              prependRoot root (cechBoundary chain') :=
        (prependRoot root).map_add _ _
      rw [prepend_add, boundary_prepend_add, boundary_add,
        prepend_boundary_add, cechBoundary_prependRoot_single,
        inductionHypothesis]
      abel

/-- The boundary of the boundary of one ordered Čech simplex is zero. -/
theorem cechSimplexBoundary_squared (simplex : CechSimplex Vertex) :
    cechBoundary (cechSimplexBoundary simplex) = 0 := by
  induction simplex with
  | nil => rw [cechSimplexBoundary, map_zero]
  | cons vertex rest inductionHypothesis =>
      rw [cechSimplexBoundary, cechBoundary.map_sub,
        cechBoundary_single_one, cechBoundary_prependRoot,
        inductionHypothesis, map_zero, sub_zero, sub_self]

/-- The augmented Čech boundary squares to zero. -/
theorem cechBoundary_squared (chain : SparseCechChain Vertex) :
    cechBoundary (cechBoundary chain) = 0 := by
  induction chain using Finsupp.induction with
  | zero => rw [map_zero, map_zero]
  | single_add simplex coefficient chain' _ _ inductionHypothesis =>
      rw [cechBoundary.map_add, cechBoundary_single,
        cechBoundary.map_add, map_smul, cechSimplexBoundary_squared,
        smul_zero, zero_add, inductionHypothesis]

/--
Every closed sparse chain has the explicit formal Čech filler obtained by
prepending the chosen root.  The filler is formal completion data; this
theorem says nothing about the inventory of native higher cells.
-/
theorem cech_cycle_has_formal_filler (root : Vertex)
    (cycle : SparseCechChain Vertex)
    (closed : cechBoundary cycle = 0) :
    cechBoundary (prependRoot root cycle) = cycle := by
  rw [cechBoundary_prependRoot, closed, map_zero, sub_zero]

end SparseCech

/-! ## Formal semantic equality does not reflect native cells -/

/-- A primitive native cell with the two requested boundaries, kept Type-valued. -/
structure NativeCellBetween
    {C : Type u} [Groupoid.{v} C]
    (presentation : TypedTwoPresentation.{u, v, w} C)
    {X Y : C} (left right : X ⟶ Y) where
  cell : presentation.Cell X Y
  left_eq : presentation.leftBoundary cell = left
  right_eq : presentation.rightBoundary cell = right

/-- A formal two-horn is only equality of the two images in a target category. -/
abbrev FormalTwoHorn
    {C : Type u} [Category.{v} C]
    {D : Type x} [Category D] (functor : C ⥤ D)
    {X Y : C} (left right : X ⟶ Y) : Prop :=
  functor.map left = functor.map right

/-- Every supplied native cell gives a formal equality under a cell-respecting functor. -/
theorem NativeCellBetween.toFormalTwoHorn
    {C : Type u} [Groupoid.{v} C]
    {presentation : TypedTwoPresentation.{u, v, w} C}
    {D : Type x} [Category D] {functor : C ⥤ D}
    (respects : RespectsCells presentation functor)
    {X Y : C} {left right : X ⟶ Y}
    (native : NativeCellBetween presentation left right) :
    FormalTwoHorn functor left right := by
  calc
    functor.map left =
        functor.map (presentation.leftBoundary native.cell) :=
      congrArg functor.map native.left_eq.symm
    _ = functor.map (presentation.rightBoundary native.cell) :=
      respects.map_cell native.cell
    _ = functor.map right :=
      congrArg functor.map native.right_eq

/--
Sharp non-reflection countermodel.  In the empty native presentation the
semantic kernel still makes every pair of parallel images equal, but there is
no primitive native cell between the arrows.  Hence no generic operation can
turn a formal Čech horn back into a native higher cell.
-/
theorem formalTwoHorn_without_nativeCell
    {C : Type u} [Groupoid.{v} C]
    {Semantics : Type x} (semantic : C ⥤ Discrete Semantics)
    {X Y : C} (left right : X ⟶ Y) :
    FormalTwoHorn (semanticKernelFunctor semantic) left right ∧
      ¬ Nonempty
        (NativeCellBetween
          (emptyTypedTwoPresentation.{u, v, w} C) left right) := by
  constructor
  · exact Subsingleton.elim _ _
  · rintro ⟨native⟩
    exact native.cell.elim

end EnvLean.NativeCechSeparation

#print axioms EnvLean.NativeCechSeparation.pathQuotientToSemanticKernel_spec
#print axioms EnvLean.NativeCechSeparation.cech_cycle_has_formal_filler
#print axioms EnvLean.NativeCechSeparation.formalTwoHorn_without_nativeCell
