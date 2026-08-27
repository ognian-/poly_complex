import EnvLean.CarrierMetricControls
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Representation distortion controls

This file records the construction-generic formal surface used by Work 143.
An edge may be represented by a target path of bounded length.  This covers
both quotient maps (an edge becomes one edge or a vertex) and refinements (an
edge becomes a longer path), without identifying either representation with
an ontology of mathematical operations.

The named three-vertex subdivision at the end is only a sharp countermodel:
a section/retraction pair need not preserve distance.  Concrete Work-143
inventories and measured distortion tables remain executable certificates.
-/

namespace EnvLean.RepresentationDistortion

universe u v w x y z

/-! ## Typed paths and bounded edge-to-path maps -/

/-- A directed typed path.  The endpoint indices make illegal concatenations
unrepresentable. -/
inductive Walk {Vertex : Type u} (Edge : Vertex → Vertex → Type v) :
    Vertex → Vertex → Type (max u v) where
  | nil (vertex : Vertex) : Walk Edge vertex vertex
  | cons {first middle last : Vertex}
      (edge : Edge first middle) (tail : Walk Edge middle last) :
      Walk Edge first last

namespace Walk

/-- Number of edges in a typed path. -/
def length {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {first last : Vertex} : Walk Edge first last → ℕ
  | .nil _ => 0
  | .cons _ tail => tail.length + 1

@[simp] theorem length_nil
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    (vertex : Vertex) : (Walk.nil (Edge := Edge) vertex).length = 0 := rfl

@[simp] theorem length_cons
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {first middle last : Vertex} (edge : Edge first middle)
    (tail : Walk Edge middle last) :
    (Walk.cons edge tail).length = tail.length + 1 := rfl

/-- Concatenation of endpoint-compatible typed paths. -/
def append {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {first middle last : Vertex} :
    Walk Edge first middle → Walk Edge middle last → Walk Edge first last
  | .nil _, right => right
  | .cons edge tail, right => .cons edge (append tail right)

@[simp] theorem length_append
    {Vertex : Type u} {Edge : Vertex → Vertex → Type v}
    {first middle last : Vertex}
    (left : Walk Edge first middle) (right : Walk Edge middle last) :
    (left.append right).length = left.length + right.length := by
  induction left with
  | nil => simp [append, length]
  | cons edge tail inductionHypothesis =>
      simp only [append, length_cons, inductionHypothesis]
      omega

end Walk

/-- A representation map whose image of every source edge is a target path
of length at most `bound`. -/
structure EdgePathMap
    {Source : Type u} {Target : Type v}
    (SourceEdge : Source → Source → Type w)
    (TargetEdge : Target → Target → Type x)
    (bound : ℕ) where
  onVertex : Source → Target
  onEdge : ∀ {first last : Source}, SourceEdge first last →
    Walk TargetEdge (onVertex first) (onVertex last)
  edge_length_le : ∀ {first last : Source} (edge : SourceEdge first last),
    (onEdge edge).length ≤ bound

namespace EdgePathMap

/-- Extend an edge-to-path representation over an arbitrary typed path. -/
def mapWalk
    {Source : Type u} {Target : Type v}
    {SourceEdge : Source → Source → Type w}
    {TargetEdge : Target → Target → Type x} {bound : ℕ}
    (representation : EdgePathMap SourceEdge TargetEdge bound) :
    {first last : Source} → Walk SourceEdge first last →
      Walk TargetEdge (representation.onVertex first)
        (representation.onVertex last)
  | _, _, .nil vertex => .nil (representation.onVertex vertex)
  | _, _, .cons edge tail =>
      (representation.onEdge edge).append (mapWalk representation tail)

/-- A per-edge length budget extends to the corresponding multiplicative
budget on every path. -/
theorem mapWalk_length_le
    {Source : Type u} {Target : Type v}
    {SourceEdge : Source → Source → Type w}
    {TargetEdge : Target → Target → Type x} {bound : ℕ}
    (representation : EdgePathMap SourceEdge TargetEdge bound)
    {first last : Source} (path : Walk SourceEdge first last) :
    (representation.mapWalk path).length ≤ bound * path.length := by
  induction path with
  | nil => simp [mapWalk]
  | cons edge tail inductionHypothesis =>
      simp only [mapWalk, Walk.length_append, Walk.length_cons]
      calc
        (representation.onEdge edge).length +
              (representation.mapWalk tail).length ≤
            bound + bound * tail.length :=
          Nat.add_le_add (representation.edge_length_le edge)
            inductionHypothesis
        _ = bound * (tail.length + 1) := by
          rw [Nat.mul_add, Nat.mul_one]
          exact Nat.add_comm _ _

/-- Composition maps each first-stage edge path through the second stage.
The certified stretch budgets multiply. -/
def comp
    {First : Type u} {Middle : Type v} {Last : Type w}
    {FirstEdge : First → First → Type x}
    {MiddleEdge : Middle → Middle → Type y}
    {LastEdge : Last → Last → Type z}
    {firstBound secondBound : ℕ}
    (second : EdgePathMap MiddleEdge LastEdge secondBound)
    (first : EdgePathMap FirstEdge MiddleEdge firstBound) :
    EdgePathMap FirstEdge LastEdge (secondBound * firstBound) where
  onVertex := second.onVertex ∘ first.onVertex
  onEdge := fun edge => second.mapWalk (first.onEdge edge)
  edge_length_le := by
    intro firstVertex lastVertex edge
    calc
      (second.mapWalk (first.onEdge edge)).length ≤
          secondBound * (first.onEdge edge).length :=
        second.mapWalk_length_le (first.onEdge edge)
      _ ≤ secondBound * firstBound :=
        Nat.mul_le_mul_left secondBound (first.edge_length_le edge)

/-- The path budget of a composite is the product of its component budgets. -/
theorem comp_mapWalk_length_le
    {First : Type u} {Middle : Type v} {Last : Type w}
    {FirstEdge : First → First → Type x}
    {MiddleEdge : Middle → Middle → Type y}
    {LastEdge : Last → Last → Type z}
    {firstBound secondBound : ℕ}
    (second : EdgePathMap MiddleEdge LastEdge secondBound)
    (first : EdgePathMap FirstEdge MiddleEdge firstBound)
    {firstVertex lastVertex : First}
    (path : Walk FirstEdge firstVertex lastVertex) :
    ((second.comp first).mapWalk path).length ≤
      (secondBound * firstBound) * path.length :=
  (second.comp first).mapWalk_length_le path

end EdgePathMap

/-- The quotient-like special case: each source edge becomes either a target
edge or a target vertex, expressed invariantly as target-path length at most
one. -/
structure EdgeOrVertexMap
    {Source : Type u} {Target : Type v}
    (SourceEdge : Source → Source → Type w)
    (TargetEdge : Target → Target → Type x) where
  onVertex : Source → Target
  onEdge : ∀ {first last : Source}, SourceEdge first last →
    Walk TargetEdge (onVertex first) (onVertex last)
  edge_or_vertex : ∀ {first last : Source} (edge : SourceEdge first last),
    (onEdge edge).length ≤ 1

namespace EdgeOrVertexMap

def toEdgePathMap
    {Source : Type u} {Target : Type v}
    {SourceEdge : Source → Source → Type w}
    {TargetEdge : Target → Target → Type x}
    (representation : EdgeOrVertexMap SourceEdge TargetEdge) :
    EdgePathMap SourceEdge TargetEdge 1 where
  onVertex := representation.onVertex
  onEdge := representation.onEdge
  edge_length_le := representation.edge_or_vertex

/-- Edge-or-vertex maps are nonexpansive on arbitrary path length. -/
theorem mapWalk_nonexpansive
    {Source : Type u} {Target : Type v}
    {SourceEdge : Source → Source → Type w}
    {TargetEdge : Target → Target → Type x}
    (representation : EdgeOrVertexMap SourceEdge TargetEdge)
    {first last : Source} (path : Walk SourceEdge first last) :
    (representation.toEdgePathMap.mapWalk path).length ≤ path.length := by
  simpa using representation.toEdgePathMap.mapWalk_length_le path

end EdgeOrVertexMap

/-! ## Identified fibers and lower metric bounds -/

/-- A positive integral co-Lipschitz lower bound.  This deliberately asks
only for the inequality needed by the obstruction theorem, not metric axioms. -/
def PositiveNatCoLipschitz
    {Source : Type u} {Target : Type v}
    (sourceDistance : Source → Source → ℕ)
    (targetDistance : Target → Target → ℕ)
    (representation : Source → Target) : Prop :=
  ∃ scale : ℕ, 0 < scale ∧ ∀ first last,
    scale * sourceDistance first last ≤
      targetDistance (representation first) (representation last)

/-- Identifying one distinct pair rules out a left inverse. -/
theorem identifiedFiber_noLeftInverse
    {Source : Type u} {Target : Type v}
    (representation : Source → Target) {first last : Source}
    (different : first ≠ last)
    (identified : representation first = representation last) :
    ¬ ∃ inverse : Target → Source,
      Function.LeftInverse inverse representation :=
  CarrierMetricControls.no_leftInverse_of_projection_identifies
    representation different identified

/-- Identifying one distinct pair also rules out a two-sided inverse. -/
theorem identifiedFiber_noTwoSidedInverse
    {Source : Type u} {Target : Type v}
    (representation : Source → Target) {first last : Source}
    (different : first ≠ last)
    (identified : representation first = representation last) :
    ¬ ∃ inverse : Target → Source,
      Function.LeftInverse inverse representation ∧
        Function.RightInverse inverse representation :=
  CarrierMetricControls.no_twoSidedInverse_of_projection_identifies
    representation different identified

/-- A positive-distance source pair in one representation fiber prevents
every positive co-Lipschitz lower bound. -/
theorem identifiedFiber_noPositiveNatCoLipschitz
    {Source : Type u} {Target : Type v}
    (sourceDistance : Source → Source → ℕ)
    (targetDistance : Target → Target → ℕ)
    (representation : Source → Target) {first last : Source}
    (source_positive : 0 < sourceDistance first last)
    (target_self_zero : ∀ target,
      targetDistance target target = 0)
    (identified : representation first = representation last) :
    ¬ PositiveNatCoLipschitz sourceDistance targetDistance
      representation := by
  rintro ⟨scale, scale_positive, lower_bound⟩
  have bound_at_pair := lower_bound first last
  rw [identified, target_self_zero] at bound_at_pair
  have product_positive : 0 < scale * sourceDistance first last :=
    Nat.mul_pos scale_positive source_positive
  omega

/-! ## Quotient provenance and fiber constancy -/

/-- Provenance is constant on every fiber of a quotient representation. -/
def FiberConstant
    {Source : Type u} {Quotient : Type v} {Provenance : Type w}
    (quotient : Source → Quotient) (provenance : Source → Provenance) : Prop :=
  ∀ first last, quotient first = quotient last →
    provenance first = provenance last

/-- Provenance descends through a quotient map. -/
def FactorsThrough
    {Source : Type u} {Quotient : Type v} {Provenance : Type w}
    (quotient : Source → Quotient) (provenance : Source → Provenance) : Prop :=
  ∃ descended : Quotient → Provenance, ∀ source,
    descended (quotient source) = provenance source

/-- For a surjective quotient, provenance factors through it exactly when it
is constant on quotient fibers. -/
theorem factorsThrough_iff_fiberConstant
    {Source : Type u} {Quotient : Type v} {Provenance : Type w}
    (quotient : Source → Quotient) (provenance : Source → Provenance)
    (surjective : Function.Surjective quotient) :
    FactorsThrough quotient provenance ↔
      FiberConstant quotient provenance := by
  constructor
  · rintro ⟨descended, descends⟩ first last identified
    rw [← descends first, ← descends last, identified]
  · intro fiber_constant
    classical
    choose representative representative_right using surjective
    refine ⟨fun quotientValue => provenance (representative quotientValue), ?_⟩
    intro source
    apply fiber_constant
    exact representative_right (quotient source)

/-! ## A sharp edge-subdivision countermodel -/

inductive CoarseVertex where
  | left
  | right
  deriving DecidableEq

inductive SubdividedVertex where
  | left
  | middle
  | right
  deriving DecidableEq

inductive CoarseEdge : CoarseVertex → CoarseVertex → Type where
  | whole : CoarseEdge .left .right

inductive SubdividedEdge : SubdividedVertex → SubdividedVertex → Type where
  | first : SubdividedEdge .left .middle
  | second : SubdividedEdge .middle .right

def subdivisionSectionVertex : CoarseVertex → SubdividedVertex
  | .left => .left
  | .right => .right

def subdivisionCollapseVertex : SubdividedVertex → CoarseVertex
  | .left => .left
  | .middle => .left
  | .right => .right

/-- Collapsing after selecting the old endpoints is literally the identity. -/
theorem subdivisionCollapse_section :
    Function.LeftInverse subdivisionCollapseVertex
      subdivisionSectionVertex := by
  intro vertex
  cases vertex <;> rfl

/-- The opposite composite cannot be the identity: the middle vertex is new. -/
theorem subdivisionSection_not_leftInverse :
    ¬ Function.LeftInverse subdivisionSectionVertex
      subdivisionCollapseVertex := by
  intro inverse
  have middle := inverse SubdividedVertex.middle
  simp [subdivisionSectionVertex, subdivisionCollapseVertex] at middle

def absoluteNatDifference (first last : ℕ) : ℕ :=
  (first - last) + (last - first)

def coarseCoordinate : CoarseVertex → ℕ
  | .left => 0
  | .right => 1

def subdividedCoordinate : SubdividedVertex → ℕ
  | .left => 0
  | .middle => 1
  | .right => 2

def coarseDistance (first last : CoarseVertex) : ℕ :=
  absoluteNatDifference (coarseCoordinate first) (coarseCoordinate last)

def subdividedDistance (first last : SubdividedVertex) : ℕ :=
  absoluteNatDifference (subdividedCoordinate first)
    (subdividedCoordinate last)

def DistancePreserving
    {Source : Type u} {Target : Type v}
    (sourceDistance : Source → Source → ℕ)
    (targetDistance : Target → Target → ℕ)
    (representation : Source → Target) : Prop :=
  ∀ first last,
    targetDistance (representation first) (representation last) =
      sourceDistance first last

/-- The subdivision section has sharp multiplicative distance bound two. -/
theorem subdivisionSection_distance_bound_two
    (first last : CoarseVertex) :
    subdividedDistance (subdivisionSectionVertex first)
        (subdivisionSectionVertex last) ≤
      2 * coarseDistance first last := by
  cases first <;> cases last <;> decide

/-- The collapse is nonexpansive. -/
theorem subdivisionCollapse_distance_bound_one
    (first last : SubdividedVertex) :
    coarseDistance (subdivisionCollapseVertex first)
        (subdivisionCollapseVertex last) ≤
      subdividedDistance first last := by
  cases first <;> cases last <;> decide

/-- A section/retraction pair does not imply an isometry: endpoint distance
is doubled by the subdivision section. -/
theorem subdivisionSection_not_distancePreserving :
    ¬ DistancePreserving coarseDistance subdividedDistance
      subdivisionSectionVertex := by
  intro preserves
  have endpoint := preserves CoarseVertex.left CoarseVertex.right
  norm_num [subdivisionSectionVertex, subdividedDistance,
    subdividedCoordinate, coarseDistance, coarseCoordinate,
    absoluteNatDifference] at endpoint

/-- The old edge is represented by the two-edge subdivided path. -/
def edgeSubdivisionSection :
    EdgePathMap CoarseEdge SubdividedEdge 2 where
  onVertex := subdivisionSectionVertex
  onEdge := by
    intro first last edge
    cases edge
    exact .cons .first (.cons .second (.nil SubdividedVertex.right))
  edge_length_le := by
    intro first last edge
    cases edge
    exact Nat.le_refl 2

/-- The first subdivided edge collapses to a vertex and the second survives
as the old edge. -/
def edgeSubdivisionCollapse :
    EdgePathMap SubdividedEdge CoarseEdge 1 where
  onVertex := subdivisionCollapseVertex
  onEdge := by
    intro first last edge
    cases edge with
    | first => exact .nil CoarseVertex.left
    | second => exact .cons .whole (.nil CoarseVertex.right)
  edge_length_le := by
    intro first last edge
    cases edge <;> decide

theorem edgeSubdivisionSection_edge_bound
    {first last : CoarseVertex} (edge : CoarseEdge first last) :
    (edgeSubdivisionSection.onEdge edge).length ≤ 2 :=
  edgeSubdivisionSection.edge_length_le edge

theorem edgeSubdivisionCollapse_edge_bound
    {first last : SubdividedVertex} (edge : SubdividedEdge first last) :
    (edgeSubdivisionCollapse.onEdge edge).length ≤ 1 :=
  edgeSubdivisionCollapse.edge_length_le edge

/-- Every path is stretched by at most two under edge subdivision. -/
theorem edgeSubdivisionSection_walk_bound
    {first last : CoarseVertex} (path : Walk CoarseEdge first last) :
    (edgeSubdivisionSection.mapWalk path).length ≤ 2 * path.length :=
  edgeSubdivisionSection.mapWalk_length_le path

/-- Every path is nonexpanded by subdivision collapse. -/
theorem edgeSubdivisionCollapse_walk_bound
    {first last : SubdividedVertex}
    (path : Walk SubdividedEdge first last) :
    (edgeSubdivisionCollapse.mapWalk path).length ≤ path.length := by
  simpa using edgeSubdivisionCollapse.mapWalk_length_le path

#print axioms EdgePathMap.mapWalk_length_le
#print axioms EdgePathMap.comp_mapWalk_length_le
#print axioms EdgeOrVertexMap.mapWalk_nonexpansive
#print axioms identifiedFiber_noPositiveNatCoLipschitz
#print axioms factorsThrough_iff_fiberConstant
#print axioms subdivisionSection_not_distancePreserving
#print axioms edgeSubdivisionSection_walk_bound
#print axioms edgeSubdivisionCollapse_walk_bound

end EnvLean.RepresentationDistortion
