# Theory300 native packet — corrected boundary obstruction and free word families

Advisory receiver-local proof at campaign baseline
`92b9639a989c7bb8b37701ece169ad56fb0c5ca2`.
`automatic_promotions=0`. This advances successor §§5–6; it does not attempt
the literal Heisenberg comparison of §7. Native fields, one-sided laws,
integral cube signs and coefficient guards are inherited, not redefined.

## 1. An actual integral boundary correction

In the inherited open cube `(P1 minus {1})^n`, put

    C=(t,((t+1)/(t-1))²), C'=(t,((t+2)/(t-2))²),
    D=(t,(t+2)/(t+1)), K=C'-2D, eta=[-1].

Use `d=sum_i (-1)^(i-1)(partial_i^0-partial_i^infinity)`.
The complete face table of D is

    partial_1^0 D=[2], partial_1^infinity D=0,
    partial_2^0 D=[-2], partial_2^infinity D=[-1].

At t=infinity the second coordinate is the removed value 1. All other
displayed points have multiplicity one and avoid 0,1,infinity; thus all
double faces are empty and D is an admissible integral graph. Consequently

    dD=[2]-[-2]+[-1], dK=-2[-1]=dC.                 (1)

No denominator or rational coefficient is used. In particular K-C is
closed. Equation (1) does NOT supply an H with dH=K-C, or a comparison
homotopy. The Cartesian product C×K exists in the integral cubical complex
and has boundary `-2(eta×K+C×eta)`. Its raw staircase comparison fails.

In affine cube coordinate x=z/(z-1), the equation of D is

    L(x,y)=(x-1)y-(3x-2)=0.

On the actual staircase edge `(r,0,r,1)`, the equations of C×D restrict to

    -(2r-1)²=0, 1-2r=0.                              (2)

They share r=1/2, away from both edge endpoints. A codimension-two cycle
must miss a one-dimensional affine simplex face, so this is nonadmissible.
The exact companion checks all151 staircase face patterns: C×C' passes,
whereas (2) is the only failing pattern for C×D. Hence C×K fails; its two
distinct product components have coefficients 1 and -2 and cannot cancel.

## 2. Why moving only the second factor cannot pay this product port

Here is a restricted obstruction for ACTUAL integral chains, not merely
for the displayed graph formula. Let K be any admissible codimension-one
integral two-cube chain with nonzero coefficient of eta in dK. Then the
raw full affine staircase pullback of C×K is nonadmissible.

First collect equal irreducible components in K and discard zero
coefficients. The nonzero boundary coefficient forces some remaining
component Z to meet one of the four coordinate faces in eta with nonzero
intersection multiplicity. The corresponding staircase edge is one of

    (r,0,r,0), (r,0,r,1), (r,0,0,r), (r,0,1,r).

The zero face of C contains eta, so C×Z meets this edge at r=1/2. All four
are actual staircase edges: their endpoint sets are comparable vertices
of the Boolean four-cube and extend to a maximal staircase chain. The
intersection has dimension at least zero instead of the required empty
set. This proves the failure on a genuine face of a full simplex.

Cancellation does not rescue this actual chain. C is a geometrically
integral rational graph. Each C×Z is therefore integral, and different Z
give different product components by projection to the last two factors.
Their nonzero coefficients remain after collecting components. Each full
staircase simplex map is an affine isomorphism onto the affine four-cube,
so those components remain distinct after full-simplex pullback as well.
Admissibility is a support condition on these remaining components; an
imagined cancellation of undefined improper edge pullbacks cannot define
the missing map. Thus this is stronger than rejection of an uncollected
presentation.

In particular NO boundary-preserving replacement of the second factor
alone can make the raw C×K staircase input admissible when dK=dC. The
restriction matters: a different chain-level comparison, simultaneous
movement with coherent boundary data, or a proved pushforward/homotopy
adapter is not excluded. No universal no-go theorem for integral monoidal
comparisons, regulator descent or moving lemmas is asserted.

## 3. Independent shifts in the actual native receiver

Retain the ACTUAL fields F,L,T,H, algebra A, augmentation A/I=H and
one-sided Psi of Theory291. Put B=Psi(b), e=[theta,B], u=1-2theta,
u² in F*, p=bu=h-2s and g=s+bu. The inherited native hypotheses include
characteristic zero, b transcendental over L, s,theta in L, b,h in T,
and an actual beta in Aut(Omega/T) with beta(theta)=1-theta and beta(s)=g,
where Omega is an algebraic closure of the actual H. In particular beta
fixes b and h. None of these fields is replaced by a symbolic toy.

For ANY tuple of nonzero lambda_1,...,lambda_n in F choose independently
actual automorphisms alpha_j in Aut(Omega/L) with alpha_j(h)=h+lambda_j.
Their existence is inherited from h transcendental over L, extending an
automorphism of L(h) through a transcendence basis and algebraic closure.
No effective extension algorithm or analytic continuity is claimed.

Define sigma_0=id and successively

    sigma_(2j-1)=sigma_(2j-2) beta,
    sigma_(2j)=sigma_(2j-1) alpha_j.                    (3)

Composition acts rightmost first. Crucially, independent choices preserve

    sigma_(2j-2)|T=sigma_(2j-1)|T,
    sigma_(2j-1)|L=sigma_(2j)|L.

These adjacent restrictions, not repeated use of one automorphism, are
all that Theory291's representation proof needs. For x_i=sigma_i(x), set

    S(x)_ii=x_i,
    S(x)_ij=x_j-x_(j-1) for i<j and j even,
    S(x)_ij=0 for all remaining off-diagonal entries.

For ell in L, S(ell)=D(ell) is diagonal. For v in T, S(v) is conjugation
of diag(v_i) by the upper triangular matrix having every on/above-diagonal
entry one. Thus S|T is multiplicative. The adjacent restrictions give
`S(x)D(ell)=S(x ell)` and `S(v)S(x)=S(vx)` by the same telescoping sum.
The actual normal-form multiplication in L tensor_F T therefore gives
a unital F-algebra homomorphism

    rho(ell Psi(v))=D(ell)S(v) from actual A.            (4)

This restates the bridge, rather than assuming arbitrary matrix values
extend to A. For EVERY native ideal generator kappa(ell,v), its image is

    rho(kappa(ell,v))_ij=(ell_i-ell_j)(v_j-v_(j-1))

in even target columns, and zero otherwise. Adjacent entries vanish by
agreement on L. Upper triangular multiplication by arbitrary images of A
preserves this support property. EVERY element of I consequently has
only steps of size at least two, into even columns. It follows that the
whole ideal I^(n+1), not just the chosen words, is killed in dimension2n+1.

Write b_j=sigma_(2j)(b), u_j=sigma_(2j)(u), s_j=sigma_(2j)(s).
The actual automorphism rules give

    u_j=(-1)^j u,
    b_j=b+u^(-1) sum_(k=1)^j (-1)^k lambda_k,
    s_j=s_(j-1)+b_(j-1)u_(j-1).                       (5)

At every two-step link, theta_(2j-2)-theta_(2j)=-u_(j-1)
and b_j-b_(j-1)=-lambda_j/u_(j-1). Therefore

    rho(e)_(2j-2,2j)=lambda_j.                         (6)

## 4. All-degree independent words and an actual free subalgebra

For n>=1 and a multiindex i=(i_1,...,i_n) of nonnegative integers put

    w_i=e B^(i_1) e B^(i_2) ... e B^(i_n) in I^n.

There is precisely one n-step ideal path from0 to2n. All B factors must
use diagonal entries along it, so (5)–(6) imply

    rho(w_i)_(0,2n)=(product_j lambda_j)(product_j b_j^(i_j)).   (7)

For arbitrary left H coefficients a_i, any chosen lift has (0,0) entry
the ACTUAL a_i. No other entry can contribute after n ideal steps.
Suppose a finite sum sum a_i w_i belongs to I^(n+1). Applying (4) for
every tuple in (F*)^n gives

    sum_i a_i product_j b_j^(i_j)=0.

An infinite-field grid (F*)^n is Zariski dense over Omega: induct on the
number of variables using the univariate root bound. Moreover the affine
change from (lambda_1,...,lambda_n) to (b_1,...,b_n) has determinant

    (-1)^(n(n+1)/2) u^(-n) !=0.                        (8)

It follows that all a_i vanish. Thus the ACTUAL submodule N_n spanned by
these classes has the presentation

    H[Y_1,...,Y_n] -> N_n subset I^n/I^(n+1),
    product_j Y_j^(i_j) |-> [w_i],                     (9)

and this map is an isomorphism onto the specified submodule. This proves
an all-degree result, including all length-three families. The finite
matrix checks are only companions to (3)–(8), not its authority.

Word multiplication is literal concatenation: w_i w_j=w_(i,j).
In particular the elements x_i=e B^i (i>=0) generate a FREE associative
F-subalgebra of A. Indeed a polynomial relation first has zero constant
term by augmentation; its least positive word length contradicts (9).
More precisely, intersecting this free subalgebra with I^n yields exactly
the span of words of length at least n. This is a proved explicit
subalgebra statement, NOT freeness or a PBW presentation of all gr_I A.
Nor does it assert that the H-left spans form an H-central subalgebra.

Independent shifts are essential. The actual element

    e²B-B e² in I²

has extreme receiver entry

    lambda_1 lambda_2 (lambda_2-lambda_1)/u.             (10)

It vanishes in EVERY old level-two equal-shift receiver lambda_1=lambda_2, but is
nonzero for lambda_1=1,lambda_2=2, proving exact ideal order two. Therefore
those old receivers could not justify the tempting relation e²B=b e²
in I²/I³. This preserves their previous positive results while exposing
their joint-kernel blind spot.

## 5. Degree-dependent coefficients and exact restricted closure

In the associated graded ring, the inherited native identities imply

    e u=-u e, [s,e]=-bu e, [s,b]=0,

where b,s,u now mean degree-zero coefficients in H. Using the derivation
rule for [s,-] on each word in (9) gives the following complete action of
the specified right polynomial coefficient ring:

    right b:       Y_n,
    right u:       (-1)^n u,
    right theta:   Theta_n=(1-(-1)^n u)/2,
    right s:       S_n=s+u(b-Y_1+Y_2-...+(-1)^(n-1)Y_(n-1)). (11)

The alternating sum is empty for n=1. To check its sign, inserting bu
before the j-th e and moving u to the left crosses j-1 copies of e;
the b combines with Y_(j-1) when j>1 and is a left b when j=1.
This proves (11) on actual products, not by extrapolating matrix equality.
All these actions commute with left H by the canonical bimodule axioms.
At n=2, right s is g-uY_1; at n=3 it is g-uY_1+uY_2. Right theta alternates
between 1-theta and theta. Right h=2s+bu consequently acts by
`2S_n+(-1)^n uY_n`, consistent with the actual embedding diagonals.

There is an exact layerwise right-field closure. Put E=F(theta) and retain
the same actual K=F(s,theta,b)=E(s,b) used by Theory299. First s is
transcendental over E: otherwise applying beta to an algebraic relation
would make g=s+bu algebraic over L, contrary to b transcendental over L.
Since b is transcendental over L, s and b are algebraically independent
over E. Thus K really is the rational function field in these two named
generators over E, without assuming any larger presentation of H.

Let phi_n:E[s,b] -> H[Y_1,...,Y_n] send theta to Theta_n, s to S_n and b
to Y_n. It is injective. For n=1, S_1=g is transcendental over E and Y_1
is a free variable. For n>=2, S_n is a nonconstant affine-linear form in
Y_1,...,Y_(n-1), independent of Y_n, with nonzero coefficient -u of Y_1.
The theta map is either the identity or the inherited conjugation on E.
Define the multiplicative set

    T_n={phi_n(q):0!=q in E[s,b]}.

Then the actual right-K closure of N_n inside I^n/I^(n+1) is exactly

    (N_n)_K = T_n^(-1) H[Y_1,...,Y_n].                 (12)

Each nonzero right field coefficient is invertible on the full bimodule.
Send P/phi_n(q) to the unique solution of m*q=P; the commuting right K
actions make this well-defined. Clearing a common right denominator
reduces injectivity to (9). Conversely any finite expression in the
right-K closure admits this form. These arguments prove BOTH directions;
invariance under an invertible map alone would not justify inverse closure.
The enlargement is strict: e^n*b^(-1) corresponds to 1/Y_n, not a polynomial.
For n=1 this agrees with Theory299's localization after denominators in
E[s] become invertible left scalars.

This is not arbitrary localization at every nonzero H-polynomial, and
right elements of H outside K are not classified. Nor is multiplication
of the separately localized layers claimed to close in this presentation:
middle coefficients and denominators need their actual tensor actions.

## 6. Validation, authority and successor

The companion checks literal D faces, all151 patterns for C×C' and C×D,
all39 words with exponents0..2 and lengths1..3, an additional length-four
concatenation, the triangular determinant, coefficient parity, and the
level-two equal-shift blind spot. Seven tests pass in the pinned audited runtime.
The claims (3)–(12) additionally depend on the actual inherited fields,
source automorphisms, whole-ideal generator theorem, and one-sided native
laws. They are receiver-local written proofs, not kernel-checked Lean
theorems. Ordinary I-adic finite-quotient continuity persists; analytic
coefficient continuity, solid realization and whole-algebra faithfulness
remain unpaid. Infinite sums of words have not been admitted.

The productive successor is now sharper: construct a genuinely coherent
integral moving comparison that escapes the one-factor boundary obstruction;
and determine which coefficients of H beyond K preserve or enlarge the
explicit word layers, including middle-denominator multiplication. A full
conormal tensor algebra, spanning all I^n/I^(n+1), or separation of every
element of A remains open. The Heisenberg simplicial/continuous comparison
is unchanged. No prior evidence artifact has been rewritten.
