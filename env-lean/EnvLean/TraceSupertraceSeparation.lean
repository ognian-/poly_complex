import EnvLean.ClaimAuthority
import Mathlib.Algebra.Star.Prod
import Mathlib.LinearAlgebra.Trace

set_option linter.style.header false

/-!
# Positive trace versus Lefschetz supertrace

The common comparison object is a finite signed graded trace packet.  Its
trace polynomial specializes at `1` to the unsigned total trace and at `-1`
to the Lefschetz supertrace.  These two specializations cannot be identified
in general: a faithful positive trace is strictly positive on the unit of a
nonzero unital star ring, whereas the supertrace of one even and one odd copy
of the identity is zero.

This module proves that algebraic separator.  It does not claim a Lefschetz
fixed-point theorem, construct cohomology, or construct an analytic
completion.
-/

namespace EnvLean.TraceSupertraceSeparation

open scoped BigOperators

/-! ## The signed graded comparison envelope -/

/-- Component traces together with their cohomological degrees. -/
@[ext] structure SignedGradedTrace (ι : Type*) (R : Type*) where
  degree : ι → Nat
  componentTrace : ι → R

namespace SignedGradedTrace

variable {ι R : Type*} [Fintype ι] [CommRing R]

/-- Forget degree and sum every component with positive sign. -/
noncomputable def totalTrace (packet : SignedGradedTrace ι R) : R :=
  ∑ i, packet.componentTrace i

/-- Retain parity and take the alternating trace. -/
noncomputable def supertrace (packet : SignedGradedTrace ι R) : R :=
  ∑ i, (-1 : R) ^ packet.degree i * packet.componentTrace i

/-- The trace polynomial retains the full integer degree rather than only its
parity. -/
noncomputable def tracePolynomial
    (packet : SignedGradedTrace ι R) : Polynomial R :=
  ∑ i, Polynomial.monomial (packet.degree i) (packet.componentTrace i)

/-- Unsigned totalization is evaluation of the trace polynomial at `1`. -/
theorem eval_tracePolynomial_one (packet : SignedGradedTrace ι R) :
    Polynomial.eval 1 packet.tracePolynomial = packet.totalTrace := by
  rw [tracePolynomial, Polynomial.eval_finsetSum]
  simp [totalTrace]

/-- Lefschetz totalization is evaluation of the trace polynomial at `-1`. -/
theorem eval_tracePolynomial_neg_one (packet : SignedGradedTrace ι R) :
    Polynomial.eval (-1) packet.tracePolynomial = packet.supertrace := by
  rw [tracePolynomial, Polynomial.eval_finsetSum]
  simp [supertrace, mul_comm]

/-- In characteristic two, parity is invisible, so signed and unsigned
totalization coincide.  This is a guard, not a positive-trace theorem. -/
theorem supertrace_eq_totalTrace_zmod_two
    (packet : SignedGradedTrace ι (ZMod 2)) :
    packet.supertrace = packet.totalTrace := by
  have signCollapse : (-1 : ZMod 2) = 1 := by decide
  simp [supertrace, totalTrace, signCollapse]

end SignedGradedTrace

/-! ## Actual finite-dimensional linear traces -/

section LinearTrace

variable {ι : Type*}
variable (V : ι → Type*)
variable [∀ i, AddCommGroup (V i)] [∀ i, Module ℝ (V i)]

/-- Convert a finite family of actual endomorphisms into the signed graded
trace envelope using `LinearMap.trace`. -/
noncomputable def linearTracePacket (degree : ι → Nat)
    (endomorphism : ∀ i, Module.End ℝ (V i)) :
    SignedGradedTrace ι ℝ :=
  { degree := degree
    componentTrace := fun i ↦
      LinearMap.trace ℝ (V i) (endomorphism i) }

@[simp] theorem linearTracePacket_degree (degree : ι → Nat)
    (endomorphism : ∀ i, Module.End ℝ (V i)) (i : ι) :
    (linearTracePacket V degree endomorphism).degree i = degree i :=
  rfl

@[simp] theorem linearTracePacket_component (degree : ι → Nat)
    (endomorphism : ∀ i, Module.End ℝ (V i)) (i : ι) :
    (linearTracePacket V degree endomorphism).componentTrace i =
      LinearMap.trace ℝ (V i) (endomorphism i) :=
  rfl

variable [∀ i, Module.Free ℝ (V i)] [∀ i, Module.Finite ℝ (V i)]

/-- The component trace of the identity is the finite dimension. -/
theorem linearIdentityPacket_component (degree : ι → Nat) (i : ι) :
    (linearTracePacket V degree (fun _ ↦ LinearMap.id)).componentTrace i =
      (Module.finrank ℝ (V i) : ℝ) := by
  simp [linearTracePacket, LinearMap.trace_id]

end LinearTrace

/-! ## The two Theory202 cancellation witnesses -/

/-- One one-dimensional even component and one one-dimensional odd
component, both carrying the identity trace. -/
def twoDegreeIdentityPacket : SignedGradedTrace (Fin 2) ℝ :=
  { degree := fun i ↦ i.val
    componentTrace := fun _ ↦ 1 }

/-- The same packet constructed from actual traces of identity linear maps on
two one-dimensional real vector spaces. -/
noncomputable def twoDegreeLinearIdentityPacket :
    SignedGradedTrace (Fin 2) ℝ :=
  linearTracePacket (fun _ : Fin 2 ↦ ℝ) (fun i ↦ i.val)
    (fun _ ↦ LinearMap.id)

theorem twoDegreeLinearIdentityPacket_eq :
    twoDegreeLinearIdentityPacket = twoDegreeIdentityPacket := by
  apply SignedGradedTrace.ext
  · funext i
    rfl
  · funext i
    simp [twoDegreeLinearIdentityPacket, twoDegreeIdentityPacket,
      linearTracePacket, LinearMap.trace_id]

theorem twoDegreeIdentity_totalTrace :
    twoDegreeIdentityPacket.totalTrace = 2 := by
  simp [SignedGradedTrace.totalTrace, twoDegreeIdentityPacket]

theorem twoDegreeIdentity_supertrace :
    twoDegreeIdentityPacket.supertrace = 0 := by
  simp [SignedGradedTrace.supertrace, twoDegreeIdentityPacket,
    Fin.sum_univ_two]

theorem twoDegreeLinearIdentity_totalTrace :
    twoDegreeLinearIdentityPacket.totalTrace = 2 := by
  rw [twoDegreeLinearIdentityPacket_eq, twoDegreeIdentity_totalTrace]

theorem twoDegreeLinearIdentity_supertrace :
    twoDegreeLinearIdentityPacket.supertrace = 0 := by
  rw [twoDegreeLinearIdentityPacket_eq, twoDegreeIdentity_supertrace]

/-- The second Theory202 witness, represented by two odd eigenvalues `2,2`
and one even eigenvalue `4`. -/
def threeEigenvalueCancellationPacket :
    SignedGradedTrace (Fin 3) ℝ :=
  { degree := ![1, 1, 2]
    componentTrace := ![2, 2, 4] }

theorem threeEigenvalueCancellation_totalTrace :
    threeEigenvalueCancellationPacket.totalTrace = 8 := by
  norm_num [SignedGradedTrace.totalTrace,
    threeEigenvalueCancellationPacket, Fin.sum_univ_succ]

theorem threeEigenvalueCancellation_supertrace :
    threeEigenvalueCancellationPacket.supertrace = 0 := by
  norm_num [SignedGradedTrace.supertrace,
    threeEigenvalueCancellationPacket, Fin.sum_univ_succ]

/-- A control showing that equality can occur on a special packet: the odd
component is zero.  The no-go theorem concerns universal identification, not
pointwise inequality for every graded object. -/
def evenOnlyPacket : SignedGradedTrace (Fin 2) ℝ :=
  { degree := fun i ↦ i.val
    componentTrace := ![3, 0] }

theorem evenOnly_total_eq_supertrace :
    evenOnlyPacket.totalTrace = evenOnlyPacket.supertrace := by
  simp [SignedGradedTrace.totalTrace, SignedGradedTrace.supertrace,
    evenOnlyPacket, Fin.sum_univ_two]

/-! ## Faithful positive traces -/

/-- An algebraic faithful positive trace.  The codomain is real so positivity
has its ordinary ordered meaning. -/
structure FaithfulPositiveTrace (A : Type*) [Ring A] [StarMul A] where
  toAddMonoidHom : A →+ ℝ
  cyclic : ∀ a b, toAddMonoidHom (a * b) = toAddMonoidHom (b * a)
  nonnegative : ∀ a, 0 ≤ toAddMonoidHom (star a * a)
  faithful : ∀ a, toAddMonoidHom (star a * a) = 0 → a = 0

namespace FaithfulPositiveTrace

variable {A : Type*} [Ring A] [StarMul A]

/-- Faithfulness upgrades nonnegativity on the unit to strict positivity in a
nonzero unital receiver. -/
theorem unit_strictly_positive [Nontrivial A]
    (trace : FaithfulPositiveTrace A) :
    0 < trace.toAddMonoidHom 1 := by
  have nonnegativeUnit : 0 ≤ trace.toAddMonoidHom 1 := by
    simpa using trace.nonnegative 1
  have nonzeroUnit : trace.toAddMonoidHom 1 ≠ 0 := by
    intro traceUnitZero
    have unitZero : (1 : A) = 0 := by
      apply trace.faithful 1
      simpa using traceUnitZero
    exact one_ne_zero unitZero
  exact lt_of_le_of_ne nonnegativeUnit (Ne.symm nonzeroUnit)

/-- A functional vanishing on the unit cannot equal a faithful positive
trace. -/
theorem ne_of_apply_one_eq_zero [Nontrivial A]
    (trace : FaithfulPositiveTrace A) (functional : A →+ ℝ)
    (functionalUnit : functional 1 = 0) :
    trace.toAddMonoidHom ≠ functional := by
  intro equalMaps
  have traceUnitZero : trace.toAddMonoidHom 1 = 0 := by
    rw [equalMaps, functionalUnit]
  exact (ne_of_gt trace.unit_strictly_positive) traceUnitZero

end FaithfulPositiveTrace

/-! ## Minimal common-domain witness -/

/-- Unsigned component sum on the product star ring. -/
def pairTotalTrace : ℝ × ℝ →+ ℝ where
  toFun pair := pair.1 + pair.2
  map_zero' := by simp
  map_add' left right := by
    simp
    ring

/-- Even component minus odd component. -/
def pairSupertrace : ℝ × ℝ →+ ℝ where
  toFun pair := pair.1 - pair.2
  map_zero' := by simp
  map_add' left right := by
    simp
    ring

/-- The total trace on `ℝ × ℝ` is faithful and positive. -/
def pairFaithfulPositiveTrace : FaithfulPositiveTrace (ℝ × ℝ) where
  toAddMonoidHom := pairTotalTrace
  cyclic := by
    rintro ⟨a₀, a₁⟩ ⟨b₀, b₁⟩
    simp [pairTotalTrace]
    ring
  nonnegative := by
    rintro ⟨a₀, a₁⟩
    change 0 ≤ a₀ * a₀ + a₁ * a₁
    nlinarith [sq_nonneg a₀, sq_nonneg a₁]
  faithful := by
    rintro ⟨a₀, a₁⟩ equality
    change a₀ * a₀ + a₁ * a₁ = 0 at equality
    have a₀Zero : a₀ = 0 := by
      nlinarith [sq_nonneg a₀, sq_nonneg a₁]
    have a₁Zero : a₁ = 0 := by
      nlinarith [sq_nonneg a₀, sq_nonneg a₁]
    simp [a₀Zero, a₁Zero]

theorem pairTotalTrace_one : pairTotalTrace 1 = 2 := by
  norm_num [pairTotalTrace]

theorem pairSupertrace_one : pairSupertrace 1 = 0 := by
  norm_num [pairSupertrace]

/-- The Theory202 separator as an equality-of-observers theorem. -/
theorem faithful_positive_trace_ne_supertrace :
    pairFaithfulPositiveTrace.toAddMonoidHom ≠ pairSupertrace := by
  exact pairFaithfulPositiveTrace.ne_of_apply_one_eq_zero
    pairSupertrace pairSupertrace_one

/-- The unsigned and signed observers are already distinct on the smallest
two-degree identity packet. -/
theorem totalTrace_ne_supertrace_on_two_degree_identity :
    twoDegreeIdentityPacket.totalTrace ≠
      twoDegreeIdentityPacket.supertrace := by
  rw [twoDegreeIdentity_totalTrace, twoDegreeIdentity_supertrace]
  norm_num

/-! ## A nonfaithful hostile control -/

/-- The zero functional is nonnegative on all star squares but is not
faithful. -/
def pairZeroFunctional : ℝ × ℝ →+ ℝ := 0

theorem pairZeroFunctional_nonnegative (a : ℝ × ℝ) :
    0 ≤ pairZeroFunctional (star a * a) := by
  simp [pairZeroFunctional]

theorem pairZeroFunctional_not_faithful :
    ¬ (∀ a : ℝ × ℝ,
      pairZeroFunctional (star a * a) = 0 → a = 0) := by
  intro faithful
  have : (1 : ℝ × ℝ) = 0 := faithful 1 (by simp [pairZeroFunctional])
  exact one_ne_zero this

theorem pairZeroFunctional_agrees_with_supertrace_on_unit :
    pairZeroFunctional 1 = pairSupertrace 1 := by
  simp [pairZeroFunctional, pairSupertrace]

/-! ## Kernel-authority publication -/

def traceSeparationProvenance : ClaimAuthority.ClaimProvenance :=
  { label := "Theory202 positive-trace/supertrace separator"
    carrier := "real product star ring with even/odd grading"
    convention := "total trace at +1; Lefschetz supertrace at -1"
    artifact := "EnvLean.TraceSupertraceSeparation"
    digest := "kernel-checked-source" }

/-- Publication packet whose authority comes from the proof above rather than
from the historical Python receipt. -/
def traceSeparationKernelClaim :
    ClaimAuthority.KernelClaim
      (pairFaithfulPositiveTrace.toAddMonoidHom ≠ pairSupertrace) :=
  { provenance := traceSeparationProvenance
    scope := "finite algebraic trace separator; no analytic completion claim"
    proof := faithful_positive_trace_ne_supertrace }

theorem traceSeparationKernelClaim_holds :
    pairFaithfulPositiveTrace.toAddMonoidHom ≠ pairSupertrace :=
  traceSeparationKernelClaim.proof

end EnvLean.TraceSupertraceSeparation

#print axioms
  EnvLean.TraceSupertraceSeparation.SignedGradedTrace.eval_tracePolynomial_one
#print axioms
  EnvLean.TraceSupertraceSeparation.SignedGradedTrace.eval_tracePolynomial_neg_one
#print axioms
  EnvLean.TraceSupertraceSeparation.FaithfulPositiveTrace.unit_strictly_positive
#print axioms
  EnvLean.TraceSupertraceSeparation.faithful_positive_trace_ne_supertrace
#print axioms
  EnvLean.TraceSupertraceSeparation.traceSeparationKernelClaim_holds
