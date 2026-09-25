# Theory273 — the endpoint anti-character is a split global Chow summand

Main mathematical argument for independent review. Work over C with rational
Chow groups, the exact Theory269 smooth total/SNC central model Y', and the
same cycle as Theory272. No change of cycle or resolution is made.

## 1. The actual action and the question

Let delta be R -> iR, and let E_p be the eight strict first endpoint
exceptional components. All later weighted and toric centers are delta-stable;
the ordered U/V sections and toric rays are preserved individually. Thus
delta lifts to the final model, has order four, and preserves every central
component. On the unsigned graph boundary b, delta_*b=tau_*b and delta^2_*b=b,
as follows directly from the reciprocal X and Y equations. Consequently

    beta = (b-tau_*b)/2,             delta_*beta = -beta.

For ANY rational Chow module with this action use the genuine idempotent

    e_- = (1-delta+delta^2-delta^3)/4.

The shorter expression (1-delta)/2 is not an idempotent on an arbitrary
order-four representation. Theory272 supplies beta as the sum of inclusions
of c_p=(1/2)sum_epsilon([S^+_(p,epsilon)]-[S^-_(p,epsilon)]).
On the endpoint R-chart, delta normalizes the homogeneous R coordinate by i:
it sends (q,b,d,h) to -i(q,b,d,h), fixes a (or b0), and interchanges the
two reciprocal-X signs. It preserves epsilon. Thus c_p already belongs to
CH_2(E_p)_Q^-; this does not infer anything from abstract curve isomorphism.

The previous all-relations support quotient did not make the inclusion of
these groups injective. The decisive new input is the action on their actual
INTERSECTIONS with other central components.

## 2. Exhausting the endpoint intersections

The central components are the strict original fibre, the eight first
endpoint components, the sixteen second weighted line components, and the
three toric repair components over each ordered U/V section. This is the
inherited reduced SNC model, with original parameter R=s*q*c in repaired
endpoint neighborhoods; none of these factors is discarded.

Different E_p are disjoint because they map to different original points.
For fixed p there are precisely the four incident strict lines. The first
modification separates their directions. The following cases exhaust every
pair intersection involving E_p.

* The strict original central component is fixed pointwise by delta: it is
  fixed on its dense isomorphic open, and the lifted automorphism is the
  identity everywhere on that integral proper transform. Every intersection
  with it is therefore fixed as well.
* The intersection with an incident second line component is the repaired
  weighted threefold described in section 3. The unchanged line parameter s
  vanishes on E_p. Before repair its equation is obtained by setting s=0 in
  UV-z^8-w^8+r^8(1+s^8)=0. Hence its coefficient is exactly 1, not a possibly
  vanishing parameter. Toric modifications act only on the transverse
  quotient coordinates and commute with this s=0 restriction.
* Intersecting E_p with a toric repair component gives its fibre over that
  endpoint of the line. This is the three-dimensional toric exceptional
  divisor in the transverse four-dimensional quotient resolution. The
  unchanged s coordinate makes this identification literal. Delta is a
  diagonal torus action on the quotient covers and preserves every ray.

There is no pair intersection with a nonincident line or its repair. Multiple
intersections are retained inside these pair intersections; they need not
be treated as independent relations or thrown away.

## 3. Divisor Chow groups of the overlap threefolds are invariant

The middle case is the strict resolution of

    Q: UV=z^8+w^8-r^8  in P(4,4,1,1,1).

Its only quotient points are the U and V vertices. The fixed ambient
three-ray repair is applied to each. Its restriction to the STRICT line
component has only one exceptional divisor at each vertex: in the inherited
fan, the old component ray e_t is adjacent only to v3, not v1 or v2.
On r!=0 and U!=0, normalize r=1 and solve for V.
The resulting open is Gm x A^2, with coordinates U,z,w. Its CH_2 is zero:
it is open in A^3, whose positive-codimension Chow groups vanish, and Chow
localization is surjective onto an open.

The divisorial complement on Q consists of r=0 and U=0. The former is
irreducible since UV-z^8-w^8 is irreducible (primitive and linear in V,
with coprime coefficient U and constant term). The latter is the cone,
with coordinate V, over the irreducible plane Fermat curve
z^8+w^8-r^8=0. This curve is smooth; distinct projective plane components
would intersect and make it singular. Thus it too is irreducible. After
repair, add the two irreducible exceptional divisors of the strict Q.
All four divisors
are individually delta-stable: delta scales r and fixes U,V,z,w before
normalization, and preserves the two vertices and each chosen toric ray.
This count is not the number of ambient repair components: all six ambient
components have their own toric threefold intersections with E_p.

Localization therefore generates CH_2 of the repaired Q by classes of
these stable divisors. Independence is not required. Delta acts identically
on this group. This is a Chow statement, not just a Picard-rank estimate.

For a toric exceptional threefold fibre, use its dense three-dimensional
torus. That torus also has CH_2=0 by the same open-in-A^3 argument. Its
divisorial complement consists of invariant toric prime divisors, each
fixed as a cycle by the diagonal delta action. Localization again proves
triviality on CH_2. Singularities, if any, do not invalidate homological
Chow localization. No smooth P1-bundle or unproved Lefschetz assertion is used.

We have proved, for every other central component Y_j,

    delta_* = id on CH_2(E_p intersection Y_j)_Q.          (1)

The localization input is the general scheme statement
[Stacks, Tag 02RX](https://stacks.math.columbia.edu/tag/02RX).

## 4. Global descent and the split inclusion

For a finite closed union Y'=union_i Y_i, homological Chow groups have the
right-exact presentation

    directsum_(i<j) CH_2(Y_i intersection Y_j)
        -> directsum_i CH_2(Y_i) -> CH_2(Y') -> 0.          (2)

One can prove this directly: every integral surface belongs to a component;
duplicates are identified on intersections. Every generating rational
equivalence is a divisor of a function on an integral threefold, itself
contained in one component. Lifting that relation to its component leaves
only the duplicate-cycle identifications. The pair map is the difference
of the two proper inclusions. No injectivity on its left is asserted.

Apply e_- to (2); rational finite-group projectors preserve exactness.
By (1), every relation has zero projection to CH_2(E_p)^-. Thus projection
to that component descends to a well-defined global homomorphism

    r_p: CH_2(Y')_Q^- -> CH_2(E_p)_Q^-.

It is independent of the chosen component presentation. The inclusion j
of the direct sum of the eight endpoint minus groups satisfies

    (directsum_p r_p) o j = id.                            (3)

This is an actual split global Chow inclusion, not a conjectured scalar
intersection form. Relations through other components cannot kill a
nonzero endpoint minus-class. It is restricted to this character and these
endpoint groups; ordinary/invariant support classes may still be killed.

For the supplied cycle the detector is explicitly

    r_p(beta) = (1/2)sum_(epsilon=+/-1)
                    ([S^+_(p,epsilon)]-[S^-_(p,epsilon)]).

Therefore beta=0 iff all eight c_p vanish in their own endpoint Chow groups.
The inherited same-cycle nonzero global detector implies at least one c_p
is nonzero. We have not proved all eight nonzero, independence of individual
surface terms, or computed their local rational-equivalence groups.

There is nevertheless a genuine lower bound, not a count of supports. For
zeta^4=1 the automorphism x0->zeta*x0, x3->zeta^(-1)*x3 fixes the other
coordinates and R. It preserves A,B,U,V and the actual weighted ideals
and ordered toric repairs, so lifts to the chosen final model. On the
quotient graph it sends X->zeta X, X'->zeta^(-1)X', while Y,Y' are
unchanged. Since zeta^4=1, both reciprocal equations are preserved. The
unsigned graph-unit and its odd projector are therefore preserved.

This automorphism is transitive on the four first-block endpoints and on
the four second-block endpoints, separately, and sends c_p to c_(zeta p)
with the corresponding inverse action in the second block. Nonzero c_p
thus implies four nonzero classes in its block. Their global inclusions
are linearly independent by the split direct sum (3). In particular,

    dim_Q CH_2(Y')_Q^- >= 4.                              (4)

The group can have infinite dimension; (4) is only a lower bound. It uses
the inherited nonzero SAME-cycle detector as well as the new split
inclusion, not genus or term counts. We do not identify which block is
nonzero, prove both blocks nonzero, or assert a four-dimensional basis.

## 5. A complementary obstruction to numerical detection

If an operational codimension-two class alpha is delta-invariant, proper
degree and cap-product functoriality give

    deg(alpha cap beta)=deg(delta^*alpha cap beta)
                       =deg(alpha cap delta_*beta)
                       =-deg(alpha cap beta)=0.

In particular, products of the original hyperplane class and the registered
individual exceptional Cartier divisors are invariant, hence cannot detect
beta. This includes the natural globally glued relatively ample divisor
from the fixed toric repair. Their zero intersections do not contradict (3).
Only the anti-character part of an operational class can pair with beta.
Existence of such a scalar-valued algebraic detector is not inferred from
nonzero Chow class: numerical equivalence can be strictly coarser.

The next problem is now local Chow detection inside an endpoint, followed
by any required global operational lift, or a full motivic stratum cocycle.
The general Hodge hard gates, scalar intersection pairing and motivic
totalization are not discharged. Discovery origin: manual use of the actual
endpoint incidence, open-cell Chow localization, and the finite-character
projector; not a result count or an automatically inferred atlas edge.
