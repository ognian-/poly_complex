# Work 496 — factorization and poly-incidence adapters

Status: complete. Date: 2026-08-31.

## Factor-unit local system

The core receives the flat rational-unit character

\[
k\mapsto1,qquad t\mapsto-1,qquad
x\mapsto2,qquad y\mapsto3.
\]

All three face words evaluate to one.  Its twisted core homology is

\[
(H_2,H_1,H_0)=(1,1,0),
\]

and the detached side root changes the full profile to `(1,1,1)`.  Because
`x=2`, there is no nonzero fixed rational factor section on the main
component even though factor products can remain invariant.

## Unit gauge and valuation

The factor presentation

\[
(6,35)\xmapsto{\epsilon=5}(30,7)
\]

uses the gauge action

\[
(u,v)\mapsto(\epsilon u,\epsilon^{-1}v).
\]

The product `210` and its total prime valuation are unchanged, while both
ordered factor slots and their individual valuations change.  Product and
total valuation are therefore quotient observers of factor presentation,
not reconstructions of it.

The free unit holonomies have

\[
v_2(x)=1,\qquad v_3(y)=1,
\]

but every prime valuation sends the torsion sign `t=-1` to zero.  Valuation
detects the free factor sector and forgets torsion monodromy.

## Root permutation

The `t` loop swaps two ordered roots and the `t^2` face returns them.  Their
sum and product remain unchanged after one swap.  Thus symmetric polynomial
data cannot reflect ordered root transport, even though the explicit
permutation local system can.

## Poly-incidence information ladder

The shared carrier makes the following forgetful ladder concrete:

~~~text
free based word
    -> presented-group class
    -> unit character
    -> prime valuation
    -> factor product / symmetric-root data.
~~~

Five exact collisions prove that every displayed arrow can forget relevant
structure:

1. `xy` and `yx` have the same commutative-unit value but distinct free
   words; the commutator face supplies their quotient relation.
2. `[x,y]` and the empty word have the same exponent vector but different
   attaching incidence.
3. `t` and killed `k` both have zero prime valuation but different group
   classes.
4. `(6,35)` and `(30,7)` have the same product.
5. `(r1,r2)` and `(r2,r1)` have the same symmetric data.

This gives the poly complex a precise role: it retains placement and
attaching words before scalar polynomial, unit, valuation, or symmetric
observation.  No polynomial face sum is claimed to recover the words.

Eight attacks retain unit, torsion, root-order, factor-section, and
incidence boundaries.

~~~text
report  Coh_poly/work496-factor-poly-incidence-adapter/v1
digest  5e7e65cca0f9d6d9f1a01e74b53456dc3e1346fdb68c9d5f2349b17b03279fc6
~~~

> **Freeze evidence, not ontology.**
