# Theory322 — actual nondivisor planes and a closed nonconstant K3 higher cycle

Baseline `389daa08aa5c30bf68e25a483e85b8fb6d722684`. The four-client
Theory322 blind packet was frozen before this role began. Provenance exception:
the orchestrator could not create another agent thread, so the former RDIC
agent `/root/t321_blind_rdic` was reassigned a new bounded, conditioned
exact-source/Hodge/orthogonal role. It is not represented as a fresh blind
reader. No Theory321 claim is inherited merely from that agent continuity.
Automatic promotions = 0; root alone adjudicates admission.

Two different receivers are constructed, with no map between them asserted.
The split quadric supplies actual nondivisor middle classes, but remains a
Tate/cellular variety. A nonconstant Kummer K3 family supplies an explicit
closed higher cycle. Its general-parameter regulator theorem is source-scoped;
the exact service does not certify its value at a numeric parameter.

## 1. Explicit quadric geometry and an actual rational-equivalence family

Over Q, embedded in C for Hodge realization, let

    Q={x0*x3+x1*x4+x2*x5=0} subset P5.

The polar matrix is `B=[[0,I3],[I3,0]]`; it has rank six, so Q is a smooth
projective fourfold. Put u=(x0,x1,x2), v=(x3,x4,x5), and choose the actual
planes

    A={v=0}, B_plane={u=0}.

They are disjoint P2s contained in Q. Write a,b for their integral Chow
classes and h for the hyperplane class. The repeated letter B for a polar
matrix is avoided below by calling the second plane B_plane.

The codimension-two linear section `x1=x2=0` has equation `x0*x3=0` in
its P3. It is reduced with two plane components, each multiplicity one:
B_plane and `C=span(e0,e4,e5)`. Thus `h^2=b+[C]` in integral Chow.

There is a literal family joining A to C:

    P_[s:t]=span(e0, s*e1+t*e5, s*e2-t*e4), [s:t] in P1.       (1)

Its quadratic form vanishes identically: the mixed terms cancel. It has
rank three for every projective parameter; the minors on rows(0,1,2) and
(0,4,5) are s squared and t squared. Although the first column is written
without a homogeneous scale, its line is fixed, while the other two columns
scale together; the resulting Grassmannian map is well defined. The pullback
of the tautological projective bundle gives a flat family of planes in Q.
At [1:0] it is A and at [0:1] it is C. Fibres of this family over rationally
equivalent points of P1 are rationally equivalent as cycles. Hence

    h^2=a+b in CH^2(Q).                                       (2)

This is an actual Chow construction, not a cycle inferred from a Betti vector.

## 2. Intersection normalization and the full divisor quotient

For either plane the normal sequence in P5 and the quadric is

    0 -> N_(P2/Q) -> O_P2(1)^3 -> O_P2(2) ->0.

The last map is surjective: along A it is the three homogeneous u coordinates,
which never vanish simultaneously, and similarly for B_plane. Therefore

    c(N)=(1+H)^3/(1+2H)=1+H+H^2 through degree two.

The self-intersection formula and `degree H^2=1` give

    a^2=b^2=[point], a*b=0.                                  (3)

Disjointness proves the mixed equality. For an alternate self-intersection
check, a generic skew 3-by-3 graph plane meets A in the projectivization of
its one-dimensional kernel, transversely in Q; it moves in A's ruling.
All intersection degrees therefore have an actual geometric normalization.

Here is a receiver-local cellular computation of the needed ranks. The
complement of B_plane has projection `[u:v] -> [u]` to P2. Its fibre is the
two-dimensional space of v with u dot v=0, with the scaling of u retained.
More precisely it is the vector bundle
`Hom(O(-1),ann(O(-1)))=Omega_P2^1(2)`. Over the three standard affine cells
of P2, the equation solves for one v coordinate, so the bundle restricts to
a trivial affine-two bundle. Together with the three cells of the closed
B_plane this gives an affine paving of dimensions

    0,1,2,2,3,4.                                             (4)

For completeness, localization and homotopy invariance generate Chow groups
by one class in each listed dimension. The middle open generator is the
fibre over `[1:0:0]`, whose projective closure is C and hence has class a;
the closed middle generator is b. The other generators can be chosen as
`1,h,l,p`, where l and p are a line and a point in B_plane. Their complementary
intersection pairing is unimodular: `1*p=h*l=a*a=b*b=1`, with zero cross
middle pairing. This proves independence as well as generation, so there is
no hidden extension or torsion in this computation. The same affine paving,
or its Borel--Moore homology induction, identifies these cycle classes with
integral even cohomology; odd cohomology vanishes. In particular

    H^2(Q,Q)=Q*h,
    H^4(Q,Q)=H^(2,2)(Q,Q)=Q*a direct-sum Q*b.                  (5)

Every divisor class therefore has cohomology proportional to h. The **full**
divisor-product span in H4 is Q*(a+b), not a restricted list of coordinate
divisors. Define

    eta=a-b, eta*h^2=0, integral eta^2=2.                     (6)

Thus eta is a nonzero primitive algebraic Hodge class outside divisor products.
For a supplied rational cycle z=c*a+d*b, its orthogonal primitive projection is

    pi_prim(z)=((c-d)/2)*(a-b),
    pi_prim=(1/2)[[1,-1],[-1,1]].                             (7)

It is nonzero exactly when c differs from d. The factor 1/2 is necessary:
`Z*(a+b)+Z*(a-b)` has index two in `Z*a+Z*b`. No integral direct-sum
decomposition or integral projector is claimed. The plane a itself is an
effective nondivisor class; eta is an actual signed difference, not asserted
effective. This is genuinely new geometry relative to E_i^4, whose full
nondivisor quotient was zero. Q is neither a Weil abelian fourfold nor the
native octic, and there is no octic correspondence in this packet.

The general split-quadric ring in Hornbostel--Xie--Zibrowius,
1811.12685v2, Theorem6.3, provides a primary-source normalization check.
Equations(1)--(7) above were reconstructed directly.
[Primary source](https://arxiv.org/html/1811.12685v2#S6)

## 3. Exact higher-cycle obstruction on this new nondivisor receiver

Nondivisor is not the same as non-Tate. We retain a complete argument rather
than infer higher indecomposability from a rank count.

The product affine paving of Q times Q gives external-product generators
for its Chow groups by the same localization argument. The unimodular pairing
just exhibited makes these generators independent. Thus the diagonal class is
the following equality in `CH^4(Q times Q)`, not merely in cohomology:

    Delta_Q=1 times p+h times l+a times a+b times b
                          +l times h+p times 1.              (8)

Indeed both sides have the same pairing with every complementary external
generator, which is a complete integral test here.

These explicit correspondences act by pullback, intersection and proper
pushforward on higher Chow groups. Apply (8) to any Xi in `CH^3(Q,1)_Q`.
For a basis class e of codimension c with dual e-dual of codimension4-c,
the coefficient extracted by intersecting e-dual and pushing to Spec C lies
in `CH^(3-c)(C,1)_Q`; reinsertion is multiplication by e. Over a field the
only nonzero group in this list is `CH^1(C,1)=C^*`: for codimension>1,
the degree-one cycle group vanishes by dimension, and the normalized
codimension-zero complex has no positive homology. Consequently

    CH^3(Q,1)_Q=(a . C^*)_Q direct-sum (b . C^*)_Q.           (9)

This is an explicit correspondence splitting, not an unjustified splitting
of localization extensions. Both terms are products of ordinary codimension-
two cycles and units; the indecomposable quotient in this degree is zero.
The conclusion concerns Q itself, not every nondivisor receiver or arbitrary
nonconstant families with Q as one fibre. It explains why the newly constructed
eta does not alone supply the missing genuinely higher detector.

## 4. A different nonconstant receiver: explicit resolved Kummer functions

The historical reopening now changes both variety and grading. For
`a in C minus {0,1}`, let `E_a: w^2=x(x-1)(x-a)` and let X_a be the smooth
projective Kummer resolution of `(E_a times E_a)/{+/-1}`. The double-sextic
model and an actual birational change of variables are

    w^2=F(x1)F(x2), x=x1, t=x1*x2, y=w*x1,
    y^2=t*(x-1)*(x-t)*(x-a)*(a*x-t).                         (10)

These are distinct from the old constant native family. The rational map t
extends on the elliptic-surface resolution; `(x,y)=(1,0)` is a section.
We work over `S'=A1 minus {0,1,-1}`. The fibre t=1 is nodal in (10), and
its resolution is an I2 fibre with strict component D_a and exceptional E_a^exc.

The normalization of the strict component is explicitly P1 with coordinate u:

    x=(a*u^2-1)/(u^2-a),
    z=u*(a^2-1)/(u^2-a), y=(x-1)*z, t=1.                   (11)

Substitution gives `z^2=(x-a)*(a*x-1)` identically, and the inverse on its
generic chart is `u=z/(x-a)`. These maps extend to the smooth projective
normalization. The two points above the node x=1 are u=i and u=-i; their
denominators are `-1-a`, nonzero on S'.

To specify the exceptional component and the attachment rather than hide a
resolution choice, put `xi=x-1`, `tau=t-1`, and `b0=i*(a-1)`. The local
quadratic tangent cone of the surface equation is

    y^2=b0^2*xi*(xi-tau).

It is nondegenerate since b0 is nonzero. Blowing up this ordinary double point
resolves it and gives the smooth exceptional conic

    Y^2=b0^2*Xi*(Xi-T),
    [Xi:Y:T]=[1:b0*v:1-v^2].                              (12)

The projective parametrization is
`[v0:v1] -> [v0^2:b0*v0*v1:v0^2-v1^2]`, so it includes infinity.
The strict transform of t=1 meets it at T=0. By (11), its two branches obey
`v=z/b0=i*u`. Therefore the actual attachment points are

    P_plus:  u=i on D_a,  v=-1 on E_a^exc;
    P_minus: u=-i on D_a, v=1 on E_a^exc.                  (13)

Now choose the two genuine rational functions

    f=(u-i)/(u+i) on D_a,
    g=(v-1)/(v+1) on E_a^exc.                              (14)

Their divisors on the smooth rational components are exactly

    div f=P_plus-P_minus,
    div g=P_minus-P_plus.                                 (15)

No further zero or pole occurs at infinity, where both functions approach1.
For every integer m the function-cycle sum

    Xi_(a,m)=m*(D_a,f)+m*(E_a^exc,g) in CH^2(X_a,1)_Q       (16)

therefore has zero total divisor on the **smooth projective** surface. This
is a closed Bloch function-cycle, not an open precycle needing an unspecified
opposite-divisor carrier. The support, functions, exceptional curve and gluing
points are all supplied. Unequal coefficients leave boundary
`(m-n)(P_plus-P_minus)` and reject. Omitting the exceptional component also
fails closure. The construction is over Q(i,a); rational cycle coefficients
do not mean all functions descend to Q.

## 5. What the source proves, and what the exact receiver does not prove

Asakura, *A simple construction of indecomposable higher Chow cycles in
elliptic surfaces*, 1402.0074v2, gives the relevant theorem and this precise
Kummer family. The pinned primary TeX was read in its main theorem, full
three-step proof, and self-product example. The source's hypotheses include
a smooth projective family of elliptic surfaces with section, a split
multiplicative I_n fibre specializing to I_m with m>n, and the comparison
`NF_Q=NS_Q` for indecomposability modulo all divisor products. In this family
the t=1 fibre changes from I2 to I4 at a=-1. Away from that specialization,
NF has rank19; for non-CM E_a it is all NS over Q. These are source-scoped
geometric/regulator inputs, not consequences of the finite substitution test.

Our explicit function-cycle has loop valuation m in the orientation(13)--(15).
Here is the precise comparison with the source's cycle rather than a claim
that any nonconstant function is automatically indecomposable. On the I2
polygon, the normalization sequence of the source gives a one-dimensional
rational quotient of `CH^1(D_a union E_a^exc,1)` by the image from the two
normalized P1s. Formula(15) winds once around that polygon, so m=1 represents
its generator. Normalized-component higher CH1 groups are their constant
units. Thus, after scaling the source's nonzero-loop cycle to valuation1,
its difference from (16) is a sum of divisor-times-constant cycles. The
source's vertical correction also changes only those decomposable terms.
Consequently its regulator-indecomposable **quotient class** transfers to
our supplied family for nonzero m under the source's general-parameter and
NF=NS hypotheses. This is source-scoped family authority, not a new proof of
the analytic normal-function theorem.
[Primary source](https://arxiv.org/abs/1402.0074v2)

No numeric rational parameter is certified to be in the regulator's nonzero
generality locus. The companion uses a=3 for exact equations and reports
`j(E_3)=21952/9`; its nonintegrality excludes CM because a rational CM
j-invariant is an algebraic integer. This separate check does **not** prove
regulator nonvanishing at a=3. At a=2, j=1728 is a useful hostile CM example:
the same explicit higher cycle still closes, but NF=NS and the general-source
indecomposability inference may not be asserted there. The service returns
`regulator_nonzero_at_supplied_parameter_certified=false` in all cases.

This reopens the historical missing compact opposite-divisor carrier of
Theory124 and the same-family higher-cycle residual surfaced by the frozen
search, but in a new K3 receiver. It does not discharge those original
receiver-specific obligations, prove an octic correspondence, or detect an
arbitrary old ordinary Deligne-zero class. The old residual actually zero in
Chow remains zero. Nonzero regulator, indecomposability, and correspondence
to a requested target are three different assertions.

## 6. Executable API and authority boundaries

`apoly/theory322_hodge.py` has `fixture()` (quadric), `fixture('higher')`
(resolved K3), and strict `receive_packet(packet)` dispatch. Quadric input
includes literal polar matrix, marked planes, projective family parameter,
rational cycle coefficients and class normalization. It checks universal
isotropy coefficients, rank minors, disjointness and the rational primitive
projector. The higher mode verifies the cleared-denominator normalization
identity, actual node attachment and canceling divisors. It rejects singular
parameters, wrong functions or resolution, missing component, changed grading,
and extra generic-regulator claims. No string input can authorize an analytic
nonvanishing certificate.

The geometric Chow proofs, diagonal decomposition and cycle closure are
receiver-local written mathematics plus exact finite checks. Source-based
regulator indecomposability stays source-scoped. No Lean kernel is claimed for
these geometric or analytic statements. Corpus provenance, role reuse,
screening limits, old obligations and falsifiers are frozen separately in
`theory322-corpus.md/json`; no mirror file was changed.
