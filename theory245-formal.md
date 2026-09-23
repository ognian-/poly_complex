# Theory 245 selective Lean boundary

`env-lean/EnvLean/Theory245Core.lean` was checked with the pinned Lean 4.33.0 toolchain using `../lean-env.sh lake env lean EnvLean/Theory245Core.lean` from `env-lean` (exit 0). It kernel-checks four rational algebraic identities: the same-root pairing deduced from a root-sum law; the root-difference pairing; its primitive-polarization rewrite; and the cross-pair residual square (84). The four `#print axioms` reports contain only the standard Lean/mathlib foundations `propext`, `Classical.choice`, and `Quot.sound`.

The existence of the smooth octic joins, the integral Chow root-sum law, the refined mixed intersection, weighted specialization, and the rank of (NS(S)) are **not** formalized by this file. Those are separately argued in [the geometric proof](theory245-global-join.md) and finite-check receipt. No `Prop := True` shadow is counted as a proof of them.
