# Theory320 — an actual algebraic cycle family with a singular L2 response

## 1. Named geometric receiver, not a substitute nondivisor theorem

Let E/Q be the smooth projective completion of y²=x³-x, with origin O at
infinity, and let B=E^4. Over C this is a projective flat hyper-Kähler torus
in the differential-geometric sense, not an irreducible holomorphic symplectic
fourfold. Group factors in pairs and use the product flat quaternionic
structure. Write h_i for the pullback of [O], H=O(h1+h2+h3+h4),
L=O(h1-h2), N=L⊕L^-1. The invariant curvature of L is the pullback of
Theory319's anti-selfdual line curvature from the first pair. N is an actual
algebraic, polystable hyperholomorphic rank-two bundle with c1(N)=0.

This is an explicit decomposable calibration of the319 producer, **not** the
nondivisor Weil family or a new Hodge case. Its advantage is that all maps,
sections, cycle components, and a singular parameter fibre are specified.

Let T=A1_Q minus {4}. On B×T take the pair of sections of N⊗H³

 sigma_+=(x1²-t)(x2-2)(y3-2)(y4-4),
 sigma_-=(x1-2)(x2²-5)(y3-3)(y4-5).                    (1)

These are global sections, not globally regular functions: x has pole2O
and y pole3O. The component line-bundle degrees are respectively
(4,2,3,3) and (2,4,3,3), exactly those of L H³ and L^-1 H³. Their leading
pole coefficients are nonzero, so there are no extra zeros at O.

Their zero divisors D_+,D_- have no common component for t!=4. On factor1,
x=2 and x²=t overlap precisely at t4; on factor2, x=2 and x²=5 never
overlap; on factors3,4 the distinct y-levels never overlap. Divisor components
in different factors are distinct. Since B is smooth, these two sections
form a regular sequence in every fibre. Their zero scheme Z_t has pure
codimension2, including nonreduced fibres.

Each factor divisor is finite flat of its stated degree; for the moving
factor the affine coordinate ring

 Q[t,x,y]/(x²-t, y²-x³+x)

is free over Q[t] with basis1,x,y,xy. The same monic-polynomial argument
handles the constant factors. The total codimension-two intersection is
flat over T: locally the two fibrewise regular sections in the smooth
relative fourfold give a relative regular sequence and a flat quotient.
Equivalently use the relative complete-intersection flatness criterion over
the regular curve T. No smoothness of the individual Z_t is asserted.

## 2. Actual Chow representative and its rational transport

The top Chern class of a regular section gives

 [Z_t]=c2(N⊗H³)=9h²-(h1-h2)²,  h=sum h_i.

Since h_i²=0 on this product, this becomes

 [Z_t]=20h1h2+18(h1h3+h1h4+h2h3+h2h4+h3h4),
 [Z_t]-9h²=2h1h2=c2(N) in CH²(B).                     (2)

The coefficients can also be obtained directly: for each i<j, the two
ordered intersections contribute a_i b_j+a_j b_i, with a=(4,2,3,3) and
b=(2,4,3,3). This independently retains occurrence multiplicities.

For rational t,u!=4 there is a direct rational-equivalence certificate,
not just equality of Betti classes. On E1 the rational function
(x1²-t)/(x1²-u) has divisor D1(t)-D1(u). Multiply its pullback by the fixed
D_-; proper intersections are assured by t,u!=4. The other summands of
D_+ are fixed. Thus [Z_t]-[Z_u]=0 in CH²(B), with a product-of-principal-
divisor description. Over any extension field the same formula applies.
The class is rational of type(2,2); all maps and cycle coefficients in this
argument are algebraic overQ when the parameter is rational. No irrational
analytic primitive is being used to infer rationality.

At t0, D1(0)=4P, P=(0,0). Indeed x has order2 at P and x² has order4.
At t1, D1(1)=2P_++2P_-, where P_±=(±1,0). Elsewhere away0,1 the divisor
has four distinct geometric points. The total degree stays4. Replacing
4P by its reduced support P changes the factor degree4 to1 and corrupts
the cycle coefficients involving factor1. Thus multiplicity is necessary
fold residual data. At t4, D_+ and D_- share the divisor x1=2; ordinary
zero-locus production is no longer a codimension-two regular-section
construction. The Chern class still exists, but (1) requires an excess-
intersection treatment, not the same naive surface cycle.

## 3. The same geometric collision has a fourth-root analytic normal form

Near P, y is a holomorphic local parameter and x=-y²+O(y6). Thus x² is
y4 times a holomorphic unit with value1. A local analytic coordinate u,
with nonzero derivative at P, gives exactly x²=u4. Near a general point of
one of the other-factor divisors of sigma_- (avoiding all other components),
units may be removed and a second coordinate v chosen; (1) becomes

                     (u4-t, v).                        (3)

The local zero algebra is C[t,u]/(u4-t), free of rank4. At t0 it is
C[u]/u4. Its regular Koszul resolution survives; the **Jacobian** response
can nevertheless degenerate. These are different complexes, not two
computations of the same cohomology. Work2 retains the section and its
ordered equations, together with nilpotent multiplicity at the collision.

For t>0 choose the four branches u_j=ζ4^j t^(1/4). Their differential
equation is

 4u_j³ du_j/dt=1,  |du_j/dt|²=(1/16)t^(-3/2).           (4)

Hence branches extend continuously to0 and have integrable speed, but not
square-integrable speed in the declared dt metric. This is a statement
about a specified geometric response, not failure of the algebraic family.

## 4. A genuine von Neumann coefficient realization

Choose epsilon>0 small enough for the local chart and removed units in (3)
to remain valid; also take epsilon<=1. Let A=L∞((0,epsilon),M4(C)),
with trace integral Tr4/4.
On its right regular module define left multiplication

 d=M(t), M=diag(4u0³,...,4u3³): A→A.                    (5)

This is a bounded right-A-linear two-term cochain complex. M* M=16t^(3/2)I.
Its kernel is0 and its range is dense in L²(A), so both reduced cohomology
trace dimensions are0. Its range is not closed. The target cycle I has
unique primitive M^-1, with trace L2 norm squared
(1/16) integral_0^epsilon t^(-3/2)dt=infinity. Nevertheless its reduced
log determinant is finite:

 logdet(M*M)=epsilon log16+(3/2)(epsilon log epsilon-epsilon).

The truncated primitive on t>=eta has squared norm
(1/8)(eta^(-1/2)-epsilon^(-1/2)), which diverges as eta→0.
This is an actual trace/module instance of the319 weight threshold a3/4,
not an assignment of a real number to a point-set cell.

The isolated t0 fibre has measure zero for this trace and contributes
nothing to these module dimensions. Its scheme length4 must therefore be
retained independently; the trace cannot reconstruct it. With counting
trace the same nonintegrability remains and all values scale by4.

The ramified base change t=r4 makes u_j=ζ4^j r have bounded r-derivative.
It does not repair the original metric: its energy pulls back to
|du/dr|²/(4r³)dr and still diverges. Using dr instead changes the receiver.
Similarly a parameter-dependent fibre metric can change admissibility,
but must be declared and cannot undo a fixed-metric obstruction.

## 5. What this joint direction proves

We now have on one named family: actual algebraic cycles and rational
equivalences; a nonreduced collision with retained multiplicity; a square-
zero Koszul incidence complex; an explicit Jacobian response; and a genuine
von Neumann cochain realization. **An inadmissible L2 primitive of the
response does not obstruct the flat algebraic cycle family or its Chow
transport.** Conversely, analytic solvability alone is not an algebraic
cycle producer. This is a useful separator that a joint comparison theorem
must respect, not a general Hodge proof.

The finite receiver verifies the actual section degrees, proper-intersection
guards, divisor multiplicities, Chow coefficients and normal-form polynomial
identities. Geometric regularity, rational equivalence and analytic domain
claims use the displayed arguments; the checker does not construct arbitrary
Weil embeddings or solve unspecified PDEs.

Primary premises checked: Stacks [Chern classes and sections,0FA8](https://stacks.math.columbia.edu/tag/0FA8),
[relative Cartier divisors,056P](https://stacks.math.columbia.edu/tag/056P), and
[Gysin and rational equivalence,02TK](https://stacks.math.columbia.edu/tag/02TK). These are source-scoped general
facts; the explicit product construction and analytic separator are proved
here. Automatic promotions=0.
