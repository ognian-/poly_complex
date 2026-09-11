# Theory 120 source contract

Status: prospectively frozen before native calculation.
Date: 2026-09-11.

## Pinned primary archives

Eleven version-pinned primary-source archives are read from the sibling
literature store. Work 3192 byte-checks every `source.tar`; conclusions are
licensed only at the row in which they appear.

| source | licensed input | not licensed |
|---|---|---|
| Lin--Zhang, `2609.03784v1` | rational noncommutative Hodge for the declared very-general split squarefree binary-form family; explicit rank-one graded matrix factorizations, boundary--bulk generation, Burau monodromy, sector ranks, and Orlov transfer | the integral, arbitrary-family, arbitrary-hypersurface, or unrestricted classical Hodge conjecture |
| Lin, `2102.03481v2` | source-native noncommutative Hodge definitions and comparison with the classical rational statement for `Perf(X)`; additivity under suitable semiorthogonal decompositions | automatic degeneration, integral surjectivity, or a cycle lift from a Hochschild class |
| Blanc, `1211.7360v4` | topological K-theory of complex dg categories and the topological Chern character into periodic cyclic homology | identification of `K_0`, `K_top`, `HH`, `HN`, and `HP`, or surjectivity for an arbitrary category |
| Perry, `2004.03163v2` | integral and variational categorical Hodge interfaces under the hypotheses stated there | promotion of the rational Lin--Zhang theorem to an integral theorem |
| Polishchuk--Vaintrob, `1002.2116v2` | explicit boundary--bulk/Chern formula for matrix factorizations | generation or linear independence in the selected split family without a native check |
| Polishchuk--Vaintrob, `1105.2903v4` | Thom--Sebastiani and CohFT structures for matrix singularities | the campaign's signed finite tensor formula without checking its conventions |
| Preygel, `1101.5834v1` | Thom--Sebastiani and duality context for matrix factorizations | properness of an arbitrary factorization category or the chosen finite arithmetic rank |
| Orlov, `math-0503632v3` | the three Gorenstein-parameter chambers relating graded singularity categories and projective hypersurfaces | equivalence in the two nonzero-parameter chambers, or invariance without exceptional summands |
| Cattani--Deligne--Kaplan, `alg-geom-9402009v1` | algebraicity of Hodge loci in a polarized variation | algebraicity of cycles, the Hodge conjecture, or equality of Hodge and cycle loci |
| Nikolaus--Scholze, `1707.01799v2` | the spectral Tate diagonal, its additivity mechanism, and its algebraic no-go boundary | a coefficient-compatible cyclotomic structure on the campaign's finite edge model |
| Nakamura--Yoshino, `1710.08625v1` | derived Mayer--Vietoris/Čech constructions for families of ideals | exactness of the quotient-incidence complex for every arrangement |

## Source-native distinctions

1. For a smooth proper dg category `C`, rational noncommutative Hodge classes
   are defined through a pullback involving `K_top(C)`, `HN(C)`, and `HP(C)`
   and then projected to `HH_0(C)`. The inverse image is essential; the map
   from negative to periodic cyclic homology cannot be silently inverted.
2. The categorical Hodge conjecture compares the image of the Hochschild
   Chern character from `K_0(C)_Q` with those noncommutative Hodge classes.
   It does not say that every Hochschild class is algebraic.
3. A boundary--bulk class is an explicitly computable categorical Chern
   class. A class becoming a Chow cycle requires a separate realization and
   relift passage.
4. Semiorthogonal decomposition gives additive invariants, while Orlov's
   three chambers determine which side contains exceptional objects. Only
   the Calabi--Yau chamber is an equivalence without extra summands.
5. Algebraicity of the Hodge locus controls where a rational class remains
   Hodge. It does not produce an algebraic cycle representing that class.
6. The Tate edge of an Eilenberg--MacLane spectrum can have a faithful finite
   degree-zero shadow even when full spectral and cyclotomic coherences have
   not been constructed.

## Native versus source-backed work

Finite linear algebra, finite-field Fourier ranks, incidence homology,
mapping cones, determinant formulas, augmentation lattices, direct-sum
residuals, and lift groupoids are recomputed natively. Properness,
degeneration, categorical Chern comparisons, monodromy-to-Hodge passage, and
Orlov transfer retain their exact source guards.

## Nonclaims

This source contract is not a claim that:

- the unrestricted Hodge conjecture is proved;
- a rational theorem has an integral lift;
- every rational Hodge class in every member of the split family is
  algebraic;
- `HH_0`, `HN_0`, `HP_0`, `K_0`, and `K_top,0` are interchangeable;
- every boundary--bulk class is the class of a geometric subvariety;
- every noncoordinate ideal arrangement has vanishing derived incidence
  residual;
- the dual-number Tate edge supplies a circle action or cyclotomic
  Frobenius; or
- heuristic search has proof authority.

> **Freeze evidence, not ontology.**
