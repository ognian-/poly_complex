# The three-block Stanley shuffle associator

Status: general type-A proof-fibre theorem with finite audit at Work 2079.

For permutations `u in S_a`, `v in S_b`, and `w in S_c`, the three simple
reflection alphabets in `u direct-sum v direct-sum w` are separated by the
unused reflections `a` and `a+b`.  Projection of a reduced word onto the
three addressed alphabets recovers one reduced word in each factor, and the
inverse fibre consists of their order-preserving three-way shuffles.  Hence

\[
F_{u\oplus v\oplus w}=F_uF_vF_w.
\tag{SF.79.1}
\]

More is true at proof level.  The two nested constructions

\[
(W_u\mathbin{\shuffle}W_v)\mathbin{\shuffle}W_w,
\qquad
W_u\mathbin{\shuffle}(W_v\mathbin{\shuffle}W_w)
\]

map bijectively to the same addressed final word.  Final-word identity gives
a canonical associator between their proof fibres.  All eighty bounded
three-block panels pass the word-fibre bijection, associator, and
four-variable Stanley truncation tests.

For four separated simple-reflection blocks, all five binary parenthesizations
produce the same 24 addressed words.  The two routes around the associahedral
pentagon act identically on every word.  Thus the stable proof fibre carries a
literal pentagon coherence, not merely associativity of its scalar value.

Ordinary Schubert polynomials remain a hostile representation: the bounded
audit records every failure separately.  The associator belongs to the stable
Stanley/addressed-word target and does not repair global flag-prefix
coordinates.

Evidence: [proof-fibre certificate](evidence/Stanley-three-block-shuffle-associator-v1.json).
