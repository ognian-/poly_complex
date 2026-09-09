# Valuation--coset source and bridge ledger

Status: frozen at Work 2218. Date: 2026-09-09.

## Primary-source authority

The external authority is
[Lamy, *Tame polynomial automorphisms*, arXiv:2609.05655v1](https://arxiv.org/abs/2609.05655v1),
submitted 4 September 2026.  The paper is a survey about actions of tame
polynomial automorphism groups on coset and valuation complexes.  This
campaign imports only the following claims, with their native hypotheses.

| Claim | Authority retained here |
|---|---|
| Coset vertices | affine-equivalence classes of extendable partial coordinate tuples; maximal simplices are nested flags |
| Group action | precomposition gives a type-preserving action with a standard simplex as fundamental domain |
| Dimension two | the coset complex is the Bass--Serre tree attached to the amalgam description |
| Dimension three | in characteristic zero the triangle complex is simply connected, contractible, and Gromov hyperbolic, using degree reduction and corrected curvature |
| Orthogonal dimension four | the stated square complex is CAT(0) and hyperbolic under the paper's algebraically closed characteristic-zero hypotheses |
| Valuation apartments | monomial valuations in polynomial coordinate systems, with positive projective weights and ordered chambers |
| Stabilizers/intersections | the paper's monomial/linear stabilizer description and fixed-set apartment intersection result |
| Metric | zero-sum logarithmic weights give Euclidean apartments; the induced pseudometric is a complete metric and apartment inclusions are isometric |
| Projection | the paper constructs a continuous surjection from the valuation complex to the coset complex by clipping normalized weight ratios |
| Dimension-three valuation space | in characteristic zero it is simply connected and locally CAT(0), hence complete CAT(0) |
| Dynamics | weighted degrees, leading maps, algebraic stability, and elliptic/parabolic/loxodromic action types are used within their stated scope |

The source does **not** assert that the valuation-to-coset projection is a
homotopy equivalence, that all dimensions are CAT(0), or that the complexes
are buildings.  The obstruction in dimension at least five and the open
dimension-four situation are retained rather than smoothed away.

## New derived constructions

The following are project constructions, not claims of the paper:

- splitting a logarithmic ratio into its clipped coordinate and excess;
- treating the excess as a local metric residual;
- adding apartment address and stabilizer/fibre data for global
  reconstruction;
- comparing corrected curvature with a discrete Stokes transgression;
- reading polynomial relation disks as ETP proof cells;
- adapting the structures to object-per-dimension, Newton/toric,
  HN/building, ComparisonNerve, Work2, BGP, EML, and meta-grammar search.

Each construction must earn its own finite theorem or remain explicitly
heuristic/conjectural.

## Exact reusable laboratory

The module `apoly/valuation_coset_common.py` supplies dependency-free sparse
rational polynomials, composition, affine-span classes, weighted valuations,
Newton and leading supports, projective log metrics, chambers, and the
clipping/excess split.  These are finite witnesses.  They do not materialize
the infinite source complexes and they do not replay historical Works.

