# Work 666 — Derived transfer is an endomorphism dg algebra

Status: complete. Date: 2026-09-01.

A transfer operator in every degree is not yet a transfer of a chain complex.
Let \(C_\bullet\) be a chain complex with a compatible \(G\)-action. Its
equivariant endomorphisms form the dg algebra

\[
\operatorname{End}_G^r(C)
=\prod_n\operatorname{Hom}_G(C_n,C_{n+r}),
\qquad
\delta\phi=d\phi-(-1)^r\phi d.
\tag{66.1}

Degree-zero cocycles are equivariant chain maps; degree-zero coboundaries are
equivariant chain homotopies. Therefore

\[
\boxed{
H^0\operatorname{End}_G^\bullet(C)
=\frac{\{\text{equivariant chain transfers}\}}
{\text{equivariant chain homotopy}}.}
\tag{66.2}

If each \(C_n\) is regular and the differential is convolution by \(b_n\), a
degreewise kernel tuple \((k_n)\) is a chain transfer exactly when

\[
\boxed{b_n*k_n=k_{n-1}*b_n.}
\tag{66.3}

This is the derived universality theorem: finite regular representation still
reduces operators to kernels, while the differential cuts their product down
to a cocycle equalizer.

## Object per dimension becomes structural

Equation (66.3) gives object-per-dimension a concrete meaning:

- each degree carries its own observable module and kernel;
- each differential carries the adjacent compatibility square;
- a degree-one operator is a homotopy witness;
- the endomorphism differential records its boundary.

For abelian residual groups, one uniform kernel in every degree commutes with
all convolution differentials. This is false in general: on \(D_8\), right
convolution by a reflection does not commute with a rotation differential.
Centrality is sufficient in the nonabelian case, but not necessary.

## Coefficients and the Bockstein

An integral chain transfer reduces to a chain transfer modulo every \(N\).
Naturality of the coefficient long exact sequence gives

\[
\boxed{\beta\,T_N=T\,\beta.}
\tag{66.4}

The certificate verifies this directly in 440 scalar coefficient panels and
retains the 1,440 nonzero ETP Bockstein controls from Work 644. The cyclic
group-ring laboratory uses the exact complex

\[
\mathbb Z[C_n]\xrightarrow{N}
\mathbb Z[C_n]\xrightarrow{1-g}
\mathbb Z[C_n],
\qquad (1-g)N=0,
\]

for \(2\le n\le8\), exhausts bounded degreewise kernel triples, rejects the
non-chain maps, verifies all coefficient reductions, and checks that every
constructed homotopy coboundary is a cocycle.

The Bockstein naturality used here is the ordinary connecting-map naturality
in the [Stacks Project coefficient sequence](https://stacks.math.columbia.edu/tag/0F7N).

The executable certificate is
[`apoly/derived_transfer_endomorphism.py`](apoly/derived_transfer_endomorphism.py),
with evidence in
[`evidence/derived-transfer-endomorphism-v1.json`](evidence/derived-transfer-endomorphism-v1.json).

> **Freeze evidence, not ontology.**
