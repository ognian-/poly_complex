import Mathlib

set_option linter.style.header false

/-!
# Work 109: collared zero-Pachner theorem layer

This file records two independent abstract facts needed by the proposed
collared zero-Pachner branch.

First, it packages the finite count data of a triangulated two-sphere and the
exact recurrence for the boundary of an `n`-gonal bipyramid.  The associated
path-length object is only a symbolic budget: it says that the `n = 3` profile
has total length three and every profile with `n >= 4` has total length
`n + 1`.  It does not construct a geometric path.

Second, it exposes a relative disk/cone replacement theorem through an
explicit adapter.  Its premises include a common oriented boundary, one
common collar lying on that boundary, and literal source and target
sector--complement intersections equal to that collar.  No adapter is
constructed for arbitrary PL disks or cones, and none of these premises is
inferred from untyped topology.
-/

namespace EnvLean.CollaredZeroPachner

/-! ## Finite triangulated two-sphere count data -/

/-- Finite numerical data expected of a closed triangulated two-sphere.

The two stored equations are Euler's relation and the triangle/edge incidence
relation.  This is count data, not a recognizer or a realization theorem for
an arbitrary simplicial complex. -/
structure TriangulatedSphereCounts where
  vertices : ℕ
  edges : ℕ
  faces : ℕ
  euler : vertices + faces = edges + 2
  triangularIncidence : 3 * faces = 2 * edges

namespace TriangulatedSphereCounts

/-- Adding one equatorial sector to a triangulated bipyramid adds one vertex,
three edges, and two triangular faces.  The two sphere count equations are
preserved abstractly. -/
def addBipyramidSector (counts : TriangulatedSphereCounts) :
    TriangulatedSphereCounts where
  vertices := counts.vertices + 1
  edges := counts.edges + 3
  faces := counts.faces + 2
  euler := by
    have sphereEuler := counts.euler
    omega
  triangularIncidence := by
    have incidence := counts.triangularIncidence
    omega

/-- Equality of count certificates is determined by the three numerical
fields; the equation proofs are propositionally irrelevant. -/
@[ext] theorem ext (left right : TriangulatedSphereCounts)
    (vertices : left.vertices = right.vertices)
    (edges : left.edges = right.edges)
    (faces : left.faces = right.faces) :
    left = right := by
  cases left
  cases right
  simp_all

@[simp] theorem addBipyramidSector_vertices
    (counts : TriangulatedSphereCounts) :
    counts.addBipyramidSector.vertices = counts.vertices + 1 := by
  rfl

@[simp] theorem addBipyramidSector_edges
    (counts : TriangulatedSphereCounts) :
    counts.addBipyramidSector.edges = counts.edges + 3 := by
  rfl

@[simp] theorem addBipyramidSector_faces
    (counts : TriangulatedSphereCounts) :
    counts.addBipyramidSector.faces = counts.faces + 2 := by
  rfl

end TriangulatedSphereCounts

/-- Exact count certificate for the boundary of the `n`-gonal bipyramid.

Geometrically the intended range is `n >= 3`; the two numerical identities
hold for every natural `n`, so the lower-bound hypothesis is retained only by
the theorems that interpret the symbolic reduction profile. -/
def bipyramidCounts (n : ℕ) : TriangulatedSphereCounts where
  vertices := n + 2
  edges := 3 * n
  faces := 2 * n
  euler := by
    omega
  triangularIncidence := by
    omega

@[simp] theorem bipyramidCounts_vertices (n : ℕ) :
    (bipyramidCounts n).vertices = n + 2 := by
  rfl

@[simp] theorem bipyramidCounts_edges (n : ℕ) :
    (bipyramidCounts n).edges = 3 * n := by
  rfl

@[simp] theorem bipyramidCounts_faces (n : ℕ) :
    (bipyramidCounts n).faces = 2 * n := by
  rfl

/-- The all-`n` bipyramid recurrence at the level of finite sphere counts. -/
theorem bipyramidCounts_recurrence (n : ℕ) :
    bipyramidCounts (n + 1) =
      (bipyramidCounts n).addBipyramidSector := by
  apply TriangulatedSphereCounts.ext <;>
    simp [bipyramidCounts, TriangulatedSphereCounts.addBipyramidSector] <;>
    omega

/-- The Work-80 face-centre refinement has three boundary triangles, hence
three canonical-cone tetrahedra, for each triangular semantic face. -/
def bipyramidCarrierTetrahedra (n : ℕ) : ℕ :=
  6 * n

@[simp] theorem bipyramidCarrierTetrahedra_recurrence (n : ℕ) :
    bipyramidCarrierTetrahedra (n + 1) =
      bipyramidCarrierTetrahedra n + 6 := by
  simp [bipyramidCarrierTetrahedra]
  omega

/-- Every later bipyramid in a size-decreasing reduction has no more
canonical-carrier tetrahedra than the input. -/
theorem bipyramidCarrierTetrahedra_mono {m n : ℕ} (bounded : m ≤ n) :
    bipyramidCarrierTetrahedra m ≤ bipyramidCarrierTetrahedra n := by
  simp [bipyramidCarrierTetrahedra]
  omega

/-! ## Symbolic collared path-length profile -/

/-- The three separately audited portions of the proposed symbolic path.

For `n = 3` no collar-opening step is charged.  For `n >= 4`, one opening
step precedes `n - 3` sector reductions.  The terminal three-step profile is
common to both branches.  These numbers do not assert that the corresponding
geometric moves or collar hypotheses exist. -/
structure SymbolicPathProfile where
  collarOpeningSteps : ℕ
  sectorReductionSteps : ℕ
  terminalSteps : ℕ
deriving DecidableEq, Repr

namespace SymbolicPathProfile

def total (profile : SymbolicPathProfile) : ℕ :=
  profile.collarOpeningSteps +
    profile.sectorReductionSteps +
      profile.terminalSteps

end SymbolicPathProfile

def bipyramidSymbolicPathProfile (n : ℕ) : SymbolicPathProfile where
  collarOpeningSteps := if n = 3 then 0 else 1
  sectorReductionSteps := n - 3
  terminalSteps := 3

def bipyramidSymbolicTotalLength (n : ℕ) : ℕ :=
  (bipyramidSymbolicPathProfile n).total

@[simp] theorem bipyramidSymbolicTotalLength_three :
    bipyramidSymbolicTotalLength 3 = 3 := by
  decide

theorem bipyramidSymbolicTotalLength_of_four_le
    {n : ℕ} (atLeastFour : 4 ≤ n) :
    bipyramidSymbolicTotalLength n = n + 1 := by
  have notThree : n ≠ 3 := by
    omega
  simp [bipyramidSymbolicTotalLength, bipyramidSymbolicPathProfile,
    SymbolicPathProfile.total, notThree]
  omega

/-- Combined symbolic formula on the geometrically intended range. -/
theorem bipyramidSymbolicTotalLength_of_three_le
    {n : ℕ} (atLeastThree : 3 ≤ n) :
    bipyramidSymbolicTotalLength n =
      if n = 3 then 3 else n + 1 := by
  by_cases isThree : n = 3
  · subst n
    simp
  · have atLeastFour : 4 ≤ n := by
      omega
    simp [isThree, bipyramidSymbolicTotalLength_of_four_le atLeastFour]

/-! ## Conditional lower-bound accounting -/

/-- Counts of the only move effects used by the v3 shortest-path argument.

`births` and `deletions` are zero-labelled `Z13` and `Z31` steps,
`topologyPreserving` counts `Z22` steps, and `relabels` counts the inherited
one-bit tetrahedral relabellings.  Geometry supplies the balance and opening
hypotheses to the arithmetic lemmas below. -/
structure SymbolicMoveAccounting where
  births : ℕ
  deletions : ℕ
  topologyPreserving : ℕ
  relabels : ℕ

namespace SymbolicMoveAccounting

def total (accounting : SymbolicMoveAccounting) : ℕ :=
  accounting.births + accounting.deletions +
    accounting.topologyPreserving + accounting.relabels

end SymbolicMoveAccounting

/-- For the triangular bipyramid, vertex balance and the two required label
changes force at least three steps. -/
theorem triangularBipyramid_lowerBound
    (accounting : SymbolicMoveAccounting)
    (vertexBalance : accounting.deletions = accounting.births + 1)
    (twoRelabels : 2 ≤ accounting.relabels) :
    3 ≤ accounting.total := by
  simp [SymbolicMoveAccounting.total]
  omega

/-- For `n >= 4`, reducing `n+2` vertices to four requires `n-2` net
deletions.  Since the initial bipyramid has no degree-three vertex, geometry
must additionally supply at least one birth or topology-preserving opening
step.  Together with two required relabellings this forces `n+1` steps.

The no-initial-deletion statement is deliberately a hypothesis here; it is a
local link fact checked by the executable geometric certificate. -/
theorem bipyramid_lowerBound_of_four_le
    {n : ℕ} (atLeastFour : 4 ≤ n)
    (accounting : SymbolicMoveAccounting)
    (vertexBalance :
      accounting.deletions = accounting.births + (n - 2))
    (openingRequired :
      1 ≤ accounting.births + accounting.topologyPreserving)
    (twoRelabels : 2 ≤ accounting.relabels) :
    n + 1 ≤ accounting.total := by
  simp [SymbolicMoveAccounting.total]
  omega

/-! ## Abstract relative disk/cone replacement -/

universe uDisk uBoundary uCollar uSector uComplement uCone

/-- The typed operations whose outputs must be compared literally before a
relative replacement theorem can be invoked.

`sectorComplementIntersection` is intentionally supplied by the chosen
geometric model.  The present file does not define intersection for arbitrary
PL subspaces. -/
structure RelativeDiskConeGeometry
    (Disk : Type uDisk)
    (OrientedBoundary : Type uBoundary)
    (Collar : Type uCollar)
    (Sector : Type uSector)
    (Complement : Type uComplement)
    (Cone : Type uCone) where
  orientedBoundary : Disk → OrientedBoundary
  collar : Disk → Collar
  collarLiesOnBoundary : Collar → OrientedBoundary → Prop
  sectorComplementIntersection : Sector → Complement → Collar
  cone : Disk → Cone

/-- Literal source, target, and unchanged-complement data for one proposed
relative replacement. -/
structure RelativeDiskConeDatum
    (Disk : Type uDisk)
    (OrientedBoundary : Type uBoundary)
    (Collar : Type uCollar)
    (Sector : Type uSector)
    (Complement : Type uComplement) where
  sourceDisk : Disk
  targetDisk : Disk
  commonOrientedBoundary : OrientedBoundary
  commonCollar : Collar
  sourceSector : Sector
  targetSector : Sector
  fixedComplement : Complement

/-- Every geometric premise that the abstract replacement adapter consumes.

In particular, equality of the two boundary values alone does not synthesize
a collar, and sharing a collar name does not synthesize either exact
sector--complement intersection. -/
structure RelativeDiskConePremises
    {Disk : Type uDisk}
    {OrientedBoundary : Type uBoundary}
    {Collar : Type uCollar}
    {Sector : Type uSector}
    {Complement : Type uComplement}
    {Cone : Type uCone}
    (geometry : RelativeDiskConeGeometry Disk OrientedBoundary Collar Sector
      Complement Cone)
    (datum : RelativeDiskConeDatum Disk OrientedBoundary Collar Sector
      Complement) : Prop where
  sourceBoundaryExact :
    geometry.orientedBoundary datum.sourceDisk =
      datum.commonOrientedBoundary
  targetBoundaryExact :
    geometry.orientedBoundary datum.targetDisk =
      datum.commonOrientedBoundary
  sourceCollarExact :
    geometry.collar datum.sourceDisk = datum.commonCollar
  targetCollarExact :
    geometry.collar datum.targetDisk = datum.commonCollar
  commonCollarLiesOnBoundary :
    geometry.collarLiesOnBoundary datum.commonCollar
      datum.commonOrientedBoundary
  sourceSectorComplementExact :
    geometry.sectorComplementIntersection datum.sourceSector
      datum.fixedComplement = datum.commonCollar
  targetSectorComplementExact :
    geometry.sectorComplementIntersection datum.targetSector
      datum.fixedComplement = datum.commonCollar

/-- An external theorem adapter for the chosen disk/cone model.

An inhabitant must supply the actual relative replacement implication.  This
file deliberately supplies no universal inhabitant. -/
structure RelativeConeReplacementAdapter
    {Disk : Type uDisk}
    {OrientedBoundary : Type uBoundary}
    {Collar : Type uCollar}
    {Sector : Type uSector}
    {Complement : Type uComplement}
    {Cone : Type uCone}
    (geometry : RelativeDiskConeGeometry Disk OrientedBoundary Collar Sector
      Complement Cone) where
  RelativeReplacement : Cone → Cone → Prop
  replaceOfExactRelativeData :
    ∀ datum : RelativeDiskConeDatum Disk OrientedBoundary Collar Sector
        Complement,
      RelativeDiskConePremises geometry datum →
        RelativeReplacement (geometry.cone datum.sourceDisk)
          (geometry.cone datum.targetDisk)

/-- Abstract relative disk/cone replacement with every collar premise visible.

The theorem only packages the seven supplied geometric hypotheses for the
supplied adapter.  It does not prove that arbitrary PL disks have a common
oriented boundary or collar, does not compute an intersection, and does not
construct a ball-preserving replacement adapter. -/
theorem relativeDiskConeReplacement
    {Disk : Type uDisk}
    {OrientedBoundary : Type uBoundary}
    {Collar : Type uCollar}
    {Sector : Type uSector}
    {Complement : Type uComplement}
    {Cone : Type uCone}
    (geometry : RelativeDiskConeGeometry Disk OrientedBoundary Collar Sector
      Complement Cone)
    (adapter : RelativeConeReplacementAdapter geometry)
    (datum : RelativeDiskConeDatum Disk OrientedBoundary Collar Sector
      Complement)
    (sourceBoundaryExact :
      geometry.orientedBoundary datum.sourceDisk =
        datum.commonOrientedBoundary)
    (targetBoundaryExact :
      geometry.orientedBoundary datum.targetDisk =
        datum.commonOrientedBoundary)
    (sourceCollarExact :
      geometry.collar datum.sourceDisk = datum.commonCollar)
    (targetCollarExact :
      geometry.collar datum.targetDisk = datum.commonCollar)
    (commonCollarLiesOnBoundary :
      geometry.collarLiesOnBoundary datum.commonCollar
        datum.commonOrientedBoundary)
    (sourceSectorComplementExact :
      geometry.sectorComplementIntersection datum.sourceSector
        datum.fixedComplement = datum.commonCollar)
    (targetSectorComplementExact :
      geometry.sectorComplementIntersection datum.targetSector
        datum.fixedComplement = datum.commonCollar) :
    adapter.RelativeReplacement (geometry.cone datum.sourceDisk)
      (geometry.cone datum.targetDisk) := by
  exact adapter.replaceOfExactRelativeData datum
    { sourceBoundaryExact := sourceBoundaryExact
      targetBoundaryExact := targetBoundaryExact
      sourceCollarExact := sourceCollarExact
      targetCollarExact := targetCollarExact
      commonCollarLiesOnBoundary := commonCollarLiesOnBoundary
      sourceSectorComplementExact := sourceSectorComplementExact
      targetSectorComplementExact := targetSectorComplementExact }

end EnvLean.CollaredZeroPachner
