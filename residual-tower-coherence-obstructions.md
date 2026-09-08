# Residual-tower minimality and coherence obstructions

Status: finite theorem and hostile controls established at Work 2072.

The composite packet of Work 2071 is sufficient, but three further questions
are independent.

## 1. Fibrewise minimality

For a finite shadow `F:X->Y`, let

\[
m(F)=\max_{y\in Y}|F^{-1}(y)|.
\]

There exists a residual `r:X->{0,...,m(F)-1}` such that `(F,r)` is injective:
number each element inside its `F`-fibre.  No smaller uniform residual
alphabet can work, by the pigeonhole principle on a largest fibre.  Hence

\[
\boxed{\min |A|=m(F)}.
\tag{RT.2}
\]

This is a cardinality theorem, not a canonical construction.  The numbering
depends on choices and may destroy symmetries.  Moreover, concatenating stage
residuals preserves provenance even when a smaller terminal code exists.

## 2. Naturality is extra data

Let the free `C2` action swap the two points of `X`, and let `F:X->*` be the
orbit shadow.  A two-valued residual separates the points, but it cannot be
equivariant if its target has trivial `C2` action.  Giving the residual target
the same swapping action repairs equivariance.  Thus pointwise sufficiency
does not determine the transport law; an action groupoid or equivalent
descent datum is part of a natural completion.

## 3. Pairwise transports need a higher cocycle

On a three-chart cycle take `C2` fibre transports

\[
t_{01}=0,\qquad t_{12}=0,\qquad t_{02}=1.
\]

Every edge transport is a bijection, hence loses no local information, but
the triangle defect

\[
\kappa_{012}=t_{01}+t_{12}-t_{02}=1\pmod2
\tag{RT.3}
\]

is nonzero.  Direct and staged transport disagree.  The missing datum is a
2-cell trivializing this defect; one cannot infer it from conservative edges.

Consequently a residual tower has three levels of certification:

1. reconstruction sufficiency;
2. natural transport of each residual; and
3. coherence of those transports on higher overlaps.

Only the first is automatic from the Work 2071 tower theorem.

Evidence: [finite certificate](evidence/Residual-tower-coherence-v1.json).
