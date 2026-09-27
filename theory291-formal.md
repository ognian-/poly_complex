# Theory291 — three reusable Lean kernels

`EnvLean/Theory291Core.lean` proves that matrix support gaps add under
multiplication; consequently any three gap-two matrices of size5 multiply
to zero. This formalizes the entire-ideal nilpotence pattern needed for the
native second-layer detector, independently of numerical entries.

The third kernel proves that a linear observer annihilating a whole
submodule and detecting a given element certifies that element is outside
the submodule. The native proof must still establish the observer, its
annihilation hypothesis and nonzero image; none is assumed from samples.

All three compile without sorry. These are kernel-checked algebraic results,
not formalizations of field-automorphism existence, the all-order native
representation, higher-Chow intersection theory, contour convergence or
Hodge-cycle construction. Their written and exact computational authority
is recorded separately. No Prop:=True markers are used.
