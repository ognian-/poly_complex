# Theory290 — four reusable Lean kernels

`env-lean/EnvLean/Theory290Core.lean` checks:

1. A character projector kills a vector fixed by the corresponding symmetry
   when the projected eigencharacter is not1.
2. A linear map vanishing on a spanning set is zero.
3. A bilinear map vanishing on its first spanning generators is zero.
4. Adjacent additive transfers compose with the sum of their signed residuals.

These are general algebraic statements, not arithmetic receipts. The first
supports the separated-cycle projector obstruction; the next two isolate
the linear-algebra end of the action-correction obstruction; the last
supports signed contour/Work2 composition. Their geometric/native premises
must still be established by the written arguments. In particular the
bimodule-generation reduction is not silently identical to a vector-space
generation statement.

The exact command and printed axioms are in `theory290-formal.json`.
There are no `sorry`, `admit`, or `Prop := True` placeholders. This is NOT
a Lean formalization of Griffiths residue theory, Hodge, all ETP outcomes,
the analytic Gamma bounds, or the full native infinite-field algebra.
