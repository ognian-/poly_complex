# Work 508 — factor, root, and poly-incidence relative adapters

Status: complete. Date: 2026-08-31.

## Factor-unit transport through the fold

The rational-unit adapter assigns

\[
(a,f,t,x,z)=(1,5,-1,1,2).
\]

Every face and the 3-shell evaluate to one.  Relative normalization removes
the fold unit `5` from holonomy, but does not make it dispensable in the
source chain model: the `X` block of \(d_3\) is `-5`.  Replacing it by the
ordinary `-1` makes \(d_2d_3\ne0\).

Changing the fold unit from `5` to `7` leaves ordinary incidence and the
root quotient unchanged while changing the source twisted matrix.  This is
the factorization reading of the same distinction found for proof
transport:

\[
\boxed{\text{gauge-exact does not mean locally invisible}.}
\]

Source and quotient have the exact twisted profile

\[
(H_3,H_2,H_1,H_0)=(0,1,1,0).
\]

Ordinary integral \(H_2=0\), so the factor coefficient system reveals a
relation class that ordinary chains do not.

## Unit gauge and valuation

The presentation change

\[
(6,35)\xmapsto{\epsilon=5}(30,7)
\]

preserves product `210` but changes both ordered factor slots and their
individual valuations.  On the carrier,

\[
v_2(z)=1,
\qquad v_5(f)=1,
\qquad v_p(t)=v_p(-1)=0.
\]

The `z` valuation survives as a character.  The `f` valuation is an exact
vertex-potential difference and vanishes after relative normalization.
Every prime valuation forgets the torsion sign.

## Root permutation

On the ordered roots `(2,3,5)`, let

\[
t=(01),\qquad z=(012),\qquad a=x=1.
\]

All faces are flat and the surviving image is the nonabelian group \(S_3\).
Both the transposition and three-cycle change root order, while the
polynomial

\[
(s-2)(s-3)(s-5)=s^3-10s^2+31s-30
\]

is unchanged.  Factor units and root permutations therefore occupy distinct
adapter lanes: one is commutative and scalar, the other nonabelian and
ordered.

## A visibility poset, not one ladder

Seven exact collisions expose different forgetful directions:

1. Reordering `A` and the whiskered negative `X` term preserves ordinary
   signed face incidence but destroys literal shell cancellation.
2. Fold units `5` and `7` have the same ordinary \(d_3\) and different
   twisted \(d_3\).
3. `-1` and `+1` have the same prime valuations.
4. `(6,35)` and `(30,7)` have the same product.
5. A root transposition preserves symmetric polynomial data.
6. A root three-cycle also preserves it.
7. Ordinary and factor-twisted coefficients disagree on \(H_2\).

The appropriate structure is therefore a poset of observers:

~~~text
typed based paths and ordered shells
       |                    |
       v                    v
ordinary incidence     twisted transport
                            /       \
                           v         v
                    factor units   root permutations
                       |               |
                       v               v
                   valuations      symmetric polynomials
                       |
                       v
                 factor products
~~~

Some arrows descend; others are incomparable.  The poly complex gains a
precise role as the high-information carrier of placement, based words,
signed shells, and adapter attachment.  No scalar polynomial face sum is
claimed to reconstruct those data.

Thirteen attacks retain the nonunit, torsion, exact-gauge, twisted-shell,
root-order, factor-slot, coefficient-homology, and ontology boundaries.

~~~text
report  Coh_poly/work508-factor-root-poly-relative-adapter/v1
digest  b165d7b37933bea32263986cf2da94400a1008b7eed322911e1f103502dfecdd
~~~

> **Freeze evidence, not ontology.**
