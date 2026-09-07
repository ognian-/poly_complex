# Dogbone and Whitehead hostile controls

Status: sourced negative calibration. Date: 2026-09-07.

## 1. A genuine family-level obstruction

Bing constructed an upper-semicontinuous decomposition of (E^3) into
points and tame arcs whose quotient is topologically different from (E^3).
Every nondegenerate fibre is therefore individually cellular and cell-like,
yet the decomposition cannot be shrinkable: otherwise the Bing criterion
would make the quotient near-homeomorphic, hence homeomorphic, to (E^3).

\[
 \boxed{\text{tame fibres one by one}
 \not\Rightarrow\text{simultaneous ambient shrinking}.}    \tag{HDC.1}
\]

This is R. H. Bing, *A decomposition of (E^3) into points and tame arcs
such that the decomposition space is topologically different from (E^3)*,
Ann. of Math. 65 (1957), 484--500,
[doi:10.2307/1970058](https://doi.org/10.2307/1970058).

## 2. A genuine embedding-level obstruction

The Whitehead continuum is cell-like, but its classical embedding in (S^3)
is noncellular.  Nested null-homotopy of neighbourhoods makes its shape
point-like; persistent linking in the complement obstructs the nested-ball
condition.  Thus shape data cannot reconstruct the ambient complement.

The two controls fail at different relative ranks.  Whitehead blocks the
passage from intrinsic fibre type to embedded fibre type.  Dogbone blocks the
passage from good embedded fibres to a good *family*.

The executable panel intentionally feeds the dogbone to three false
heuristics—tame fibres, cell-like fibres, and homology-trivial fibres.  All
three return positive while the sourced shrinkability verdict is negative.
This supplies the campaign's required genuine obstruction and a regression
test for later reflection search.

Bing's stabilized product result is retained as a separate fact, not used to
soften the direct verdict.  It becomes the subject of Work 1740.

> **Freeze evidence, not ontology.**
