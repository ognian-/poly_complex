# Theory302 Hodge — native moving representatives of joined octic cycles

Receiver-local advisory theorem for main-agent adjudication. Baseline
`94f9a7e84d457e9683410ca150048c79d39b0bdc`; automatic_promotions=0.

**Outcome.** Let Z be any actual Theory301 join of point, surface-curve and
six-coordinate complete-intersection seeds in the fixed smooth Fermat octic
X in P^(N−1). Let k be the number of quartic generators in its literal CI
ideal. The full fixed-X Hilbert tangent space has dimension k(k−1)/2. Its
directions integrate to an explicit **global affine open chart**

    A^(k(k−1)/2) -> Hilb(X),       f_quartic -> f_quartic + A*g_quartic,

where A ranges over skew-symmetric scalar k-by-k matrices. Every parameter
gives a saturated ambient complete intersection contained in the same X.
All these cycles are rationally equivalent in CH_(N/2−1)(X). The construction
therefore supplies native moving representatives, not new cohomology classes.

This is genuinely beyond the Theory295 single fourfold: that case has k=1,
hence no fixed-X deformation. Its already constructed non-Fermat base family
and complete Hilbert-incidence germ are not rediscovered here. Two new
surface blocks have k=2 and a native one-parameter coupling; three exceptional
blocks have k=3 and three independent coupling parameters. We prove the full
normal space, not just existence of a selected family.

No smoothness or integrality of every deformed cycle is asserted. No ambient
non-Fermat deformation, full Hilbert-component compactification, integral
Hodge theorem, or general Hodge conjecture follows. The geometric proof is
written mathematics with exact corroboration, not a Lean-verified theorem.

## 1. The regular-sequence input is native

Work over C, and put c=N/2. Theory301 supplies the actual homogeneous prime
saturated CI ideal

    I=(f1,...,fc) in S=C[x0,...,x_(2c−1)],
    degrees d_i in {1,2,4},       F=sum_i f_i*g_i=sum_j x_j^8,
    degree g_i=8−d_i.

All seed equations, containment identities, primality and saturation were
proved there; we use their actual disjoint-coordinate joins, not a formal
polynomial representing a presumed algebraic cycle. Z can be singular.

The 2c homogeneous forms (f1,...,fc,g1,...,gc) have no common projective zero:
at such a point F=0 and every derivative

    dF=sum_i (g_i df_i + f_i dg_i)

would vanish, contradicting smoothness of X. Their common affine zero is only
the origin. They are a homogeneous system of parameters in the polynomial
ring S, hence a regular sequence in any ordering. In particular R=S/I is
Cohen--Macaulay and the images of g1,...,gc form an R-regular sequence.
This implication also applies to all later skew fibers; it is not inferred
from a finite Jacobian-rank sample.

For c>=2, the saturated ambient CI has projective dimension c−1>=1. The
standard graded/projective section comparison gives

    H^0(Z,O_Z(d_i)) = R_(d_i),
    H^0(Z,O_Z(8))   = R_8.

For completeness, depth R=c>=2 kills H^0 and H^1 of its irrelevant local
cohomology, proving this comparison directly. No smoothness of Z is needed.
At c=1 our only seed is one reduced point cut by a linear form in P1. Its
sections agree with R in the nonnegative degrees used here; its g is nonzero
at that point, so its fixed-X tangent is zero. This zero-dimensional endpoint
is handled separately, not by a nonexistent depth-two argument.

The Hilbert tangent of an embedded scheme is Hom(I_(Z/X),O_Z). The exact
conormal sequence for Z⊂X⊂P identifies it with the kernel of the ambient
normal map

    phi: direct_sum_i R_(d_i) -> R_8,
    (h_i) -> sum_i g_i*h_i.                                    (1)

Equivalently one can differentiate every defining equation and the exact
containment identity, quotienting changes of generators. Because the g_i
have no common zero on Z, the associated normal-sheaf map to O_Z(8) is
surjective; Z⊂X is itself a regular immersion locally. Left exactness of
global sections is all that the kernel identification requires. We do not
assume global-section surjectivity or identify (1) with a Hodge-locus tangent.

## 2. The whole tangent kernel is quartic-pair Koszul incidence

The Koszul resolution of the regular sequence g in R computes the kernel of
(1). Its degree-eight first term is direct_sum_i R_(d_i). Its second term is

    direct_sum_(i<j) R_(d_i+d_j−8).

All d_i<=4. The only nonzero second-term summands occur at d_i=d_j=4,
where the coefficient lies in R_0=C. The third term has degrees

    d_i+d_j+d_l−16 <= −4,

so it is zero in degree eight. Exactness therefore proves, not merely bounds,

    ker(phi) = direct_sum_(i<j, d_i=d_j=4)
               C * (g_j e_i − g_i e_j),
    dim H^0(N_(Z/X)) = binom(k,2).                              (2)

In particular the pair directions are independent and exhaustive. This
calculation exposes the additional freedom created by joining individually
rigid blocks. The new tangent is not a sum of their isolated tangents: it
comes from **cross-block quartic factor/cofactor interactions**.

An independent numerical identity follows from the two CI Hilbert series:

    H_R(t) = product_i (1−t^(d_i))/(1−t)^(2c),
    H_(R/(g))(t) = product_i (1−t^(d_i))(1−t^(8−d_i))/(1−t)^(2c).

The normal-map rank is dim R_8 − dim(R/(g))_8; subtracting it from
sum_i dim R_(d_i) gives exactly binom(k,2). The companion checks this identity
for every ordered multidegree in {1,2,4} of length one through six. This is
an independent finite reconstruction of (2), not its unbounded proof.

## 3. Global native integration, not only first-order tangency

Index quartic addresses in their original order. For every skew matrix A
with scalar complex entries, replace precisely those generators by

    f'_i = f_i + sum_(j quartic) A_ij*g_j,

and leave all other f_i and every g_i unchanged. Degree is preserved. Since
g_i commute and A is skew,

    sum_i f'_i*g_i = F + g_quartic^T A g_quartic = F.           (3)

Moreover (f',g)=(f,g): recover f by subtracting A*g. Thus the full parameter
ideal has height 2c at **every** A. Its displayed 2c generators form a
regular sequence, and its initial c generators f' form a regular sequence.
Every fiber Z_A is an actual ambient CI of the same multidegree. For c>=2,
its quotient has depth c>=2 and its ideal is saturated. The c=1 endpoint is
unchanged. No generic-parameter or smallness assumption is needed.

Here is a direct flatness justification for the family over the affine
space of skew entries. The homogeneous Koszul complex of f' has finite free
parameter-ring modules in each fixed x-degree. At every geometric parameter
the fiber complex is exact, with the same CI Hilbert function. Starting at
the top of this finite complex shows that each differential has constant
rank; hence its images and kernels are vector subbundles, and the degree-r
quotient is locally free. This holds in every degree. The graded quotient
and its projectivization are therefore flat over the whole parameter space.
This supplies the actual Hilbert morphism, rather than a formal solution of
the linearized equation. Flat CIs may still be singular, reducible or
nonreduced; none of those possibilities is suppressed by the constructor.

## 4. This family is an affine open chart in the full Hilbert scheme

The same regular-sequence argument applies at each A. Consequently its full
Hilbert tangent has dimension binom(k,2), and differentiating the family
gives precisely the basis (2). Its tangent map is an isomorphism everywhere.

We also need actual injectivity, not just injective tangent vectors. Suppose
Z_A=Z_B over an algebraically closed extension of C. Their saturated ideals
agree. Taking differences of the quartic generators gives

    sum_j (A_ij−B_ij)*g_j = 0 in S/(f_A).

There is no nonzero constant relation among these quartic g_j. Indeed this
would be a degree-four Koszul relation, whereas the second Koszul term has
degree at least eight and contributes nothing in degree four. Therefore
A=B. The argument works over every algebraically closed field extension;
it gives geometric-point injectivity, not just a test on complex samples.

The finite-type parameter morphism is quasi-finite, so its image through each
point has dimension binom(k,2). The Hilbert local ring has at least that
dimension and embedding dimension exactly binom(k,2), by (2). It is a
regular local ring. Over C the target is thus smooth near each image point,
and the tangent isomorphism makes the parameter morphism étale. An étale
universally injective morphism is an open immersion. This proves the claimed
global affine chart in the ordinary Hilbert scheme, including all embedded
deformations near every chart point. It does not yet identify its projective
boundary or all other connected components.

## 5. Actual Chow equivalence and what the new freedom means

Connect A and B by the affine parameter line A+t(B−A). Pulling back the
flat projective family gives actual same-dimensional CI cycles inside
X×A1. Take its cycle closure in X×P1. On each dominating component the
rational function t/(t−1) has the flat fiber at zero as its zero divisor
and the flat fiber at one as its pole divisor, with the correct fundamental
multiplicities. It has no order at infinity. Push this rational equivalence
to X. It gives

    [Z_A] = [Z_B] in CH_(c−1)(X).                              (4)

This does not discard nonreduced fiber multiplicities. The standard proper
pushforward of rational equivalences justifies the step also for a component
whose projection to X has smaller dimension. Applying any fixed diagonal
graph operation or rational combination of them preserves (4). Thus the
Theory301 projected cycles can move by the same native family; this assertion
does not require or newly assert Chow idempotence of the earlier projector.

The gain for the framework is a constructive distinction: the Hodge and Chow
observers stay constant while the geometric representative moves in a fully
described native chart. Fold/observer equality alone did not supply these
representative changes. Quartic Koszul incidence now provides them, and
Work2's native-filler demand is met by literal flat families, not by freely
adjoining a formal homotopy. Object-per-dimension separates quartic generators,
pair syzygies, parameter directions and actual relative cycles.

## 6. A first new joined example

Join two copies of the Theory301 smooth (2,4) curve on disjoint coordinates
x0,...,x3 and x4,...,x7. Write each block's factor pair as (q_i,p_i) of
degrees (2,4), with cofactors (r_i,h_i) of degrees (6,4). Then

    I_t=(q_1, p_1+t*h_2, q_2, p_2−t*h_1),
    F=q_1*r_1+(p_1+t*h_2)*h_1+q_2*r_2+(p_2−t*h_1)*h_2.

This is a native one-dimensional Hilbert chart in the smooth Fermat octic
sixfold X_8. The central cycle is a singular join of two curves, not a smooth
cycle. At a first-block endpoint the two second-block gradient rows vanish;
the companion records this hostile rather than treating Hilbert smoothness
as smoothness of the represented subvariety. Three six-coordinate blocks
give an actual three-parameter chart in X_18. Point blocks may be appended
without adding a quartic direction; they do change ambient and cycle degree.

For the inherited (2,2,4) fourfold seed the exact normal figures remain
domain122, target404, Artinian quotient282, rank122, kernel0. This is a
necessary input check and precise historical boundary, not a trust replay
or a newly claimed result.

## 7. Hostiles, remaining debt, and a strong successor

- A symmetric off-diagonal replacement gives residual 2t*g_i*g_j, not zero.
  The constructor permits only exact scalar skew entries and preserves their
  addressed signs. Coordinate-dependent, floating, noncommutative, Boolean,
  nonfinite and incorrectly sized entries are rejected. Symbolic entries
  are polynomial in free scalar parameters with finite complex coefficients;
  a meromorphic entry such as 1/t is rejected, rather than asserting an
  all-parameter family at its pole.
- Smoothness of X is essential. For F=x0^8 and f=g=x0^4, g=0 modulo f and
  the normal kernel is nonzero despite k=1. The full regular-sequence gate
  cannot be replaced by merely having F=sum f_i*g_i.
- Degrees above four admit positive-degree syzygy coefficients; formula (2)
  is not silently exported to every octic CI. Unknown degrees are rejected.
- A smooth Hilbert chart does not assert smooth cycle fibers. An actual flat
  fixed-X family does not assert persistence over an arbitrary deformation
  of X or reach a Theory295 excluded mixed ambient branch.
- The new chart moves representatives of the same Chow class. It does not
  generate additional Hodge classes or solve the general benchmark.

The clearest new frontier is the compactification suggested by the split
quadratic form sum f_quartic*g_quartic. The skew chart is the usual affine
chart of a maximal-isotropic Grassmannian OG(k,2k). Holding lower-degree
generators fixed, one may try to replace the quartic span by any maximal
isotropic subspace, prove an actual proper universal CI family, and determine
whether each connected spinor component is an entire Hilbert component.
The equality of parameter ideals, geometric injectivity, transition functions,
flatness at the boundary and properness must be proved there; the current
receipt deliberately does not claim that compactification. For k=2 it predicts
a P1 completion of the present affine line, a useful exact next pilot.

Companion: `apoly/theory302_hodge.py`; nine tests in
`tests/test_theory302_hodge.py`; exact equations/profiles in
`theory302-hodge.json`. Computational checks do not independently prove the
Hilbert/Chow arguments above; those require the explicit receiver-local proof
and skeptical mathematical review.
