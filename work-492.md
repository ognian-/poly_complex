# Work 492 — twisted Fox chains on the shared carrier

Status: complete. Date: 2026-08-31.

## Frozen convention

Fibers are column vectors with a left representation.  Attaching words use
the right Fox derivative

\[
D_g^R(uv)=D_g^R(u)v+D_g^R(v),
\qquad D_g^R(g^{-1})=-g^{-1}.
\]

Consequently

\[
r-I=\sum_g(g-I)D_g^R(r),
\]

and the twisted cellular matrices satisfy

\[
d_1d_2=0
\]

exactly when every represented attaching word acts as identity.  The code
constructs `d2` from the archived words rather than the ordinary abelian
boundary matrix.

## Coefficient-sensitive homology

Five flat representations and three deliberately nonflat representations
were evaluated over exact rational arithmetic.

| representation on the core | fiber rank | `(H2,H1,H0)` |
|---|---:|---:|
| trivial | 1 | `(1,2,1)` |
| free character `x=2,y=3,t=1` | 1 | `(0,0,0)` |
| torsion sign `t=-1` | 1 | `(2,2,0)` |
| torsion swap | 2 | `(3,4,1)` |
| mixed free diagonal plus swap | 2 | computed exactly, flat |

The three nonflat panels violate respectively the `k`, `t^2`, and `[x,y]`
relations.  All three produce nonzero `d1*d2`; flatness is therefore checked
face by face rather than inferred from unit-valued edges.

The contrast is already powerful.  The same incidence has ordinary
`(1,2,1)`, can become twisted-acyclic under a nontrivial free character, and
gains an additional `H2` class under the sign character.  Twisting is not a
scalar annotation on fixed homology.

## Covariance

For a nontrivial rank-two matrix representation, an exact change of fiber
frame conjugates every generator and gives

\[
d_1'=S^{-1}d_1\,\operatorname{diag}(S),
\qquad
d_2'=\operatorname{diag}(S^{-1})d_2\operatorname{diag}(S).
\]

Both identities and the homology dimensions hold exactly.  Reversing a face
orientation and cyclically moving the commutator basepoint preserve the
homology under flatness.

The carrier's relators happen to be single-generator or commuting words, so
a separate noncommuting flat sentinel `ABC=I` is used to test convention.
Right suffix derivatives satisfy the chain law; substituting opposite
prefix blocks does not.  This keeps orientation evidence stronger than what
the chosen positive fixtures alone can expose.

~~~text
report  Coh_poly/work492-twisted-fox-intersection/v1
digest  2ed7ee8187a9d51750890b9aa606cd4d47c9c1098332d5dd75cc3c0a44888c34
~~~

> **Freeze evidence, not ontology.**
