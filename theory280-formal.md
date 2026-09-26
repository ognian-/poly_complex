# Theory280 — six reusable finite formal kernels

`env-lean/EnvLean/Theory280Core.lean` checks in the SETUP.md Lean environment.
It proves six declarations: polynomial sheet addition, its identity value,
cubic nilpotence, its nonzero second-response formula, transport of group
conjugation by a homomorphism, and the finite geometric-series inverse
identity in every commutative ring. Three printed axiom reports contain only
`propext`, `Classical.choice`, `Quot.sound`; no `sorryAx` occurs in the
successful build. Every theorem is compiled, not only those three reports.

This formalizes reusable kernels, **not** Mellin analytic confluence, faithful
native-solid realization, Hodge trace geometry or the entire AC compiler.
The sheet matrix is over Q; the analytic complex specialization remains in
the written proof. Matrix indexing and simplification failures were corrected
without changing statements. Attempt001/002/003 source files retain those
failed forms; the last indexing correction replaces a non-definitionally
equal `change 2*h*h` by the actual `h*(2*h)` before `ring`.
A mistaken invocation from inside env-lean could not locate the launcher;
the root invocation below is the verified one. No dependency was installed.

```sh
./lean-env.sh lake env lean EnvLean/Theory280Core.lean
```

The successful command, source hash, six-declaration count and scope are
recorded in [the receipt](theory280-formal.json). Failed attempt files are
retained historical evidence and are not imported into the core.
