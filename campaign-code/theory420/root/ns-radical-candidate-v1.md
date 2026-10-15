# Explicit intermediate NS curves: candidate before computation

Root derived this candidate from the inherited actual coefficient field after
the fresh blind freeze and before its implementation. It is not adjudicated.
The Ferrari identities below were conceived independently; no retrospective
paper credit is assigned to that derivation. The subsequent valuation/degree
implementation will use the explicitly read Kummer mechanism in source33491,
with its generic symmetric-group hypotheses excluded.

On the actual elliptic tau curve write s=sm, p=sp, p^3-s^3=2,
a=s^3+1, L=s^6/a. Fix a primitive cube root zeta and set

    u_j=(s^4/a)(zeta^j p^2-s^2), j=0,1,2.

The candidate identities are sum(u_j)=-3L, sum(u_i u_j)=3L^2,
product(u_j)=4L^2. Choose t_j^2=u_j with t0*t1*t2=-2L.
Then y=t0+t1+t2 should satisfy the original quartic
y^4+6Ly^2+16Ly-3L^2=0. The inverse formulas and retained signs must be
checked in the actual field, not supplied by arbitrary root labels.

Writing v_j^2=zeta^j p^2-s^2, the square class of u_j is v_j^2/a.
Each v_j radicand appears to have simple zeros at three of the nine a=0
points and one of the three infinity points, with even poles elsewhere.
The three branch sets are disjoint. Therefore u_j has odd valuations on
the other two four-point sets. Their valuation matrix should prove two
independent square classes; a adds a third independent class.

This suggests the explicit tower

    E -> E(t0) -> E(t0,t1) -> E(t0,t1,r) -> E(t0,t1,r,h),
    r^2=a, h^2=r/y,

with genera 1,5,13,25,49. The last field should be the inherited actual
NS field, and the two upper double covers should be étale. Neither the
genus calculation nor matching dimensions identifies this tower with the
particular retained compact subgroup chain. That marking is a separate
finite-action comparison; all possible choices must remain available.

Planned hostile controls: wrong sign of t0*t1*t2, omitted a square class,
wrong infinity orders, treating zero divisor parity as a sufficient square
test, identifying a nonmatching subgroup chain by genus alone, and claiming
projective Prym/torsion equations from curve equations alone.
