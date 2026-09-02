# Work 866 — BGP reflection becomes a guarded grammar production

Status: complete. Date: 2026-09-02.

The executable reflection packet is
[apoly/guarded_bgp_reflection.py](apoly/guarded_bgp_reflection.py),
with canonical evidence in
[evidence/guarded-BGP-reflection-v1.json](evidence/guarded-BGP-reflection-v1.json).

## Typed production

At a sink with positive weight, reflection carries

\[
d'_i=\sum_{j\to i}n_{ji}d_j-d_i,
\qquad
\theta'_i=-\theta_i,
\qquad
\theta'_j=\theta_j+n_{ji}\theta_i.
\]

All 60 admissible `A_2` dimension/weight panels preserve the zero-weight
constraint, and double dimension reflection returns the source dimensions.
The rank `(2,1)` fixture realizes the reduction-in-stages geometry as the
orthogonal decomposition

\[
A^*A+BB^*=I,
\qquad \ker A=\operatorname{im}B.
\]

## Distinct theorem outputs

The production records two different witnesses imported from the paper:

- isomorphism of the guarded Kähler quotients; and
- strong Morita equivalence of the associated `C*`-algebras when acyclicity
  is also present.

It does not assert literal equality of the reflected quivers or algebra
isomorphism.  Zero/negative weights, negative reflected dimension, an
incorrect weight transform, a non-sink, and a cyclic Morita input are all
rejected by separate guards.

This is a useful production for the global relation grammar precisely because
its source, target, guards, and witness species are explicit.  BGP reflection
is not identified with the framework's meta-reflective search.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m guarded_bgp_reflection
```

All 13 checks pass. Archive SHA-256:
`ec1b032465ef5b8fc05084d8a4581d17593ed97e63e3fd84f99a4fb25cec021d`.
Report digest:
`bb55a25a5f2707db74ad9bce647ea435613647c84654da64224efac1c84b6925`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
