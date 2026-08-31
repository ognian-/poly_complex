# Work 514 — typed literal/Peiffer coherence format v2

Status: complete. Date: 2026-08-31.

## Additive format

`Coh_poly/typed-coherence-complex/v2` leaves the sealed v1 format and all of
its archives unchanged.  It gives every 3-cell exactly one of two disjoint
schemas.

### Literal shell

An ordered list of signed face occurrences retains a whisker from the cell
base to each face base.  It is accepted exactly when

\[
\prod_i w_i(\partial F_i)^{\epsilon_i}w_i^{-1}
\]

freely reduces to the empty based edge word.  This is the evidence lane of
Theory 35.

### Peiffer certificate

Two positive based occurrences \(P,Q\) and the frozen left-action convention
determine, rather than merely label, four face tokens:

\[
P,\quad Q,\quad P^{-1},\quad
({}^{\partial P}Q)^{-1}.
\]

The validator constructs the last occurrence by prefixing the right whisker
with the complete based boundary of \(P\).  It then requires all three facts:

1. the face-token word has nonempty free normal form;
2. its expanded edge-boundary word freely reduces to empty; and
3. its ordinary face linearization is zero.

Thus the certificate is neither ordinary shell cancellation nor an arbitrary
zero column.  Its semantic quotient is explicitly the free pre-crossed module
modulo Peiffer elements.

## Synthetic separation

The format fixture contains both lanes on the same two-object carrier.  The
literal shell expands and cancels.  The Peiffer cell retains four irreducible
based face tokens, while its edge expansion cancels and every ordinary face
coefficient is zero.  This freezes the desired nonreflection:

\[
\boxed{
d_3^{\mathrm{ordinary}}=0
\quad\not\Rightarrow\quad
\text{no dimension-three coherence}.}
\]

Twenty-two hostile mutations are rejected, including mixed schemas, wrong
action convention, commutator substituted for the Peiffer word, wrong
semantic quotient, inverse generator orientation, bad bases or whiskers,
nonliteral shells, cyclic folds, incomplete adapter typing, and stale seals.

The format makes no claim that every identity among relations is Peiffer, or
that this finite schema presents a complete crossed resolution.

~~~text
report  Coh_poly/work514-typed-coherence-complex-format/v2
digest  3fd3ef0fb72afc331378206afa10833b32ef571dd0088ffae5ed6af486f737e3
~~~

> **Freeze evidence, not ontology.**
