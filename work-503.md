# Work 503 — the relative fold–relator carrier

Status: complete. Date: 2026-08-31.

## Frozen carrier

The canonical archive

~~~text
evidence/relative-fold-relator-carrier-v1.json
SHA-256  fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d
semantic 3fda5509c4af8e0a7eeec99c43b3ab6c6817aa42b2f509ccdc7189ad842fb5dd
~~~

contains

\[
(|K_0|,|K_1|,|K_2|,|K_3|)=(2,5,4,1).
\]

Its graph is connected with cycle rank four.  Collapsing the declared fold
changes the vertex count `2 -> 1` but retains the four loop generators.

## Integral cellular complex

With faces ordered `A,X,R,T`, the 3-cell has ordinary boundary

\[
d_3(C)=A-X+R.
\]

The exact ranks are

\[
(\operatorname{rank}d_1,
  \operatorname{rank}d_2,
  \operatorname{rank}d_3)=(1,3,1),
\]

and both chain laws hold:

\[
d_1d_2=0,qquad d_2d_3=0.
\]

Rationally,

\[
(H_3,H_2,H_1,H_0)=(0,0,1,1).
\]

Integral minors give

\[
H_1\cong\mathbb Z\oplus\mathbb Z/2,
\qquad H_2=H_3=0.
\]

The free class is `z`; the torsion class is `t`.  The groupoid presentation
based on `f:leaf -> root`, with `a` at the leaf and `x,t,z` at the root,
simplifies at the root to

\[
\pi_1(K)\cong\mathbb Z*\mathbb Z/2.
\]

The `a,x,R` sector is redundant at the relation-module level, and the
literal 3-cell kills exactly that dependency.  The `z,t` sector survives.

## Word-level coherence

The shell expands to

\[
f x f^{-1}a^{-1};
a;
f x^{-1}f^{-1},
\]

an eight-step word which freely reduces to the empty path.  This proves the
identity before using any face relation.

Its ordinary shadow `(A,-X,R,0)` records neither:

- the order `R,A,X^-1`;
- the whisker `f` on `X`;
- the shell base at the leaf;
- the nonabelian free cancellations.

Thus an ordinary \(d_3\) column is necessary cellular evidence but does not
reflect the supplied identity among relations.

The carrier deliberately retains both shadows.  No 3-cell is inferred from
the ordinary dependency, and no cell is added to Work2.

~~~text
report  Coh_poly/work503-relative-fold-relator-carrier/v1
digest  3781ba9d0587a3d57738ca866be790dc566e311934ce11bf45fa5097a73af40e
~~~

> **Freeze evidence, not ontology.**
