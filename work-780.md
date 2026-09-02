# Work 780 — Typed path-groupoid production grammar

Status: complete. Date: 2026-09-02.

[apoly/typed_path_groupoid_grammar.py](apoly/typed_path_groupoid_grammar.py)
implements identity, generator, inverse, composition, whiskering,
representation, comparison, and filling productions. Evidence is frozen in
[evidence/typed-path-groupoid-grammar-v1.json](evidence/typed-path-groupoid-grammar-v1.json).

## One grammar, genuinely different coefficients

The same path operations are realized exactly in four finite coefficient
models: additive integers, rational invertible matrices, permutations, and a
free proof groupoid. Endpoint matching, guards, coefficient matching, and the
identity-boundary filling gate are enforced independently.

For root degrees two through eight, a generator of the base loop acts as a
full cycle on sheets and as addition by `d-1` on logarithmic/discriminant
winding. Its `d`-th power is identity in the sheet representation but remains
nonzero in the additive representation. It is also nontrivial in the chosen
linear and free-proof representations.

Thus the same topological loop can be fillable for one observer and
unfillable for another:

\[
\rho_{\rm sheet}(\gamma^d)=1,
\qquad
\rho_{\rm wind}(\gamma^d)=d(d-1)\ne0.
\]

This strengthens Theory 52's representation-relative filling statement from
an interpretation into an executable production rule.

## Endpoint closure is weaker than filling

Potential transports on noncommutative matrix fibers telescope to identity
around square, pentagon, and hexagon boundaries. A single inserted shear
leaves the same closed combinatorial path but makes all three boundaries
unfillable. Four mutations catch coefficient mismatch, endpoint mismatch,
guard erasure, and a nonidentity filling.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import typed_path_groupoid_grammar as m; print(m.self_check())'
```

All 16 checks pass. Archive SHA-256:
`54822450d9a257ad55314e72fef8d6797f3c20e592d888878e0facbba350af50`.
Report digest:
`cf28e646cbc760c1e84600963cfd5ac25e070baeee701d2bdea7c0519619eb5d`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
