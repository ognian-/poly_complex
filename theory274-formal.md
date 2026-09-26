# Theory274 — five reusable algebraic Lean kernels

`env-lean/EnvLean/Theory274Core.lean` compiles under the repository Lean setup.
It proves general statements for commuting minus-character transport,
injective nonzero transport, factorization through an annihilated map, a
two-rate partial fraction identity over Q, and proportional coordinate
reconstruction. The compiler's axiom reports use only propext,
Classical.choice and Quot.sound; there is no sorry.

These are stable kernels supporting the written arguments. They do not
formalize the blowup/fan geometry, eight independent Chow classes, solid
category, infinite colimit, positive spectral operator, analytic inversion,
or AC search correctness. Their stronger geometric hypotheses are proved
or source-scoped separately. One development compile failed on an algebraic
rewrite orientation, was corrected, and clean compilation was then obtained.
No full-project build or new foundational axiom is claimed.
