# Theory320 selective Lean kernel receipt

`env-lean/EnvLean/Theory320Core.lean` contains eight proved algebraic
identities. The targeted command
`./lean-env.sh lake build EnvLean.Theory320Core` passed with no warnings
on the final pinned file under Lean 4.33.0 and Mathlib v4.33.0.
See `theory320-lean.json` for file/toolchain digests and each theorem's
printed axiom dependencies. No sorry/admit is present; the aggregate
library imports were not edited.

The kernels cover the split rank-two twist polynomial, the 2*h1*h2
residual and actual 20/18 four-factor coefficients conditional on supplied
square-zero relations, the noncommutative identity U=I-G implies
U squared=-2G conditional on G squared=-I (including integer matrices),
and two denominator-cleared scalar-fold equations guarded by s nonzero.

These are not formal proofs of a Chow-ring realization, actual geometric
sections, rational equivalence, a Hodge theorem, isogeny existence, closed
Hilbert-complex domains, L2 integrability, or root-count/box estimates.
Those retain their separate written or source-scoped authority. Earlier
build attempts succeeded with style-only warnings; the final build removed
those warnings without changing the theorem statements' mathematics.
Automatic promotions = 0.
