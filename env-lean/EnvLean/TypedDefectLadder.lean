import EnvLean.ColoredFactorizationFibers
import Mathlib.Tactic

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Typed defect ladders

This file isolates the chain-level mechanism used by the exact colored-to-
neutral triangle comparison.  A cycle in the neutral degree two group can be
lifted as a chain, while the boundary of that lift can retain a typed defect
one degree lower.  The generic results are representative-level statements:
they require explicit chain maps, lifts, and exactness hypotheses and do not
postulate a long exact homology sequence.

The finite specialization uses the matrices already frozen in
`ColoredFactorizationFibers`.  No native-to-Cech comparison, relative
attachment, or guarded path system is asserted to instantiate this ladder.
-/

namespace EnvLean.TypedDefectLadder

universe uC2 uC1 uC0 uN2 uN1 uN0

/-! ## A three-degree chain-map ladder -/

/-- Two three-term chain complexes and a chain map between them.  Surjectivity
and exactness are deliberately hypotheses of individual theorems rather than
fields: the structure records only the chain-level data that is actually
present. -/
structure Ladder
    (C2 : Type uC2) (C1 : Type uC1) (C0 : Type uC0)
    (N2 : Type uN2) (N1 : Type uN1) (N0 : Type uN0)
    [AddCommGroup C2] [AddCommGroup C1] [AddCommGroup C0]
    [AddCommGroup N2] [AddCommGroup N1] [AddCommGroup N0] where
  sourceD2 : C2 →+ C1
  sourceD1 : C1 →+ C0
  targetD2 : N2 →+ N1
  targetD1 : N1 →+ N0
  forget2 : C2 →+ N2
  forget1 : C1 →+ N1
  forget0 : C0 →+ N0
  sourceSquareZero : ∀ value, sourceD1 (sourceD2 value) = 0
  targetSquareZero : ∀ value, targetD1 (targetD2 value) = 0
  commutesD2 : ∀ value, forget1 (sourceD2 value) = targetD2 (forget2 value)
  commutesD1 : ∀ value, forget0 (sourceD1 value) = targetD1 (forget1 value)

namespace Ladder

variable
    {C2 : Type uC2} {C1 : Type uC1} {C0 : Type uC0}
    {N2 : Type uN2} {N1 : Type uN1} {N0 : Type uN0}
    [AddCommGroup C2] [AddCommGroup C1] [AddCommGroup C0]
    [AddCommGroup N2] [AddCommGroup N1] [AddCommGroup N0]
    (ladder : Ladder C2 C1 C0 N2 N1 N0)

/-- Degree-two chains erased by the typed-to-neutral map. -/
abbrev KernelTwo := ladder.forget2.ker

/-- Degree-one chains erased by the typed-to-neutral map. -/
abbrev KernelOne := ladder.forget1.ker

/-- Degree-zero chains erased by the typed-to-neutral map. -/
abbrev KernelZero := ladder.forget0.ker

/-- The differential induced on the literal kernels. -/
def kernelBoundary (value : ladder.KernelTwo) : ladder.KernelOne :=
  ⟨ladder.sourceD2 value.1, by
    change ladder.forget1 (ladder.sourceD2 value.1) = 0
    rw [ladder.commutesD2]
    have valueZero : ladder.forget2 value.1 = 0 := value.property
    rw [valueZero, map_zero]⟩

/-- The boundary of an explicit source lift of a closed target chain is a
literal element of the degree-one kernel. -/
def boundaryDefect (target : N2) (lift : C2)
    (isLift : ladder.forget2 lift = target)
    (targetClosed : ladder.targetD2 target = 0) : ladder.KernelOne :=
  ⟨ladder.sourceD2 lift, by
    change ladder.forget1 (ladder.sourceD2 lift) = 0
    rw [ladder.commutesD2, isLift, targetClosed]⟩

/-- A connecting defect is automatically a source cycle. -/
theorem boundaryDefect_sourceClosed (target : N2) (lift : C2)
    (isLift : ladder.forget2 lift = target)
    (targetClosed : ladder.targetD2 target = 0) :
    ladder.sourceD1
        (ladder.boundaryDefect target lift isLift targetClosed).1 = 0 :=
  ladder.sourceSquareZero lift

/-- Two lifts differ by a degree-two kernel element, and their defects differ
by its kernel boundary.  This is lift independence modulo kernel boundary,
without constructing a quotient homology object. -/
theorem boundaryDefect_sub_of_two_lifts
    (target : N2) (leftLift rightLift : C2)
    (leftIsLift : ladder.forget2 leftLift = target)
    (rightIsLift : ladder.forget2 rightLift = target)
    (targetClosed : ladder.targetD2 target = 0) :
    ladder.boundaryDefect target leftLift leftIsLift targetClosed -
        ladder.boundaryDefect target rightLift rightIsLift targetClosed =
      ladder.kernelBoundary
        ⟨leftLift - rightLift, by
          change ladder.forget2 (leftLift - rightLift) = 0
          simp only [map_sub, leftIsLift, rightIsLift, sub_self]⟩ := by
  apply Subtype.ext
  change ladder.sourceD2 leftLift - ladder.sourceD2 rightLift =
    ladder.sourceD2 (leftLift - rightLift)
  exact (map_sub ladder.sourceD2 leftLift rightLift).symm

/-- The connecting class vanishes modulo a kernel boundary exactly when the
target cycle has a source lift that is itself closed.  The right-to-left
direction constructs the kernel correction from the chosen lift. -/
theorem boundaryDefect_vanishes_iff_cycleLift
    (target : N2) (lift : C2)
    (isLift : ladder.forget2 lift = target)
    (targetClosed : ladder.targetD2 target = 0) :
    (∃ correction : ladder.KernelTwo,
        ladder.boundaryDefect target lift isLift targetClosed =
          ladder.kernelBoundary correction) ↔
      ∃ cycleLift : C2,
        ladder.sourceD2 cycleLift = 0 ∧
          ladder.forget2 cycleLift = target := by
  constructor
  · rintro ⟨correction, equality⟩
    refine ⟨lift - correction.1, ?_, ?_⟩
    · have underlying := congrArg Subtype.val equality
      change ladder.sourceD2 lift = ladder.sourceD2 correction.1 at underlying
      simp only [map_sub, underlying, sub_self]
    · have correctionZero : ladder.forget2 correction.1 = 0 := correction.property
      simp only [map_sub, isLift, correctionZero, sub_zero]
  · rintro ⟨cycleLift, cycleClosed, cycleIsLift⟩
    let correction : ladder.KernelTwo :=
      ⟨lift - cycleLift, by
        change ladder.forget2 (lift - cycleLift) = 0
        simp only [map_sub, isLift, cycleIsLift, sub_self]⟩
    refine ⟨correction, ?_⟩
    apply Subtype.ext
    change ladder.sourceD2 lift = ladder.sourceD2 (lift - cycleLift)
    simp only [map_sub, cycleClosed, sub_zero]

/-- If the source degree-two boundary is injective, a vanishing connecting
class reflects that the target cycle itself is zero.  This is the
representative-level form of injectivity of the connecting map when source
`H2` vanishes. -/
theorem target_eq_zero_of_vanishing_defect
    (sourceD2Injective : Function.Injective ladder.sourceD2)
    (target : N2) (lift : C2)
    (isLift : ladder.forget2 lift = target)
    (targetClosed : ladder.targetD2 target = 0)
    (vanishes : ∃ correction : ladder.KernelTwo,
      ladder.boundaryDefect target lift isLift targetClosed =
        ladder.kernelBoundary correction) :
    target = 0 := by
  obtain ⟨cycleLift, cycleClosed, cycleIsLift⟩ :=
    (ladder.boundaryDefect_vanishes_iff_cycleLift
      target lift isLift targetClosed).mp vanishes
  have cycleZero : cycleLift = 0 := by
    apply sourceD2Injective
    simpa using cycleClosed
  rw [cycleZero, map_zero] at cycleIsLift
  exact cycleIsLift.symm

/-- Injectivity in degree zero reflects that every degree-one kernel chain is
a source cycle. -/
theorem kernelOne_sourceClosed_of_forget0_injective
    (forget0Injective : Function.Injective ladder.forget0)
    (value : ladder.KernelOne) :
    ladder.sourceD1 value.1 = 0 := by
  apply forget0Injective
  rw [map_zero, ladder.commutesD1]
  have valueZero : ladder.forget1 value.1 = 0 := value.property
  rw [valueZero, map_zero]

/-- A kernel cycle which is a source boundary is literally the connecting
defect of the image of the chosen filling chain.  This is exactness at the
kernel term, stated without a homology quotient. -/
theorem sourceBoundary_in_kernel_is_boundaryDefect
    (value : ladder.KernelOne) (filling : C2)
    (fills : ladder.sourceD2 filling = value.1) :
    ∃ targetClosed : ladder.targetD2 (ladder.forget2 filling) = 0,
      ladder.boundaryDefect (ladder.forget2 filling) filling rfl targetClosed =
        value := by
  have closed : ladder.targetD2 (ladder.forget2 filling) = 0 := by
    rw [← ladder.commutesD2, fills]
    exact value.property
  refine ⟨closed, ?_⟩
  apply Subtype.ext
  exact fills

/-- If every closed target one-chain is a target boundary and degree two is
surjective, every closed source one-chain differs from a kernel cycle by a
source boundary.  This is the representative-level exactness calculation
used to identify source `H1` with a connecting cokernel. -/
theorem sourceCycle_reducesToKernel
    (targetOneExact : ∀ value : N1, ladder.targetD1 value = 0 →
      ∃ filling : N2, ladder.targetD2 filling = value)
    (forget2Surjective : Function.Surjective ladder.forget2)
    (sourceCycle : C1) (sourceClosed : ladder.sourceD1 sourceCycle = 0) :
    ∃ filling : C2, ∃ remainder : ladder.KernelOne,
      ladder.sourceD1 remainder.1 = 0 ∧
        sourceCycle = remainder.1 + ladder.sourceD2 filling := by
  have targetClosed : ladder.targetD1 (ladder.forget1 sourceCycle) = 0 := by
    rw [← ladder.commutesD1, sourceClosed, map_zero]
  obtain ⟨targetFilling, targetBoundary⟩ :=
    targetOneExact (ladder.forget1 sourceCycle) targetClosed
  obtain ⟨sourceFilling, sourceFillsTarget⟩ :=
    forget2Surjective targetFilling
  let remainderValue := sourceCycle - ladder.sourceD2 sourceFilling
  have remainderForgotten : ladder.forget1 remainderValue = 0 := by
    simp only [remainderValue, map_sub, ladder.commutesD2,
      sourceFillsTarget, targetBoundary, sub_self]
  let remainder : ladder.KernelOne :=
    ⟨remainderValue, remainderForgotten⟩
  refine ⟨sourceFilling, remainder, ?_, ?_⟩
  · simp [remainder, remainderValue, sourceClosed, ladder.sourceSquareZero]
  · simp [remainder, remainderValue]

end Ladder

/-! ## The exact Work-144 colored-to-neutral triangle -/

open ColoredFactorizationFibers

abbrev ZVector := ColoredFactorizationFibers.IntegralVector

private def coloredD2Hom : ZVector 3 →+ ZVector 9 where
  toFun := coloredD2
  map_zero' := by
    funext index
    fin_cases index <;> simp [coloredD2]
  map_add' left right := by
    funext index
    fin_cases index <;> simp [coloredD2] <;> ring

private def coloredD1Hom : ZVector 9 →+ ZVector 5 where
  toFun := coloredD1
  map_zero' := by
    funext index
    fin_cases index <;> simp [coloredD1]
  map_add' left right := by
    funext index
    fin_cases index <;> simp [coloredD1] <;> ring

private def neutralD2Hom : ZVector 3 →+ ZVector 6 where
  toFun := neutralD2
  map_zero' := by
    funext index
    fin_cases index <;> simp [neutralD2]
  map_add' left right := by
    funext index
    fin_cases index <;> simp [neutralD2] <;> ring

private def neutralD1Hom : ZVector 6 →+ ZVector 5 where
  toFun := neutralD1
  map_zero' := by
    funext index
    fin_cases index <;> simp [neutralD1]
  map_add' left right := by
    funext index
    fin_cases index <;> simp [neutralD1] <;> ring

private def forgetTriangleOneHom : ZVector 9 →+ ZVector 6 where
  toFun := forgetTriangleOne
  map_zero' := by
    funext index
    fin_cases index <;> simp [forgetTriangleOne]
  map_add' left right := by
    funext index
    fin_cases index <;> simp [forgetTriangleOne] <;> ring

/-- The imported colored and neutral matrices, bundled as the exact generic
ladder.  Degrees zero and two are identities; degree one adds the three
terminal parallel pairs and preserves the last three coordinates. -/
def triangleLadder :
    Ladder (ZVector 3) (ZVector 9) (ZVector 5)
      (ZVector 3) (ZVector 6) (ZVector 5) where
  sourceD2 := coloredD2Hom
  sourceD1 := coloredD1Hom
  targetD2 := neutralD2Hom
  targetD1 := neutralD1Hom
  forget2 := AddMonoidHom.id _
  forget1 := forgetTriangleOneHom
  forget0 := AddMonoidHom.id _
  sourceSquareZero := colored_boundary_square_zero
  targetSquareZero := neutral_boundary_square_zero
  commutesD2 := forgetTriangleOne_commutes_d2
  commutesD1 := fun value => (forgetTriangleOne_commutes_d1 value).symm

/-- Literal display of the degree-one pair-sum matrix. -/
theorem triangle_forget_one_matrix (value : ZVector 9) :
    triangleLadder.forget1 value =
      ![value 0 + value 1, value 2 + value 3, value 4 + value 5,
        value 6, value 7, value 8] :=
  rfl

/-- The degree-one pair-sum projection is onto; together with the identity
maps in degrees zero and two this supplies the degreewise-surjective row of
the finite defect ladder. -/
theorem forgetTriangleOne_surjective :
    Function.Surjective forgetTriangleOne := by
  intro value
  refine ⟨![value 0, 0, value 1, 0, value 2, 0,
    value 3, value 4, value 5], ?_⟩
  funext index
  fin_cases index <;> simp [forgetTriangleOne]

theorem triangle_forget_two_surjective :
    Function.Surjective triangleLadder.forget2 := by
  intro value
  exact ⟨value, rfl⟩

theorem triangle_forget_zero_surjective :
    Function.Surjective triangleLadder.forget0 := by
  intro value
  exact ⟨value, rfl⟩

/-- The literal kernel vanishes in degree two because forgetting there is the
identity. -/
theorem triangle_kernelTwo_eq_zero
    (value : triangleLadder.KernelTwo) : value = 0 := by
  apply Subtype.ext
  have erased : triangleLadder.forget2 value.1 = 0 := value.property
  exact erased

/-- The literal kernel also vanishes in degree zero. -/
theorem triangle_kernelZero_eq_zero
    (value : triangleLadder.KernelZero) : value = 0 := by
  apply Subtype.ext
  have erased : triangleLadder.forget0 value.1 = 0 := value.property
  exact erased

/-- Coordinates in the saturated kernel basis `(A,B,C)`. -/
def kernelCoordinates (value : ZVector 9) : ZVector 3 :=
  ![value 0, value 2, value 4]

/-- The integral combination `a A + b B + c C`, displayed coordinatewise. -/
def kernelCombination (coefficients : ZVector 3) : ZVector 9 :=
  ![coefficients 0, -coefficients 0,
    coefficients 1, -coefficients 1,
    coefficients 2, -coefficients 2, 0, 0, 0]

theorem kernelCombination_eq_ABC (coefficients : ZVector 3) :
    kernelCombination coefficients =
      coefficients 0 • coloredH1A + coefficients 1 • coloredH1B +
        coefficients 2 • coloredH1C := by
  funext index
  fin_cases index <;>
    simp [kernelCombination, coloredH1A, coloredH1B, coloredH1C]

theorem kernelCombination_forgotten_zero (coefficients : ZVector 3) :
    forgetTriangleOne (kernelCombination coefficients) = 0 := by
  funext index
  fin_cases index <;>
    simp [forgetTriangleOne, kernelCombination]

theorem forgotten_zero_decomposes_in_ABC (value : ZVector 9)
    (forgotten : forgetTriangleOne value = 0) :
    value = kernelCombination (kernelCoordinates value) := by
  have pair0 := congrFun forgotten 0
  have pair1 := congrFun forgotten 1
  have pair2 := congrFun forgotten 2
  have last0 := congrFun forgotten 3
  have last1 := congrFun forgotten 4
  have last2 := congrFun forgotten 5
  simp [forgetTriangleOne] at pair0 pair1 pair2 last0 last1 last2
  funext index
  fin_cases index <;>
    simp [kernelCombination, kernelCoordinates] <;> omega

theorem kernelCombination_injective : Function.Injective kernelCombination := by
  intro left right equality
  funext index
  fin_cases index
  · simpa [kernelCombination] using congrFun equality 0
  · simpa [kernelCombination] using congrFun equality 2
  · simpa [kernelCombination] using congrFun equality 4

/-- `A,B,C` are a unique saturated integral basis of the literal degree-one
kernel. -/
theorem forgetTriangleOne_kernel_basis (value : ZVector 9) :
    forgetTriangleOne value = 0 ↔
      ∃! coefficients : ZVector 3, value = kernelCombination coefficients := by
  constructor
  · intro forgotten
    refine ⟨kernelCoordinates value,
      forgotten_zero_decomposes_in_ABC value forgotten, ?_⟩
    intro coefficients equality
    apply kernelCombination_injective
    rw [← equality]
    exact forgotten_zero_decomposes_in_ABC value forgotten
  · rintro ⟨coefficients, equality, _⟩
    rw [equality]
    exact kernelCombination_forgotten_zero coefficients

theorem kernelCombination_colored_closed (coefficients : ZVector 3) :
    coloredD1 (kernelCombination coefficients) = 0 := by
  funext index
  fin_cases index <;> simp [coloredD1, kernelCombination]

/-- The colored degree-two boundary is injective: coordinates `0`, `1`, and
`3` of its output recover all three input coordinates. -/
theorem coloredD2_injective : Function.Injective coloredD2 := by
  intro left right equality
  funext index
  fin_cases index
  · simpa [coloredD2] using congrFun equality 0
  · simpa [coloredD2] using congrFun equality 1
  · simpa [coloredD2] using congrFun equality 3

/-- Every closed neutral degree-one chain is a neutral boundary.  This is the
explicit representative calculation behind neutral `H1=0`. -/
theorem neutral_one_cycle_is_boundary (value : ZVector 6)
    (closed : neutralD1 value = 0) :
    ∃ filling : ZVector 3, neutralD2 filling = value := by
  have total := congrFun closed 0
  have branch0 := congrFun closed 1
  have branch1 := congrFun closed 2
  have branch2 := congrFun closed 3
  simp [neutralD1] at total branch0 branch1 branch2
  refine ⟨![0, value 0, value 1], ?_⟩
  funext index
  fin_cases index <;> simp [neutralD2] <;> omega

/-- Consequently every colored one-cycle is represented, modulo a colored
boundary, by a unique-coordinate chain in the literal `(A,B,C)` kernel. -/
theorem colored_cycle_reduces_to_kernelCombination (value : ZVector 9)
    (closed : coloredD1 value = 0) :
    ∃ filling : ZVector 3, ∃ coefficients : ZVector 3,
      value = kernelCombination coefficients + coloredD2 filling := by
  obtain ⟨filling, remainder, _, decomposition⟩ :=
    triangleLadder.sourceCycle_reducesToKernel
      neutral_one_cycle_is_boundary triangle_forget_two_surjective value closed
  have remainderForgotten : forgetTriangleOne remainder.1 = 0 :=
    remainder.property
  obtain ⟨coefficients, remainderCoordinates, _⟩ :=
    (forgetTriangleOne_kernel_basis remainder.1).mp remainderForgotten
  refine ⟨filling, coefficients, ?_⟩
  rw [decomposition, remainderCoordinates]
  rfl

/-- The chosen neutral top generator is closed. -/
theorem neutral_top_generator_closed :
    neutralD2 triangleTopCombination = 0 := by
  decide

/-- The lift-boundary calculation fixing the connecting-map sign:
`q=(1,-1,1)` maps to `A-B+C`, not to an inferred rank difference. -/
theorem triangle_connecting_defect_exact :
    coloredD2 triangleTopCombination =
      coloredH1A - coloredH1B + coloredH1C := by
  rw [triangleTopCombination_boundary, coloredTopBoundary_relation]

/-- Coordinates of the connecting defect in the ordered basis `(A,B,C)`. -/
def connectingColumn : ZVector 3 := ![1, -1, 1]

/-- The quotient coordinates in the ordered surviving basis `([B],[C])`.
Its displayed matrix is `[[1,1,0],[-1,0,1]]`. -/
def quotientCoordinates (value : ZVector 3) : ZVector 2 :=
  ![value 0 + value 1, -value 0 + value 2]

theorem connectingColumn_is_q : connectingColumn = triangleTopCombination := by
  rfl

theorem kernelCombination_connectingColumn :
    kernelCombination connectingColumn =
      coloredH1A - coloredH1B + coloredH1C := by
  decide

/-- The generic lift-boundary construction specializes to the exact column
`D=(1,-1,1)` in the saturated `(A,B,C)` kernel basis. -/
def triangleTopDefect : triangleLadder.KernelOne :=
  triangleLadder.boundaryDefect triangleTopCombination
    triangleTopCombination rfl neutral_top_generator_closed

theorem triangleTopDefect_value :
    triangleTopDefect.1 = kernelCombination connectingColumn := by
  change coloredD2 triangleTopCombination = kernelCombination connectingColumn
  rw [triangle_connecting_defect_exact, kernelCombination_connectingColumn]

theorem quotient_connecting_zero :
    quotientCoordinates connectingColumn = 0 := by
  decide

theorem quotientCoordinates_surjective :
    Function.Surjective quotientCoordinates := by
  intro value
  refine ⟨![0, value 0, value 1], ?_⟩
  funext index
  fin_cases index <;> simp [quotientCoordinates]

/-- Integral multiples of the primitive connecting column. -/
def connectingMultiple (coefficient : Int) : ZVector 3 :=
  ![coefficient, -coefficient, coefficient]

/-- The neutral degree-two kernel consists exactly of the multiples of the
chosen oriented generator `q=(1,-1,1)`. -/
theorem neutralD2_kernel_eq_q_multiples (value : ZVector 3) :
    neutralD2 value = 0 ↔
      ∃ coefficient : Int, value = connectingMultiple coefficient := by
  constructor
  · intro equality
    have first := congrFun equality 0
    have second := congrFun equality 1
    simp [neutralD2] at first second
    refine ⟨value 0, ?_⟩
    funext index
    fin_cases index <;> simp [connectingMultiple] <;> omega
  · rintro ⟨coefficient, rfl⟩
    funext index
    fin_cases index <;> simp [neutralD2, connectingMultiple]

theorem coloredD2_connectingMultiple (coefficient : Int) :
    coloredD2 (connectingMultiple coefficient) =
      kernelCombination (connectingMultiple coefficient) := by
  funext index
  fin_cases index <;>
    simp [coloredD2, connectingMultiple, kernelCombination]

/-- Exactness of `Z --D--> Z^3 --Q--> Z^2`: the kernel of `Q` is precisely
the image of the connecting column. -/
theorem quotient_kernel_eq_connecting_image (value : ZVector 3) :
    quotientCoordinates value = 0 ↔
      ∃ coefficient : Int, value = connectingMultiple coefficient := by
  constructor
  · intro equality
    have first := congrFun equality 0
    have second := congrFun equality 1
    simp [quotientCoordinates] at first second
    refine ⟨value 0, ?_⟩
    funext index
    fin_cases index <;> simp [connectingMultiple] <;> omega
  · rintro ⟨coefficient, rfl⟩
    funext index
    fin_cases index <;>
      simp [quotientCoordinates, connectingMultiple]

/-- Among literal kernel chains, the colored boundaries are exactly the
multiples of `A-B+C`. -/
theorem kernelCombination_is_boundary_iff_connecting_image
    (coefficients : ZVector 3) :
    (∃ filling : ZVector 3,
        coloredD2 filling = kernelCombination coefficients) ↔
      ∃ coefficient : Int,
        coefficients = connectingMultiple coefficient := by
  constructor
  · rintro ⟨filling, fills⟩
    have neutralZero : neutralD2 filling = 0 := by
      rw [← forgetTriangleOne_commutes_d2, fills]
      exact kernelCombination_forgotten_zero coefficients
    obtain ⟨coefficient, fillingCoordinates⟩ :=
      (neutralD2_kernel_eq_q_multiples filling).mp neutralZero
    refine ⟨coefficient, ?_⟩
    apply kernelCombination_injective
    calc
      kernelCombination coefficients = coloredD2 filling := fills.symm
      _ = coloredD2 (connectingMultiple coefficient) := by
        rw [fillingCoordinates]
      _ = kernelCombination (connectingMultiple coefficient) :=
        coloredD2_connectingMultiple coefficient
  · rintro ⟨coefficient, rfl⟩
    exact ⟨connectingMultiple coefficient,
      coloredD2_connectingMultiple coefficient⟩

/-- The displayed quotient matrix kills exactly the colored boundary
relation.  This is the direct representative-level calculation replacing a
heavy construction of the long exact sequence. -/
theorem kernelCombination_is_boundary_iff_quotient_zero
    (coefficients : ZVector 3) :
    (∃ filling : ZVector 3,
        coloredD2 filling = kernelCombination coefficients) ↔
      quotientCoordinates coefficients = 0 :=
  (kernelCombination_is_boundary_iff_connecting_image coefficients).trans
    (quotient_kernel_eq_connecting_image coefficients).symm

/-- A convenient certificate of integral primitivity: projection to the
first coordinate sends the connecting column to `1`. -/
def firstCoordinate : ZVector 3 →+ Int where
  toFun := fun value => value 0
  map_zero' := rfl
  map_add' _ _ := rfl

def IsPrimitive (value : ZVector 3) : Prop :=
  ∃ functional : ZVector 3 →+ Int, functional value = 1

theorem firstCoordinate_connectingColumn :
    firstCoordinate connectingColumn = 1 := by
  rfl

theorem connectingColumn_primitive : IsPrimitive connectingColumn :=
  ⟨firstCoordinate, firstCoordinate_connectingColumn⟩

/-! ## Why doubling the relation would change the integral answer -/

def doubledConnectingMultiple (coefficient : Int) : ZVector 3 :=
  ![2 * coefficient, -2 * coefficient, 2 * coefficient]

def doubledConnectingColumn : ZVector 3 := ![2, -2, 2]

theorem doubledConnectingColumn_eq_twice :
    doubledConnectingColumn = (2 : Int) • connectingColumn := by
  decide

theorem doubledConnectingColumn_not_primitive :
    ¬ IsPrimitive doubledConnectingColumn := by
  rintro ⟨functional, equality⟩
  rw [doubledConnectingColumn_eq_twice, map_zsmul] at equality
  have parityContradiction :
      2 * functional connectingColumn = 1 := by
    simpa using equality
  omega

/-- The primitive column is not an integral multiple of the doubled column. -/
theorem connectingColumn_not_in_doubled_image :
    ¬ ∃ coefficient : Int,
      connectingColumn = doubledConnectingMultiple coefficient := by
  rintro ⟨coefficient, equality⟩
  have first := congrFun equality 0
  simp [connectingColumn, doubledConnectingMultiple] at first
  omega

/-- Twice the primitive column is in the doubled image.  Together with the
previous theorem this is the explicit order-two quotient witness; it warns
that rational rank alone cannot distinguish the primitive and doubled
attachments. -/
theorem twice_connectingColumn_in_doubled_image :
    ∃ coefficient : Int,
      (2 : Int) • connectingColumn = doubledConnectingMultiple coefficient := by
  refine ⟨1, ?_⟩
  funext index
  fin_cases index <;>
    simp [connectingColumn, doubledConnectingMultiple]

end EnvLean.TypedDefectLadder
