# Work 587 — Candidate-free square-zero extension census

Status: complete. Date: 2026-08-31.

To cross the split rectangular boundary, fix

\[
G=(\mathbb Z/9)^2
\]

and let

\[
q=3A,
\qquad A\in M_2(\mathbb F_3).
\]

Then \(q^2=0\) automatically and \(z=I+q\) is invertible with inverse
\(I-q\).  Similarity of \(A\) over \(\mathbb F_3\) is exactly the quotient
induced by lifted \(R\)-module isomorphism on this grammar.

All 81 matrices have been enumerated and quotiented by the 48 elements of
\(GL_2(\mathbb F_3)\), giving twelve similarity classes.  Each record retains
trace, determinant, rank, orbit, polynomial identities, the lifted deck
action, and the normalized connecting operator \(A=q/3\).

The scalar bifiltered log-order grid depends only on the rank \(r\) of \(A\):

\[
\begin{pmatrix}
2&2\\
4-r&4
\end{pmatrix}.
\]

Thus the three distinct rank-one similarity classes have the same complete
scalar grid.  The census includes a unique nonzero nilpotent class and a
unique nontrivial idempotent class, both of rank one, but names no candidate
pair and defines no score.

This does not contradict the rectangular Möbius theorem.  These actions are
extension data outside the split block category, and the normalized map is
precisely what the scalar profile forgets.

> **Freeze evidence, not ontology.**
