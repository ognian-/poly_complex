# Exact compact CM domination and elliptic-cone construction

This is a new bounded Theory361 advisory delta, not a new campaign or a
replacement for sealed evidence. The two prospective questions and current
retrieval packets precede this calculation. The current retrieval has zero
native-checker calls for both questions; it supplies no mathematical authority
for the results below. No source text or read-only mirror was modified or used
as a substitute for these receiver-local calculations. Root admission remains
required, and `automatic_promotions = 0`.

The characteristic is zero. Fix K=Q(zeta), zeta^3=1, zeta!=1, and eta=-zeta^2.
The receiver is the literal compact Fermat cubic

    barX = {Z0^3+Z1^3+Z2^3+Z3^3+Z4^3=0} in P4.

It is smooth because its five partial derivatives cannot vanish at a
projective point. It is not the separate cubic329 receiver or a marked
Kuga-Satake tensor target. The elliptic curve is

    E = {A^3+B^3=C^3} in P2.

The polynomial checks below are exact in K and QQ. Basic projective-bundle,
blow-up-chart and proper-pushforward facts are explicit standard geometric
premises, not Lean-checked foundations. The written argument establishes
geometry independently of retrieval. The probe checks its finite algebraic
identities, cases and local models; it is not a native homology checker.

## Map, multihomogeneity and geometric degree

On E^3 use the sections

    (Z0,...,Z4) = (C1*C2*C3, eta*A1*C2*C3, eta*B1*A2*C3,
                  eta*B1*B2*A3, eta*B1*B2*B3).

Every section has multidegree (1,1,1), so away from their common zero locus
they define a projective map independently of each source representative.
Writing gi=Ci^3-Ai^3-Bi^3 gives the polynomial certificate

    sum Zi^3 = g1*C2^3*C3^3 + B1^3*g2*C3^3 + B1^3*B2^3*g3.

Hence the map lands in the actual barX. The sign eta^3=-1 is essential.

On C1=C2=C3=1 and Z0=1, put yk=Zk/eta. Then

    y=(a1, b1*a2, b1*b2*a3, b1*b2*b3),    sum yk^3=1.

For a target with s1=1-y1^3!=0 and s2=1-y1^3-y2^3!=0, every inverse lies
in this chart: Z0!=0 forces all Ci!=0. Choose u^3=s1 and v^3=s2, and set

    (a1,b1)=(y1,u),
    (a2,b2)=(y2/u,v/u),
    (a3,b3)=(y3/v,y4/v).

These satisfy all three E equations, and every inverse has this form.
Each nonzero cube root has three distinct choices in characteristic zero,
and u and v recover b1 and b1*b2, so the nine source points are distinct.
The excluded partial-sum divisors are proper closed subsets; this is a
dense target open set. Thus the map is dominant, generically finite and
has geometric generic degree 9. On this open set the two root equations
are etale. Equivalently, its invariant group is mu3^2 with action

    (a1,b1,a2,b2,a3,b3) ->
    (a1,r*b1,r^-1*a2,r^-1*s*b2,s^-1*a3,s^-1*b3).

The exact probe checks all nine actions and invariance. Degree 9 provides
no integral inverse on compact H3 and does not remove the existing index
243 compact producer obstruction.

## All projective base strata and a smooth resolution

On E no two of A,B,C can be zero. Each of A=0, B=0 and C=0 consists of
three reduced points: after fixing one other coordinate, the remaining
coordinate satisfies a nonzero separable cubic. Enumerating the four
possible zero types in each factor therefore covers all 64 projective
zero patterns, including strata omitted by affine charts.

The reduced base locus is exactly the union

    S12={B1=0,C2=0}, S13={B1=0,C3=0}, S23={B2=0,C3=0}.

Indeed, if C3!=0, vanishing of Z0 and Z1 forces C2=0, since C1=A1=0
is impossible; then A2!=0, and Z2 forces B1=0. If C3=0, A3 and B3
are nonzero, and Z3=Z4=0 is exactly B1*B2=0. These two cases prove
necessity and sufficiency everywhere.

Each Si is nine disjoint copies of E. S12 meets S13 at the 27 points
B1=C2=C3=0. S13 meets S23 at the 27 points B1=B2=C3=0. S12 and S23
are disjoint because C2=B2=0 is impossible. There are no triple points.
Thus there are 27 elliptic curves and 54 double points. Stratifying the
free E factor by its own coordinate zeros gives ten base zero-pattern
types: three types of dimension one (nine copies of E minus its nine
coordinate points each) and seven finite types (27 points each). The 189
finite-stratum points include the 54 double points and 135 smooth marked
points on the curves; they are not 189 intersections.

The scheme structure is also reduced. Away from double points the local
base ideal is respectively (B1,C2), (B1,C3) or (B2,C3), up to units.
At the first kind of crossing use regular local parameters
(x,y,z)=(B1,C2,C3). A1,C1,A2,B2,A3,B3 are units, so the ideal is

    (x,y*z) = (x,y) intersect (x,z).

At the second crossing use (x,y,z)=(C3,B1,B2); the same ideal appears.
The coordinate functions are regular parameters since their zero divisors
are reduced on the smooth E factors. Both intersecting curve branches are
transverse. The exact ideal intersections are checked by the probe.

The raw graph closure is the blow-up of this base ideal, not automatically
a smooth resolution. At a crossing its chart has equation y*z=x*t. Its
gradient vanishes only at the origin, and its quadratic Hessian is
nonsingular. It therefore has an ordinary double point there. In
particular, calling the graph closure smooth would be false.

There is nevertheless an explicit smooth resolution of the rational map:
first blow up all nine disjoint components of S12; next all nine components
of the strict transform of S13; finally all nine components of the strict
transform of S23. The proper transforms are smooth elliptic curves.
At a transverse crossing, blowing a curve at its intersection with another
curve changes the latter by the blow-up of a smooth curve at a Cartier
point, which is isomorphic to that curve. The local chart calculation
below also exhibits its regular defining parameters. Centers within each
round remain disjoint, so every ambient blow-up is smooth.

The whole principalization proof reduces to the displayed local model.
For I=(x,y*z), blowing the first branch (x,y) gives two charts:

    x=y*a: I=y*(a,z), with the other strict-transform branch (a,z);
    y=x*b: I=(x), with no remaining base ideal.

Blowing (a,z) in the first chart gives a=z*c or z=a*d, and the total
ideal becomes principal (y*z) or (y*a). A lone smooth branch (x,y)
is principalized by its own blow-up. At the first type of crossing the
ordered centers are S12 then S13; at the second they are S13 then S23.
Away from these crossings the single-branch model applies. This exhausts
all base points and proves that the final pullback base ideal is invertible.
Dividing the five pulled-back sections by its local generator then gives
sections with no simultaneous zero; they glue to a morphism

    f_tilde: M -> barX

from a smooth projective threefold M. M is birational to E^3 and the
morphism has generic degree 9. This is a complete algebraic resolution
argument, distinct from claiming that the raw graph was smooth. No
intersection matrix or marked H3 action of this resolution was computed.

## Explicit exceptional P1 and its cone image

Near S12 choose C1=A2=C3=1. Write b=B1, c=C2 and keep
A1^3=1-b^3, B2^3=c^3-1 and a3^3+b3^3=1. The original target is

    [c:eta*A1*c:eta*b:eta*b*B2*a3:eta*b*B2*b3].

In the blow-up chart b=c*t it extends to

    [1:eta*A1:eta*t:eta*t*B2*a3:eta*t*B2*b3].

In the other chart c=b*u it extends to

    [u:eta*A1*u:eta:eta*B2*a3:eta*B2*b3].

Both satisfy the Fermat equation using the source equations. At the
exceptional divisor, A1=alpha with alpha^3=1 and B2=beta with beta^3=-1.
The complete homogeneous fibre is

    [s:eta*alpha*s:eta*t:eta*beta*a3*t:eta*beta*b3*t], [s:t] in P1.

It lies in Z1=eta*alpha*Z0. The endpoint t=0 is its vertex
[1:eta*alpha:0:0:0]; the endpoint s=0 is retained and lies on the
remaining-coordinate elliptic cubic. Varying (a3,b3) therefore gives an
actual line family on this cone. This calculation is on the generic part
of S12; the ordered global resolution treats the other seam charts.
It is not a singular-chain comparison with the native affine complex.

## All thirty cone resolutions and actual compact cylinders

For any pair i<j and root r^3=-1, the hyperplane Zi=r*Zj intersects
barX in a cone Sigma over the remaining-coordinate curve

    E_q={q0^3+q1^3+q2^3=0} in P2.

The q gradient shows this curve is smooth. The cone has exactly one
singular point v, where all three q coordinates vanish. Its plane cubic
base is integral, and away from v it is a line bundle over that base.
There are ten pairs and three distinct roots, giving thirty cone families.

Use the lines convention for P(V). Put

    R = P_Eq(O_Eq direct-sum O_Eq(-1)).

Its natural map to Sigma sends a line in Kv direct-sum Kq to its
projective point: locally [s:t] maps to [r*s:s:t*q0:t*q1:t*q2],
with coordinates inserted in their original positions. If q is rescaled,
t rescales inversely, exactly the transition rule of O(-1). Thus this is
a global morphism, not a choice of affine representative. The identity

    sum Zi^3 = t^3*(q0^3+q1^3+q2^3)

is checked for all thirty cases. R is a smooth projective ruled surface;
the map is an isomorphism off v, and collapses the section P(O) to v.
Consequently it resolves the cone. The exceptional section has normal
O_Eq(-1), degree -3 and self-intersection -3. The other section P(O(-1))
maps isomorphically to the plane base; every complete P1 fibre maps
isomorphically onto a generator line of the cone. This is a resolution of
the singular surface; barX itself is already smooth.

For an oriented actual closed loop gamma:S1->E_q, pull back R to S1.
The complex line bundle gamma*O(-1) is trivial, since H2(S1,Z)=0, so
this is an oriented closed three-manifold isomorphic to S1 times P1.
Orient by the loop followed by the complex orientation of P1. Its map
to R and then barX pushes its integral fundamental cycle to an actual
closed compact singular three-cycle. This supplies a genuine cylinder
construction H1(E_q,Z)->H3(barX,Z), with no asserted value of its marked matrix.
The chosen trivialization is immaterial to the fundamental class. Taking
two oriented loops representing an integral symplectic H1 basis would
give two actual cycles per family, once those loop representatives are
provided. The bounded rank and three-local saturation calculation below
does not assert integral primitivity or spanning of the compact lattice.

These complete fibres meet the vertex, where three homogeneous coordinates
are zero, and meet the plane base where Zi=Zj=0. Their displayed chains
therefore cross the boundary D and are not cycles in X=barX minus D.
Replacing them by punctured fibres produces a chain with boundary and
does not yield an affine cycle without an actual filling construction.

## Tangency and the next exact intersection input

At the cone vertex, in chart Zj=1 write Zi=r+u and the remaining
coordinates w0,w1,w2. The actual smooth-threefold equation is

    3*r^2*u + 3*r*u^2 + u^3 + sum wk^3 = 0.

The coefficient 3*r^2 is nonzero. Thus w are regular local parameters
on barX, and the hyperplane u=0 cuts a cubic of multiplicity exactly
three there. Blowing up barX at this point, its strict-transform cone is
the above smooth ruled surface; the exceptional P2 meets it in its smooth
plane cubic. The explicit local cone blow-up is the same tautological
resolution. By the Cartier-divisor total-transform formula,

    [strict Sigma] = pi*H - 3*Exc.

A generator line through the vertex has hyperplane degree one, and its
strict transform meets Exc once. Therefore the normal bundle of the
strict-transform surface in this blown-up threefold has degree -2 on a
P1 fibre. This is a geometric degree input, not an asserted marked H3
matrix. It permits the following independently reconstructed bounded
intersection calculation; the relative positions of the thirty families
and their native matrices remain uncomputed.

## Bounded compact cylinder rank and three-local saturation

For this paragraph explicitly import integral Poincare duality for closed
oriented manifolds, the complex-oriented smooth-divisor Gysin map and its
projection and self-intersection formulas, the integral projective-bundle
formula, and the integral blow-up formula at a smooth point. These are
standard foundations, not reconstructed foundations or formal proofs.
The local geometry and normal degree needed to apply them were established
above in the literal receiver. No source proximity or rank agreement is
used to substitute for their hypotheses.

Let M=Bl_v(barX), j:Sigma_tilde->M be its smooth strict-transform divisor,
and r:Sigma_tilde->E_q the ruled-surface projection. Choose integral H1
cohomology classes alpha,beta with integral_E(alpha cup beta)=+1. The
projective-bundle formula identifies H1(Sigma_tilde,Z) with r*H1(E_q,Z).
Put A=j_*r*alpha and B=j_*r*beta in H3(M,Z). The Gysin convention is
fixed by the complex normal orientation; its self-intersection formula
is j*j_*u=u cup c1(N). Since r*alpha has degree one and c1(N) degree two,
there is no extra commutation sign when moving the latter past beta.
The projection formula therefore gives

    integral_M(A cup B)
      = integral_Sigma(r*(alpha cup beta) cup c1(N))
      = -2 integral_E(alpha cup beta) = -2.

The diagonal pairings vanish since H3(M,Z) is torsion free. The same
calculation for reversed order gives +2, so this rank-two image has
cohomological intersection matrix [[0,-2],[2,0]] and determinant 4.
In particular its two classes are independent: pairing a relation with
A and B forces both integral coefficients to vanish. Under Poincare
duality these are the actual loop-times-complete-fibre cycles described
above, with the corresponding loop orientations. The point blow-up
formula adds cohomology only in degrees two and four; H3(M,Z)=H3(barX,Z)
via pullback, compatibly with this middle-degree pairing. Thus each cone
family has an actual compact rank-two cylinder image with this pairing.

Let L be that image and Lsat its saturation in its rational span inside
the free compact H3 lattice. If m=[Lsat:L], the determinant change of
basis gives 4=m^2*det(Gram(Lsat)). The latter is an integer, so m is 1 or
2. Hence L is saturated at prime 3 in its own rational span. This is
neither integral primitivity (a possible index two remains) nor a
statement about the sum of the thirty families or its position relative
to the existing compact producer. The argument also proves useful
three-local independence directly, without any division by degree nine.

Two hostile lattice examples enforce those limits. In a unimodular
symplectic lattice with basis e1,f1,e2,f2, the sublattice generated by
e1 and 2*f1 has pairing 2J and saturation index two: determinant four
does not prove integral primitivity. The two sublattices generated by
(e1,2*f1) and (e1+3*e2,2*f1) both have pairing 2J and are three-saturated
in their individual rational spans. Their sum is generated by
e1,2*f1,3*e2 and has saturation index six in its rank-three rational
span. Thus summing individually three-saturated cone images need not
repair the compact mod-three defect. Actual relative-position matrices
are indispensable.

## Field, marking, native and target guards

The recorded eta=-zeta^2 map is K-defined. Its conjugate has eta'=-zeta,
eta'/eta=zeta^2, so conjugation changes it by a nontrivial target deck
rotation on Z1,...,Z4. Descent of this chosen marked map is not supplied.
There is an elementary alternate formula with eta=-1 that is Q-defined
and has the same identity and degree. Likewise ten of the thirty cones,
those with r=-1, are Q-defined; the twenty other cones form conjugate
pairs over K. These facts rule out a blanket impossibility claim about
Q-defined domination. They do not descend the CM endomorphism action,
integral marking, loops, orientations or any native coefficient field.

The inherited Theory361 exact results remain unchanged: j* identifies a
primitive W3 lattice of rank ten; the whole placed open Y^3 family has
index 729; its compact image has index 243 and quotient (Z/3)^5; its
boundary defect is Z/3; the total Z/9 plus four Z/3 extension is nonsplit.
This followup provides new geometric operands but no new value in those
quotients. In particular, the degree-nine domination and literal cones
do not automatically repair any compact mod-three direction.

The missing operands are concrete:

* A marked compact cylinder matrix: choose and exhibit the E_q loops,
  compute their actual correspondences and orientations, and identify
  their ten coordinates against the compact basis dual to the stored W3
  rows, retaining the allowed GL10(Z) change. Check rank, Smith factors,
  saturation, pairings and the five existing mod-three residuals there.
* An affine producer: exhibit actual chain modifications avoiding every
  coordinate divisor, their boundary fillings at the cone seams, and
  their integral native 84-coordinate comparison. Compact existence
  alone gives no chosen integral affine lift, even where abstract
  surjectivity of j_* is known. Then check the Z/9 and four Z/3 residues
  and the separate boundary-defect direction without formal division.
* For the resolved E^3 route: provide marked integral pushforward and
  exceptional contributions, physical source chains, and their target
  comparison. The resolution is an actual morphism; it is not an
  integral inverse correspondence or native-chain recipe.
* For a CM-field compiler: specify the literal field, embedding,
  conjugation/deck compatibility and descent data of the marked chains
  and endomorphisms, rather than deducing them from the Q-defined
  alternative polynomial formula.
* For a KS bridge: supply the actual marked KS target, polarization,
  coefficient/tensor realization and a checked correspondence from this
  actual barX. No map to cubic329 or a named CM source replaces this
  operand. Neither this degree-nine map nor a cone identifies that target.

All parent commitments remain open at their broader scope. No source was
ingested into the atlas, no authoritative record was changed by this agent,
and no git mutation occurred. The fresh benchmark, corpus and trajectory
lanes are owned by the root campaign; this bounded construction packet
does not claim to run or close them independently.

## Reproduction and execution boundary

`exact_probe.py` checks the polynomial identity, multidegree, all 64
zero patterns, reduced local ideals, principalization charts, graph node,
mu3^2 invariance, the complete exceptional P1 and all thirty cone identities.
Its hostile controls reject eta^3=+1, erasing the base locus, declaring every
C1=0 or C3=0 point a base point, calling the raw graph smooth, and declaring
the chosen eta Galois fixed. It does not calculate H3 or native coordinates.

The ordinary Sage launcher cannot run in the current mount sandbox. The
first direct Python attempt also tried to write Sage's cache outside the
writable roots. The successful read-only runtime invocation relocates
Sage's cache into /tmp:

    DOT_SAGE=/tmp/theory361-compact-sage \
      /home/ogi-agent/.local/glibc-chroot/lib64/ld-linux-x86-64.so.2 \
      --library-path /home/ogi-agent/.local/glibc-chroot/lib64:/home/ogi-agent/.local/sage-10.9/lib \
      /home/ogi-agent/.local/sage-10.9/bin/python \
      campaign-code/theory361/compact-followup/exact_probe.py

It passes. No launcher, environment or cache outside /tmp was modified.
The execution boundary is recorded, rather than changing repository-wide
search recipes for a campaign-local runtime workaround.
