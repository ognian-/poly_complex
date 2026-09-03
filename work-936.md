# Work 936 — parenthesization and fixed-arity colored braiding form one chart

Status: complete. Date: 2026-09-03.

The construction is
[apoly/parenthesized_colored_braid.py](apoly/parenthesized_colored_braid.py),
with evidence in
[evidence/parenthesized-colored-braid-v1.json](evidence/parenthesized-colored-braid-v1.json).

## Result

Objects are pairs consisting of a binary parenthesization and a color word.
Associator arrows change only the tree; fixed-arity Artin generators change
the color order.  The `(a,a,b)` and `(a,a,b,c)` panels contain 66 objects in
two connected actual charts, while their formal codiscrete envelopes contain
3,636 pair addresses.

Positive and negative crossings have the same endpoints but distinct exact
Artin actions.  The pure braid `sigma_1^2` is invisible to the permutation
observer and remains distinct from the identity.  Yang--Baxter and
Reidemeister II hold under exact free-group automorphisms.

The standard block tensor preserves arity.  The historical generatorwise
`B_3 -> B_2` strand merge sends the two Yang--Baxter words to unequal
`B_2` elements and is retained as a failing control.  Thus arity-changing
copy or merge operations must be typed nodes outside the braid group.

No universal braided-PROP word problem is claimed and no historical Work is
replayed.

> **Freeze evidence, not ontology.**

