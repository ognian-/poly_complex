import Mathlib
import EnvLean.ComparisonAuthority

set_option linter.style.header false

/-!
# Factor-fibre scaffold transport

The file formalizes the stable algebraic kernel used by Theory209.  Concrete
Jones fibres, three-cube cylinders, and the TL4 bridge remain externally
reconstructed inputs; once supplied, connected scaffold transport and boundary
telescoping are kernel checked here.
-/

namespace EnvLean.FactorFiberTransport

open ComparisonAuthority

universe u v

/-- Factor edges and adjacent-slot bridges retain distinct constructors. -/
inductive ScaffoldEdge {Vertex : Type u}
    (factor bridge : Vertex → Vertex → Prop) : Vertex → Vertex → Prop where
  | factor {left right} : factor left right → ScaffoldEdge factor bridge left right
  | bridge {left right} : bridge left right → ScaffoldEdge factor bridge left right

theorem pathComp {Vertex : Type u} {edge : Vertex → Vertex → Prop}
    {first second third : Vertex} :
    Path edge first second → Path edge second third → Path edge first third
  | .refl _, tail => tail
  | .step step rest, tail => .step step (pathComp rest tail)

/-- Connected factor fibres plus paths from their chosen representatives to a
global base give a connected total scaffold. -/
theorem connected_scaffold {Vertex Slot : Type*}
    (factor bridge : Vertex → Vertex → Prop)
    (slot : Vertex → Slot) (representative : Slot → Vertex) (base : Vertex)
    (inside : ∀ vertex, Path (ScaffoldEdge factor bridge) vertex
      (representative (slot vertex)))
    (between : ∀ index, Path (ScaffoldEdge factor bridge)
      (representative index) base) :
    ∀ vertex, Path (ScaffoldEdge factor bridge) vertex base := by
  intro vertex
  exact pathComp (inside vertex) (between (slot vertex))

/-- Two chains are the same modulo the image of a registered boundary map. -/
def SameBoundary {Cell Chain : Type*} [AddCommGroup Cell] [AddCommGroup Chain]
    (boundary : Cell →+ Chain) (left right : Chain) : Prop :=
  ∃ filler, boundary filler = right - left

theorem sameBoundary_refl {Cell Chain : Type*} [AddCommGroup Cell]
    [AddCommGroup Chain] (boundary : Cell →+ Chain) (chain : Chain) :
    SameBoundary boundary chain chain := by
  refine ⟨0, ?_⟩
  simp

theorem sameBoundary_symm {Cell Chain : Type*} [AddCommGroup Cell]
    [AddCommGroup Chain] {boundary : Cell →+ Chain} {left right : Chain}
    (witness : SameBoundary boundary left right) :
    SameBoundary boundary right left := by
  rcases witness with ⟨filler, equation⟩
  refine ⟨-filler, ?_⟩
  rw [map_neg, equation]
  abel

theorem sameBoundary_trans {Cell Chain : Type*} [AddCommGroup Cell]
    [AddCommGroup Chain] {boundary : Cell →+ Chain} {first second third : Chain}
    (left : SameBoundary boundary first second)
    (right : SameBoundary boundary second third) :
    SameBoundary boundary first third := by
  rcases left with ⟨leftFiller, leftEquation⟩
  rcases right with ⟨rightFiller, rightEquation⟩
  refine ⟨leftFiller + rightFiller, ?_⟩
  rw [map_add, leftEquation, rightEquation]
  abel

/-- Native fillers on generator edges telescope along every scaffold path. -/
theorem sameBoundary_along_path {Vertex Cell Chain : Type*}
    [AddCommGroup Cell] [AddCommGroup Chain]
    (edge : Vertex → Vertex → Prop) (boundary : Cell →+ Chain)
    (residue : Vertex → Chain)
    (edgeLift : ∀ {left right}, edge left right →
      SameBoundary boundary (residue left) (residue right))
    {left right} (path : Path edge left right) :
    SameBoundary boundary (residue left) (residue right) := by
  induction path with
  | refl vertex => exact sameBoundary_refl boundary (residue vertex)
  | step edgeWitness _ inductionHypothesis =>
      exact sameBoundary_trans (edgeLift edgeWitness) inductionHypothesis

/-- The exact abstraction of Theory209's all-n result: a connected native
scaffold makes all addressed residue cycles represent one common class. -/
theorem all_residues_common_class {Vertex Cell Chain : Type*}
    [AddCommGroup Cell] [AddCommGroup Chain]
    (edge : Vertex → Vertex → Prop) (boundary : Cell →+ Chain)
    (residue : Vertex → Chain) (base : Vertex)
    (edgeLift : ∀ {left right}, edge left right →
      SameBoundary boundary (residue left) (residue right))
    (connected : ∀ vertex, Path edge vertex base) :
    ∀ vertex, SameBoundary boundary (residue vertex) (residue base) := by
  intro vertex
  exact sameBoundary_along_path edge boundary residue edgeLift (connected vertex)

end EnvLean.FactorFiberTransport

#print axioms EnvLean.FactorFiberTransport.connected_scaffold
#print axioms EnvLean.FactorFiberTransport.sameBoundary_along_path
#print axioms EnvLean.FactorFiberTransport.all_residues_common_class
