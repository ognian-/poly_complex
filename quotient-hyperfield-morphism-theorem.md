# Quotient-hyperfield morphism theorem

Status: promoted finite/general algebraic theorem at Work 1780.

Let `G` be a subgroup of `H` in `F*`.  The coarsening

\[
 \pi:F/G\longrightarrow F/H,
 \qquad aG\longmapsto aH                                  \tag{QM.1}
\]

preserves zero, one, negation, and multiplication exactly and satisfies

\[
 \pi(x\boxplus_G y)\subseteq
 \pi(x)\boxplus_H\pi(y).                                  \tag{QM.2}
\]

Indeed every fine representative is also a coarse representative.  Equality
need not hold because the coarse classes admit additional representatives.

The exhaustive `F_7/{+-1}->F_7/F_7*` and
`F_13/(F_13*)^2->F_13/F_13*` panels both contain strict rows.  Two fine
nonzero classes can have no zero in their fine sum even though their common
Krasner image satisfies

\[
 1\boxplus_{\mathbb K}1=\{0,1\}.
\]

Thus a hyperfield morphism transports possible outputs monotonically; it
does not generally transport them bijectively.  The missing coarse outputs
are a representative-choice residual.

For the typed complex this produces a directed information ladder rather
than an equality edge.  It also fixes the convention needed later for root
multiplicity and matroid pushforward.

