import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# A typed factor-graph adapter for distributivity and copying

These predicates expose the internal witnesses of four presentations of
`x * (y + z)`.  The theorems compare relations with the same declared
boundary.  In particular, the fresh-occurrence relation is compared only on
the diagonal `xLeft = xRight`; no global identification of its two input
ports is inferred.
-/

namespace EnvLean.FactorGraphAdapter

variable {R : Type*} [CommSemiring R]

/-- A factored circuit has one internal sum wire. -/
def Factored (x y z output : R) : Prop :=
  ∃ sum, sum = y + z ∧ output = x * sum

/-- A distributed shared circuit has two product wires and one shared `x`. -/
def DistributedShared (x y z output : R) : Prop :=
  ∃ leftProduct rightProduct,
    leftProduct = x * y ∧
    rightProduct = x * z ∧
    output = leftProduct + rightProduct

/-- A fresh-occurrence circuit exposes two independently typed input ports. -/
def DistributedFresh
    (xLeft y xRight z output : R) : Prop :=
  ∃ leftProduct rightProduct,
    leftProduct = xLeft * y ∧
    rightProduct = xRight * z ∧
    output = leftProduct + rightProduct

/-- An explicit-copy factor names both copied wires and requires their
equality with the external source wire. -/
def ExplicitCopy (x y z output : R) : Prop :=
  ∃ xLeft xRight leftProduct rightProduct,
    xLeft = x ∧
    xRight = x ∧
    leftProduct = xLeft * y ∧
    rightProduct = xRight * z ∧
    output = leftProduct + rightProduct

/-- Distributivity identifies the factored and shared relations on their
common four-port boundary. -/
theorem factored_iff_distributedShared (x y z output : R) :
    Factored x y z output ↔ DistributedShared x y z output := by
  constructor
  · rintro ⟨sum, hsum, houtput⟩
    refine ⟨x * y, x * z, rfl, rfl, ?_⟩
    calc
      output = x * sum := houtput
      _ = x * (y + z) := congrArg (fun value => x * value) hsum
      _ = x * y + x * z := mul_add x y z
  · rintro ⟨leftProduct, rightProduct, hleft, hright, houtput⟩
    refine ⟨y + z, rfl, ?_⟩
    calc
      output = leftProduct + rightProduct := houtput
      _ = x * y + x * z := congrArg₂ (· + ·) hleft hright
      _ = x * (y + z) := (mul_add x y z).symm

/-- Naming both fresh ports by the same input is a diagonal pullback, and
exactly recovers the shared relation. -/
theorem distributedShared_iff_freshDiagonal (x y z output : R) :
    DistributedShared x y z output ↔ DistributedFresh x y x z output := by
  rfl

/-- Inserting an explicit copy factor preserves the shared boundary
relation. -/
theorem distributedShared_iff_explicitCopy (x y z output : R) :
    DistributedShared x y z output ↔ ExplicitCopy x y z output := by
  constructor
  · rintro ⟨leftProduct, rightProduct, hleft, hright, houtput⟩
    exact ⟨x, x, leftProduct, rightProduct, rfl, rfl,
      hleft, hright, houtput⟩
  · rintro ⟨xLeft, xRight, leftProduct, rightProduct,
      hLeftCopy, hRightCopy, hleft, hright, houtput⟩
    subst xLeft
    subst xRight
    exact ⟨leftProduct, rightProduct, hleft, hright, houtput⟩

/-- The three typed comparisons compose on the common boundary. -/
theorem factored_iff_explicitCopy (x y z output : R) :
    Factored x y z output ↔ ExplicitCopy x y z output :=
  (factored_iff_distributedShared x y z output).trans
    (distributedShared_iff_explicitCopy x y z output)

/-- The fresh port distinction is real: over `ZMod 3`, choosing the left
port as a shared input changes the output on a concrete assignment. -/
theorem fresh_leftProjection_counterexample :
    DistributedFresh (0 : ZMod 3) 0 1 1 1 ∧
      ¬ DistributedShared (0 : ZMod 3) 0 1 1 := by
  constructor
  · exact ⟨0, 1, by norm_num, by norm_num, by norm_num⟩
  · intro shared
    rcases shared with ⟨leftProduct, rightProduct, hleft, hright, houtput⟩
    rw [hleft, hright] at houtput
    norm_num at houtput

/-- Symmetrically, choosing the right port as the shared input also fails. -/
theorem fresh_rightProjection_counterexample :
    DistributedFresh (1 : ZMod 3) 1 0 0 1 ∧
      ¬ DistributedShared (0 : ZMod 3) 1 0 1 := by
  constructor
  · exact ⟨1, 0, by norm_num, by norm_num, by norm_num⟩
  · intro shared
    rcases shared with ⟨leftProduct, rightProduct, hleft, hright, houtput⟩
    rw [hleft, hright] at houtput
    norm_num at houtput

end EnvLean.FactorGraphAdapter
