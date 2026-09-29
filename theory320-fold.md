# Theory320 — an addressed weighted fold of the actual triple overlap

Baseline `07fb516882d521767740fe84b78531e2f5c42384` (Theory319).
Receiver-local written construction with exact rational finite companions.
The strict-blind geometry packet was frozen first, SHA-256
`1ae139ec79ce815cacf1359c35b65f5ab62f9aeb8c08af1bc8a3cd0e0b8183c7`.
This is the subsequent conditioned Work2/fold attack; no new external
theorem or source import is needed. `automatic_promotions=0`.

## 1. Actual carrier and outcome

Theory319's supported disk has zero-divisor vertex 4, and the boundary of
its closed star is the literal oriented link

```text
L = [0,3] - [1,3] + [1,2] - [0,2],
positive cyclic vertex order = (0,3,1,2).
```

Write the four forward edges in that order as `e0,e1,e2,e3`. Its original
primitive eta is one on `e2=[1,2]` and zero on the other forward edges.
The triple link is precisely Theory319's 384-simplex shuffle torus in the
nonproduct six-chain's support, not a new torus with the same dimensions.

We construct:

- a weighted circle contraction and actual arc maps to Theory319's
  addressed two-parallel-edge fold;
- a signed tensor contraction retaining all eight cohomology coordinates,
  with ranks `(1,3,3,1)` and their exact metric;
- explicit shuffle, Alexander–Whitney and carrier-cone homotopy maps to
  the actual simplicial torus;
- a metric-dependent replacement of eta on the actual disk and an explicit
  homotopy transporting every one of the seven higher correction cochains.

All eight mixed disk/link periods and the three primitive fluxes on the
nonproduct chain remain one. Positive-degree periods are not silently
replaced by a point, and their metric is not replaced by the identity.

## 2. Weighted circle harmonic data

Give the four vertices positive rational weights `a_j` and the four forward
edges positive rational weights `w_j`. Let

```text
A = sum a_j,       r_j = 1/w_j,       R = sum r_j,
(d x)_j = x_(j+1) - x_j                  (indices mod 4).
```

Use the diagonal metrics `diag(a)` in degree zero and `diag(w)` in degree
one. The normalized harmonic inclusion and coordinate maps are

```text
i0(c) = c 1,                 q0(x) = (sum a_j x_j)/A,
i1(t)_j = t r_j/R,           q1(y) = sum y_j.
```

Thus `P=i q` is the orthogonal harmonic projection. In degree one this
follows directly from `(d* y)_j=0`: all `w_j y_j` must be equal. The period
is the oriented edge sum, not a weighted average. The harmonic metrics are

```text
g0=A,                         g1=1/R.
```

For arbitrary `y`, put `z=y-i1 q1(y)`, set `f_0=0` and
`f_k=sum_(j<k) z_j` for `1<=k<=3`, and subtract the weighted vertex mean
from f. Define `h(y)` to be that mean-zero potential. Its zero-period
condition ensures the closing edge also has difference z. Consequently

```text
d h = 1-P1,       h d = 1-P0,       P0 h = h P1 = 0.
```

This is the weighted inverse on the orthogonal exact summand. Positivity
is required: zero weights are not an alternative metric for this receiver.
For edge weights `(1,2,3,4)`, the period-one harmonic representative is
`(12,6,4,3)/25`, of energy `12/25`. The uniform representative `(1,1,1,1)/4`
has the same period but energy `5/8`. Retaining a period while replacing
its representative or metric without transport loses valid geometric data.

## 3. Literal connection to the addressed parallel-edge fold

The upper arc runs `0->3->1`; the lower runs `0->2->1`. Give the coarse
parallel edges the order `(lower,upper)` and orientation `0->1`. For fine
edge cochains define

```text
F1(y)=(-y2-y3, y0+y1),         F0(x)=(x0,x2).
Ru=r0+r1,       Rl=r2+r3,
w_lower=1/Rl,  w_upper=1/Ru.
```

Here `x0,x2` are entries in the cyclic vertex order, so the target endpoint
vertices really are labels 0 and 1. Integration along the actual arcs
gives `F1 d = d_coarse F0`. Define the energy-minimizing lift

```text
I1(b_lower,b_upper) =
 (r0 b_upper/Ru, r1 b_upper/Ru, -r2 b_lower/Rl, -r3 b_lower/Rl),
I0(u,v) = (u, (r1 u+r0 v)/Ru, v, (r2 u+r3 v)/Rl).
```

Then `d I0=I1 d_coarse` and `F I=id`. A contraction for the kernel is
also explicit: for `z=y-I1 F1(y)`, take the fine vertex values
`k(y)=(0,z0,0,-z3)`. The zero arc sums give
`d k=1-I1 F1` and `k d=1-I0 F0`.

The edge metric transports exactly to `diag(1/Rl,1/Ru)`. The period
coordinate in Theory319's fold is
`delta=b_upper-b_lower=sum y_j`, and its metric is

```text
w_lower*w_upper/(w_lower+w_upper)=1/(Rl+Ru)=1/R.
```

Thus its weighted mean/period separation is literally the same period
line as the circle harmonic line. This is an addressed cochain retraction,
not a bare topological edge deletion. The transported degree-zero metric
is `I0^t diag(a) I0` and generally has off-diagonal entries. Replacing it
by a diagonal endpoint metric would be an additional, unjustified change.

## 4. Tensor differential, contraction, and every degree's metric

Use three independently weighted copies of this circle. In
`C=C(L0) tensor C(L1) tensor C(L2)` the cochain dimensions are
`(64,192,192,64)`. For homogeneous factors of degrees `d0,d1,d2`, the
differential has the usual signs `1,(-1)^d0,(-1)^(d0+d1)`. Set

```text
P=P0 tensor P1 tensor P2,
H=h0 tensor 1 tensor 1
  + P0 tensor h1 tensor 1
  + P0 tensor P1 tensor h2,
```

where tensor application uses the same Koszul signs for the odd map h.
Here the subscript labels the circle factor, not cohomological degree.
Expanding the graded commutator telescopes:

```text
dH+Hd = (1-P0) tensor 1 tensor 1
       + P0 tensor (1-P1) tensor 1
       + P0 tensor P1 tensor (1-P2) = 1-P.
```

The side conditions on each h give `H^2=0`. This is an ordered tensor
contraction onto an orthogonal harmonic subspace; it is not asserted to be
the canonical Green homotopy of the full tensor Laplacian. It does not
identify cochain projection with a multiplicative/CDGA map.

Index harmonic coordinates by subsets S of `{0,1,2}` in the order
`empty,0,1,2,01,02,12,012`. The representative for S uses `i1(1)` on
active axes and `i0(1)` elsewhere. Product diagonal metrics make different
S orthogonal, and their squared lengths are

```text
g_S = product_(i not in S) A_i * product_(i in S) (1/R_i).
```

For a closed cochain the coordinate q_S equals integration over the
corresponding coordinate subtorus at any fixed inactive vertices: moving
an inactive base vertex changes this cycle by a boundary. The executable
uses the literal vertex labelled 0. For arbitrary nonclosed cochains,
q_S is instead the specified weighted inactive-vertex average; no
basepoint-independence is claimed then.

The fixture's harmonic metric is

```text
(64, 192/25, 960/77, 16/3, 576/385, 16/25, 80/77, 48/385).
```

A point collapse loses all seven positive-degree harmonic coordinates;
three independent circle generators do not replace the three degree-two
and one degree-three product periods. Dropping Koszul signs breaks the
contraction identity on an explicit degree-two basis cochain.

## 5. Explicit comparison with the actual 384-simplex overlap torus

The forward circle edges are first represented by their sorted simplicial
edges with their orientation sign. This point matters: reversing an edge
before choosing a product triangulation could select the other diagonal.
Let S map a cubical tensor cell to the signed shuffle triangulation used
by `theory319_geometry.triple_product`. It is a chain map.

For a simplex `(v0,...,vk)`, the normalized iterated Alexander–Whitney map
AW sums over `d0+d1+d2=k` the three coordinate projections of consecutive
vertex blocks of lengths `d_i+1`. Repeated projected vertices give zero;
nondegenerate projected edges are converted to the four forward orientations.
On this circle product only `d_i in {0,1}` contribute. Directly,

```text
AW S=id,
boundary S=S boundary,        boundary AW=AW boundary.
```

There is also an explicit homotopy, not an appeal to equal Betti numbers.
For a simplex sigma recursively form

```text
z_sigma = sigma - S AW(sigma) - K(boundary sigma),
K(sigma) = cone_(coordinatewise minimum of sigma)(z_sigma).
```

The boundary of z is zero by induction. Every term lies in the minimal
product cell containing sigma, whose staircase triangulation is conical
from its minimum vertex. The cone stays in the same triangulation, and
the elementary cone boundary formula gives
`boundary K+K boundary=id-S AW`. Degenerate cones are zero. All maps
have integral coefficients; the weights enter only afterward.

The implementation checks S on all 512 cubical cells, AW and K on all
1664 simplices; the simplicial f-vector is `(64,448,768,384)`. The shuffled
top cycle equals the actual Theory319 torus as a signed chain and is
checked to remain in the nonproduct six-chain's support. Its terminal
cochain is literally Theory319's ordered eta0 cup eta1 cup eta2, and the
eight coordinate cycles/cocycles have the identity period pairing.

Dually these maps give `I_s=AW^* i`, `q_s=q S^*` and the actual simplicial
cochain homotopy `K^*+AW^* H S^*`, with
`dH_s+H_s d=id-I_s q_s`. The retained harmonic metric is the transported
cubical metric on the image of `I_s`. A diagonal metric on every simplicial
cochain has not been supplied; orthogonality for such an unspecified
metric is not claimed.

## 6. Transport all seven supported corrections, not only their terminal period

On factor i, restrict the original eta to L and apply its h from section 2:
`f_i=h_i(eta_i|L)`. Extend this actual vertex function to the disk by
`f_i(4)=0`, and put

```text
eta'_i = eta_i - d f_i.
```

Then `d eta'_i=T_i` on every disk triangle, while `eta'_i|L=i1_i(1)` is
the desired weighted harmonic representative. T remains the same integral
supported Thom cochain. The primitive is generally rational and may spread
to edges on which the old primitive was zero; unchanged primitive edge
support is expressly not claimed.

For each S let A_S be the old ordered cup product with eta in S and T
elsewhere, and A'_S the product using eta'. All retain

```text
d A'_S=sum_(i in S)(-1)^(number of j in S with j<i) A'_(S minus i).
```

For a completely explicit comparison, sum over `i in S` the ordered
product using primed factors before i, `-f_i` at i, and old factors after
i, with coefficient `(-1)^(number of earlier eta factors)`. Call it B_S;
set B_empty=0. The tensor homotopy Leibniz identity gives

```text
A'_S-A_S = d B_S
           + sum_(i in S)(-1)^(number of earlier eta factors) B_(S minus i).
```

This proves the entire correction cube transports coherently. It is
checked independently in the tensor complex of the actual five-vertex,
nine-edge, five-triangle disk. Ordered AW cup evaluation carries these
identities to its actual shuffled geometric product, including diagonal
simplices. No strict commutativity of arbitrary simplicial cups is needed.

The code then evaluates all eight new A'_S on the actual ordered product
with L in S and the disk elsewhere: every value is one. It separately
evaluates each new singleton primitive on the *nonproduct* chain's ordinary
boundary: all three fluxes are one. The unchanged top Thom product still
has integral one on that chain. Thus a boundary-vanishing primitive remains
impossible by Stokes. The terminal harmonic triple product has period one
on exactly the old overlap torus, not on an abstract replacement cycle.

## 7. Coefficient law, scope, and executable

All maps above combine only geometric cochain coordinates by scalars.
Consequently each of Theory318/319's five retained parenthesized graded
coefficient maps commutes separately with the construction. Grades and
parenthesization tags remain unchanged. The inherited nonassociative
witness remains nonassociative. For the actual balanced source module the
cohomology trace dimensions are `(1024,3072,3072,1024)`; for each law
target they are `(2,6,6,2)`. Positive metric weights are not trace
multiplicities.

`apoly/theory320_fold.py` exposes `fixture()`, `receive_packet(packet)` and
`evidence()`. It accepts the exact named rational receiver, three sets of
four positive vertex and edge weights, eight addressed rational harmonic
coordinates, and the inherited nonzero corner fixture. It rejects unknown
fields, booleans, noncanonical fractions, wrong coefficients/receiver and
zero or negative weights. Returned cached receipts are copy-isolated.

This is an actual finite supported geometric comparison, stronger than a
formal cohomology-rank match. It is not a global moving/refinement theorem,
a filtration-preserving rational/real/complex de Rham or DB comparison,
an arbitrary geometric Kähler arrow, or a new Chow-cycle producer. The
broader Hodge/Kähler hard gates remain open. The exact successor input is
a named filtered/relative realization of these actual chain maps that
retains the displayed nonzero boundary and higher periods.
