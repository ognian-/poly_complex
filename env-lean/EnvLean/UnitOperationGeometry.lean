import Mathlib.Data.Matrix.Mul
import Mathlib.LinearAlgebra.Matrix.DotProduct
import Mathlib.LinearAlgebra.Matrix.ToLin
import Mathlib.Algebra.Order.Ring.Rat

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Unit operation geometry without completion assumptions

This file records the generic formal layer used by Work 141.  Its objects are
deliberately proof-relevant:

* a finite directed multigraph has an endpoint-indexed type of edge tokens,
  so parallel operations are never collapsed merely because their endpoints
  agree;
* weak endpoint-geodesic lifting is distinguished from lifting every
  geodesic path word;
* Boolean cube charts retain their individual edge tokens, while their metric
  certificate is only the standard rational Gram matrix on the declared
  coordinate axes;
* link edges and link simplices contain square and cube witnesses.  Pairwise
  square witnesses do not manufacture a cube witness;
* a closed inventory of cube-boundary faces carries no filler constructor;
* the unit rational Hodge calculation is stated for explicit based matrices.

There is no CAT(0) theorem here, no identification of a semantic completion
with native cells, and no claim that every native polygon is cubical.
-/

namespace EnvLean.UnitOperationGeometry

open Matrix

universe u v w x

/-! ## Finite directed multigraphs and edge-token paths -/

/--
A finite directed multigraph.  `Edge source target` is a type, rather than a
mere proposition, so distinct parallel edge tokens remain distinct.
-/
structure FiniteDirectedMultigraph where
  Vertex : Type u
  Edge : Vertex → Vertex → Type v
  vertexFintype : Fintype Vertex
  edgeFintype : ∀ source target, Fintype (Edge source target)

attribute [instance] FiniteDirectedMultigraph.vertexFintype
attribute [instance] FiniteDirectedMultigraph.edgeFintype

namespace FiniteDirectedMultigraph

variable (graph : FiniteDirectedMultigraph.{u, v})

/-- A composable directed path retaining every edge token. -/
inductive Path : graph.Vertex → graph.Vertex → Type (max u v)
  | nil (vertex : graph.Vertex) : Path vertex vertex
  | cons {source middle target : graph.Vertex}
      (edge : graph.Edge source middle) (tail : Path middle target) :
      Path source target

namespace Path

variable {graph}

/-- The number of primitive operation tokens in a path. -/
def length {source target : graph.Vertex} :
    graph.Path source target → ℕ
  | .nil _ => 0
  | .cons _ tail => tail.length + 1

@[simp] theorem length_nil (vertex : graph.Vertex) :
    (Path.nil vertex : graph.Path vertex vertex).length = 0 :=
  rfl

@[simp] theorem length_cons
    {source middle target : graph.Vertex}
    (edge : graph.Edge source middle) (tail : graph.Path middle target) :
    (Path.cons edge tail).length = tail.length + 1 :=
  rfl

/-- Concatenation of edge-token paths. -/
def append {source middle target : graph.Vertex}
    (first : graph.Path source middle) (second : graph.Path middle target) :
    graph.Path source target :=
  match first with
  | .nil _ => second
  | .cons edge tail => .cons edge (tail.append second)

@[simp] theorem length_append
    {source middle target : graph.Vertex}
    (first : graph.Path source middle) (second : graph.Path middle target) :
    (first.append second).length = first.length + second.length := by
  induction first with
  | nil => simp [append]
  | cons edge tail inductionHypothesis =>
      simp [append, inductionHypothesis, Nat.add_assoc, Nat.add_comm]

/-- A path is geodesic when no path with the same endpoints is shorter. -/
def IsGeodesic {source target : graph.Vertex}
    (path : graph.Path source target) : Prop :=
  ∀ competitor : graph.Path source target, path.length ≤ competitor.length

end Path

/-- Reachability retains the existence of an actual edge-token path. -/
def Reachable (source target : graph.Vertex) : Prop :=
  Nonempty (graph.Path source target)

/--
Extended directed distance.  It is the infimum of all edge-token path lengths
and is `⊤` when no path exists.
-/
noncomputable def distance (source target : graph.Vertex) : WithTop ℕ :=
  sInf {value : WithTop ℕ |
    ∃ path : graph.Path source target, value = path.length}

/-- Every displayed path gives an upper bound on extended distance. -/
theorem distance_le_pathLength {source target : graph.Vertex}
    (path : graph.Path source target) :
    graph.distance source target ≤ path.length :=
  sInf_le ⟨path, rfl⟩

/-- A morphism maps vertices and each individual parallel edge token. -/
structure Hom (source : FiniteDirectedMultigraph.{u, v})
    (target : FiniteDirectedMultigraph.{w, x}) where
  onVertex : source.Vertex → target.Vertex
  onEdge : ∀ {left right}, source.Edge left right →
    target.Edge (onVertex left) (onVertex right)

namespace Hom

variable {source : FiniteDirectedMultigraph.{u, v}}
  {target : FiniteDirectedMultigraph.{w, x}}
  (map : Hom source target)

/-- Map a path token-by-token. -/
def mapPath {left right : source.Vertex} :
    source.Path left right →
      target.Path (map.onVertex left) (map.onVertex right)
  | .nil _ => .nil _
  | .cons edge tail => .cons (map.onEdge edge) (mapPath tail)

@[simp] theorem mapPath_length {left right : source.Vertex}
    (path : source.Path left right) :
    (mapPath map path).length = path.length := by
  induction path with
  | nil => rfl
  | cons edge tail inductionHypothesis =>
      simp [mapPath, inductionHypothesis]

/-- If the mapped edge-token word is geodesic, then its source word is
geodesic as well.  Any shorter source competitor would map to an equally
short target competitor. -/
theorem sourceGeodesic_of_mappedGeodesic {left right : source.Vertex}
    (path : source.Path left right)
    (mappedGeodesic : (mapPath map path).IsGeodesic) :
    path.IsGeodesic := by
  intro competitor
  simpa only [mapPath_length] using mappedGeodesic (mapPath map competitor)

/--
Weak lifting: for each reachable pair of source objects, at least one target
geodesic between their images has a pathwise source lift.
-/
def WeakEndpointGeodesicLifting : Prop :=
  ∀ left right : source.Vertex,
    (∃ targetPath : target.Path (map.onVertex left) (map.onVertex right),
      targetPath.IsGeodesic) →
      ∃ (sourcePath : source.Path left right)
        (targetPath : target.Path (map.onVertex left) (map.onVertex right)),
        targetPath.IsGeodesic ∧ mapPath map sourcePath = targetPath

/-- Strong lifting: every target geodesic path word between image endpoints lifts. -/
def StrongPathwiseGeodesicLifting : Prop :=
  ∀ (left right : source.Vertex)
    (targetPath : target.Path (map.onVertex left) (map.onVertex right)),
    targetPath.IsGeodesic →
      ∃ sourcePath : source.Path left right,
        mapPath map sourcePath = targetPath

/-- Strong pathwise lifting implies the weaker endpoint-existence statement. -/
theorem weakEndpoint_of_strongPathwise
    (strong : map.StrongPathwiseGeodesicLifting) :
    map.WeakEndpointGeodesicLifting := by
  intro left right geodesicExists
  rcases geodesicExists with ⟨minimumPath, minimumPathGeodesic⟩
  rcases strong left right minimumPath minimumPathGeodesic with
    ⟨sourcePath, projection⟩
  exact ⟨sourcePath, minimumPath, minimumPathGeodesic, projection⟩

end Hom

end FiniteDirectedMultigraph

/-! ## Boolean cube charts and exact rational angle certificates -/

/-- Change one Boolean coordinate. -/
def setBit {n : ℕ} (bits : Fin n → Bool) (axis : Fin n) (value : Bool) :
    Fin n → Bool :=
  Function.update bits axis value

/--
A declared Boolean cube chart in a directed multigraph.  Its vertices are
distinct and each increasing coordinate edge carries its exact edge token.
-/
structure BooleanCubeChart
    (graph : FiniteDirectedMultigraph.{u, v}) (n : ℕ) where
  vertex : (Fin n → Bool) → graph.Vertex
  vertex_injective : Function.Injective vertex
  edge : ∀ (bits : Fin n → Bool) (axis : Fin n), bits axis = false →
    graph.Edge (vertex bits) (vertex (setBit bits axis true))

/-- A square chart is a two-dimensional Boolean cube chart. -/
abbrev SquareChart (graph : FiniteDirectedMultigraph.{u, v}) :=
  BooleanCubeChart graph 2

/-- A cube chart is a three-dimensional Boolean cube chart. -/
abbrev CubeChart (graph : FiniteDirectedMultigraph.{u, v}) :=
  BooleanCubeChart graph 3

theorem square_bitVertex_count : Fintype.card (Fin 2 → Bool) = 4 := by
  decide

theorem cube_bitVertex_count : Fintype.card (Fin 3 → Bool) = 8 := by
  decide

/-- The standard rational coordinate axis. -/
noncomputable def unitAxis {n : ℕ} (axis : Fin n) : Fin n → ℚ :=
  Pi.single axis 1

/-- Exact unit-length statement for a declared coordinate axis. -/
@[simp] theorem unitAxis_gram_self {n : ℕ} (axis : Fin n) :
    unitAxis axis ⬝ᵥ unitAxis axis = 1 := by
  classical
  simp [unitAxis]

/-- Distinct declared cube axes are exactly orthogonal. -/
theorem unitAxis_gram_ne {n : ℕ} {left right : Fin n}
    (different : left ≠ right) :
    unitAxis left ⬝ᵥ unitAxis right = 0 := by
  classical
  simp [unitAxis, different]

/-- A rational certificate for a right angle between two unit directions. -/
structure RightAngleCertificate {n : ℕ}
    (left right : Fin n → ℚ) : Prop where
  left_unit : left ⬝ᵥ left = 1
  right_unit : right ⬝ᵥ right = 1
  orthogonal : left ⬝ᵥ right = 0

/-- Every pair of distinct axes in a declared Boolean cube has the exact
standard right-angle certificate. -/
theorem cubeAxes_rightAngle {n : ℕ} {left right : Fin n}
    (different : left ≠ right) :
    RightAngleCertificate (unitAxis left) (unitAxis right) :=
  ⟨unitAxis_gram_self left, unitAxis_gram_self right,
    unitAxis_gram_ne different⟩

/-! ## Witness-bearing operation links -/

/--
Local native square and cube witnesses at one state.  A cube witness must
explicitly supply its three square faces at that corner.
-/
structure LocalOperationCells where
  Direction : Type u
  Square : Direction → Direction → Type v
  Cube : Direction → Direction → Direction → Type w
  cubeFace₀₁ : ∀ {first second third}, Cube first second third →
    Square first second
  cubeFace₀₂ : ∀ {first second third}, Cube first second third →
    Square first third
  cubeFace₁₂ : ∀ {first second third}, Cube first second third →
    Square second third

namespace LocalOperationCells

variable (cells : LocalOperationCells.{u, v, w})

/-- A link edge contains the native square witness that creates it. -/
structure LinkEdge (first second : cells.Direction) where
  squareWitness : cells.Square first second

/-- A link triangle contains the native cube witness that creates it. -/
structure LinkSimplex (first second third : cells.Direction) where
  cubeWitness : cells.Cube first second third

/-- Three pairwise link edges, with nondegenerate directions. -/
structure ThreeClique (first second third : cells.Direction) : Prop where
  first_ne_second : first ≠ second
  first_ne_third : first ≠ third
  second_ne_third : second ≠ third
  edge₀₁ : Nonempty (cells.LinkEdge first second)
  edge₀₂ : Nonempty (cells.LinkEdge first third)
  edge₁₂ : Nonempty (cells.LinkEdge second third)

/-- A witnessed link simplex always supplies all three clique edges. -/
theorem LinkSimplex.toClique {first second third : cells.Direction}
    (simplex : cells.LinkSimplex first second third)
    (first_ne_second : first ≠ second)
    (first_ne_third : first ≠ third)
    (second_ne_third : second ≠ third) :
    cells.ThreeClique first second third where
  first_ne_second := first_ne_second
  first_ne_third := first_ne_third
  second_ne_third := second_ne_third
  edge₀₁ := ⟨⟨cells.cubeFace₀₁ simplex.cubeWitness⟩⟩
  edge₀₂ := ⟨⟨cells.cubeFace₀₂ simplex.cubeWitness⟩⟩
  edge₁₂ := ⟨⟨cells.cubeFace₁₂ simplex.cubeWitness⟩⟩

/-- Three-flagness is only the local three-direction filling condition. -/
def ThreeFlag : Prop :=
  ∀ first second third : cells.Direction,
    cells.ThreeClique first second third →
      Nonempty (cells.LinkSimplex first second third)

/-- A missing triangle retains all pairwise square witnesses and the absence
of a native cube witness. -/
structure MissingTriangle (first second third : cells.Direction) : Prop where
  clique : cells.ThreeClique first second third
  no_simplex : ¬ Nonempty (cells.LinkSimplex first second third)

/-- A witnessed missing triangle refutes local three-flagness. -/
theorem MissingTriangle.not_threeFlag
    {first second third : cells.Direction}
    (missing : cells.MissingTriangle first second third) :
    ¬ cells.ThreeFlag := by
  intro flag
  exact missing.no_simplex (flag first second third missing.clique)

/-- Link regularity forbids two different native square witnesses from
occupying the same ordered pair of direction germs. -/
def LinkRegular : Prop :=
  ∀ first second : cells.Direction, Subsingleton (cells.Square first second)

/-- An explicit repeated link edge is a prior obstruction to link regularity. -/
structure RepeatedLinkEdge where
  first : cells.Direction
  second : cells.Direction
  left : cells.Square first second
  right : cells.Square first second
  distinct : left ≠ right

theorem RepeatedLinkEdge.not_linkRegular
    (repeated : cells.RepeatedLinkEdge) : ¬ cells.LinkRegular := by
  intro regular
  exact repeated.distinct ((regular repeated.first repeated.second).allEq
    repeated.left repeated.right)

/-- The hypotheses needed even to *state* the elementary regular flag-link
test.  No curvature conclusion is attached to this record. -/
structure RegularThreeFlag : Prop where
  regular : cells.LinkRegular
  threeFlag : cells.ThreeFlag

end LocalOperationCells

/-! ## Exact open cube boundaries do not manufacture fillers -/

/-- The `2n` formal codimension-one face slots of an `n`-cube. -/
abbrev CubeFaceSlot (n : ℕ) := Fin n × Bool

theorem cubeFaceSlot_count (n : ℕ) :
    Fintype.card (CubeFaceSlot n) = 2 * n := by
  simp [CubeFaceSlot, Nat.mul_comm]

/--
An exact face inventory carrying a supplied closure certificate.  The closure
predicate is external because different native chain theories have different
sign and interface conventions.  There is intentionally no filler field.
-/
structure OpenCubeBoundary (Face : Type u) (n : ℕ)
    (Closed : (CubeFaceSlot n → Face) → Prop) where
  face : CubeFaceSlot n → Face
  closed : Closed face

/-- A filler exists only relative to a separately supplied cell inventory and
boundary map. -/
def OpenCubeBoundary.HasFiller
    {Face : Type u} {Cell : Type v} {n : ℕ}
    {Closed : (CubeFaceSlot n → Face) → Prop}
    (boundary : OpenCubeBoundary Face n Closed)
    (cellBoundary : Cell → CubeFaceSlot n → Face) : Prop :=
  ∃ cell, cellBoundary cell = boundary.face

/-- Canonical closed three-cube face inventory used by the no-converse model. -/
def emptyFillerBoundary :
    OpenCubeBoundary (CubeFaceSlot 3) 3 (fun _ => True) where
  face := id
  closed := trivial

/-- A closed six-face inventory can coexist with an empty native 3-cell type. -/
theorem closedBoundary_without_filler :
    ¬ emptyFillerBoundary.HasFiller (Cell := Empty) Empty.elim := by
  rintro ⟨cell, _⟩
  exact Empty.elim cell

/-! ## Exact unit Hodge calculations over the rationals -/

section RationalHodge

variable {Previous Current Next : Type*}
  [Fintype Previous] [Fintype Current] [Fintype Next]

/-- Unit-coordinate Hodge Laplacian for consecutive rational boundary
matrices `d : C_q → C_{q-1}` and `next : C_{q+1} → C_q`. -/
def unitLaplacian
    (d : Matrix Previous Current ℚ) (next : Matrix Current Next ℚ) :
    Matrix Current Current ℚ :=
  d.transpose * d + next * next.transpose

/-- Exact energy decomposition for the unit-coordinate Laplacian. -/
theorem unitLaplacian_energy
    (d : Matrix Previous Current ℚ) (next : Matrix Current Next ℚ)
    (chain : Current → ℚ) :
    chain ⬝ᵥ (unitLaplacian d next *ᵥ chain) =
      (d *ᵥ chain) ⬝ᵥ (d *ᵥ chain) +
        (next.transpose *ᵥ chain) ⬝ᵥ (next.transpose *ᵥ chain) := by
  have firstTerm :
      chain ⬝ᵥ d.transpose *ᵥ (d *ᵥ chain) =
        (d *ᵥ chain) ⬝ᵥ (d *ᵥ chain) :=
    Matrix.dotProduct_transpose_mulVec d chain (d *ᵥ chain)
  have secondTerm :
      chain ⬝ᵥ next *ᵥ (next.transpose *ᵥ chain) =
        (next.transpose *ᵥ chain) ⬝ᵥ
          (next.transpose *ᵥ chain) := by
    rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
  rw [unitLaplacian, Matrix.add_mulVec, dotProduct_add]
  rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
  exact congrArg₂ (· + ·) firstTerm secondTerm

/-- The kernel of the unit Laplacian is exactly cycles orthogonal to incoming
boundaries. -/
theorem unitLaplacian_mulVec_eq_zero_iff
    (d : Matrix Previous Current ℚ) (next : Matrix Current Next ℚ)
    (chain : Current → ℚ) :
    unitLaplacian d next *ᵥ chain = 0 ↔
      d *ᵥ chain = 0 ∧ next.transpose *ᵥ chain = 0 := by
  constructor
  · intro harmonic
    have energyZero :
        (d *ᵥ chain) ⬝ᵥ (d *ᵥ chain) +
            (next.transpose *ᵥ chain) ⬝ᵥ
              (next.transpose *ᵥ chain) = 0 := by
      rw [← unitLaplacian_energy d next chain, harmonic]
      simp
    have firstNonnegative : 0 ≤ (d *ᵥ chain) ⬝ᵥ (d *ᵥ chain) := by
      exact Finset.sum_nonneg fun index _ => mul_self_nonneg ((d *ᵥ chain) index)
    have secondNonnegative :
        0 ≤ (next.transpose *ᵥ chain) ⬝ᵥ
          (next.transpose *ᵥ chain) := by
      exact Finset.sum_nonneg fun index _ =>
        mul_self_nonneg ((next.transpose *ᵥ chain) index)
    have parts := (add_eq_zero_iff_of_nonneg
      firstNonnegative secondNonnegative).mp energyZero
    exact ⟨dotProduct_self_eq_zero.mp parts.1,
      dotProduct_self_eq_zero.mp parts.2⟩
  · rintro ⟨cycle, coclosed⟩
    rw [unitLaplacian, Matrix.add_mulVec]
    rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
    simp [cycle, coclosed]

/-- In top degree, where the next chain group is empty, every cycle is
unit-harmonic. -/
theorem topCycle_is_unitHarmonic
    (d : Matrix Previous Current ℚ) (next : Matrix Current (Fin 0) ℚ)
    (chain : Current → ℚ) (cycle : d *ᵥ chain = 0) :
    unitLaplacian d next *ᵥ chain = 0 := by
  apply (unitLaplacian_mulVec_eq_zero_iff d next chain).2
  refine ⟨cycle, ?_⟩
  funext index
  exact Fin.elim0 index

/-- A boundary orthogonal to every incoming boundary is zero. -/
theorem boundary_eq_zero_of_coclosed
    (next : Matrix Current Next ℚ) (chain : Current → ℚ)
    (isBoundary : ∃ filler : Next → ℚ, next *ᵥ filler = chain)
    (coclosed : next.transpose *ᵥ chain = 0) :
    chain = 0 := by
  rcases isBoundary with ⟨filler, rfl⟩
  apply dotProduct_self_eq_zero.mp
  rw [← Matrix.dotProduct_transpose_mulVec next filler (next *ᵥ filler)]
  simp [coclosed]

/-- Over `ℚ`, a nonzero scalar multiple which is a boundary already makes the
original chain a boundary. -/
theorem rational_boundary_of_nonzero_multiple
    {C D : Type*} [AddCommGroup C] [Module ℚ C]
    [AddCommGroup D] [Module ℚ D]
    (boundary : C →ₗ[ℚ] D) (scalar : ℚ) (nonzero : scalar ≠ 0)
    (chain : D) (filler : C) (multipleBoundary : scalar • chain = boundary filler) :
    chain ∈ LinearMap.range boundary := by
  refine ⟨scalar⁻¹ • filler, ?_⟩
  rw [map_smul, ← multipleBoundary, smul_smul, inv_mul_cancel₀ nonzero,
    one_smul]

/-- A rationally harmonic chain representing a torsion class is zero.  The
torsion witness is supplied as a nonzero rational multiple boundary. -/
theorem torsion_harmonic_chain_eq_zero
    (d : Matrix Previous Current ℚ) (next : Matrix Current Next ℚ)
    (chain : Current → ℚ) (scalar : ℚ) (nonzero : scalar ≠ 0)
    (filler : Next → ℚ)
    (multipleBoundary : scalar • chain = next *ᵥ filler)
    (harmonic : unitLaplacian d next *ᵥ chain = 0) :
    chain = 0 := by
  have coclosed :=
    ((unitLaplacian_mulVec_eq_zero_iff d next chain).1 harmonic).2
  let nextLinear : (Next → ℚ) →ₗ[ℚ] (Current → ℚ) :=
    Matrix.mulVecLin next
  have boundaryWitness : chain ∈ LinearMap.range nextLinear := by
    apply rational_boundary_of_nonzero_multiple nextLinear scalar nonzero
      chain filler
    simpa [nextLinear] using multipleBoundary
  rcases boundaryWitness with ⟨scaledFiller, scaledBoundary⟩
  apply boundary_eq_zero_of_coclosed next chain
  · exact ⟨scaledFiller, by simpa [nextLinear] using scaledBoundary⟩
  · exact coclosed

end RationalHodge

end EnvLean.UnitOperationGeometry

#print axioms EnvLean.UnitOperationGeometry.FiniteDirectedMultigraph.Hom.weakEndpoint_of_strongPathwise
#print axioms EnvLean.UnitOperationGeometry.cubeAxes_rightAngle
#print axioms EnvLean.UnitOperationGeometry.LocalOperationCells.MissingTriangle.not_threeFlag
#print axioms EnvLean.UnitOperationGeometry.closedBoundary_without_filler
#print axioms EnvLean.UnitOperationGeometry.unitLaplacian_mulVec_eq_zero_iff
#print axioms EnvLean.UnitOperationGeometry.torsion_harmonic_chain_eq_zero
