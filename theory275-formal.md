# Theory275 — four reusable formal kernels

`EnvLean/Theory275Core.lean` proves four variable-level statements: unilateral
shift left/right identities, its first-coordinate defect, annihilation of
that defect under a supplied additive quotient, and the scaled push/pull
response identity for two supplied linear correspondences. These are actual
kernel-checked theorems, not numerical counts or scope-stop propositions.

The native solid quotient's hypotheses, finite-column classification,
elliptic maps and their degrees, Chow localization, and spectral asymptotics
remain independently reviewed written mathematics. This file does not claim
they have been formalized merely because their algebraic kernels have been.
No `sorry` or extra axiom is admitted. The receipt lists each theorem's
actual foundational dependencies and pins the Lean environment.
