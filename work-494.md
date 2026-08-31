# Work 494 — ETP proof-holonomy adapter

Status: complete. Date: 2026-08-31.

## Conditional adapter

The carrier is given an explicit ETP reading, rather than being declared
intrinsically proof-theoretic:

~~~text
vertices     proof presentations;
whiskers     invertible proof comparisons in the local-system lane;
core loops   proof automorphisms;
2-cells      supplied relations among those automorphisms.
~~~

The four-state representation assigns

- `k` to identity;
- `x` and `y` to disjoint commuting transpositions;
- `t` to an involutive double transposition.

The image is the nonabelian order-eight dihedral group.  All three face words
act trivially, so the proof transport is flat:

\[
k=1,\qquad[x,y]=1,\qquad t^2=1.
\]

These equations are now literal consequences of attached 2-cells, not
relations guessed from endpoints.

## Twisted proof homology

Linearizing the four proof states over the rationals gives core twisted
homology

\[
(H_2,H_1,H_0)=(4,5,1).
\]

The trivial rank-four representation on exactly the same cells gives

\[
(4,8,4).
\]

Thus incidence plus coefficient rank does not determine proof homology; the
actual proof action matters.  Adding the detached side root gives full
homology `(4,5,5)`.

The dihedral action has no individually fixed proof state, although its
permutation module has a one-dimensional invariant subspace because the
action is transitive.  Set-valued proof selection and linearized proof
release are therefore distinct observers.

## Fold compatibility and attacks

Five explicit bijections decorate the nested whiskers.  Their two-stage path
order is noncommutative, their root frames factor in reverse order, and all
five gauge exactly to identity as predicted by Work 493.

Seven attacks retain the adapter boundaries:

- a nontrivial `k` violates the nullhomotopy face;
- noncommuting `x,y` violate the commutator face;
- an order-three `t` violates the torsion face;
- a nonbijection is a directed repair, not a local-system arrow;
- permutation sign does not reflect proof automorphisms;
- absence of fixed states does not remove the linear invariant vector;
- no 3-cell coherence is inferred from the three relation cells.

The twisted `H2` rank is a chain invariant.  It is not renamed a count of
ETP coherences without explicit 3-dimensional proof data.

~~~text
report  Coh_poly/work494-etp-holonomy-adapter/v1
digest  529213451b61b79d165b7f4d345ebe573c1221e4e67a8f28e1844da8d169f5d1
~~~

> **Freeze evidence, not ontology.**
