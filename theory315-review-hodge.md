# Theory315 — independent supplied-map / finite-locus review

Reviewer: the fresh paired discrete-Lie/condensed sentinel, reassigned after
its blind freeze and its separate Hom/transfer work. Baseline
`6ad629b9e1cdc4e23a3ef273299922ff79f950f2`. Reviewed
`theory315-hodge.md`, `theory315-finite.md`,
`apoly/theory315_hodge.py`, and the new map tests. Necessary inherited
normalizations were read in Theory313/314 Hodge proofs; historical suites
were not rerun. This is advisory mathematical review, not atlas authority.
`automatic_promotions = 0`.

Active reviewed evidence is `theory315-hodge-v2.json`, SHA256
`008b282b430771963fefc4bafdcb3db1ff7a31e1772224f48a1f520682d75dde`;
the uncorrected v1 receipt is retained historical evidence, not the active
native-output contract. The unchanged finite receipt is
`theory315-finite.json`, SHA256
`5bf6f3d0e797d59bb76dfdad0208b2ea7f04b7fd30571be8e12f474ec3927397`.
Reviewed code SHA256:
`1e8eadba227711d2950b8a61018b82267f4cd21820735ac25584b20a4d403af4`.

## Verdict

The supplied-map sufficiency, bounded degree-three completeness, local
boundary length6, and degree-dependent native pairing are supported by the
displayed mathematics. No unresolved mathematical blocker was found in that
scope. One operational evidence-loss issue was found and repaired by the
owner during review: the original native output omitted the selected curve
channels. The final output retains channels, beta, a deep copy of the whole
input, and its digest, and identifies C_ij using those channel labels.
Do not widen this verdict to arbitrary map degrees, unlabelled descent,
absolute periods, integral cycle saturation or global Hodge claims.

## 1. Why the literal map certificate is sufficient

A checked packet supplies reduced rational functions z=V(x), Y=yW(x)
with W²f=V³+aV²+bV+c and V'=lambda W, lambda!=0, on the smooth
source J_u. The target's depressed cubic has constant0 and nonzero linear
coefficient p. It is therefore a genuine smooth genus-one curve, not merely
a claimed equal-j target. Nonconstant V defines a rational map, and properness
of the target plus normality of the smooth source extends it uniquely.

The two x-coordinate projections each have degree2. Their commuting square
gives 2 deg(map)=2 deg(V), so the checked reduced rational-function degree
is exactly the curve-map degree. The enforced numerator/denominator degree
difference1 sends source infinity to target infinity. The finite denominator
support, checked kernel equation and nonzero differential then agree with
the claimed origin-preserving isogeny and its unramified characteristic-zero
degree. No bare field-coordinate matrix is promoted to an algebraic map.

Independently reconstructed the depressed constant identity

    2*8^3-9*8*b'+27*c'=-2C(r,u).

The target adapter has dq/R=dx0/(h y0) and hence
b*(dq/R)=(lambda l/h)dx/y. This checks the coefficient and sign in the
general, not only normalized-lambda1, packet.

An additional exact positive stress test, not merely a replay of the owner's
named cases, rescales a quartic-field degree-three certificate by

    V_new=4V, W_new=8W,
    (a_new,b_new,c_new)=(4a,16b,64c), lambda_new=1/2.

The checker accepts this changed map, preserves its degree and source
parameter square, and returns target_scale_square multiplied by16. Its
certificate digest changes. This independently exercises the supplied-map
boundary beyond the named root formulas and the negative-y test.

## 2. Completeness and boundary multiplicity independently reconstructed

On a smooth complex elliptic curve every degree-three map becomes an
origin-preserving isogeny after a target translation. Its kernel is cyclic
of order3, so its two nonzero points have one x-coordinate r. The displayed
doubling equation therefore captures every kernel in the stated source
family. The quotient formula and depressed-constant condition C=0 capture
exactly the j1728 target condition, up to the declared target isomorphism.

Since C is affine-linear in u with coefficient216(21r+20), and its remaining
constant is nonzero at r=-20/21, solving for u discards no affine solution.
Substitution gives the degree-six squarefree F. Thus the affine scheme is
the graph of u(r) over Q[r]/F, not merely a set of roots found by search.
The exceptional gcd checks certify smoothness and preserve all six points.
The squarefree u eliminant shows six distinct normalized sources. Projection
to s² merges the two u labels over196; this is not nonreduced affine geometry
and cannot increase the rank of a cycle span on one fibre.

There is an independent local proof of the length6 boundary that does not
rely on the production Gröbner basis. Near [0:1:0], put W=R²a. The leading
weighted terms are

    ph=R^4(3+48a-64a²)+higher weighted terms,
    ch=R^3(945+4536a)+higher weighted terms.

The first polynomial has distinct roots a_±=(3±2sqrt(3))/8. Formal implicit
function theory after this substitution gives the two local branches
W=R²(a_±+O(R)); each is smooth with parameter R. They account for the local
degree-two Weierstrass polynomial in W. The coefficient of R³ in ch on
either branch is nonzero: its unique zero would be a=-5/24, but

    3+48(-5/24)-64(-5/24)²=-88/9 != 0.

Hence each branch has intersection multiplicity3 with ch, for total6.
This leading-coefficient identity was also checked exactly in Sage.
Together with the six reduced affine points, it independently verifies
the stated Bezout total12. The owner's localized-resultant argument for
adjoining W^6 is valid because the remaining resultant factor is a unit at
the origin; the quotient is not an unjustified truncation of local data.

## 3. Both-channel geometry and the native normalization

For an actual accepted map of degree d, the curve projection formula gives
b_*b^*=d id on H1. Applying the **same** map after both inherited degree16
channels yields trace matrix16d times the channel identity; cross traces
remain zero. Therefore the multiplicity deck action is conjugated by the
same invertible H1 comparison in both channels and is unchanged. Neither
channel alone is declared deck-stable.

Each selected K eigenline contributes half of that trace. Thus for the
crosswise cycle with Theta_N²=4096,

    Z²=(8d_s)(8d_t)*4096,
    C²=Z²/64=4096d_s d_t.

The last denominator is the inherited resolved native degree64, not48,
3,8 or256. The g translate remains orthogonal and has the same square;
the cohomological channel relations imply all eight translates have rank2.
Consequently the mixed normalization scales12288 and24576 are consistent.
The rational equal-scalar orthonormal rescaling warning is correct: it
requires d_s d_t to be a rational square. No stronger quadratic-form
classification is needed or claimed.

## 4. Repaired issue and retained authority limits

Initial code validated left_channel/right_channel but returned only a generic
cycle expression and map digests. This erased which actual C_ij had been
constructed, although C_-+=g*C_++ is not generally C_++. The owner repaired
the output to preserve the exact input, beta, channels and input digest and
to index the cycle expression. I inspected that patch and checked that two
packets differing only in left_channel now produce distinct receipts.
No reviewer edit to the owner's mathematical code was made.

All accepted raw field data are rational coordinates in a checked number
field. Complex embeddings and further normalizing roots remain symbolic
labelled finite-cover choices. Q means rational coefficients on cycles over
C, not definition of every generator over Q. Both normalized and original
family parameters are tied by s²=4u²/(u²-1), with exclusions recorded.
The checker does not claim to validate arbitrary numeric complex inputs.

The broad Hodge and filtered-period obligations, uniform10635/4072 accounting,
individual-generator descent, Chow-level channel equalities and effectivity
remain unchanged. Main-agent receiver-local adjudication remains necessary.
