# Theory286 — four honest reusable Lean kernels

Theory286Core.lean formalizes the cleared resolvent Richardson numerator,
the 5 eta/t measurement-noise inequality, first-error cancellation in any
commutative ring, and the second exponential-series coefficient over Q.
These are parameterized algebraic facts, not arithmetic count receipts.

The first attempted quotient proof did not close denominator obligations
under this Lean/mathlib version; a second attempt still failed. The retained
theorem states the cleared numerator exactly. Division by nonzero denominators
and the spectral functional calculus remain in the written proof. The first
noise attempt also used an obsolete triangle-inequality lemma name; it was
replaced by the available abs_add_le. Failed attempts do not count as proofs.

No sorry, axiomatized campaign theorem, or Prop=True scope marker is used.
The printed axioms and complete successful compiler output are frozen in the
formal receipt. Hodge descent, native condensed multiplication, Gamma analysis,
and all benchmark conclusions remain separately scoped written mathematics.
