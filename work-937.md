# Work 937 — coherence is carried by typed fillers, not inferred from endpoints

Status: complete. Date: 2026-09-03.

The executable construction is
[apoly/braided_coherence_cells.py](apoly/braided_coherence_cells.py), with
frozen evidence in
[evidence/braided-coherence-cells-v1.json](evidence/braided-coherence-cells-v1.json).

## Result

The harmonic-Catalan rotation chart now has actual coherence cells.  The
five-vertex chart has its pentagon filler; the fourteen-vertex chart has
three square and six pentagon fillers.  Exact transports obtained as a
coboundary have zero holonomy on every boundary.  Over the four tested
coefficient fields, those fillers kill the graph-level first homology.

For graded colors in `Z/N`, the crossing exponent

\[
\beta(a,b)=ab\pmod N
\]

obeys both hexagons, Yang--Baxter, and Reidemeister II for
`N = 2,3,5,7`.  The exact Artin representation supplies a separate
nonabelian witness.  A constant crossing phase passes Yang--Baxter but fails
the hexagon, proving that the cell families cannot be conflated.

Consequently, coherence in the global relation complex has a concrete
relative-dimensional reading: paths are comparison arrows; square,
pentagon, hexagon, and Yang--Baxter attachments are distinct repairs of
their boundary residuals.  Endpoint equality alone authorizes none of them.

No universal coherence theorem and no completeness claim is made.  The
finite charts are witnesses and counter-witnesses, not a frozen ontology.

> **Freeze evidence, not ontology.**
