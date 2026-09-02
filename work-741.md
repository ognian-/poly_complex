# Work 741 — Shared phantom obstruction

## Purpose

Work 740 gave every missing incidence a private contractible helper.  That is a
safe normalization, but a chart will often want to share helpers.  This work
asks for the exact obstruction to that compression before any geometric
realization is claimed.

The governing rule remains **freeze evidence, not ontology**: the calculation
below concerns finite rational chain data.  It does not identify every formal
repair with a regular CW, polyhedral, or metric cell.

## Mixed-square theorem

Let a differential be enlarged by repairs

\[
 D=d+\delta _1+\cdots+\delta _r .
\]

If every private repair has already been checked against the old differential,
then the remaining square is

\[
 D^2=\sum_{i<j}(\delta_i\delta_j+\delta_j\delta_i).
\]

Thus two repairs may share a helper only after their mixed (Maurer–Cartan)
obstruction

\[
 \Omega_{ij}=\delta_i\delta_j+\delta_j\delta_i
\]

vanishes.  Vanishing is necessary for a chain complex, but it is not sufficient
for a semantics-neutral compression: the relative helper attachment must also
be acyclic.

## Exact bounded atlas

The executable probe enumerates eight oriented primitive exact repairs of

\[
 \mathbb Q\longrightarrow\mathbb Q^2\longrightarrow\mathbb Q
\]

and all 28 unordered pairs.  It finds:

| class | count |
|---|---:|
| mixed-square compatible | 20 |
| compatible and relatively acyclic | 8 |
| compatible but non-acyclic | 12 |
| incompatible | 8 |
| nontrivial oriented cross-cancellations | 8 |

The smallest useful witnesses are explicit.

* `R00 + R04` has cross terms `1` and `-1`; their cancellation makes the
  shared total square-zero and its Betti vector is `(0,0,0)`.
* `R00 + R01` has zero cross terms but Betti vector `(1,1,0)`.  Compatibility
  alone therefore leaves new homology.
* `R00 + R05` has obstruction `2`, so the proposed shared boundary does not
  square to zero.

The obstruction and acyclicity verdict survive an invertible shear of the
helper coordinates.  They are properties of the repair, not of the displayed
basis.

## Helper-rank lower bound

A second control uses the rank-two identity defect.  A one-dimensional linear
helper contributes rank at most one, so it cannot cancel that defect.  Two
helper channels do, via the exact factorization

\[
 -I_2=(-I_2)I_2.
\]

This supplies a cheap lower bound for rank-skipping chart normalization:
helper dimension is constrained by curvature rank, not merely by path depth.

## Consequence for the chart

Private exactification remains the default.  A chart may compress two repairs
into a shared helper only when both gates pass:

1. the mixed Maurer–Cartan obstruction is zero;
2. the relative helper attachment is acyclic.

For the depth-two fixture this reduces eight private coordinates to six, but
only for the eight safe pairs.  Orientation is semantic data: deleting it
destroys valid cancellations.

This sharpens the role of phantom pairs.  They are a normalization device with
a computable interaction law, not permission to invent arbitrary incidence.

## Reproducibility

Run:

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/shared_phantom_obstruction.py
```

Frozen evidence: [shared-phantom-obstruction-v1.json](evidence/shared-phantom-obstruction-v1.json).
The report has 20/20 checks, four caught mutations, no historical Work replay,
archive SHA-256
`8d0ad5c29519e58e3eceab313419e50d2f9a5020cb5395997e4d288a50ce027e`,
and report digest
`5a89f95aee68373604b2216e241dd8642441b4b69be336e28f8b78a2f9a4aab0`.

## Status

**Promoted, bounded.**  Mixed-square cancellation plus relative acyclicity is
the exact sharing criterion in this finite linear model.  Extension to general
incidence schemas and geometric realizability remains a later theorem, not a
silent assumption.
