# Schubert polynomial, Gröbner, and Newton source contract

Status: frozen at Work 1972. Date: 2026-09-08.

## Source identities

### SP1

- Allen Knutson and Ezra Miller, *Gröbner geometry of Schubert polynomials*;
- arXiv:math/0110058v3, revised 2003-09-17;
- source archive SHA-256:
  `ab6896b7f49f573d7901ca402a4c2207f352df1294da1184fa388c3553e3c1fa`;
- PDF SHA-256:
  `b4025f4052c9a27f189b38b3d9bb5edac1f4b901bcf75c32d5462a3ba485fb73`.

### SP2

- Alex Fink, Karola Mészáros, and Avery St. Dizier, *Schubert polynomials as
  integer point transforms of generalized permutahedra*;
- arXiv:1706.04935v2, revised 2017-06-16;
- source archive SHA-256:
  `052b348cd540d37cec55ae17af2dfafd4615e125b634ad0279011b669d7d63f9`;
- PDF SHA-256:
  `0669eb0d7b72fcaaadec9db41ac58d8f21df89befb99d010981426eed925b1fa`.

The sources and PDFs are not vendored.  Their nodes have
`authority = guarded-source`, never native-project authority.

## Guarded source claims

1. `SP1` associates a determinantal matrix Schubert ideal `I_w` to each
   permutation `w` and relates its multidegree to Schubert polynomials.
2. `SP1` relates suitable Hilbert series and multidegrees to ordinary,
   double, and Grothendieck polynomial representatives.
3. `SP1` supplies Gröbner bases of matrix minors for its declared term order.
4. `SP1` identifies the corresponding initial Stanley--Reisner complexes
   with permutation-diagram/subword-complex combinatorics.
5. `SP1` gives a positive weak-Bruhat recursion for the relevant facets and
   Schubert coefficients.
6. `SP1` proves the selected initial complexes Cohen--Macaulay through their
   shellable subword-complex models.
7. `SP2` proves that Schubert and key polynomials are positively weighted
   integer-point transforms of generalized permutahedra.
8. `SP2` applies more generally to dual characters of flagged Weyl modules
   of diagrams, under its stated definitions.

## Imported definitions and background

1. Type-A Schubert polynomials are indexed by finite permutations and obey
   the Lascoux--Schützenberger divided-difference recursion.
2. The longest permutation has top polynomial
   `x1^(n-1) x2^(n-2) ... x_(n-1)`.
3. The BGG divided-difference operator is
   `(f-s_i f)/(x_i-x_(i+1))` on integral polynomials when divisible.
4. Bruhat and weak orders, Rothe diagrams, rank matrices, and essential sets
   use fixed side and indexing conventions.
5. Stanley--Reisner and Hochster constructions retain their previously
   proved project meanings.
6. Newton polytopes forget coefficient multiplicities unless separately
   decorated.

## Explicit nonclaims

1. No source identifies a Schubert polynomial with a Schubert variety.
2. Polynomial equality does not recover singular scheme structure.
3. A Gröbner degeneration is not an isomorphism of the original variety with
   its initial union.
4. A bounded `S3/S4` computation does not prove either general source.
5. Positive coefficients do not imply that every coefficient is one.
6. An integer-point-transform theorem does not say the Newton polytope alone
   determines all coefficients.
7. Every generalized permutahedron is not asserted to occur as a Schubert
   Newton polytope.
8. Type-A polynomial formulas are not assigned automatically to `B2` or
   `I2(5)`.
9. Ordinary polynomial factorization is not Schubert multiplication.
10. A source citation does not promote a search-generated rule.
11. The campaign will use native finite arithmetic to reconstruct its
    fixtures; source claims remain source-guarded.
12. Neither source supplies EML, superconnection, sheaf-descent, or global
    relation-complex theorems.

## Campaign use

The source nodes provide targets and general theorem boundaries.  Native
fixtures may `model` them and may independently prove bounded cases.  They do
not inherit source authority through matching output.

