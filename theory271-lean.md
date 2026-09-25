# Theory271 — kernel-checked exact-support transport

`env-lean/EnvLean/Theory271Core.lean` proves six general additive statements:
two-action image fixedness, exact support lifting, nonzero support lifting,
their combination, and two detector guards. Checked with
`./lean-env.sh lake env lean EnvLean/Theory271Core.lean`.

The variables are arbitrary additive groups and homomorphisms. Exactness and
the action/fixedness hypotheses are explicit inputs. There is no `sorry`,
axiom declaring the geometric theorem, numerical shadow, or `Prop := True`
marker. The printed axioms are ordinary Lean/mathlib foundations (`propext`,
and in two proofs `Classical.choice`, `Quot.sound`).

This formalizes the reusable logical kernel behind smaller-support detection.
It does not construct Chow groups, prove localization, identify the actual
graph, formalize AB6 or justify Mellin convergence. Those remain separately
proved/source-scoped mathematical arguments.
