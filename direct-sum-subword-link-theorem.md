# Direct-sum SR joins are links in the triangular subword carrier

Status: general parabolic-link mechanism with bounded exact audit at Work
2081.

Let `Q_4=(1,2,3,1,2,1)` and let `Q_8` be the triangular word in type `A7`.
There are 210 subsequences of `Q_8` equal to `Q_4` on the first four-letter
parabolic block, and one subsequence equal to `Q_4+4` on the last block.  The
two supports are disjoint and may interleave because their generators commute.

Conjugation by the long element reverses blocks.  If `t_u` and `t_v` are the
opposite-chamber targets attached to `u,v in S_4`, then the target attached to
`u direct-sum v` is

\[
t_{u\oplus v}=t_v\oplus t_u.
\tag{SW.81.1}
\]

Fix any of the 210 first-block embeddings, combine it with the unique second
block, and let `U` be the other sixteen positions of `Q_8`.  Then

\[
\boxed{
\operatorname{lk}_{U}\Delta(Q_8,t_{u\oplus v})
\cong
\Delta(Q_4,t_v)*\Delta(Q_4,t_u).
}
\tag{SW.81.2}
\]

The proof is direct.  A reduced subword for a standard parabolic product uses
only its two parabolic alphabets.  Projection recovers reduced subwords for
the factors; conversely their interleaving multiplies to the block product.
Taking complements turns the product of reduced-subword choices into the
join of subword facets.  The factor reversal in (SW.81.1) is part of the
adapter, not suppressed.

All 64 bounded pairs and all 210 embeddings pass, giving 13,440 exact link
comparisons.  Minimal nonfaces split into the two addressed factor lists, so
their Stanley--Reisner ideals agree.  Moreover

\[
\operatorname{st}_{U}\Delta
=2^U*\operatorname{lk}_{U}\Delta,
\]

and its SR ring is the external-product ring with sixteen free variables.

The link is usually proper.  In 56 of 64 pairs the full triangular carrier
has reduced subwords using alternative first-block positions; only the eight
cases with identity second factor have the chosen star equal to the complete
carrier.  Thus the former failed identification is repaired as a **link/star
comparison**, not as equality with the ambient complex.

Evidence: [link certificate](evidence/Direct-sum-subword-link-v1.json).
