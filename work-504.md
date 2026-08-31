# Work 504 — relative fold quotient

Status: complete. Date: 2026-08-31.

## Root-groupoid quotient

The relative fold is the path functor

\[
q(u)=q(r)=r,qquad q(f)=1_r,
\]

with `a,t,x,z` retained as loops at `r`.  It commutes with concatenation,
orientation reversal, and free reduction.

The canonical quotient archive is

~~~text
evidence/relative-fold-relator-quotient-v1.json
SHA-256  07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb
semantic b788d88d59b45ca99db35d5c7a98405546494785a7b21a4082252be36ab01fe3
~~~

Its transported faces are

\[
q(A)=a,qquad q(X)=x,qquad
q(R)=xa^{-1},qquad q(T)=t^2.
\]

The crossing word was not discarded.  Its fold letters became the identity
path after their endpoints were identified.

## Shell transport

The source shell expansion

\[
f x f^{-1}a^{-1};a;f x^{-1}f^{-1}
\]

pushes term by term to

\[
x a^{-1};a;x^{-1},
\]

which is exactly the expansion of

\[
q(C)=R A X^{-1}.
\]

Both words freely reduce to empty.  Thus expansion and relative quotient
commute before reduction; coherence is transported, not recreated from the
ordinary column afterward.

## Chain contraction through dimension three

Let \(q_i\) be the cellular quotient and choose the root section \(i_0\).
On the quotient groupoid the word section sends

\[
a\longmapsto f^{-1}af,
\]

and fixes `t,x,z`.  Applying `q` returns every quotient word.

The ordinary cellular maps satisfy

\[
q_{i-1}d_i=d_i'q_i,qquad i=1,2,3,
\]

and

\[
q_i i_i=1
\]

in every degree.  With

\[
h_0(u)=-f,qquad h_0(r)=0,
\]

the remaining identities are

\[
d_1h_0=1-i_0q_0,qquad
h_0d_1=1-i_1q_1.
\]

Higher degrees retract identically.  This is an explicit special chain
contraction, so ordinary homology is preserved through \(d_3\).  The word
section and transported face conjugacies independently preserve the
fundamental group presentation

\[
\mathbb Z*\mathbb Z/2.
\]

The result is stronger than deleting `f` from printed formulas: bases,
paths, faces, shell whiskers, chain maps, and a groupoid section all agree.

~~~text
report  Coh_poly/work504-relative-fold-quotient/v1
digest  0339185d8a00b8533fdcf1af5e13457c8b9bd66c740cb00e08b3477bc4f15441
~~~

> **Freeze evidence, not ontology.**
