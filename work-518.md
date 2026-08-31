# Work 518 — integral contractions and syzygy visibility

Status: complete. Date: 2026-08-31.

## Composable special contractions

Exact integral matrices now give special contractions for

\[
q_f:K\to K/f,\qquad q_g:K/f\to K/\{f,g\},\qquad
q_{fg}:K\to K/\{f,g\}
\]

through degree three.  Every chain square and retraction square commutes.  In
the convention

\[
1-iq=dh+hd,
\]

the nonzero degree-zero homotopies are

\[
h_f(u)=-f,
\qquad h_g(m)=-g,
\qquad h_{fg}(u)=-f-g,
\qquad h_{fg}(m)=-g.
\]

They obey the exact composition law

\[
h_{fg}=h_f+i_fh_gq_f.
\]

Thus nested fold normalization composes not only on paths but as an integral
chain contraction.

## Independent and derived literal syzygies

The three supplied literal columns remain independent and span all of
\(\ker d_2\).  Their sum is

\[
C_{ab}+C_{bx}+C_{\mathrm{composite}}=A+D-X.
\]

This is exactly the ordinary boundary of the derived direct shell

\[
D A((fg)X(fg)^{-1})^{-1}.
\]

So the direct coherence is a consequence of the three supplied cells, not a
fourth independent syzygy.  The composite shell is load-bearing: deleting it
leaves rational profile

\[
(H_3,H_2,H_1,H_0)=(1,1,1,1).
\]

Deleting only the Peiffer cell instead gives `(0,0,1,1)`: relation coherence
is unchanged, but the zero-column 3-cell is no longer present.

## Integral and modular shadows

Source, middle, and root all have rational profile `(1,0,1,1)` and integral

\[
H_1=\mathbb Z\oplus\mathbb Z/2,
\qquad H_2=0,
\qquad H_3=\mathbb Z.
\]

Over \(\mathbb F_2\), the torsion face vanishes and the profile becomes
`(1,1,2,1)`; over \(\mathbb F_3\) it returns to `(1,0,1,1)`.

The ordinary complex therefore separates the existence of the Peiffer
3-cell from the literal relation kernel, but cannot recover its relator pair,
action convention, bases, whiskers, or validity.  Those live strictly above
the relation-module shadow.

~~~text
archive  evidence/nested-integral-chains-v1.json
sha256   68a3b5bb898462e23541bfbd0043d16674db574ce5713e8b6889525531757a24
report   Coh_poly/work518-nested-integral-chains/v1
digest   dc63afc4328ca95d191cd54316b3e7d40f8fe47b88c8011624aaa49315f4fba2
~~~

> **Freeze evidence, not ontology.**
