# Theory 112 Connes source contract

Status: pinned source boundary. Date: 2026-09-10.

## Primary reconstruction theorem

The primary source is Alain Connes,
[*On the spectral characterization of manifolds*](https://arxiv.org/abs/0810.2088v1),
`arXiv:0810.2088v1`. The retrieved PDF has SHA-256

```text
50981b73078009f4bd5dd9b26e366bd63a9fd02093b7e916c016a71751f5b8e0
```

The imported conclusion is scoped exactly: a commutative spectral triple
satisfying the paper's strengthened reconstruction hypotheses determines the
algebra of smooth functions on a unique smooth oriented compact manifold; its
operator is of Dirac type and its metric is Riemannian. Theory 112 does not
import this conclusion for a finite graph, an incidence algebra, a singular
space, or a noncommutative presentation merely because it has a self-adjoint
matrix called `D`.

Existing project objects do not automatically satisfy any omitted axiom, and
the campaign does not import missing hypotheses from similarity of notation.

## Corrected almost-commutative companion

The source-boundary companion is Branimir Cacic,
[*A reconstruction theorem for almost-commutative spectral triples*](https://arxiv.org/abs/1101.5908v4),
`arXiv:1101.5908v4`. Version four explicitly incorporates the 2012 weak-
orientability correction. Its retrieved PDF SHA-256 is

```text
6c5ef49c7ae7d6eaeddc6d98696f2874d18e6e5b7fc15089ab48b2d936d3efb6
```

It supplies a guarded model for nontrivial finite algebra bundles and records
stability under suitable bounded perturbations. It does not make arbitrary
ETP fibres, presentation algebras, or linking bimodules almost-commutative
spectral triples.

## Three meanings of reconstruction

The campaign keeps three operations distinct.

1. **Gelfand reconstruction** obtains a compact Hausdorff space from a
   commutative unital C-star algebra.
2. **Connes reconstruction** obtains smooth oriented Riemannian manifold data
   only after the full commutative spectral hypotheses.
3. **Theory 111 concrete reconstruction** asks when representation-category
   comparison plus concrete Hilbert fibre functors recovers or identifies a
   universal C-star completion.

The second depends on far more than the first, while the third need not have a
commutative algebra or a manifold as receiver.

## Import firewall

- The cellular identity `D=d+d^dagger` supplies an operator candidate, not an
  algebra representation or bounded-commutator theorem.
- On finite-dimensional Hilbert space, self-adjointness after choosing a
  metric and compact resolvent are elementary, and every bounded operator is
  summable in the weak finite sense. Such automatic facts do not test metric
  dimension, regularity, absolute continuity, orientability, or duality.
- Connes' chain operator `B` belongs to cyclic homology. A spectral triple's
  Chern or JLO character belongs to cyclic cohomology until an explicit
  pairing or duality adapter is supplied.
- Isospectrality alone reconstructs neither incidence nor represented
  algebra.

Every later source theorem will be cited at the work where it is first used.
No unverified project object is asserted to satisfy a source hypothesis.

> **Freeze evidence, not ontology.**
