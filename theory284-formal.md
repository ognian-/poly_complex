# Theory284 — selective formal kernels, not a formalized campaign

`env-lean/EnvLean/Theory284Core.lean` contains four reusable kernels:

1. Natural-number bounds for the depth `floor(m/2)+1`.
2. Separation of the two first-response magnitude branches.
3. The field identity in the logarithmic Gauss coefficient recurrence.
4. The rank-two transport matrices' exact word-order residual.

The first compile passed all declarations with the standard reported axioms
`propext`, `Classical.choice`, `Quot.sound`; there were two unused simp-argument
warnings in the final matrix calculation. Removing only those redundant
arguments gives the recorded final compile. There is no sorry, new axiom,
native_decide shortcut or `Prop := True` scope marker.

This does NOT formalize mixed Hodge theory, native solid realization or dg
quotients, the free-word first-response proof, infinite functional calculus,
gamma integrals/analytic continuation, or the AC/compiler/search code.
The authority of those claims remains their written proof, source hypotheses,
independent reconstruction and bounded tests. A kernel is not its entire
application theorem. The final receipt records the actual compiler result.
