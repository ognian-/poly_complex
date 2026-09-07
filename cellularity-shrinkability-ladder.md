# Contractible, cell-like, cellular, and shrinkable are different types

Status: source-calibrated implication ladder. Date: 2026-09-07.

The four predicates belong to three levels:

| predicate | input type |
|---|---|
| contractible, cell-like | a compactum |
| cellular | a compactum embedded in a specified manifold |
| shrinkable | an upper-semicontinuous decomposition in an ambient space |
| near-homeomorphic | its quotient map and an approximation topology |

For compact metric spaces, contractible implies cell-like.  A cellular set
in a manifold is cell-like.  The reverse embedded implication fails: the
Whitehead continuum in (S^3) is cell-like but noncellular, detected by its
complement rather than its intrinsic shape.

More decisively for this campaign, Bing's dogbone decomposition has points
and tame arcs as elements, hence cellular nondegenerate elements, but the
decomposition is not shrinkable in (E^3).  Its quotient is not (E^3), even
though stabilization changes the verdict.  Thus

\[
 \boxed{\text{all fibres cellular}\not\Rightarrow
        \text{the decomposition is shrinkable}.}          \tag{CSL.1}
\]

This is the exact error that an object-by-object reading of a fold can make:
shrinking is simultaneous ambient control, not a predicate independently
checked on each fibre.

The negative sources are R. H. Bing, *A decomposition of (E^3) into points
and tame arcs such that the decomposition space is topologically different
from (E^3)*, Ann. of Math. 65 (1957),
[doi:10.2307/1970058](https://doi.org/10.2307/1970058), and the classical
Whitehead-continuum complement obstruction.  Bing's later stabilization is
kept for Work 1740.

The executable ladder includes a ball and the singleton decomposition as
positive calibrations.  No homology flag is allowed to discharge an embedded
or family-level predicate.

> **Freeze evidence, not ontology.**
