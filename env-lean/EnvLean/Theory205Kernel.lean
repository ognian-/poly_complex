import EnvLean.ThreeCellLift
import EnvLean.K7ThreeFaceClient

set_option linter.style.header false

/-!
# Theory205 higher-coherence kernel barrel

This barrel activates the reusable three-cell transport and lift-torsor
theorems together with the finite K7 incidence client.  Exact ranks of the
large external matrices remain reconstructed-exact evidence; the kernel only
uses those ranks when they are supplied as explicit hypotheses.
-/

namespace EnvLean.Theory205Kernel

inductive Lane where
  | relationKernel
  | sourceThreeFaces
  | normalizedLift
  | nativeThreeCells
  | authority
  deriving DecidableEq, Repr

def lanes : List Lane :=
  [.relationKernel, .sourceThreeFaces, .normalizedLift, .nativeThreeCells,
    .authority]

theorem lanes_length : lanes.length = 5 := rfl

/-- Every one of the 120 addressed K7 three-faces has a kernel-certified
signed boundary whose edge boundary vanishes. -/
theorem k7_boundary_square_bundle
    (face : Fin 120) (edge : K7ThreeFaceClient.Edge) :
    K7ThreeFaceClient.coefficient
      (K7ThreeFaceClient.composedBoundary face) edge = 0 :=
  K7ThreeFaceClient.boundary_square_all face edge

/-- The 435-dimensional relation count is a formal consequence of the two
finite ranks, not a formalization of the external rank computation. -/
theorem diamond_syzygy_rank_bundle
    {A B : Type} [AddCommGroup A] [Module ℚ A]
    [AddCommGroup B] [Module ℚ B]
    [FiniteDimensional ℚ A] [FiniteDimensional ℚ B]
    (boundary : A →ₗ[ℚ] B)
    (domain_rank : Module.finrank ℚ A = 780)
    (image_rank : Module.finrank ℚ (LinearMap.range boundary) = 345) :
    Module.finrank ℚ (LinearMap.ker boundary) = 435 :=
  ThreeCellLift.kernel_finrank_435 boundary domain_rank image_rank

/-- Cyclehood, free attachment, and a native receiver filler are logically
different: a closed two-chain need not lie in the native three-boundary
image. -/
theorem native_three_filler_separation :
    ∃ (boundary₂ boundary₃ : ℚ →ₗ[ℚ] ℚ) (cycle : ℚ),
      boundary₂ cycle = 0 ∧ ¬ ∃ volume, boundary₃ volume = cycle :=
  ThreeCellLift.two_cycle_without_native_three_filler

end EnvLean.Theory205Kernel

#print axioms EnvLean.Theory205Kernel.k7_boundary_square_bundle
#print axioms EnvLean.Theory205Kernel.diamond_syzygy_rank_bundle
#print axioms EnvLean.Theory205Kernel.native_three_filler_separation
