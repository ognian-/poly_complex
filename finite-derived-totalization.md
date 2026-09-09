# Finite derived totalization

Status: established at Work 2153.

## 1. Signed total complex

For a bounded finite double complex `C_(p,q)` whose horizontal and vertical
differentials lower `p` and `q`, set

`Tot_n C = direct_sum_(p+q=n) C_(p,q)`

and, on bidegree `(p,q)`,

`D = d_h + (-1)^p d_v`.

Then `D^2=0` exactly when the horizontal and vertical squares vanish and the
two displayed directions commute before the totalization sign is inserted.
The column filtration is part of the carrier.  Its `E1` page is vertical
homology and its later differentials are observers of the same filtered
total complex; no page agreement is silently promoted to collapse.

## 2. The two-by-two square

Put one copy of `Q` in every bidegree `(0,0),(1,0),(0,1),(1,1)`.  When all
four structure maps are identity, the total boundary is

`Q --(-1,1)^T--> Q^2 --(1,1)--> Q`.

It is acyclic.  Both column complexes are already acyclic, so the vertical
`E1` page vanishes.  In a second legal square the vertical maps are zero and
the horizontal maps are identity: `E1` is nonzero but the horizontal `d1`
kills it at `E2`.  Thus even this tiny carrier records a meaningful page
transition rather than treating `E1` as the answer.

For the hostile square `(h_0,v_1,v_0,h_1)=(1,1,1,2)`, the two composites
differ.  The total composite is multiplication by one, so the proposed
totalization is not a chain complex.

## 3. Scoped proposition

Finite direct sums allow row-first and column-first assembly of the same
signed total object.  A filtered spectral sequence is therefore available
for this bounded carrier, but degeneration is an additional theorem about a
particular differential or filtration.  Tensor and base-change claims are
deferred until flatness is declared.

