# Work 880 — Finite ramification balances ambiguity against voids

Status: complete. Date: 2026-09-03.

The executable census is
[apoly/finite_observer_ramification.py](apoly/finite_observer_ramification.py),
with evidence in
[evidence/finite-observer-ramification-v1.json](evidence/finite-observer-ramification-v1.json).

## Exact balance law

For a finite observer `q:W->O`, define

\[
A(q)=\sum_o\max(|q^{-1}(o)|-1,0),
\qquad V(q)=|\{o:q^{-1}(o)=\varnothing\}|.
\]

Then the signed defect is the exact identity

\[
\boxed{\rho(q)=A(q)-V(q)=|W|-|O|.}
\]

The census exhausts all 5,699 maps with source and target sizes at most five.
A second exhaustive census verifies

\[
\boxed{\rho(pq)=\rho(q)+\rho(p)}
\]

for every tested composable pair.  This additivity is cardinal arithmetic,
not evidence that witness transports compose strictly.

## Necessary refinement

Ambiguity and void are not separately additive.  An injection from one point
to two has `(A,V)=(0,1)`; the collapse from two points to one has `(1,0)`;
their composite is bijective.  The signed defects cancel although both
intermediate losses were real.  Full fibre profiles refine `(A,V)`, which in
turn refines the signed number.

Under base change the signed defect is a weighted pullback sum and need not
be invariant.  This identifies the correct role of `rho`: it is a compact
receipt useful for composition, but not a witness classifier or yet an
algebraic ramification divisor.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m finite_observer_ramification
```

All 16 checks pass across 5,699 maps and 133,300 composable pairs. Archive
SHA-256:
`c9ec3f20a97cd72e7a95b3a16d966dd456edd91897d5103d0df2326862194b49`.
Report digest:
`46abe556054ab8074bab523c9079cc255e00fa35eb704fb555b645d349f9cbd9`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
