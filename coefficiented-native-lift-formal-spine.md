# The formal coefficiented native-lift spine

Status: certified at Work 2180.

The [Lean module](env-lean/EnvLean/CoefficientedNativeLiftFrontier.lean)
contains 39 warning-free theorems and no axioms or proof escapes.

## 1. Native lifts and exceptional coefficients

The formal core proves that lift existence is membership in the range, that
two additive lifts differ by a kernel element, and that kernels act on lift
fibres.  It formalizes the BGP sum map, its one-dimensional kernel and sign
action, and the integral `(2)` obstruction.

The exceptional coefficient complex has formal projection, inclusion, and
both nontrivial contraction identities.  Its comparison to the bare `V`
boundary is a chain map.  Transport curvature, the flat/nonflat triangle
controls, signed double-totalization, and the cellular Stokes identity are
also checked.

## 2. Inertia and rectangular response

Explicit finite sign and trivial actions distinguish origin inertia from a
nonfixed generic point.  The two rectangular matrices have their common
kernel characterized over `Z`; the three nonnegative factorizations and the
inaccessible parity target are proved using integer arithmetic.

The determinant-two cone, determinant-six response minor, square monomial
Jacobian formula, one rectangular Fitting minor, bad characteristics two and
three, and the three prime-power Smith shadows are formal theorems.

## 3. Transfer and associahedral structure

Finite Fubini and a general homotopy-invariance lemma for cycle observers
formalize the transfer interface.  A native computation over all 120
permutations proves that the support graph of the minimal `C5` differential
has exactly ten automorphisms.

The module does not formalize arbitrary derived categories, a geometric
equivalence of comma fibres, global toric stacks, a nonlinear Work2 filler,
analytic complex/p-adic logarithms, or exactness of every base-changed
resolution.  Those claims retain their external guards.

