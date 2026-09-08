# Proof-fibre addressed response

Status: native finite theorem at Work 2030.

For a finite fibre of histories (h), with multiplicity (m_h) and address
vector (a_h), define

\[
Z(t)=\sum_h m_h e^{\langle a_h,t\rangle}.
\]

Then

\[
Z(0)=\sum_hm_h,
\qquad
\nabla\log Z(0)=\mathbb E(a),
\qquad
\operatorname{Hess}\log Z(0)=\operatorname{Cov}(a).
\]

When the addresses are the standard basis indexed by terminal cells, the
first jet is the complete normalized multiplicity profile.  The Hessian is
positive semidefinite, its rows sum to zero, and its rank is one less than
the number of occupied addresses.  Total proof mass is deliberately stored
beside, rather than inside, this normalized information geometry.

The exact `S3/S4` laboratory has 73 fibres and 21 braid comparisons.  The
addressed gradient separates every braid residual, including the eleven for
which every scalar length jet agrees.  Doubling every history leaves gradient
and Hessian unchanged but doubles (Z(0)), proving why mass must remain a
separate coordinate.

This adapter retains paths, edges, higher chords, and Cech transitions.  It
does not infer that a separated pair lacks a filler or that an equal profile
has one.

Evidence: [exact certificate](evidence/proof-fibre-addressed-response-v1.json).

