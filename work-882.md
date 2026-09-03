# Work 882 — Corners preserve part of a Hodge package and expose the rest

Status: complete. Date: 2026-09-03.

The executable matrix laboratory is
[apoly/corner_hodge_transport_receipt.py](apoly/corner_hodge_transport_receipt.py),
with evidence in
[evidence/corner-hodge-transport-receipt-v1.json](evidence/corner-hodge-transport-receipt-v1.json).

## Componentwise transport

For an orthogonal idempotent `p`, matrix adjoint and restricted positivity
transport exactly:

\[
(pFp)^*=pF^*p,
\qquad
F>0\Longrightarrow pFp>0\text{ on }\operatorname{im}p.
\]

Trace localizes as `tr(pFp)=tr(Fp)` but does not generally equal `tr(F)`.
A non-self-adjoint idempotent can destroy symmetry, so orthogonality is a
load-bearing guard.

## Exact cross-boundary receipt

Brackets do not transport naively.  All 6,561 two-by-two matrix panels obey

\[
\boxed{[pAp,pBp]-p[A,B]p
=-pA(1-p)Bp+pB(1-p)Ap.}
\]

The two terms are precisely the excursions across the corner boundary.  In
the standard two-dimensional `sl2` fixture, compressed `L` and `Lambda`
remain adjoints while their commutator no longer equals compressed `H`; the
displayed receipt is exactly the missing Lefschetz relation.

This is stronger than a generic warning that corners lose structure.  It
identifies which metric components transport and gives the exact witness
field needed for the component that does not.  It remains a finite real
matrix shadow, not a categorical Kähler theorem.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m corner_hodge_transport_receipt
```

All 17 checks pass; 3,888 panels refute naïve bracket transport. Archive
SHA-256:
`ea77b4d8bba22074abd2f2440fc702c6795b8ed68041d6ecc4896ad4602d4156`.
Report digest:
`ad37a43b7585bc0e180860b3417c20dbd233285ff17934a6513a25b606eb755a`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
