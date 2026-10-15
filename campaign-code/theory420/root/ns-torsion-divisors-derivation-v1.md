# Cartier representatives of the two retained étale characters

Use the same marked radical tower as ns-radical-tower-derivation-v1.md,
and the actual compact boundary charts proved in418. Points below always
mean points on the smooth projective normalizations. This construction
executes the source17703 pullback-kernel mechanism on explicit divisors;
it does not give polynomial coordinates in a projective Jacobian embedding.

On C13=E(t0,t1), each of the nine a=0 points of E has two points above it,
with ord(a)=2. Each of the three points at infinity has two points above it,
with ord(a)=−6. Therefore

    D_a = sum_(18 points over a=0) P − 3 sum_(6 infinity points) P
    div(a)=2D_a, deg(D_a)=0.

The class O(D_a) is nontrivial: the compact valuation matrix proves that
a is not a square in E(t0,t1). If D_a were principal, a would be a square
up to a constant, and every nonzero complex constant is a square. On C25,
r²=a and div(r)=pi*D_a, so this line bundle pulls back to the trivial one.
It is exactly the unique nonzero kernel element of pullback on Jacobians
for this connected étale double map.

For C49→C25, let f=r/y. At a=0 the418 chart has r as local uniformizer
and z=ry a unit satisfying z⁴+6z²−3=0 at the boundary. Thus f=r²/z has
order2. There are four C25 points over each of the nine E points, giving
36 simple zeroes of half the divisor of f.

At a=1, take t=s. The three low quartic roots are y=t²z, z³→−16; the
high root is y=t⁶z, z→3/16. The companion checks the cleared polynomial
and simplicity of these leading roots. For each of the three E points,
the two signs of r give six low and two high C25 points. The orders of f
are−2 and−6 respectively. At infinity, y/r is a unit by the actual chart,
so f is a unit. At a=−1, r,y are units. At all other finite points r is a
unit and the quartic constant term−3L² is nonzero, so y has neither a
zero nor a pole. Consequently

    D_h = sum_(36 points over a=0) P
          − sum_(18 low points over a=1) P
          − 3 sum_(6 high points over a=1) P,
    div(r/y)=2D_h, deg(D_h)=36−18−18=0.

The existing connectedness theorem for the actual central double cover
implies O(D_h) is nontrivial; a principal divisor D_h would make r/y a
square and split the cover. Its pullback is principal, with explicit
trivializing function h. Thus this is the other actual embedded Pic0[2]
kernel used by the Prym polarization formula.

The complete144-label comparison identifies these maps with the419 compact
cellular maps. Each étale pullback kernel has exactly one nonzero element,
so these divisor classes represent the same retained characters already
stored as F2 cochains. This identifies geometric representatives, not a new
choice of abstract two-torsion. The full product-addition kernel, projective
torsion ideals, periods and original surface markings remain separate.
