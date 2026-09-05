# Prospective exact-cotangent search adapters

Status: frozen before search. Date: 2026-09-05.

Three independent exact-cotangent bundles now use the established generic
constructor/observer interface:

| bundle | coarse collision | finer observers |
|---|---|---|
| continuation | equal endpoint chain map and homotopy | face count, boundary support, oriented second boundary |
| scale | equal unfiltered chain/homology ranks | Maslov grading, strip energy, generator action, full filtered signature |
| polygon | equal strict associative \(q_2\) shadow | \(K_4\) endpoints, boundary support, orientation type, oriented boundary |

The continuation objects compare a full six-faced cube with side-face and
broken-face deletions. The scale objects compare positive and negative
multiples of \(\varepsilon\), so energy sees magnitude while grading sees
sign. The polygon objects compare the complete oriented interval, either
single-endpoint deletion, and an unsigned interval.

Eighteen training and eighteen holdout objects are content-addressed. Their
recipes, identifiers, coarse observers, fine observers, costs, and declared
losses are sealed here before collision search. The holdouts use different
moduli cubes, scales, and \(K_4\) relation ports from training.

These adapters contain no search policy and no theorem authority. They are
designed to ask whether the unchanged kernel discovers the need for action,
energy, grading, orientation, and compactified boundary information.

> **Freeze evidence, not ontology.**
