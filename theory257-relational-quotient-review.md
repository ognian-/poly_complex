# Theory 257 — independent relational quotient correction

The general direct-image formula RT.1 in
`relational-residual-transfer-theorem.md` is correct. Its following assertion
that the ordinary square commutes in `Rel` / nonempty-powerset Kleisli is not
correct without an input-fibre constancy condition.

Write `Q=q×q`, with composition read right-to-left. The precise identities are

`m_q = q ∘ m ∘ Qᵒᵖ`,

`q ∘ m ⊆ m_q ∘ Q`,

and equality in the second display holds exactly when `q(m(a,b))` is constant
on every `Q` fibre. Equivalently, saturating the original input relation gives
the right-hand side. Surjectivity is unnecessary on represented inputs; it
ensures nonempty outputs for every pair in `Y×Y`.

For addition on F7 modulo multiplication by ±1, the canonical orbit labels
are `{0}`, `{1,6}`, `{2,5}`, `{3,4}`. At source input `(1,1)`, the functional
path has the singleton output `{q2}`. The saturated path considers `(1,1)`,
`(1,6)`, `(6,1)`, `(6,6)`, whose sums are `2,0,0,5`; its outputs are
`{q0,q2}`. This is strict inclusion. The direct image and exact witness-fibre
partition survive unchanged; only the unguarded commuting-square assertion
needs an append-only correction.

## Selective formal proof

`env-lean/EnvLean/Theory257RelationalQuotient.lean` proves the direct-image
identity, lax inclusion, input-saturation identity, equality iff fibre
constancy, and nonempty output under surjectivity. It also proves that the
concrete `Fin 7` quotient has exactly the ±1 fibres, computes the hostile's
output set `{0,2}`, and proves failure of fibre constancy and square equality.

Validation completed successfully with Lean 4.33.0:

```text
./lean-env.sh lake env lean EnvLean/Theory257RelationalQuotient.lean
```

The three general direct-image/inclusion/equality kernels have **no axiom
dependencies**. The finite hostile proofs use only Lean's standard `propext`
and `Quot.sound`; no custom axioms, `sorry`, or native-evaluation oracle were
introduced. The final command exited zero. The first compile exposed missing
decidability unfolding in four finite statements; those were fixed by
unfolding the definitions before kernel-reduced `decide`.

This is independent from the parent lane's exhaustive three-element operation
enumeration. It does not prove geometric quotient realization or repair any
atlas record automatically. Historical evidence is unchanged; main imports
and manifests were not edited.

The successful compile was observed at **2026-09-24 17:34:13 UTC**. This was
subsequent to the 64-record calibration packet; it is not counted among its
13 fresh finite record checks. There was no separate stopwatch for proof
planning; file creation/modification timestamps and command history record
implementation effort without invented individual-card times.
