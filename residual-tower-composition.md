# Residual towers compose conservatively

Status: finite mechanism theorem established at Work 2071.

Let

\[
X\xrightarrow{F}Y\xrightarrow{G}Z
\]

be shadows of finite typed objects.  Let `r:X->A` repair `F` and `s:Y->B`
repair `G`, in the precise sense that

\[
(F,r):X\longrightarrow Y\times A,
\qquad
(G,s):Y\longrightarrow Z\times B
\]

are injective.  Then

\[
\boxed{(GF,sF,r):X\longrightarrow Z\times B\times A
\text{ is injective}.}
\tag{RT.1}
\]

Indeed, equality of `GF(x)` and `GF(x')` together with equality of `sF(x)`
and `sF(x')` implies `F(x)=F(x')` by conservativity of `(G,s)`.  Equality of
the remaining `r` coordinate then implies `x=x'` by conservativity of
`(F,r)`.

The residual packet is ordered outer-to-inner because reconstruction proceeds
in that order.  Equivalently it may be stored as a filtration

\[
Z\longleftarrow (Z,B)\longleftarrow (Z,B,A),
\]

where each stage restores precisely one earlier target.  Rebracketing the
product is canonically bijective at this set-valued level, so three successive
completions obey the same reconstruction theorem.

This theorem proves **sufficiency**, not minimality or naturality.  Either
residual may contain redundant information.  A pointwise sufficient residual
need not transform along comparison maps.  In noncartesian, derived, or
groupoid-valued targets, the comparison between parenthesizations may itself
require a coherence cell.  Those are separate Work 2072 obligations.

The exhaustive finite audit tests every map in the declared size envelope and
finds no counterexample to (RT.1).  The proof above, rather than enumeration,
is the theorem.

Evidence: [finite audit](evidence/Residual-tower-composition-v1.json).
