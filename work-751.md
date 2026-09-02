# Work 751 — Nonlinear divisor objects and positive correspondences

## The affine-wall obstruction is constructively reopened

For the exact `n=6, k=2`, target-corank-two Vandermonde fixture, the two Gale
vectors are fourth finite differences.  With four lift parameters and

\[
C+UG^{\mathsf T},
\]

all eight target equations remain exact.  Its fifteen `2 x 2` Plücker
coordinates are all genuinely quadratic.  They are therefore represented as
fifteen divisor nodes rather than rows of a fictitious affine wall matrix.

For every four indices, the chart adds the ternary relation cell

\[
\Delta_{ij}\Delta_{kl}-\Delta_{ik}\Delta_{jl}
 +\Delta_{il}\Delta_{jk}=0.
\]

All fifteen Plücker relations vanish as sparse polynomials in the four lift
variables.  The resulting object is a **quadratic divisor hypergraph**: 15
coordinate/divisor nodes, 15 syzygy cells, maximum relation arity three.  It
preserves precisely the nonlinear information that the old wall/Gale adapter
could not carry.

## Positive boundary transport is a span

A finite positive-presentation control has six parent presentations
`(a,b,c) >= 0` with sum two and three boundary presentations `(u,v) >= 0`
with sum two.  Redistribution of the presentation mass gives a 14-row span

\[
P\longleftarrow R\longrightarrow B.
\]

Both projections are surjective and the semantic square commutes, but five of
the six parent presentations have multiple boundary images.  Consequently no
termwise function represents this positive transport.  Naively deleting the
third coordinate also fails on explicit presentations.

This does not make residue ill-defined.  It says that residue is single-valued
after the semantic fold while the presentation-level lift is naturally a
correspondence.  The chart's relational semantics can retain all choices and
their residual redistribution coordinate.

## Consequence and limit

Two formerly awkward boundaries now fit one language: nonlinear divisors are
constraint hypergraphs, and positive restriction is a relation/span.  This is
a bounded constructive replacement for forcing either into a linear map.
The positive span is an exact toy presentation model, not yet the full
amplituhedron canonical-form residue correspondence.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/nonlinear_positive_chart.py
```

Frozen evidence: [nonlinear-positive-chart-v1.json](evidence/nonlinear-positive-chart-v1.json).
It records 24/24 checks and five caught mutations.  Archive SHA-256:
`4e9f15600a39c4e5319ba95ee544fed785d15df9b11af84159fef91e05e1c20d`;
report digest:
`a66fd9f714c92009fe0a60d7d8e8505ed5d03102d87435957216520032e9a00e`.

## Status

**Quadratic relation object promoted; positive presentation span promoted as a
finite model; geometric residue identification remains open.**
