# Work 502 — typed relative 3-complex format

Status: complete. Date: 2026-08-31.

## Format

`Coh_poly/typed-three-complex/v1` extends the earlier 2-complex contract with
ordered 3-cell shells.  Every shell term stores

~~~text
face identifier,
face orientation,
whisker path from the 3-cell base to the face base.
~~~

The archive therefore distinguishes an ordinary cellular coefficient from
a nonabelian identity among relations.

A fold stage now declares one of two face-interaction policies:

- `forbidden`, retaining the Work-490 face-disjoint rule;
- `relative-transport`, permitting fold edges in based face words and
  requiring later quotient transport.

Fold stages must still form a forest and partition all declared fold edges.

## Literal shell gate

For a shell term \((F,\epsilon,w)\), expansion inserts

\[
w\,\partial F^{\epsilon}w^{-1}.
\]

The ordered product of all expanded terms must freely reduce to the empty
edge word.  In the synthetic fixture,

\[
R\,A\,(fXf^{-1})^{-1}
\]

expands to eight signed edge steps and reduces exactly to zero steps.  The
validator checks the shell base, every whisker endpoint, face orientation,
order, sign, and expanded identity.

This is stronger than checking the ordinary vector `(R,A,-X)`.  A linear
dependence can survive after word order, whiskers, or basepoints have been
lost; the typed shell cannot.

## Hostile validation

Sixteen attacks reject:

- dangling endpoints, open faces, and invalid orientations;
- cyclic or incompletely declared folds;
- a face crossing a fold whose policy is `forbidden`;
- unknown shell faces and invalid shell orientations;
- a whisker ending at the wrong face base;
- missing, reordered, or sign-reversed shell terms;
- a wrong 3-cell base;
- incomplete adapter typing;
- unsealed semantic mutation;
- conflation of byte and semantic identity.

Canonical byte serialization and semantic sealing remain separate.  The
format reads no Work2 incidence and infers no 3-cell from homology.

~~~text
report  Coh_poly/work502-typed-three-complex-format/v1
digest  70ab88172e2a637af3a9e9c058141ae7cea4f22541fd9ca6692eee3332513d60
~~~

> **Freeze evidence, not ontology.**
