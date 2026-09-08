# HDAG witness fibrations compose; their bare nerves do not

Status: general finite-set theorem with exhaustive bounded audit at Work 2086.

Let `W_i` be the set of histories witnessing boundary obligation `i`, and let

\[
p:Y\longrightarrow X
\]

be a later witness refinement.  The correct composite family is

\[
\widetilde W_i=p^{-1}(W_i).
\tag{HW.86.1}
\]

Preimage commutes with intersections:

\[
\bigcap_{i\in S}p^{-1}(W_i)
=p^{-1}\!\left(\bigcap_{i\in S}W_i\right),
\tag{HW.86.2}
\]

and preimages compose strictly under a second witness map.  Consequently a
surjective refinement preserves the whole witness nerve.  The audit checks
all 3,745 triples of nonempty subsets of universes of size two through four,
plus 343 two-stage families.

What composes is the **addressed witness fibration**, not only the abstract
nerve.  Two families can have identical full-simplex nerves but pull back to
different nerves under the same nonsurjective next stage, because their
actual witnesses differ.  Even surjective pullback changes multiplicities.

Parenthesized composition exposes the same boundary.  For the complement
family `W_i=U-{i}`, every proper joint fibre is inhabited but the total fibre
is empty.  All 195 binary parenthesizations at arities three through seven
return the empty set when intersections are retained.  If each child is
prematurely replaced by the Boolean flag “inhabited,” all 195 falsely return
true.  Adding one common witness repairs every exact tree.

Thus the nerve remains an effective homological sieve, while restriction
maps and witness identities are the compositional data.  No abstract simplex
is promoted to a source-native HDAG history.

Evidence: [composition certificate](evidence/HDAG-composed-witness-nerve-v1.json).
