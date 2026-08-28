# Work 255 — The Intrinsic Cellular Higher Descent Theorem

Status: complete.

Date: 2026-08-28.

## Theorem

Let bounded finite-free integral chain complexes carry two composable
homotopy-commutative squares with corrections `Q01,Q12`, and a direct square
with correction `Q02`. Then the pasted correction is

```text
Qpaste = Q12 R01 + S12 Q01.
```

If a supplied degree-two map `H` satisfies

```text
Q02 - Qpaste = dH - Hd,
```

the direct and pasted corrected cone maps are chain-homotopic through the
forced block `-H`, and their corrected homotopy-fiber maps are chain-homotopic
through the forced lower-left block `H`. Fiber maps paste strictly. These are
the inherited generic clauses of coherent fibered descent, proved by block
multiplication rather than by the example below.

Now suppose the corrections are realized in an admitted oriented cellular
carrier by presentation vertices `p0,p1,p2`, edge chains `qij` with

```text
d(qij) = pj - pi,
```

and a supplied oriented 2-chain `f` with

```text
d(f) = q01 + q12 - q02.
```

Then

```text
H = -f
```

is a carrier-native secondary comparison for direct-minus-pasted correction.
The edge cycle defines the precise obstruction class in
`ker(d1)/im(d2)` when no admitted filler is present. Rectangular integral
coefficient maps preserve every displayed equation and composition, although
nonfaithful maps need not reflect vanishing.

For the interval-union indexed family of these triangles, restriction,
intersection, and compatible union are closed and retain `Q`, `H`,
orientation, coefficients, and provenance without ambient enumeration. At
`N=10^12`, three stored schemas denote `7N` virtual cells.

## Proof

Expanding the two square defects gives the paste formula. The difference of
two corrections for one outer square is a degree-one cycle. The displayed
`H` equation gives its boundary, and substitution into the standard cone and
fiber block differentials yields the two homotopies. The fiber composition
law follows by multiplying the lower-triangular block maps.

In the cellular clause,

```text
d(q01+q12-q02)
 = (p1-p0)+(p2-p1)-(p2-p0)
 = 0.
```

The face incidence makes this cycle `d(f)`, hence
`q02-q01-q12=d(-f)`. This is exactly the generic secondary equation because
the presentation source is concentrated in degree zero. The single triangle
calculation gives `H=-1`; the opposite sign leaves residual
`(-2,-2,2)`.

The triangular 1-skeleton has cycle group generated primitively by
`z=q01+q12-q02`. Attaching a face by `m z` gives quotient `Z/m`, with `m=0`
interpreted as `Z`; this proves the stated obstruction cases. Kronecker's
mixed-product law proves coefficient naturality. Half-open interval endpoint
arithmetic proves the lazy meet/join clauses and literal overlap agreement
gives unique compatible union.

## Bounded corollaries

- Factor, EML/branch, and cellular carriers realize the same nine-operation
  algebraic spine, but only the cellular carrier currently has a native face
  and genuine triple panel.
- A supplied HDAG joint-history record maps to cellular `H`; the formal image
  does not reconstruct joint history.
- Paste/fill/collapse geometry gives exact dynamic features but no semantic
  classifier.
- Triple-aware extraction filters real lazy projections before declared,
  target-dependent cost.

## Exact boundary

The theorem does not assert automatic fillers, generic Čech/hyperdescent,
all-carrier intrinsic faces, coefficient reflection, semantic meaning from a
formal cell, history reflection, metric classification, a canonical cost, or
a fixed object-per-dimension ontology. Ten such formulations and their
reopening data remain in the executable report.

This is the first theorem in the lineage where the arranged carrier's own
geometry supplies the secondary coherence rather than merely supporting an
externally introduced `H`.

> **Freeze evidence, not ontology.**
