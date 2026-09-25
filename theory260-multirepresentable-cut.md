# Theory260 — the next cut is a family, not one representing object

This is a main mathematical argument, motivated by the source-reader's
finite-poset-cut question. It is not a claim that the general derived cut
equivalence has been implemented.

Let A be a lower ideal in a finite poset P and let B=P\A. For a in A, put
U_a={b in B : a<=b}, and M_a=min(U_a). Suppose each b in U_a lies above exactly
one element of M_a. The covariant incidence functor on B is

    I_a(b) = {*} if a<=b, and empty otherwise.

There is then a natural isomorphism

    I_a ≅ coproduct_{u in M_a} Hom_B(u,-).

Indeed, finiteness ensures that every b in U_a lies above a minimal element.
The uniqueness hypothesis makes exactly one summand at b a singleton. Outside
U_a every summand is empty. These objectwise bijections are natural: if b<=c,
the minimal element below b is also below c, and uniqueness identifies the
two selected summands. This proves the assertion including empty U_a.

In a poset, a nonempty such row is singly representable precisely when M_a
has one element. For two distinct minimal elements, a representing u would
itself lie in U_a and be below both, contradicting minimality. Empty rows are
empty coproducts, not representables. Without uniqueness the obvious map from
the coproduct is still onto each nonempty value, but duplicates at overlaps
prevent it from being a bijection. Thus overlap multiplicity is the exact
residual; it must not be silently Booleanized.

Variance matters. Our profunctor convention is A×B^op -> Set. The displayed
covariant row is therefore a profunctor from the point **to B^op**, not to B
without a variance change. The exact discrete-two-branch pilot has B=B^op;
that coincidence is not a general variance rule.

## Two independent separators

For a<b and a<c with b,c incomparable, the row is the coproduct of two distinct
representables on the discrete target {b,c}. The finite universal-element
checker rejects a single representing object. Its singleton A2 predecessor
is representable. This isolates why an A2 cone comparison does not by itself
implement a branching-cut comparison: a whole finite family and its overlap
coherence have to be transported.

For the same V-shaped three-object poset, the functor F:V->* is ordinary final.
Its nerve is contractible because V has an initial object: the unique arrows
from that object give a natural transformation from the constant functor to
the identity. Nevertheless F has no right adjoint, because V has no terminal
object. Equivalently its conjoint, the terminal presheaf on V, is not
representable. Thus even homotopy finality is not an adjoint or equivalence
certificate. The native finality checker uses terminal objects as one
sufficient contraction criterion and honestly returns unknown in this
homotopy subcase; the explicit initial-object argument is separately retained.

The construction and universal-element checks are in
`apoly/theory260_cut_pilot.py`. This motivates a finite-family representability
and branching-cone receiver as a successor, without admitting it retrospectively.
