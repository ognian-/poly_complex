# Theory 244 selective Lean boundary

`env-lean/EnvLean/Theory244Core.lean` proves, for every abelian group,
the integral split-pair identity

`p+q=h, r+s=h => (p-q)-(r-s)=2(p-r)`

and the additive mixed-corner expansion. It compiled with
`../lean-env.sh lake env lean EnvLean/Theory244Core.lean`; `#print axioms`
reported only standard `propext`, with no `sorryAx`.

This is exactly the reusable algebraic kernel behind the
`D_i-D_j=2(Q_{+,i}-Q_{+,j})` calculation. Lean does **not** prove that
the cone components are actual subvarieties, that their sum equals the
plane pullback in Chow, Ran's injective join theorem, the weighted
quotient, localization, or the Hodge conjecture. Those have separate
geometric and source-scoped authority.
