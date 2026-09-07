# Fold fibres as decompositions

Status: exact typed adapter, with a guarded topological realization. Date:
2026-09-07.

## 1. The adapter

For a surjective typed fold (q:X\to Y), define

\[
 \mathcal D_q=\{q^{-1}(y):y\in Y\}.                       \tag{FFD.1}
\]

This is the canonical fibre decomposition: its elements are disjoint, cover
(X), and retain exactly which source attachments were identified.  An
observer (f:X\to Z) descends through (q) precisely when it is constant on
every member of \(\mathcal D_q\).  Thus the residual of a relative fold is not
an informal list of lost labels; it is the family

\[
 y\longmapsto(q^{-1}(y),\;\text{non-descending observers on }q^{-1}(y)).
                                                               \tag{FFD.2}
\]

Work 504's vertex fold is the finite witness: the fibre over `r` is
`{u,r}`, while the side vertex remains a singleton.  Root values descend;
distinct leaf/root frames do not.  The executable artifact checks both cases.

## 2. Topological transport

There is a clean but guarded bridge to decomposition theory.  If (X) is
compact Hausdorff, (Y) is Hausdorff, and (q:X\twoheadrightarrow Y) is
continuous, then its fibres are compact and the fibre decomposition is upper
semicontinuous.  Equivalently for this quotient setting, saturated
neighbourhood control is inherited from the closed/proper character of the
map.

This bridge does **not** say that every combinatorial fold has a suitable
ambient realization.  A `TopologicalGuard` therefore records compactness,
Hausdorffness, continuity, surjectivity, properness, complete metrizability,
compact fibres, and upper semicontinuity separately.  Only a supplied
realization may discharge those fields.

## 3. Consequence for the unified complex

The relative ranks now have a source-native interpretation:

\[
 \text{source attachments}
 \xrightarrow{q}
 \text{quotient cell}
 \quad\text{with fibre residual }\mathcal D_q.             \tag{FFD.3}
\]

Nested folds compose as iterated decompositions, but the first-stage fibre
partition cannot in general be reconstructed from the composite fibres.
This is why relative fold data remain part of the packet even when the final
quotient is fixed.

No shrinkability follows from (FFD.1).  It supplies the object to which the
Bing criterion can later be applied; it does not satisfy that criterion.

> **Freeze evidence, not ontology.**
