# Theory269 — endpoint completion and the actual exceptional-support quotient

Work over C (or characteristic zero containing the required roots). Keep the
actual signed split-octic family of Theory267 and its fixed base
R^8=1-t²/4. Restrict to a neighborhood of R=0,t=2 with t(t+2) invertible.
The construction is projective over this base neighborhood, preserves the
punctured family and uses no further base ramification. The statements about
Chow groups below are integral; no nonzero joined boundary is assumed.

## 1. Endpoint coordinates and a first projective modification

At a first-block endpoint use x1=1. Put
A=x0^4+t/2, b=x3, c=x4, z=x2, w=x5. Since x0^4=-1 at the endpoint,
4x0³ is a unit; A is an etale coordinate. Exactly, the local family is

  A²+b⁸+c⁸-t b⁴c⁴-z⁸-w⁸+R⁸=0.                         (1)

Use the normalized weighted blowup of weights (4,1,1,1,1,1) on
(A,b,c,z,w,R), or equivalently the normalized blowup of the coherent ideal
(A)+(b,c,z,w,R)^4. This description provides projectivity, not just a fan
analogy. At the other four endpoints interchange the block roles and use
the etale coordinate B=x3^4-t/2 on x4=1; the sign of the mixed term changes,
with no change to the argument. These eight centers are disjoint.
In that second block the completion of the square is beta⁴+t/2, whose
central roots satisfy beta⁴=-1; its derivative is again a unit.

The ideals extend by the unit ideal off their finite closed supports. Thus
the local ideals glue as coherent ideals on the actual family; the product
of the two disjoint-support ideal systems performs the eight modifications.
Take the strict transform, with its normal weighted charts. Normalization
is finite here. None of these operations changes the complement of the
eight central points.

### c-chart and the retained original parameter

Set c=s, b=s beta, z=s zeta, w=s omega, R=s rho, A=s^4 a.
The strict equation is

  a²+beta⁸+1-t beta⁴-zeta⁸-omega⁸+rho⁸=0.

Using t²/4=1-s⁸rho⁸, it becomes

  a²+(beta⁴-t/2)²-zeta⁸-omega⁸+rho⁸(1+s⁸)=0.             (2)

At each beta⁴=1, the coordinate beta⁴-t/2 is etale. Let
U=a+i(beta⁴-t/2), V=a-i(beta⁴-t/2). Then

  UV-zeta⁸-omega⁸+rho⁸(1+s⁸)=0,       R_original=s rho.   (3)

This is Theory268's receiver with parameter s, but its base coordinate rho
is NOT the original base R. The divisor s=0 is also central and cannot be
forgotten. The remaining singular line has U=V=zeta=omega=rho=0 and
parameter s. Its four distinct beta directions are the four incoming lines
at this endpoint. The b-chart has the same description; near these directions
both b and c directions are nonzero. The other block has beta⁴=-1 instead.

### Other first-blowup charts

On a z-chart the central equation is

  a²+(beta⁴-gamma⁴)²-1-omega⁸+rho⁸=0,
  R_original=s rho.

Vanishing of the relevant gradients for either central component or their
intersection forces a=omega=0, beta⁴=gamma⁴ and (where relevant) rho=0,
contradicting the constant -1. The w-chart is identical. On the R-chart
the corresponding constant is +1 and R_original=s; the same argument
proves smoothness of the total space and central divisor near the central
fibre.

On the A-chart take the cover A=q⁴ and b=q beta,c=q gamma,z=q zeta,
w=q omega,R=q rho. Its central equation is

  1+(beta⁴-gamma⁴)²-zeta⁸-omega⁸+rho⁸=0.

The group mu4 acts with weights (1,-1,-1,-1,-1,-1) on
(q,beta,gamma,zeta,omega,rho), fixing t. Every nonidentity element fixes
only the origin, which is excluded by the constant 1. The quotient is
therefore etale on this hypersurface. Its two central components q=0 and
rho=0 are separately invariant and transverse on the cover, hence descend
as reduced SNC components. There is no hidden quotient-origin singularity
to repair on this first A-chart.

Thus the first modification leaves singularities only along the strict
transforms of the sixteen original lines. They are now pairwise disjoint:
their only former intersections were the eight endpoints, and the four
tangent directions at every endpoint are distinct. Each strict line is a
complete P1 with two marked intersections with the first exceptional divisor.

## 2. The second modification keeps BOTH central factors

Apply the Theory268 weighted center (4,4,1,1,1) to (U,V,zeta,omega,rho),
leaving s fixed. Its ideal is (U,V)+(zeta,omega,rho)^4. The original
parameter remains s rho. For example the zeta-chart has equation

  uv-1-alpha⁸+beta⁸(1+s⁸)=0,  rho=e beta,
  R_original=s e beta.                                  (4)

At s=0 the fixed coefficient is 1. Every stratum obtained by setting any
subset of s,e,beta to zero is smooth: with beta=0 the constant -1 excludes
a critical point; without beta=0 its derivative gives the same conclusion.
The rho-chart has equation uv-alpha⁸-beta⁸+1+s⁸=0 and R_original=s e;
its s=0 stratum is smooth for the same constant-term reason.

At s!=0 only rho contributes the additional local central factor, and
Theory268 already treats 1+s⁸, including its simple zeros. Thus its 128
distinguished points remain covered; no generic-unit shortcut is used there.

The second U,V charts are the Theory268 mu4 quotients on (q,a,b,c), with
rho=q c. Their regular projective fan repair has three new rays and ten
unimodular maximal cones. Since s is an unchanged parameter, the old
character becomes R_original=s q c. All new ray multiplicities are one;
the extra factor s is transverse. The central divisor remains reduced SNC,
not merely SNC for the substituted coordinate rho.

## 3. Why the constructions glue projectively

Use the globally ordered quartic forms

  A=x0⁴+(t/2)x1⁴, B=x3⁴-(t/2)x4⁴,
  U=A+iB, V=A-iB.

On projective affine overlaps U,V scale by the fourth power of a unit;
z,w scale by a unit and R stays a unit multiple of itself. On a first
endpoint slope overlap, U,V are divided by the fourth power of that slope,
and z,w,R by its first power. These are diagonal unit changes, not an
uncontrolled mixing or a permutation of U,V. Their fourth weighted ideal
(U,V)+(z,w,R)^4 is unchanged as an ideal on overlaps. At endpoints these
symbols mean the transformed normal coordinates in (3).

Consequently the second coherent weighted ideal glues along the sixteen
disjoint strict lines. Its normalized blowup is a single projective
modification, not sixteen unrelated formal charts. The two quotient singular
sections on each resulting exceptional bundle are the ordered U and V
vertices. They are closed, disjoint sections over the complete strict lines;
they lie outside the weight-one charts.

Diagonal unit changes preserve the quotient monomial ideals and the ray
labels of Theory268's fan. Hence the same star subdivisions glue, including
on the etale charts. A fourth root of a transition unit for the U/V cover
may be chosen etale-locally; its ambiguity is mu4, under which the quotient
monomial ideals are invariant, so the modification descends. For projectivity use its integral convex height
h(v_k)=-k(4-k), zero on old rays. The corresponding Cartier divisor has
support on the exceptional rays over those closed sections. Its coefficients
and ray labels agree on overlaps. Extend by zero off the repair regions and
sum; the resulting line bundle is relatively ample on the quotient charts
and on the identity complement. Properness and relative ampleness then
give a global projective repair. This is an explicit compatible divisor,
not the invalid inference that arbitrary locally projective fans glue.
With the usual convention that a toric divisor's support function is the
negative of its ray coefficients, the relatively ample divisor here is
-3E1-4E2-3E3 on each repaired quotient, not its positive opposite: -h is
concave. This fixes the sign as well as the gluing of the height certificate.

The composite pi:X'->X is therefore projective and an isomorphism off the
original central singular locus. The total space X' is smooth near the entire
central fibre and has a reduced simple-normal-crossing central fibre Y'. Shrinking the base
neighborhood if necessary gives the stated semistable model. This supplies
the endpoint/globalization missing in Theory268. It is not a new general
semistable-reduction theorem, and it computes no regulator or cycle class.

## 4. An actual support quotient, not a numerical surrogate

Let Y be the original central octic and S its reduced sixteen-line singular
locus. Thus dim S=1. Put E=pi^-1(S)_red in Y'. The map is an isomorphism
Y'\E -> Y\S, while every surface contained in E maps to a set of dimension
at most one. Proper pushforward therefore kills its dimension-two cycle.
Chow localization on both sides now gives the exact sequence

  CH_2(E) -> CH_2(Y') --pi_*--> CH_2(Y) -> 0.             (5)

Indeed CH_2(S)=0, so restriction CH_2(Y)->CH_2(Y\S) is an isomorphism;
restriction from Y' has kernel the image of CH_2(E). Compatibility with
proper pushforward and the common open proves (5). No injectivity on the
left is claimed. This works integrally and is not a rank calculation.

For this actual receiver, a resolved surface class survives the contraction
exactly when its restriction to the common open is nonzero. A nonzero
resolved class supported on E dies. Equation (5) thus identifies the precise
quotient needed by the joined higher-Chow boundary problem; it does not
decide whether that particular boundary is zero or exceptional-supported.
The localization and dimension-dropping pushforward ingredients are the
standard ones in the [Stacks localization sequence for schemes](https://stacks.math.columbia.edu/tag/02RX)
and [proper pushforward](https://stacks.math.columbia.edu/tag/02R3);
their application to this constructed model is the argument just given.

Remaining obligations: construct the named joined cycle/divisor on X',
calculate its localization boundary including multiplicities, and prove its
class survives (5) if that is the desired target. A nonzero nearby branch
or a regular ambient model alone does not settle any of those steps, let
alone the general Hodge conjecture.

## Hostile tests and authority

Forgetting s in R=s rho miscounts central components and invalidates a
semistability assertion. Omitting the remaining beta⁴=1 directions misses
the strict lines. Treating an endpoint quartic as etale before selecting
the nonvanishing block is invalid. Omitting quotient-lattice data invalidates
the second repair. Noncompatible transition data cannot be repaired by
merely saying 'local projectivity'. Finally (5) explicitly rejects the
implication resolved nonzero => coarse nonzero.

Authority is the above geometric construction and localization argument,
supported by exact chart computations and independent source/proof review.
Computational chart identities are not formal proofs of all geometric steps.
