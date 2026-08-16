import EnvLean.GeometricKernelGadgets

set_option linter.style.header false

/-! # Work 93: geometric interchange boundaries

The frozen Work-85 horizontal schema type is empty, while Work 82 retains four
vertical schemas.  We expose the two resulting vacuous critical families and
keep a nonvacuous vertical/vertical boundary separately typed.  As on the AC
side, a filler is additional indexed data and is never inferred from common
endpoints.
-/

namespace EnvLean.GeometricInterchange

open BoundaryFibration
open GeometricKernelGadgets
open ArithmeticMacroball

inductive Family where
  | verticalVertical
  | horizontalHorizontal
  | verticalHorizontal
  | structuralMove
  | peiffer
  | equationCoherence
deriving DecidableEq, Repr

/-- A genuine vertical square has four typed occurrence edges and a common
literal terminal carrier. -/
structure VerticalSquare
    {environment : SimplicialCertificateReplayEnvironment}
    {sphere : ArithmeticMacroball.SemanticSphere}
    (kernel : VerticalReplayKernel environment)
    (source left right target : Carrier sphere environment) where
  leftFirst : VerticalOccurrence kernel source left
  leftSecond : VerticalOccurrence kernel left target
  rightFirst : VerticalOccurrence kernel source right
  rightSecond : VerticalOccurrence kernel right target

/-- Filler data are indexed by the exact four-edge boundary. -/
structure VerticalSquareFiller
    {environment : SimplicialCertificateReplayEnvironment}
    {sphere : ArithmeticMacroball.SemanticSphere}
    {kernel : VerticalReplayKernel environment}
    {source left right target : Carrier sphere environment}
    (boundary : VerticalSquare kernel source left right target) where
  identifier : String

/-- Both boundary routes have explicit reverse occurrences. -/
def VerticalSquare.reverseRoutes
    {environment : SimplicialCertificateReplayEnvironment}
    {sphere : ArithmeticMacroball.SemanticSphere}
    {kernel : VerticalReplayKernel environment}
    {source left right target : Carrier sphere environment}
    (boundary : VerticalSquare kernel source left right target) :
    (VerticalOccurrence kernel target left ×
      VerticalOccurrence kernel left source) ×
    (VerticalOccurrence kernel target right ×
      VerticalOccurrence kernel right source) :=
  ((boundary.leftSecond.reverse, boundary.leftFirst.reverse),
   (boundary.rightSecond.reverse, boundary.rightFirst.reverse))

/-- Horizontal/horizontal generator pairs are exactly vacuous for the frozen
empty Work-85 horizontal type. -/
theorem horizontalHorizontal_vacuous :
    IsEmpty (ULift Empty × ULift Empty) := by
  constructor
  intro pair
  exact Empty.elim pair.1.down

/-- Vertical/horizontal pairs are also vacuous, despite the nonempty vertical
registry. -/
theorem verticalHorizontal_vacuous :
    IsEmpty (VerticalSchema × ULift Empty) := by
  constructor
  intro pair
  exact Empty.elim pair.2.down

/-- The vertical registry remains the four Work-82 directions. -/
theorem vertical_registry_count : Mv.length = 4 := by
  exact Mv_length

/-- Every one of the four vertical schemas retains its named inverse. -/
theorem vertical_registry_inverse_closed (schema : VerticalSchema) :
    schema.inverse ∈ Mv := by
  exact Mv_inverse_closed schema (Mv_complete schema)

/-- A structural equation and its typed inverse form a round-trip boundary;
this still does not construct an equation-coherence filler. -/
structure EquationRoundTrip (Object : Type*) where
  source : Object
  target : Object
  forward : source = target
  reverse : target = source

theorem EquationRoundTrip.loop {Object : Type*}
    (boundary : EquationRoundTrip Object) : boundary.source = boundary.source :=
  boundary.forward.trans boundary.reverse

#print axioms VerticalSquare.reverseRoutes
#print axioms horizontalHorizontal_vacuous
#print axioms verticalHorizontal_vacuous
#print axioms vertical_registry_inverse_closed
#print axioms EquationRoundTrip.loop

end EnvLean.GeometricInterchange
