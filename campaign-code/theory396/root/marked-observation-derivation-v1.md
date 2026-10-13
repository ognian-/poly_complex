# The largest retained mark sets depend on the positivity and unit guards

Root research awaiting independent review. Work on the actual periodic3
four-dimensional complex and its literal85 marked3cycles:81 cube boundaries
B_v and four coordinate torus cycles T_i. Preserve all flat creation prisms,
their adjoints and the boundary. The supplied395 classification then forces
a graded commuting real orthogonal projection to be A tensor identity on
exterior grades, with A a translation-invariant projection on G=F3^4.

Write its Fourier multipliers as lambda_q in{0,1}, with conjugate symmetry.
Every single B_v has a nonzero Fourier component at every q!=0 and none
at0: it is the boundary of one full cube, whose Fourier boundary vector
has coefficients given by the coordinate differences. That vector vanishes
only when all four coordinate characters are1. Thus fixing even one B_v
forces lambda_q=1 at every nonzero q, and consequently fixes all81 B_v.
If the projection is still nonidentity, lambda_0=0, so no T_i is fixed.
The complementary harmonic projection I-H_G realizes this possibility and
retains precisely81 marks. Its rank on vertices is80; its projection DPP
is the uniform law on81-vertex subsets with one vertex deleted, probability
1/81 each. It is not unital and does not preserve coordinatewise positivity.

If unitality is required, lambda_0=1, hence any retained B_v would force
identity. At most the four T_i may be retained. Each T_i has Fourier support
on the coordinate axis corresponding to its omitted direction. Let P_axes
select the union of those four axes, nine characters in total. Then

    P_axes = sum_(i=0)^3 H_i -3H_G,

where H_i averages over translations in the three coordinates other than i.
The convolution kernel at a difference x is

    K(x)=(z(x)-1)/27, z(x)=number of zero coordinates of x.

This rational unital self-adjoint idempotent has rank9 on vertices and
retains exactly the four literal torus marks. It attains the unital maximum4.
It has a negative entry -1/27 when no coordinate agrees, so Hilbert positive
semidefiniteness must not be conflated with preservation of the positive cone.

There is a concrete positive DPP configuration: the nine points
(a,b,a+b,a-b), a,b inF3. Every two distinct such points agree in exactly
one coordinate. The corresponding9-by9 kernel minor is(1/9)I, giving
probability9^(-9). Its complete law is normalized because K is an orthogonal
projection of rank9. This does not make its conditional kernels chain maps.

For functions f=1_(x0=0),g=1_(x1=0), both are fixed by P_axes. But

    P_axes(fg)=f/3+g/3-1/9,

so P_axes(fg)-(P_axes f)(P_axes g)=-4/9 at the origin. Thus even retention
of all four torus marks, the unit and the prism equations does not supply
multiplicativity or a cup-preserving algebra map.

If coordinatewise positivity is also required, a translation-invariant
unital projection is convolution by an idempotent probability on the finite
group. Its support is closed under addition, hence is a subgroup H, and
the maximum principle in p=p*p makes p uniform on H. Equivalently, its
Fourier support is H-perp. Fixing T_i forces the i-th coordinate of every
h inH to vanish. Fixing all four therefore gives H={0} and identity.
At most three literal torus marks can survive in a nontrivial such projection,
and averaging along the fourth coordinate attains that bound. The independent
source-surprise probe verifies the actual axis0 choice, retaining marks81–83.

The sharp maxima under the same all-prism guards are consequently:

| Additional requirements | Largest number of literal marks for nonidentity |
|---|---:|
| Orthogonal projection |81 cube boundaries|
| Orthogonal projection and unit |4 torus cycles|
| Orthogonal projection, unit and coordinatewise positivity |3 torus cycles|

The original all85 receiver still admits only identity. These are explicit
changed guards, not a repair that silently weakens original retention.
`marked_observation_guards_v1.py` checks both new rational projections on
the actual324-by85 mark matrix, exact ranks and minors, and positivity/cup
hostiles. The convolution/exterior form supplies the simultaneous prism and
boundary identities without replaying the old classification proof.

## Connection with the new original algebraic carrier

The current integral/geometry construction identifies the actual source with
a retract of U=A minus(a+A[3]), A=E_i^2. All81 translations by A[3] preserve
U, so the displayed averages and their signed combination have actual
rational algebraic graph correspondences on this open variety. This assertion
requires that producer's marked identification; it does not assert a map on
an unspecified abstract torus. Translation acts trivially on compact A's
cohomology and regularly on the puncture classes, modulo their one sum relation.
Thus P_axes has graded image ranks1,4,6,12: four compact H3 directions and
eight residue directions. I-H_G retains the80 residue directions and loses
the compact summands. These are mixed/open geometric operations, with explicit
denominators and cup defects; neither is the missing CM15 H1 switch or a
positive state-preserving conditional expectation on the old physical receiver.

The source-surprise conditional-DPP calculation supplies a second obstruction:
conditioning the positive axis-average DPP at one vertex removes the entire
three-point orbit, and its residual no longer commutes with a transverse
boundary. Source sampling and admissible chain observations therefore need
different typed outputs. Both the positive construction and that failure
remain durable inputs for subsequent composition.
