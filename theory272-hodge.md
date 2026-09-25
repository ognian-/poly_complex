# Theory272 — the join avoids toric repairs and has endpoint surface models

Main working argument for independent review. Work over C, with rational
cycles, the same signed split octic, R^8=1-t^2/4 near t=2, and the exact
odd reciprocal graph-unit of Theories264–271. This is not a replacement
cycle or a proof of the general Hodge conjecture.

## 1. The extra equations of the join exclude the toric centers

Write A=x0^4+(t/2)x1^4, B=x3^4-(t/2)x4^4, z=x2, w=x5.
The joined support satisfies separately

    A^2=z^8-R^8 x1^8,       B^2=w^8-R^8 x4^8.             (1)

These are stronger than their sum, the ambient octic equation. They hold
for every component of the finite-flat pulled reciprocal graph and its
translate; closure preserves them.

On a line-interior U-chart of the weighted modification, use the covering
coordinates U=q^4,V=q^4 v,z=q a,w=q b,R=q c, with x1=1,x4=eta.
The ambient equation gives v=a^8+b^8-c^8(1+eta^8). Dividing the first
equation (1) by q^8 on the dense generic support and closing gives

    (1+v)^2/4 = a^8-c^8.                                  (2)

At the quotient singular section a=b=c=q=0 one has v=0, so (2) reads
1/4=0. The V-chart gives exactly the same contradiction. Thus the strict
joined support avoids both quotient sections, for every eta, including
the128 special coefficient zeros. No leading coefficient was inverted.

At a first endpoint the preceding weighted modification has x4=s,
x3=s beta,z=s zeta,w=s omega,R=s rho,A=s^4 a0. Its two plane equations are

    a0^2=zeta^8-rho^8,
    (beta^4-t/2)^2=omega^8-s^8 rho^8.

The second weighted modification uses U=a0+i(beta^4-t/2), V its opposite,
and weights(4,4,1,1,1). On its U/V covers the same contradiction follows
from the first plane equation. At the other four endpoints the nonvanishing
second block gives the analogous equation. Hence the avoidance holds on
the32 complete quotient sections, including their endpoint incidences.

The toric repair is an isomorphism on a neighborhood of this entire strict
joined support. No surface in the actual graph-unit boundary lies above
one of these quotient sections. This is stronger than cancellation of a
toric coefficient: those supports are absent.

## 2. Cancellation on the second weighted exceptional divisor

On the endpoint complement Theory271 already proves that the deck action
delta:R->iR fixes the unsigned boundary support on the line modification
pointwise and that delta_* b=tau_* b. Thus the odd boundary is zero there.
The same calculation works at an endpoint after the first modification:

    zeta^2 omega^2=c0^2 rho^2 x0 beta,       c0^4=2.        (3)

Here x0 and beta are units near every incoming strict line. The weights of
the two sides are4 and2. On the second exceptional divisor (3) forces
rho_hom=0, without dividing by a special direction coefficient. Delta fixes
the line parameter s, all other homogeneous coordinates and that locus.
It preserves all divisor orders of the original base R=s rho. Consequently
every odd boundary term supported in this second exceptional divisor
cancels, also over s=0. Section1 excludes any later toric exception.

Away from the second exceptional divisor, the first endpoint divisor is
fixed pointwise by delta on its subset rho=0. Odd components wholly
contained in that subset cancel too. It follows that the only potentially
nonzero odd surface terms are closures of the terms on the R-direction
charts of the eight FIRST endpoint divisors. These charts are smooth and
untouched by the later modifications. This is a cycle-level statement,
not just membership in an abstract Chow support image.

## 3. First-block endpoints: an explicit dense surface model

Fix beta0^4=-1 at [beta0:1:0:0:0:0]. On the first weighted R-chart use

    A=R^4 a, z=R q, x3=R b, x4=R d, w=R h.

The first plane equation is a^2=q^8-1. At R=0 the second is
(b^4-d^4)^2=h^8. The actual quotient coordinates X=c0 x0/z^2,
Y=(1-x0^8)/z^8 and their second-block analogues satisfy
X'=1/(R^2 X), Y'=iY/(R^4 X^4). Clearing powers of R BEFORE specializing
gives, on the central graph support,

    q^2 h^2=c0^2 beta0 b d,
    a h^8=i(d^8-b^8).                                    (4)

The sign of (4)'s first equation is reversed for tau-translated support;
the second equation is unchanged. Choose epsilon=+1 or-1 and retain the
component b^4-d^4=epsilon h^4. On d h !=0 set

    u=b/d, v=h/d, lambda=d.

Then the unsigned surface has the dense equations

    u^4-1=epsilon v^4,
    q^2 v^2=c0^2 beta0 u,
    a=i(1-u^8)/v^8,       lambda in Gm.                  (5)

The translated surface has the negative of the middle right-hand side.
Substitution in a^2=q^8-1 is exact: v^8=(u^4-1)^2 and c0^8 beta0^4=-4.
Thus no square-root sign for a is chosen arbitrarily; reciprocal Y fixes it.

Let S^+_(beta0,epsilon) and S^-_(beta0,epsilon) denote the closures of
these two dense surfaces in the FINAL central fibre. They are distinct:
on the displayed open both right-hand sides are nonzero. Here +/- labels
the reciprocal-X sign, not a coefficient convention or a new graph.

## 4. Second-block endpoints

Fix gamma0^4=1 at [0:0:0:gamma0:1:0]. Write

    B=R^4 b0, w=R q, x0=R b, x1=R d, z=R h.

The dense unsigned equations, in u=b/d,v=h/d,lambda=d, are

    u^4+1=epsilon v^4,
    q^2 v^2=c0^2 gamma0 u,
    b0=i(u^8-1)/v^8,      lambda in Gm.                  (6)

Again the translated graph changes only the sign in the middle equation.
The identity b0^2=q^8-1 follows from v^8=(u^4+1)^2 and c0^8 gamma0^4=4.
Define S^+_(gamma0,epsilon), S^-_(gamma0,epsilon) by their closures.
The sign in (6)'s last equation is the opposite of (5)'s numerator order;
interchanging the two factors without checking Y would lose it.

## 5. Irreducibility and genus of the ruling curves

Each smooth plane quartic u^4-1=epsilon v^4 or u^4+1=epsilon v^4 has genus3.
The added equation for q gives the function-field extension adjoining
sqrt(u), since v^2 and the nonzero complex constant are squares. On the
projective quartic u=b/d has four simple zeros and four simple poles.
Thus the extension is connected, degree2 and branched at exactly eight
points. Its smooth projective normalization C has

    2g(C)-2 = 2(2*3-2)+8 =16,       g(C)=9.               (7)

The characteristic-zero Riemann–Hurwitz input is
[Stacks, Tag0C1B](https://stacks.math.columbia.edu/tag/0C1B).
Each S is therefore an integral ruled surface birational to C x P1.
This does not assert its chosen compactification is smooth or a P1-bundle.
The two signs give isomorphic abstract curve covers but different embedded
surface cycles; an isomorphism is not equality after inclusion into Y'.

## 6. Divisor coefficients and exhaustiveness

At a first endpoint the relevant component of the pulled graph on the
plane-product source is the tail at beta0 paired with the epsilon main
quartic of the second plane curve. Its normalized component is exactly
the double-cover curve C in (5): the tail-to-elliptic quotient has degree2,
and the main quartic-to-elliptic quotient degree4. The generic pullback is
reduced, and both underlying central components have multiplicity1.
More precisely, remove the finitely many branch and node points. In
characteristic zero both finite maps are then etale over the regular
quotient graph. Their pulled graph is etale there too, so its total
surface is regular and R has order1 on its central curve. This supplies
the actual regular local parameters used below, rather than inferring
them from a reduced set-theoretic equation.
The bridge components of the earlier finite-flat model are not substituted
for this tail/main component.

On the source join P1-bundle let mu be the relative scale of the second
block near its first-block section. At the generic point of this central
curve, R is a uniformizer and mu is an independent regular coordinate.
Blow up (R,mu). On its R-chart mu=R lambda, which maps into the endpoint
R-chart just used. Its exceptional surface is ruled over C, and R has
order ONE there. The dense map to S^+ has degree ONE: q,a recover the
tail point, [u:1:v] the main point, and lambda the relative scale. Hence
proper pushforward assigns coefficient1 to S^+. Exactly the same argument
applies to the other block and to the translated graph. A common proper
refinement supplies the maps globally; this generic valuation calculation
determines the coefficient of each displayed integral surface.

To see these are all noncancelling terms, work on each endpoint R-chart.
The complement of d h!=0 in the displayed central equations cannot supply
another surface component. If d=0, the reciprocal-X equation forces q h=0;
the plane equations and reciprocal-Y equation leave dimension at most1.
If h=0, then b^4=+/-d^4 and bd=0, so b=d=0 and again only the tail curve
remains. Thus every surface has a dense open (5) or(6). The R-chart's
complement in the endpoint divisor and every additional exceptional sector
were disposed of by the fixed-support argument in Section2. We never divide
by a coefficient in order to discard a possible surface component.

Consequently a representative for the actual odd boundary is

    beta' = (1/2) sum_(eight endpoints p, epsilon=+/-1)
                       ([S^+_(p,epsilon)]-[S^-_(p,epsilon)]).  (8)

There are16 positive and16 negative integral surface terms before rational
equivalence, each with coefficient+/-1/2. These are NOT32 independent Chow
classes, and their base curves having genus9 does not give a Betti profile
for Y'. The inherited global residue proves the class of this same beta'
nonzero, not the survival or independence of any one summand.

## 7. What has and has not been supplied

The all-relations Chow quotient of Theory271 remains necessary; relations
through nonendpoint components cannot be discarded. Formula(8) is a cycle
representative and an exact supported nonzero class via the inherited global
detector. It is not an evaluated intersection pairing, a full Chow basis,
a motivic cohomology total cocycle, or a new singular regulator theorem.

Discovery origin: main manual use of the two separate plane equations,
followed by actual reciprocal coordinates, source-model divisor valuations,
and independent review. Search questions were frozen before this calculation;
no retrieval output is credited with originating the equations. Finite symbolic
identities validate substitutions only; the geometry and all-chart argument
above remain mathematical proof obligations until main admission.
