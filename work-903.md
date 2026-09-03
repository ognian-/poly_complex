# Work 903 — The rank-one harmonic endpoint map splits into two simple adapters

Status: complete. Date: 2026-09-03.

The calculation is implemented in
[apoly/rank_one_harmonic_path_bijection.py](apoly/rank_one_harmonic_path_bijection.py),
with canonical evidence in
[evidence/rank-one-harmonic-path-bijection-v1.json](evidence/rank-one-harmonic-path-bijection-v1.json).

## Analytic adapter followed by an exact fold

In the source paper's explicit one-vertex, rank-one harmonic-line model,
write `x` for line position and `c` for translation.  Its two asymptotic
endpoint weights have coordinates

\[
s=\pi\operatorname{arsinh}(x),\qquad
\lambda_-=c-\frac{s}{2},\qquad
\lambda_+=c+\frac{s}{2}.
\]

The map splits into the one-dimensional analytic adapter

\[
x\longleftrightarrow s=\pi\operatorname{arsinh}(x)
\]

and an exact linear fold `(s,c) <-> (lambda_-,lambda_+)`.  Since
`s'(x)=pi/sqrt(1+x^2)>0` and its limits are infinite with the correct signs,
the first adapter is a bijection.  The inverse is

\[
x=\sinh((\lambda_+-\lambda_-)/\pi),\qquad
c=(\lambda_++\lambda_-)/2.
\]

All 525 rational symbolic panels round-trip exactly, and 20,005 analytic
panels verify the implementation numerically after the calculus proof.

## A genuine bounded consequence of Conjecture 7.10

Within this explicit family, the endpoint map has both existence and
uniqueness: its Work 898 path-to-endpoint complex has `H_0=H_1=0`.
Forgetting `c` creates `H_1`, while adding an endpoint outside the represented
target creates `H_0`.  This makes the two conjectural directions separately
testable.

The result closes the scalar endpoint obligations in the source model; it
does not construct harmonic paths for general objects, establish global area
or completeness control, or derive paths from Horn feasibility.  General
Conjecture 7.10 remains open.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m rank_one_harmonic_path_bijection
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
