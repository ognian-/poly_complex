# Theory349 — an actual quadric compiler and a literal geometric chain

The [code](apoly/theory349_geometry.py) and [full evidence](theory349-geometry-evidence.json)
construct explicit projective schemes, maps, integral classes and continuous
singular simplices. The quadric-family question was disclosed in the pinned
scope. The fixed-fibre Segre/product-chain construction is a new receiver-local
derivation, developed after the fresh blind packet was frozen. The exact-source
reader independently found two flaws in the initial representation: projective
graphs need homogeneous minors, and unnormalized singular cycles need constant
caps. Both corrections are retained in the final evidence and proof below.
This is written mathematics with exact finite checks, not formal verification.

## Complete smooth-fibre comparison and actual ideal-cycle production

On `Q: x0*x1+x2^2-x3^2=0` over Q embedded in C, set

    S([a:b],[c:d]) = [2ac:2bd:ad-bc:ad+bc].

Substitution is the polynomial identity `4abcd+(ad-bc)^2-(ad+bc)^2=0`.
Both projective factors are nonzero, so the rank-one outer product is nonzero;
the displayed invertible linear transformation cannot introduce a basepoint.
The inverse identifies the rank-one matrix

    [[x0, x2+x3], [-x2+x3, x1]].

Its determinant is the quadric equation. On each of its four nonzero-entry
charts, the corresponding column and row recover the two projective factors.
These formulas agree projectively on overlaps. Thus S is an actual algebraic
isomorphism from P1×P1, not an observer fitted to a Gram matrix.

The product cellular decomposition has one cell in real dimensions zero and
four, and two in dimension two, with zero cellular differentials. Its two
ruling spheres are an integral basis of all H2. They have Gram
`[[0,1],[1,0]]`: opposite rulings meet transversely once and a ruling has trivial
normal bundle and self-intersection zero. The projective-bundle Picard formula
likewise gives CH1 = Pic(P1×P1) = Z² on these divisors. In this receiver every
H2 class is represented by a signed actual divisor cycle. There is no hidden
transcendental complement and no arbitrary Boolean Hodge-membership input.

The actual ideals `L1=(x1,x2+x3)` and `L2=(x1,x2-x3)` give the two basis
classes. For a marked complete cellular target `(a,b)`, exact inverse Gram
reconstruction supplies the signed cycle `a*L1+b*L2`; denominators are retained.
Negative coefficients are essential for the primitive `(1,-1)`, whose square
is −2. The hyperplane is `(1,1)`. These last two classes span an index-two
sublattice, so they cannot replace the integral ruling basis.

## Literal three-tetrahedron relation in the fixed smooth quadric

Let T be the oriented triangle with vertices `v0=(0,0), v1=(1,0), v2=(0,1)`.
For `(r,s)` in T and `theta` in `[0,1]`, define

    F(r,s,theta) = S([1-r:r exp(2 pi i theta)],
                     [1-s:s exp(-2 pi i theta)]).

The two homogeneous pairs never vanish. The map is continuous on the closed
domain, lands on the quadric everywhere, and its top and bottom angle faces
are identical as maps by periodicity. At a fixed triangle corner its
projective image is constant even as the angle varies. Interior angular maps
are not constant; endpoints must never be identified vertex by vertex inside
a nonconstant simplex.

The oriented chain `W = -(T × [0,1])` is the three product-prism tetrahedra,
with signs −,+,− and vertices recorded in the evidence. Each singular simplex
first interpolates `(r,s,theta)` barycentrically and then applies F. Internal
faces cancel with exactly the same maps. The remaining faces are

    ∂W = -E12 + E02 - E01,

where Eab is the two-triangle edge cylinder. This is an equality of explicit
singular chains after the proven equal-map identifications.

In **unnormalized** singular chains, Eab has boundary `constant_edge(vb) -
constant_edge(va)`. Define the closed cycle

    Kab = Eab + constant_triangle(va) - constant_triangle(vb).

The boundary of a constant triangle is one constant edge. Thus each Kab is
literally closed, and all caps cancel in `-K12+K02-K01`. The component cycles
are `C=-K12`, `L1=K01`, `L2=-K02`, and consequently

    ∂W = C - L1 - L2.

The complex orientation signs follow from explicit affine coordinates. On
edge12, `r=1-u,s=u` and the first radius `(1-u)/u` decreases, so E12 has sign −.
On edge02 the second radius increases with angle `-theta`, giving sign −.
On edge01 the first radius and angle increase, giving sign +. Their open
cylinders cover the respective P1s once; the constant caps contribute no
degree. Hence these are their actual fundamental cycles, with multiplicity
one. The conic C has ideal `(x1-x0,Q)` and class `(1,1)`; the two line ideals
are those above. This proves a literal geometric relation in the *fixed*
smooth fibre, in addition to its complete class comparison.

## Actual degenerating family, blowup and monodromy guards

Use `Q_t: x0*x1+x2^2+t*x3^2=0` over A1 and the section `[1:0:0:0]`.
The coordinate ring is free with basis `1,x2` over Q[t,x0,x1,x3], proving
flatness; projective affine charts inherit base torsion-freeness. The section
is smooth at every t because the x1 derivative is one. The central fibre is
a reduced quadric cone with vertex `[0:0:0:1]`.

Projection away from the section is resolved by the actual projective graph
in Q_t×P2_y, with equations

    x1*y2-x2*y1 = x1*y3-x3*y1 = x2*y3-x3*y2 = 0,
    x0*y1+x2*y2+t*x3*y3 = 0.

The last equation is essential: over the section it gives y1=0, an exceptional
P1 rather than a spurious P2. On x0=1, the section ideal is `(x2,x3)` and
`x1=-x2²-t*x3²`. The two graph charts are exactly its Rees blowup charts:

    y2=1,y3=z: x3=x2*z, y1=-x2*(1+t*z²), x1=-x2²*(1+t*z²);
    y3=1,y2=w: x2=x3*w, y1=-x3*(w²+t), x1=-x3²*(w²+t).

They cover a neighbourhood of the section and agree with the original graph
off the section. This identifies the actual blowup, not only a Grothendieck
class. Its projection to P2 has a point over `y1!=0`, the section point over
`y1=0,y2²+t*y3²!=0`, and a P1 over the actual hyperbolic-reduction scheme
`y1=0,y2²+t*y3²=0`. At t=0 that scheme retains a double point.

After `t=-u²`, the two line families are the everywhere-defined maps
`[a:b] -> [a:0:+/-u*b:b]`. The proper hyperplane section factors as
`(x2-u*x3)(x2+u*x3)`; at zero it is `x2²`, a double line, not a reduced line.
The deck involution exchanges the rulings and negates their primitive
difference. Along a real interval the two P1×interval maps connect the lines
to the same central line. Their difference bounds in the total degenerating
family, whereas `(1,-1)` is nonzero in a smooth fibre. No such total-space
chain is cast into the smooth fibre; that path's emitted triangulation remains
a separate output debt. The fixed-fibre conic relation above is fully emitted.

## Guarded algebraization and authority

The Segre graph in P1×P1×P3 is defined by the six **multihomogeneous** equations
`x_i*S_j-x_j*S_i=0`, with projective nonzero/saturation guards. The simple
equalities `x_i=S_i` describe compatible affine lifts only. The actual graph
is closed algebraic, semialgebraic in real/imaginary charts, and projective;
its projection is proper. Its image equation is recovered by the rank-one
determinant. This is a positive finite algebraization test with equations
already supplied. The corrected BBT theorem remains a source-scoped general
ingredient; neither it nor this pilot constructs equations for an arbitrary
analytic set or turns a complex period into an algebraic cycle.

No generic motive equivalence, cancellation of Lefschetz classes, singular
intersection pairing, standing octic comparison, finite-characteristic cast
or global Hodge discharge follows. Source guards and alternate proof paths
remain visible; exact checks and written geometry have distinct authority.
