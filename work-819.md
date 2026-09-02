# Work 819 — Fox calculus transfers the full relator residual

Status: complete. Date: 2026-09-02.

[apoly/fox_residual_transfer.py](apoly/fox_residual_transfer.py) verifies the
Fox fundamental formula in the exact free-group ring and under a genuinely
noncommuting rational matrix representation. Canonical evidence is in
[evidence/Fox-residual-transfer-v1.json](evidence/Fox-residual-transfer-v1.json).

## The scalar spine has a presentation-valued successor

For every tested word `r`, including words whose attachment is obstructed,

\[
\boxed{
\rho(r)-I=
\sum_j\rho\!\left(\frac{\partial r}{\partial x_j}\right)
(\rho(x_j)-I).}
\]

The right side is the composite of adjacent presentation objects; the left
side is the full representation-valued attachment residual. Thus `z^k-1`
was not an isolated accident: it was the one-generator instance of the Fox
fundamental formula.

The distinction between residual and chain remains essential. The identity
exists off locus as curvature. The specialized Fox maps are admitted as a
twisted chain only when every relator residual vanishes. In the noncommuting
involution fixture, `a^2` extends while `[a,b]` does not, despite their
ordinary exponent collision with the empty relator.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m fox_residual_transfer
```

All 13 checks pass across 1,365 exact group-ring panels and the same 1,365
noncommutative representation panels. Archive SHA-256:
`bac0fbcea17f36f6c98cee9c920b1c7f756362ebf07bb270d994e6b1c6be80a4`.
Report digest:
`b2fbcdd0f17f4c79fa75048f403387341a8830a5a7e5b96ff6f9123e80b3eeea`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
