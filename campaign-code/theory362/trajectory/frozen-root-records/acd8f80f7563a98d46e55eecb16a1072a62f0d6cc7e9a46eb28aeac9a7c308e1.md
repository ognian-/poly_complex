# Theory362 source challenges and local reconstructions

Root reads the primary definitions and generator statement, and admits the
local corrections below. Exact mirrored bytes, selected source lines and
reader checks are recorded by `campaign-code/theory362/corpus-reader/`.
The mirror remains read-only. Source statements, local counterexamples,
new proven identities and unconstructed adapters retain separate authority.
Automatic promotions are zero.

## Density tensors: actual nonlinear reopening of a retained gap

The source 2609.34601, `Fisher-Rao-corners.tex`, states a generator
classification for bounded Diff0-invariant tensor fields on positive
densities. The earlier intake already retained the gap in Lemma old8:
absence of invariants in an individual symmetric-power factor does not
exclude invariants in their tensor product. Repeating that symbol example
would add no mathematical progress. The following is a new natural tensor
on the full nonlinear receiver.

On an oriented closed two-torus with any positive volume density μ define
the actual Poisson bracket by `df wedge dg={f,g}_μ μ`. For tangent
densities `alpha_i=f_i μ`, put

    T_μ(alpha_1,...,alpha_5)
      =integral {{f_1,f_2}_μ,f_3}_μ {f_4,f_5}_μ μ.

This is multilinear in all five tangents. It is smooth in the positive
footpoint μ, since division by μ is smooth on that open set, and continuous
on C-infinity tangents with a bound using at most two derivatives. It is
therefore bounded in the source's smooth multilinear sense. Pullback of
the defining top-form equation makes the bracket natural under every
orientation-preserving diffeomorphism. Integration proves Diff0 invariance,
including nonlinear diffeomorphisms. No chosen metric or flat coordinate
is used in this definition.

To test the printed generator span, set μ=dx dy and use complex Fourier
operands with frequencies N times

    (1,0), (0,1), (1,-1), (0,1), (-2,-1).

Their total is zero and no proper nonempty subset sums to zero. The three
determinants in the nested-bracket calculation are `1,-2,2`; accounting
for the six factors of i gives

    T=4 (2 pi)^6 N^6.

Every displayed degree-five generator on this closed two-dimensional
receiver uses each slot at most once in disjoint Jacobian blocks; its
derivative degree is at most four. Products of lower-degree integrated
generators vanish on these operands because each proper block has nonzero
total frequency. Functions of total mass are fixed at mass one. Boundary
and vertex generators are absent on the closed torus. Hence any finite
linear combination of the printed degree-five tensor algebra generators
scales at most as N^4, and cannot equal T for all positive integers N.
Complexification is a control of real multilinear forms: a real equality
would complexify, so this also disproves the proposed real equality.

Root therefore admits a counterexample to that stated generator
completeness, on a specific allowed closed two-dimensional receiver. The
individually defined Fisher, Jacobian, boundary and vertex tensors remain
valid constructions; the classical bilinear Fisher uniqueness statement
is not refuted. Our actual RDIC Fisher pullback also remains valid by its
own derivation. The successor question is to retain nested differential
operations and determine a corrected higher-tensor grammar, rather than
silently importing the source's completeness assertion.

## Gamma regularization: a corrected beta mechanism

The source 2610.06136, `New_function.tex`, defines for a positive real a
and `Re(s)>1`

    k_a(s)=1/Gamma(s) integral x^(s-1)
           sum_(n>=1) exp(-nx) gamma(a,nx)/Gamma(a) dx.

Here gamma is the lower incomplete gamma function. Its dominated
term-by-term integration and substitution `u=nx` validly give

    k_a(s)=zeta(s) M_a(s),
    M_a(s)=1/[Gamma(a)Gamma(s)]
           integral u^(s-1) exp(-u) gamma(a,u) du.

Uniform domination uses the ordinary zeta integral on compact subsets
of `Re(s)>1`. It does not supply the later entire or zero claims.

At a=1, the literal integral gives `M_1(s)=1-2^(-s)`. Thus
`k_1(s)` is the sum over positive odd integers, not the alternating eta
series whose factor is `1-2^(1-s)`. At s=2 the two factors are `3/4`
and `1/2`; the ratio is exactly `3/2`. This refutes the printed special
case directly without a numerical zeta approximation.

There is a useful positive-probability reconstruction. For positive real
s, independent unit-rate Gamma variables U of shape a and V of shape s
give `M_a(s)=P(U<=V)`. The change of variables
`t=U/(U+V), r=U+V`, with Jacobian r, factors their joint gamma density
into a beta density and a radial gamma density. Therefore

    M_a(s)=I_(1/2)(a,s),

the regularized incomplete beta function. The identity extends
holomorphically to `Re(s)>0`; the probability interpretation itself stays
on positive real shapes. This supplies a guarded Gamma comparison/selection
mechanism for object laws, not an identification with our original clock.

Near u=0, `exp(-u) gamma(a,u)=u^a/a+O(u^(a+1))`. The original M integral
is holomorphic on `Re(s)>-a`, multiplied by the entire inverse gamma
factor. Subtracting the displayed leading term continues it to a
neighborhood of `s=-a`, with residue
`1/[a Gamma(a) Gamma(-a)]`. For a=1/2 this is `-1/pi`, nonzero. Hence
the source's unrestricted claim that M is entire is false. Integer shapes
have additional cancellations and cannot justify the generic claim.
No zero-free or functional-equation conclusion is imported.

Further minimal controls are retained. The printed series has summands
equal to one when a=s=1 and thus cannot converge. For a=1 the full x-kernel
is `1/(2 sinh x)`, asymptotic to `1/(2x)` at zero; its shifted integral
still needs `Re(s)>1`, contrary to the claimed enlarged domain. An
individual summand `exp(-u)(1-exp(-u))` has positive derivative at
`u=log(4/3)` and is not completely monotone. This does not refute complete
monotonicity of the *full* positive odd-exponential sum. Positivity
belongs to a specified operand, rather than transferring by proximity.

The original Gamma clock has its own measure, normalization, domains and
infinite-first-moment guard. An incomplete-beta comparison event cannot
replace that law. The successor should compare actual Mellin strips and
selection kernels, retaining both the corrected source mechanism and the
printed counterexamples as searchable records.

## Quantum factorization and group leads

The exact-source pass on 2609.20753 distinguishes primitive
hypercontractivity hypotheses from factorization through multiple
conditional expectations. The actual commuting-expectation adapter and
its finite-ancilla chain-rule proof are adjudicated in
`theory362-rdic-adjudication.md`. It supplies a discrete channel
contraction; a continuous original-clock entropy constant is still a
different obligation.

The exact-source reader inspected 2609.31710's operator pullback lemma
and its characteristic-p Nottingham application separately. Root admits
the following independent integral module version of the operator lemma.
Given a filtration-preserving group action, pull back the endomorphism
ideal of operators raising filtration by a to an augmentation ideal
`I_a`. Composition adds raising depth; hence
`g-1 in I_a` precisely when `rho(g)-I` raises filtration by a. Only the
group-ring map to endomorphisms is needed for this module version. It
does not imply `I_a=Delta^a` or an associated-graded PBW isomorphism.

On the actual integral Heisenberg matrices
`rho(a,b,c)=[[1,a,c],[0,1,b],[0,0,1]]`, take the flag
`F0=Z^3`, `F1=<e1,e2>`, `F2=<e1>`, `F3=0`. The matrix minus identity
raises depth one if a or b is nonzero, depth two for a nonzero central
element, and every depth for the identity. Thus the pulled-back ideals
detect the center at depth two and the identity at depth three. The
group action is faithful. Nevertheless `(x-1)^2` acts as `E12^2=0`,
so it lies in every pulled-back ideal, while its PBW class X^2 is nonzero
in the already admitted integral augmentation ring. This is a substantive
separation between group-symbol detection and all-degree group-ring
retention. The new finite matrix controls illustrate it without replaying
the earlier PBW theorem as new work.

The source's Koszul contraction also keeps its primitivity guard. For
`lambda=(2,0,0)` over Z, contraction by `(1,0,0)` gives `2 Id`, and
the exterior complex has H1=Z/2. No integral contraction gives Id.
Over F5 a coefficient three in that position gives Id; over F2 the
linear form is zero. The source's positive-characteristic Cartier
classes, ordered circuit lifts, actual cover/nilmanifold, and native
higher complex are distinct receivers. Their comparison maps remain
concrete successor obligations, with the full original Work2 questions.

All four source challenges enrich typed search. They do not discharge a
standing benchmark or close any broader object, Work2, Fox-H, Gamma,
RDIC, EML or compiler parent.
