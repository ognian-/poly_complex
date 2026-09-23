# Selective Theory 243 Lean kernel

`env-lean/EnvLean/Theory243Core.lean` checks the explicit eight-vertex
rational cycle-Laplacian Green identity `L G = I − J/8`, with the Green
entries `(21,7,−3,−9,−11)/32` by cyclic distance. It also proves the
abstract normalization `x²=128x ⇒ (x/128)²=x/128`. The file compiled with
`../lean-env.sh lake env lean EnvLean/Theory243Core.lean`, and `#print axioms`
reported no `sorryAx` for either theorem.

This formalizes a reusable finite spectral kernel, **not** Euler reflection,
the analytic period formula, the Hodge Hessian, a Chow cycle map, or a
classical Hodge theorem. Those retain their separate authority and guards.
