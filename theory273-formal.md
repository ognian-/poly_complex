# Theory273 — selective formal quotient-detector kernel

Five general-variable lemmas in `env-lean/EnvLean/Theory273Core.lean`
compile in the pinned Lean 4.33.0/Mathlib environment:

```sh
./lean-env.sh lake env lean EnvLean/Theory273Core.lean
```

The first four work over an arbitrary ring K and K-modules V,W. Given a
relation submodule S and a linear detector p:V→W with S contained in ker(p),
they prove that p descends through V/S and vanishes on every relation.
If i:W→V additionally satisfies p∘i=id, the descended detector retracts
the quotient inclusion, and W→V/S is injective. Neither annihilation of S
nor the splitting hypothesis is inferred automatically.

The fifth works over Q. For a linear action d, a vector x with d(x)=-x,
and an invariant scalar detector p∘d=p, it proves p(x)=0. It does not
assume or prove the order-four projector formula or geometric equivariance.

This is the stable algebraic kernel used by the Hodge overlap argument:
relations annihilated by the endpoint projection permit a split quotient
detector, while invariant scalar observers miss the anti-character.
Actual Chow groups, pair-intersection exhaustion, toric incidence, finite
closed-union Chow presentation, rational projector, diagonal symmetry,
and the dimension lower bound remain separate reviewed mathematics.

A single receipt compilation was run for this lane after an earlier
successful development compilation reported by the main agent. Both are
disclosed; no fresh full-project build or claim of only one lifetime compile
is made. The recorded receipt returned exit code zero and printed all five
axiom dependencies. Their union is **propext, Classical.choice, Quot.sound**.
Only detector_zero_on_relation avoids Classical.choice. There is no sorry.
The compiler output and exact source/environment pins are in the JSON.

No solid localization, derived category, Gamma functor, native AC transition,
Mellin integral, analytic continuation, or source theorem is formalized.
The source was reused unchanged. The auxiliary exporter does not recompile
Lean or replay native experiments when validating this receipt.
`automatic_promotions = 0`.

