# Selective kernel-checked Theory 242 algebra

`env-lean/EnvLean/Theory242Core.lean` compiled with the repository's
Lean 4.33.0 environment via
`../lean-env.sh lake env lean EnvLean/Theory242Core.lean`.
It proves the noncommutative nested-projector identity
\(E^2=E, P^2=P, EP=PE=P\Rightarrow(E-P)^2=E-P\), the rational
normalization identity \(x^2=98x\Rightarrow(x/98)^2=x/98\), and finite
rank/trace arithmetic. The `#print axioms` output contains no `sorryAx`.

These are useful reusable *algebraic kernels*. Lean does not construct the
relative Chow correspondence, prove the period/Hessian calculation, certify
smooth incidence, or solve Hodge. Those claims retain their own mathematical
and computational authority outside the kernel. No `Prop := True` marker is
used to impersonate them.
