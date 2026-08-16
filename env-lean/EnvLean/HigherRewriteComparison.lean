import EnvLean.AssociahedralGap
import EnvLean.SquierModulo
import EnvLean.GeometricFDT

set_option linter.style.header false

/-!
# Work 95: higher rewrite comparison and honest pointed labels

This file first proves the coordinate laws for pointed embeddings of arbitrary
types, then restricts them through `FinitePointedObject` and `FIStarMorphism`
to the actual finite category `FI_*`.  Every active label carries one
copy of the repaired Work-72 three-vertex, three-edge, one-filler chain.

Relabelling changes the label and retains the local cell slot.  The identity,
composition, and both boundary-coefficient naturality laws are proved for
arbitrary pointed injections.  Finite Python enumeration is therefore only a
regression.  The pre-existing Work-73 unlabelled structural tower is not
identified with this functor, and no representation-stability conclusion is
made.
-/

namespace EnvLean.HigherRewriteComparison

universe u v w

/-- The ambient pointed-embedding structure used by the generic proofs.  It
does not itself impose finiteness. -/
structure PointedEmbedding
    (α : Type u) (β : Type v) (baseα : α) (baseβ : β) where
  toFun : α → β
  map_base : toFun baseα = baseβ
  injective : Function.Injective toFun

namespace PointedEmbedding

def id (α : Type u) (base : α) : PointedEmbedding α α base base where
  toFun := fun value => value
  map_base := rfl
  injective := Function.injective_id

def comp
    {α : Type u} {β : Type v} {γ : Type w}
    {baseα : α} {baseβ : β} {baseγ : γ}
    (after : PointedEmbedding β γ baseβ baseγ)
    (before : PointedEmbedding α β baseα baseβ) :
    PointedEmbedding α γ baseα baseγ where
  toFun := after.toFun ∘ before.toFun
  map_base := by simp [before.map_base, after.map_base]
  injective := after.injective.comp before.injective

/-- Active labels exclude the inert basepoint. -/
abbrev Active (α : Type u) (base : α) := {label : α // label ≠ base}

def mapActive
    {α : Type u} {β : Type v} {baseα : α} {baseβ : β}
    (map : PointedEmbedding α β baseα baseβ) :
    Active α baseα → Active β baseβ := fun label =>
  ⟨map.toFun label.1, by
    intro equality
    have : map.toFun label.1 = map.toFun baseα := equality.trans map.map_base.symm
    exact label.2 (map.injective this)⟩

theorem mapActive_injective
    {α : Type u} {β : Type v} {baseα : α} {baseβ : β}
    (map : PointedEmbedding α β baseα baseβ) :
    Function.Injective map.mapActive := by
  intro left right equality
  apply Subtype.ext
  exact map.injective (congrArg Subtype.val equality)

end PointedEmbedding

/-- An actual finite pointed object. -/
structure FinitePointedObject where
  Carrier : Type u
  finite : Fintype Carrier
  decidableEq : DecidableEq Carrier
  basepoint : Carrier

attribute [instance] FinitePointedObject.finite
attribute [instance] FinitePointedObject.decidableEq

/-- A morphism of `FI_*`, obtained by restricting the ambient embedding to
two explicitly finite pointed objects. -/
structure FIStarMorphism (source : FinitePointedObject.{u})
    (target : FinitePointedObject.{v}) where
  embedding : PointedEmbedding source.Carrier target.Carrier
    source.basepoint target.basepoint

namespace FIStarMorphism

def id (object : FinitePointedObject.{u}) : FIStarMorphism object object where
  embedding := PointedEmbedding.id object.Carrier object.basepoint

def comp
    {source : FinitePointedObject.{u}}
    {middle : FinitePointedObject.{v}}
    {target : FinitePointedObject.{w}}
    (after : FIStarMorphism middle target)
    (before : FIStarMorphism source middle) : FIStarMorphism source target where
  embedding := PointedEmbedding.comp after.embedding before.embedding

end FIStarMorphism

/-! ## The exact bounded Work-72 cell slots -/

inductive VertexSlot where
  | xPlusZero
  | x
  | zeroPlusX
deriving DecidableEq, Repr

inductive EdgeSlot where
  | azSource
  | addComm
  | azAfterComm
deriving DecidableEq, Repr

inductive FillerSlot where
  | gammaAZComm
deriving DecidableEq, Repr

/-- The Work-72 `d1` coefficient in the displayed vertex/edge bases. -/
def d1Coefficient : EdgeSlot → VertexSlot → ℤ
  | .azSource, .xPlusZero => -1
  | .azSource, .x => 1
  | .azSource, .zeroPlusX => 0
  | .addComm, .xPlusZero => -1
  | .addComm, .x => 0
  | .addComm, .zeroPlusX => 1
  | .azAfterComm, .xPlusZero => 0
  | .azAfterComm, .x => 1
  | .azAfterComm, .zeroPlusX => -1

/-- The repaired primitive filler has column `(1,-1,-1)`. -/
def d2Coefficient : FillerSlot → EdgeSlot → ℤ
  | .gammaAZComm, .azSource => 1
  | .gammaAZComm, .addComm => -1
  | .gammaAZComm, .azAfterComm => -1

/-- Literal replay of `d1*d2=0` for the repaired bounded cell. -/
theorem work72_d1d2 (vertex : VertexSlot) :
    d1Coefficient .azSource vertex * d2Coefficient .gammaAZComm .azSource +
      d1Coefficient .addComm vertex * d2Coefficient .gammaAZComm .addComm +
      d1Coefficient .azAfterComm vertex *
        d2Coefficient .gammaAZComm .azAfterComm = 0 := by
  cases vertex <;> norm_num [d1Coefficient, d2Coefficient]

abbrev LabelledCoordinate
    (α : Type u) (base : α) (Slot : Type v) :=
  PointedEmbedding.Active α base × Slot

def relabel
    {α : Type u} {β : Type v} {baseα : α} {baseβ : β} {Slot : Type w}
    (map : PointedEmbedding α β baseα baseβ) :
    LabelledCoordinate α baseα Slot → LabelledCoordinate β baseβ Slot :=
  fun coordinate => (map.mapActive coordinate.1, coordinate.2)

theorem relabel_id
    {α : Type u} {base : α} {Slot : Type v}
    (coordinate : LabelledCoordinate α base Slot) :
    relabel (PointedEmbedding.id α base) coordinate = coordinate := by
  apply Prod.ext
  · exact Subtype.ext rfl
  · rfl

theorem relabel_comp
    {α : Type u} {β : Type v} {γ : Type w}
    {baseα : α} {baseβ : β} {baseγ : γ} {Slot : Type*}
    (after : PointedEmbedding β γ baseβ baseγ)
    (before : PointedEmbedding α β baseα baseβ)
    (coordinate : LabelledCoordinate α baseα Slot) :
    relabel (PointedEmbedding.comp after before) coordinate =
      relabel after (relabel before coordinate) := by
  apply Prod.ext
  · exact Subtype.ext rfl
  · rfl

def labelledD1
    {α : Type u} [DecidableEq α] {base : α}
    (edge : LabelledCoordinate α base EdgeSlot)
    (vertex : LabelledCoordinate α base VertexSlot) : ℤ :=
  if edge.1 = vertex.1 then d1Coefficient edge.2 vertex.2 else 0

def labelledD2
    {α : Type u} [DecidableEq α] {base : α}
    (filler : LabelledCoordinate α base FillerSlot)
    (edge : LabelledCoordinate α base EdgeSlot) : ℤ :=
  if filler.1 = edge.1 then d2Coefficient filler.2 edge.2 else 0

/-- Every `d1` coefficient is preserved by an arbitrary pointed injection. -/
theorem d1_relabel_natural
    {α : Type u} {β : Type v} [DecidableEq α] [DecidableEq β]
    {baseα : α} {baseβ : β}
    (map : PointedEmbedding α β baseα baseβ)
    (edge : LabelledCoordinate α baseα EdgeSlot)
    (vertex : LabelledCoordinate α baseα VertexSlot) :
    labelledD1 (relabel map edge) (relabel map vertex) =
      labelledD1 edge vertex := by
  by_cases equality : edge.1 = vertex.1
  · unfold labelledD1 relabel
    rw [if_pos equality, if_pos (congrArg map.mapActive equality)]
  · have mappedUnequal : map.mapActive edge.1 ≠ map.mapActive vertex.1 :=
      fun mappedEquality => equality (map.mapActive_injective mappedEquality)
    unfold labelledD1 relabel
    rw [if_neg equality, if_neg mappedUnequal]

/-- Every `d2` coefficient is preserved by an arbitrary pointed injection. -/
theorem d2_relabel_natural
    {α : Type u} {β : Type v} [DecidableEq α] [DecidableEq β]
    {baseα : α} {baseβ : β}
    (map : PointedEmbedding α β baseα baseβ)
    (filler : LabelledCoordinate α baseα FillerSlot)
    (edge : LabelledCoordinate α baseα EdgeSlot) :
    labelledD2 (relabel map filler) (relabel map edge) =
      labelledD2 filler edge := by
  by_cases equality : filler.1 = edge.1
  · unfold labelledD2 relabel
    rw [if_pos equality, if_pos (congrArg map.mapActive equality)]
  · have mappedUnequal : map.mapActive filler.1 ≠ map.mapActive edge.1 :=
      fun mappedEquality => equality (map.mapActive_injective mappedEquality)
    unfold labelledD2 relabel
    rw [if_neg equality, if_neg mappedUnequal]

/-- A target boundary coefficient outside the relabelled active copy is zero.
Together with `d1_relabel_natural`, this is the full coordinate chain square. -/
theorem d1_outside_relabelled_support
    {α : Type u} {β : Type v} [DecidableEq β]
    {baseα : α} {baseβ : β}
    (map : PointedEmbedding α β baseα baseβ)
    (edge : LabelledCoordinate α baseα EdgeSlot)
    (vertex : LabelledCoordinate β baseβ VertexSlot)
    (outside : ∀ sourceLabel, map.mapActive sourceLabel ≠ vertex.1) :
    labelledD1 (relabel map edge) vertex = 0 := by
  unfold labelledD1 relabel
  rw [if_neg (outside edge.1)]

/-- The corresponding support statement in degree two. -/
theorem d2_outside_relabelled_support
    {α : Type u} {β : Type v} [DecidableEq β]
    {baseα : α} {baseβ : β}
    (map : PointedEmbedding α β baseα baseβ)
    (filler : LabelledCoordinate α baseα FillerSlot)
    (edge : LabelledCoordinate β baseβ EdgeSlot)
    (outside : ∀ sourceLabel, map.mapActive sourceLabel ≠ edge.1) :
    labelledD2 (relabel map filler) edge = 0 := by
  unfold labelledD2 relabel
  rw [if_neg (outside filler.1)]

/-! The following aliases make the finite restriction explicit.  They use
the `Fintype` and `DecidableEq` data carried by `FinitePointedObject`; no
equivalence with a chosen skeleton is needed. -/

/-- Executable relabelling on an actual finite pointed morphism. -/
def fiStarRelabel
    {source : FinitePointedObject.{u}}
    {target : FinitePointedObject.{v}} {Slot : Type w}
    (map : FIStarMorphism source target) :
    LabelledCoordinate source.Carrier source.basepoint Slot →
      LabelledCoordinate target.Carrier target.basepoint Slot :=
  relabel map.embedding

theorem fiStar_relabel_id
    (object : FinitePointedObject.{u}) {Slot : Type v}
    (coordinate : LabelledCoordinate object.Carrier object.basepoint Slot) :
    fiStarRelabel (FIStarMorphism.id object) coordinate = coordinate :=
  relabel_id coordinate

theorem fiStar_relabel_comp
    {source : FinitePointedObject.{u}}
    {middle : FinitePointedObject.{v}}
    {target : FinitePointedObject.{w}} {Slot : Type*}
    (after : FIStarMorphism middle target)
    (before : FIStarMorphism source middle)
    (coordinate : LabelledCoordinate source.Carrier source.basepoint Slot) :
    fiStarRelabel (FIStarMorphism.comp after before) coordinate =
      fiStarRelabel after (fiStarRelabel before coordinate) :=
  relabel_comp after.embedding before.embedding coordinate

theorem fiStar_d1_relabel_natural
    {source : FinitePointedObject.{u}}
    {target : FinitePointedObject.{v}}
    (map : FIStarMorphism source target)
    (edge : LabelledCoordinate source.Carrier source.basepoint EdgeSlot)
    (vertex : LabelledCoordinate source.Carrier source.basepoint VertexSlot) :
    labelledD1 (fiStarRelabel map edge) (fiStarRelabel map vertex) =
      labelledD1 edge vertex :=
  d1_relabel_natural map.embedding edge vertex

theorem fiStar_d2_relabel_natural
    {source : FinitePointedObject.{u}}
    {target : FinitePointedObject.{v}}
    (map : FIStarMorphism source target)
    (filler : LabelledCoordinate source.Carrier source.basepoint FillerSlot)
    (edge : LabelledCoordinate source.Carrier source.basepoint EdgeSlot) :
    labelledD2 (fiStarRelabel map filler) (fiStarRelabel map edge) =
      labelledD2 filler edge :=
  d2_relabel_natural map.embedding filler edge

/-! ## Typed higher-cell and comparison boundaries -/

/-- A checked parallel-path shell is not itself an attached generator. -/
structure CandidateBoundary (Edge : Type u) where
  leftPath : List Edge
  rightPath : List Edge

/-- Attaching data are additional and indexed by the exact shell. -/
structure AttachedFiller {Edge : Type u} (boundary : CandidateBoundary Edge) where
  identifier : String

/-- The raw generator-to-occurrence construction is the identity at every
declared finite occurrence rank. -/
def rawGeneratorMap (rank : ℕ) : Matrix (Fin rank) (Fin rank) ℤ := 1

/-- Exact rank-248 instance matching the Python `P_AC` occurrence basis. -/
def pacRawGeneratorMap : Matrix (Fin 248) (Fin 248) ℤ := rawGeneratorMap 248

/-- Exact rank-6 instance matching the Python `G_total` occurrence basis. -/
def geometricRawGeneratorMap : Matrix (Fin 6) (Fin 6) ℤ := rawGeneratorMap 6

theorem pacRawGeneratorMap_nonzero : pacRawGeneratorMap 0 0 = 1 := by
  rfl

theorem geometricRawGeneratorMap_nonzero :
    geometricRawGeneratorMap 0 0 = 1 := by
  rfl

/-- The historical Work-69 graph-cycle map to the minimal Koszul coordinate
is structurally zero only after its typed matrices have been constructed. -/
theorem historical_minimal_map_structurally_zero :
    EnvLean.AssociahedralGap.sixToMinimalSyzygy *
      EnvLean.AssociahedralGap.cyclesToSixSyzygies = 0 :=
  EnvLean.AssociahedralGap.cyclesToMinimalSyzygy_zero

/-- Work 94 remains open; the finite AC atlas is therefore not promoted to a
homotopy basis by this comparison. -/
theorem pac_fdt_still_open :
    EnvLean.SquierModulo.pacFiniteDerivationTypeDisposition.verdict =
      EnvLean.SquierModulo.Verdict.open_ := rfl

/-- The same fail-closed boundary applies to the geometric candidate atlas. -/
theorem geometric_fdt_still_open :
    EnvLean.GeometricFDT.geometricFiniteDerivationTypeDisposition.verdict =
      EnvLean.SquierModulo.Verdict.open_ := rfl

#print axioms relabel_id
#print axioms relabel_comp
#print axioms d1_relabel_natural
#print axioms d2_relabel_natural
#print axioms d1_outside_relabelled_support
#print axioms d2_outside_relabelled_support
#print axioms fiStar_relabel_id
#print axioms fiStar_relabel_comp
#print axioms fiStar_d1_relabel_natural
#print axioms fiStar_d2_relabel_natural
#print axioms work72_d1d2
#print axioms pacRawGeneratorMap_nonzero
#print axioms geometricRawGeneratorMap_nonzero
#print axioms historical_minimal_map_structurally_zero
#print axioms pac_fdt_still_open
#print axioms geometric_fdt_still_open

end EnvLean.HigherRewriteComparison
