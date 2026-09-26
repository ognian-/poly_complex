# Theory279 — selective formal kernels

`EnvLean/Theory279Core.lean` proves three general-variable kernels:
the cardinality of three sets with common pairwise intersection, its finite
complement/rank identity, and literal terminal substitution in an arbitrary
group. The actual Lean invocation and axiom reports are captured in
`theory279-formal.json`. There are no `sorry` or vacuous scope propositions.

These are reusable parts of the finite spectral incidence proof and AC
word compiler. They do not formalize the Galois/logarithmic convergence
argument, all-word resource accounting, native solid comparisons, or Hodge
geometry. Those claims retain their separately written and reviewed authority.
