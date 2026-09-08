# Source and authority contract for arXiv:2609.04796v1

Status: frozen at Work 1920.

## Source identity

- author: Qingyun Zeng;
- title: *Superconnections, descent, and monodromy on transversely
  holomorphic foliations*;
- identifier: arXiv:2609.04796v1;
- submitted: 2026-09-04;
- abstract page: <https://arxiv.org/abs/2609.04796v1>;
- source archive SHA-256:
  `387e5520191d1821a455b8e90682d762d254d43ec8173768aeef300c0bd0de2b`;
- main TeX SHA-256:
  `9e991bdd206cb9eb345cd22bba4847ec85f1c8af2805d3f72f3ae328b9b5d1e6`;
- PDF SHA-256:
  `5097493a22ef5c7f48fe99593c09efb5995e8810a96482a87436e343d7c5e18b`;
- main TeX extent: 1606 lines.

The hashes identify the exact external material inspected.  The source and
PDF are not vendored into this repository.

## Guarded source claims

The following nodes have `authority = guarded-source-v1`, not native
project authority.

1. An elliptic involutive structure has adapted local charts
   `B^d x Delta^n` and mixed differential `d_R + bar_d`.
2. Its local structure sheaf is pulled back from holomorphic functions on
   the transversal and has regular local stalks of complex dimension `n`.
3. Every finite Maurer--Cartan object is locally homotopy gauge equivalent,
   after shrinking, to one concentrated over transverse holomorphic
   functions (Theorem `thm:local-mc`).
4. For every EIS, sheafification identifies the cohesive homotopy category
   with the globally bounded perfect derived category (Theorem
   `thm:noncompact`).
5. On compact boundaryless `X`, this is the bounded coherent derived
   category (Theorem `thm:main`).
6. Cohesive modules obey locally finite Cech descent with common amplitude
   and rank bounds; finite covers make those bounds automatic (Theorem
   `thm:eis-cohesive-descent`).
7. The coherent heart is equivalent to coherent analytic equivariant
   sheaves on the transverse monodromy groupoid and is independent of the
   complete transversal (Theorem `thm:coherent-monodromy`).
8. Passage from monodromy to holonomy retains exactly strict
   kernel-trivial coherent objects (Corollary
   `cor:coherent-holonomy-basic`).
9. For a holomorphic suspension, the cohesive category is the homotopy
   fixed-point category of the transverse automorphism (Theorem
   `thm:suspension-derived-monodromy`).
10. Suspension mapping complexes have the equivariant Ext spectral sequence
    and the elliptic involution example has self-Ext dimensions `(1,1)`.

## Imported ingredients, not new claims of the source or this project

1. Korman: EIS normal form, Poincare lemma, and flat-bundle comparison.
2. Chuang--Holstein--Lazarev: local-to-global comparison and homotopy
   invariance for Maurer--Cartan objects.
3. Block: Dolbeault cohesive-module comparison, local gauge construction,
   and quasi-representability.
4. Wei: twisted-complex descent by partitions of unity.
5. Kock--Moerdijk and Crainic--Moerdijk: monodromy-sheaf correspondence and
   change-of-transversal Morita equivalence.
6. Oka coherence and regularity of convergent power-series local rings.
7. Cartan theorem B on a Stein polydisc.
8. Standard group-cohomology computation for a cyclic action:
   `R Gamma(Z,M) = Cone(T-1)[-1]`.

## Explicit nonclaims and scope boundaries

1. The paper does not treat singular foliations.
2. It does not prove general derived monodromy for arbitrary EIS; the
   positive derived theorem is restricted to holomorphic suspensions.
3. Its coherent monodromy theorem is an abelian-heart theorem.
4. Ordinary monodromy or holonomy 1-groupoids do not recover all derived
   leaf topology, as its `S1` and `S2` examples show.
5. The unmodified sheafification functor is not asserted to be
   quasi-fully-faithful in the most general dg-enhanced setting.
6. On a noncompact manifold, globally bounded perfect objects are not
   identified with every bounded coherent complex.
7. Infinite locally finite descent is not valid without uniform amplitude
   and rank bounds.
8. Strict kernel-triviality in the heart is not replaced by a vague
   homotopy-trivial condition.
9. A transversely holomorphic suspension is not claimed to be a complex
   manifold; its total real dimension can be odd.
10. The paper does not supply EML, ETP, factorization, fold, compiler, or
    global-relation-complex theorems.
11. This campaign's finite models do not prove the analytic source claims.
12. A citation, even repeated through the atlas, never upgrades source
    authority to native authority.

## Campaign use

Each source node carries its hypotheses, theorem label, version, and
authority.  Every native finite shadow points to the source node by a
`models` edge, never an `implies` edge.  New adapters must be proved inside
their declared finite semantics or remain open interfaces.

