# Work 647 — A source-derived quadratic path weight

The campaign has found its first legitimate nonconstant fibre weight.  It is
not universal: it belongs to the even-lattice discriminant sector, where the
source already supplies a quadratic form.

For

\[
(A_L,q_L)=(L^\vee/L,q_L),
\]

define

\[
\boxed{w_L(x)=\exp(\pi i q_L(x)).}
\]

No character, origin, basis, or separating example is chosen in this
definition.  The weight is functorial under isometries of the discriminant
form and is nonconstant for every nontrivial discriminant group in the
bounded panel.

Using the perfect pairing

\[
\chi_s(x)=\exp(2\pi i b_L(s,x)),
\]

completion of the square gives

\[
\boxed{
\widehat w_L(s)
=\exp(-\pi i q_L(s))G(q_L),
\qquad
G(q_L)=\sum_x\exp(\pi i q_L(x)).}
\]

The equality is certified exactly as an identity of exponent multisets for
every character of every bounded discriminant form.  Perfectness also gives

\[
|G(q_L)|^2=|A_L|,
\]

so every Fourier sector is nonzero and has magnitude \(\sqrt{|A_L|}\).
This is a genuine finite path sector: the source geometry creates the action,
and Fourier analysis reveals rather than invents it.

The same abstract finite group can carry different discriminant quadratic
forms and therefore different quadratic weights.  Consequently this weight
does not transfer to ETP torsion or \(X_A\) pinch residues through a group
isomorphism alone.  A pairing-preserving adapter is the exact missing arrow.

This is an important partial answer to the natural-weight frontier:

- natural nonconstant weights exist in the unified framework;
- they arise from quadratic source structure;
- reflective search should look for intrinsic pairings, not preferred
  Fourier modes;
- the transport problem is now a precise naturality problem.

The finite quadratic-module Fourier setting is consistent with the Weil
representation formalism developed, for example, by
[Strömberg](https://arxiv.org/abs/1108.0202).  The present completion identity
is checked directly by
[`apoly/intrinsic_quadratic_characters.py`](apoly/intrinsic_quadratic_characters.py),
with evidence in
[`evidence/intrinsic-quadratic-characters-v1.json`](evidence/intrinsic-quadratic-characters-v1.json).

> **Freeze evidence, not ontology.**
