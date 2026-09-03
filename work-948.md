# Work 948 — the Catalan tower becomes an actual completed object of Solid

Status: complete. Date: 2026-09-03.

The executable construction is
[apoly/completed_solid_catalan_sheaf.py](apoly/completed_solid_catalan_sheaf.py),
with evidence in
[evidence/completed-solid-Catalan-sheaf-v1.json](evidence/completed-solid-Catalan-sheaf-v1.json).

## Result

The inverse limit of the integral truncation tower is

\[
\widehat M=\prod_{k\ge0}\mathbf Z z^k.
\]

It is a solid abelian group because `Solid` is closed under limits/products,
and it is separately z-adically complete by construction.  Catalan
convolution and multiplication by `1-zC(z)` act coordinatewise by finite
sums, are continuous inverse automorphisms, and preserve every truncation.

On a split finite cover, the constant sheaf with fiber `Mhat` has the
codiscrete comparison nerve.  Across fourteen coefficient/arity panels,
Catalan action commutes with every Čech boundary and the extra-degeneracy
contraction is coefficientwise exact.  The operator therefore descends as
a natural endomorphism of this completed solid comparison sheaf.

Completion and solidification remain two different structures in the
receipt.  The result also does not identify the countable product with a
free solid measure module on a profinite set.  Most importantly, the cover
is still split; nonsplit descent is the next gate.

The solid closure input is sourced from Scholze's
[*Lectures on Analytic Geometry*](https://www.math.uni-bonn.de/people/scholze/Analytic.pdf).

> **Freeze evidence, not ontology.**
