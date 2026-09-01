# Work 705 — Reflection-augmented amplituhedron campaign charter

Status: complete. Date: 2026-09-02.

This Work freezes the amplituhedron adapter campaign before constructing any
candidate relation, score, or preferred interpretation.  Works 705–722 will
test whether Theory 48's relative observer geometry contributes exact
mathematics to small amplituhedra rather than merely sharing positive-geometry
vocabulary.

The executable charter is
[apoly/amplituhedron_reflection_charter.py](apoly/amplituhedron_reflection_charter.py),
with canonical archive
[evidence/amplituhedron-reflection-charter-v1.json](evidence/amplituhedron-reflection-charter-v1.json).

## Mathematical entry point

For a positive matrix \(Z\), the amplituhedron is the image

\[
\pi_Z:\operatorname{Gr}_{\ge0}(k,n)
\longrightarrow
\operatorname{Gr}(k,k+m).
\]

The campaign treats this as a typed fold only after declaring:

\[
\boxed{
\text{source cells}
\longrightarrow
\text{image strata}
\quad+\quad
\text{fiber/provenance residual}.}
\]

Canonical forms, boundary residues, projective charts, Euclidean metrics,
triangulations, and proof relations are separate observers on that packet.
The recursive-residue definition comes from
[Positive Geometries and Canonical Forms](https://arxiv.org/abs/1703.04541).
The \(k=1\) cyclic-polytope sector and the positive-Grassmannian definition
are documented in
[The m=1 amplituhedron and cyclic hyperplane arrangements](https://arxiv.org/abs/1608.08288).
The fiber and triangulation interface is motivated by
[Triangulations and Canonical Forms of Amplituhedra](https://arxiv.org/abs/2010.07254)
and the exact \(m=2\) sign/triangulation theory by
[The m=2 amplituhedron and the hypersimplex](https://arxiv.org/abs/2104.08254).

## Frozen exact fixtures

1. **Cyclic \(k=1\) carriers.** Integer moment-curve images for
   \(m=1,\ldots,4\), minimal fibers \(n=m+2\), and polygons through
   \(n=7\).
2. **Minimal corank-one fibers.** The source simplex is one dimension above
   its cyclic-polytope image; its kernel circuit, two triangulations, and
   source filler will be retained.
3. **A genuine \(k=2\) fiber.** One exact
   \(\mathcal A_{5,2,2}\) fixture uses a totally positive integer
   Vandermonde matrix and one positive target.  Its lift fiber will be cut
   out exactly by Plücker halfspaces.
4. **Chart/metric controls.** Invertible target basis changes and selected
   Euclidean pairings will test canonical persistence against metric
   distortion.

The third fixture is bounded evidence, not a classification of
\(m=2\) amplituhedra.

## Relative observer grammar

The packet has ten optional observer fields:

- source-cell incidence and orientation;
- positive map and image stratum;
- canonical differential form;
- oriented boundary residue;
- triangulation and internal-boundary cancellation;
- fiber support, circuit, and provenance;
- projective or affine chart;
- optional Euclidean Gram and distortion;
- coefficient Hodge and maximal-minor syzygy; and
- proof-relevant filler or an explicit missing filler.

Relative dimensions retain the Theory 48 reading:

\[
0:\text{state/form/fiber},\quad
1:\text{boundary or chart map},\quad
2:\text{residue or flip relation},\quad
3:\text{triangulation relation or filler}.
\]

## Reflection boundary

Nine query shapes are frozen.  They can compare:

- coefficient equality with oriented-form sign;
- circuit signs with triangulation membership;
- active Plücker walls with source incidence;
- equal targets with fiber provenance;
- triangulation equality with a source filler;
- canonical persistence with affine or metric distortion;
- canonical symmetry with chart stabilizers;
- maximal-minor circuits with Hodge/syzygy transport; and
- known adapter squares with an explicit missing corner.

Works 717–719 separate literal census, candidate generation, and independent
checking.  Reflection may surface a diagram; it cannot ingest or prove it.

## Nonclaims frozen

The charter explicitly rejects, among other overextensions:

- identifying the kinematic associahedron with an amplituhedron;
- inferring differential orientation from coefficient residues;
- treating every amplituhedron as a polytope;
- identifying source cells from equality of triangulated forms;
- inferring affine or metric equivalence from canonical-form equality;
- promoting one \(\mathcal A_{5,2,2}\) fiber to a classification;
- calling the source map globally injective;
- treating fiber volume as a conservative residual;
- turning spurious-pole cancellation into an automatic proof filler; and
- allowing reflection to certify its own candidates.

The archive contains no candidate fields or scores and invokes no historical
Work replay.

## Reproduction

    python -c \
      'import sys; sys.path.insert(0, "apoly"); import amplituhedron_reflection_charter as m; print(m.self_check())'

Frozen report digest:

    f5466e39b29965ae8d00c8defe8b576b1ee9b0a3016a082d90210f233e2c7e74

> **Freeze evidence, not ontology.**
