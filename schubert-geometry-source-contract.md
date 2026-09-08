# Subword, smoothness, and Bott--Samelson source contract

Status: frozen at Work 1973. Date: 2026-09-08.

## Source identities

### SG1

- Allen Knutson and Ezra Miller, *Subword complexes in Coxeter groups*;
- arXiv:math/0309259v1, submitted 2003-09-16;
- source SHA-256:
  `54018e23dac59348c2a9b8409cda10a277a30b2d5730411fcd79b091edf9c348`;
- PDF SHA-256:
  `e87f54214b3a6619e0f14bcddec50ef57d0711e3cdc7d3b70af645716d3207a2`.

### SG2

- Sara Billey and Alexander Postnikov, *Smoothness of Schubert varieties via
  patterns in root systems*;
- arXiv:math/0205179v2, revised 2004-06-01;
- source SHA-256:
  `8e7375a8f7b9cc54bec2260c97cf0a2449d63f0d8f4463b19f094bc841977cef`;
- PDF SHA-256:
  `644687311506a89a1bc2efd42ea2c87c15901589e926c6ed81e189f06dc3d42b`.

### SG3

- Sergio Da Silva, *Strict Bott-Samelson Resolutions of Schubert Varieties*;
- arXiv:1702.03468v2, revised 2018-01-02;
- source SHA-256:
  `19987acd1ee327f6fa14e0562d1e509ca8cea15bdf1b8c3b2243619e79f2c593`;
- PDF SHA-256:
  `3690a289216ed426dc03d6622d6ba6cb72d29c4fb6bf2b7a296b7f026316d774`.

The sources are not vendored.  Their authority is `guarded-source`.

## Guarded source claims

1. `SG1` associates a subword complex to a word in simple reflections and a
   Coxeter-group element.
2. `SG1` proves its subword complexes are homeomorphic to balls or spheres.
3. `SG1` relates their Hilbert series to reduced-expression combinatorics and
   Grothendieck polynomial formulas.
4. `SG2` recalls the type-A criterion: `X_w` is smooth exactly when `w`
   avoids `3412` and `4231`.
5. `SG2` generalizes smoothness and rational-smoothness pattern criteria to
   root-subsystem patterns under its hypotheses.
6. `SG3` treats Bott--Samelson maps as resolutions attached to expressions
   and distinguishes ordinary resolution from strictness over the smooth
   locus.
7. `SG3` explicitly shows that the common Bott--Samelson resolution need not
   be an isomorphism over the whole smooth locus.
8. `SG3`'s positive strictness classifications are confined to its stated
   type-A ranks and expression choices.

## Imported background

1. The complete flag variety `Fl_n(C)` is a smooth projective complex
   manifold with Bruhat cells indexed by `S_n`.
2. A Bruhat cell indexed by `w` is complex affine of dimension `ell(w)`.
3. Its closure is a Schubert variety and may be singular.
4. Reduced words related by Coxeter moves can give distinct resolution
   presentations of the same indexed closure.
5. Torus fixed-point tangent weights and localization data are typed
   observers, not complete neighborhood invariants.
6. The campaign's finite word schemas are combinatorial shadows unless a
   geometric construction or source edge is explicitly attached.

## Explicit nonclaims

1. A subword complex is not automatically a Schubert variety.
2. Ball or sphere topology does not determine an initial ideal.
3. Shellability does not prove smoothness of a Schubert closure.
4. Pattern avoidance does not reconstruct the singular scheme.
5. Smoothness of `Fl_n` does not imply smoothness of every Schubert variety.
6. Smoothness of the open Bruhat cell does not extend automatically to its
   closure.
7. A reduced word alone is not a constructed algebraic resolution.
8. Equal polynomial classes do not identify exceptional fibres.
9. A Bott--Samelson resolution is not assumed strict.
10. `S4` verification does not prove the arbitrary-rank criteria.
11. Type-A pattern semantics do not descend automatically to `B2` or
    `I2(5)`.
12. These sources supply no EML, superconnection, perfectoid, condensed, or
    reflective-search theorem.

## Campaign use

Native finite models keep `cell`, `closure`, `resolution`, `exceptional
residual`, and `source theorem` as distinct sorts.  Matching a sourced
classification is a `models` edge, never an automatic authority promotion.

