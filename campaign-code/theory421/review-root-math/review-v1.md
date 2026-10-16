# Fresh independent review of Theory421 root mathematics

Recommendation: accept the octic compact comparison and the 25 actual NS
holomorphic differentials as receiver-local mathematical results, conditional
on the explicitly inherited Theory418–420 geometric inputs. Accept the revised
v2 octic recipe as a separately callable construction on its named rational
rank-two receiver. This review is advisory; root admission is required and
automatic_promotions remains zero. None of these claims is Lean verified.

All ten files in mathematical-candidates-freeze-v1.json passed byte/digest
verification. The later recipe v2 and retained-pencil v3 were separately
reviewed and pinned. The first recipe's missing explicit isogeny-translation
parameter was reported to root and corrected in v2, while v1 was preserved.
No mathematical error was found in the compact intersection argument or the
NS differential basis.

## Octic restriction, degrees, and compact boundary

I reconstructed the native equations before using the reported phase table.
On z=w=1 the native quadratics give lambda/mu=a*zeta^(a+b)*x*u and
uv=K/(xy). In the quartic, the two line-coordinate fourth-power signs cancel
the fourth power of zeta^(a+b). The remaining equation is

    -2*x^4*u^4*(x^4+i*y^4) + u^4+i*v^4 = 0.

Together with the two curve equations this gives the reported u^8 and v.
The independent checker works in the actual quotient algebra
C(C)[u]/(u^8-i/(4*x^4*y^4*(x^4+i*y^4)^2)). Its defining polynomial is
coprime to its derivative, so this is a generic reduced degree-eight algebra;
it need not be a field. In this algebra the original two coordinates of f(q)
equal the proposed g_h(p), for all four h and both retained branch signs.
The elliptic equation and the differential phases are verified without
adjoining d: after dividing the differential by d, all coefficients lie in
Q(zeta8). This is a fresh algebraic reconstruction, not execution of the
author's program.

The second projection degree has a direct elimination proof, stronger than
relying on an informal symmetry description. For U=u^4,V=v^4, a given
generic q forces

    x^8=(U+i*V)/(2*U)-i/(4*U*V),  xy=K/(uv).

The right side is generically nonzero and satisfies
x^8+(1/(4*U*V))^2/x^8=1. It therefore gives eight simple generic x choices,
with y uniquely determined. Both projection degrees are eight.

The compact argument uses the actual smooth resolved correspondence of
Theory419, including its selected exceptional-vanishing theorem. On the
complement of z=0 or w=0, its refined restriction to C×C×L is precisely
the computed divisor: no rational-map base center remains there, and neither
line endpoint can lie over the native Z unless z=0 or w=0. Thus every
uncomputed excess contribution is supported on a vertical or horizontal
curve in C×C. Localization identifies the difference of divisor classes
with a class supported on those curves. This use of Chow localization is
exactly [Stacks, Lemma 42.19.3](https://stacks.math.columbia.edu/tag/02RV).
The interpretation of smooth pullback through graph correspondences agrees
with [Stacks, Lemma 45.3.6](https://stacks.math.columbia.edu/tag/0FG5).

The mixed divisor D-96[p0×C]-16[C×q0] has zero intersection with every
vertical and horizontal curve, including arbitrary boundary multiplicities.
It therefore kills the entire possible discrepancy. The raw effective D
would not do so: its intersections with those two fibers are 16 and 96.
This is the essential geometric guard, not a numerical cancellation test.
On each normalization component of R, the graph condition is the origin
divisor of alpha*f-g composed with the first projection. This proves the
factor eight in the coincidence degree, with ramification included.

The norm input was also inspected. The two actual Fermat character forms
are orthogonal, and the complex beta formula gives H(v1)/H(v3)=2 by the
Gamma duplication formulas at 1/8 and 3/8. Since |d|^4=2, the two terms
of f*omega have equal norm; degree(f)=16 makes each norm eight times the
elliptic norm. The degree formula therefore gives 80,80,144,144 in the
sigma=tau=1 branch and the corresponding literal phases on the other
branches. There is no orientation choice from an unsigned Gram matrix.

The independent character enumeration starts with the eight opposite-Hodge-
type mixed graph terms and the two actual surface characters. The two deck
equations leave exactly four terms, each fixed by the target e projector.
Dropping the second deck condition admits terms not fixed by e; the guard
is substantive. The strict-transform/total-pullback comparison remains an
application of the inherited selected exceptional-vanishing result, and is
only asserted in cohomology. It is not an unprojected Chow identity.

The resulting intersections with A are exactly the reported ±256. Combined
with the actual phase action and the inherited V1 membership, they select
the four reported matrices. For sigma=tau=1 the result is

    [C0 C1]=[v0 v1] * [[-8,-8],[8,-8]],
    v0=(-C0-C1)/16,  v1=(C0-C1)/16.

V1 membership uses the actual algebraic k=1 graph family and Theory294's
classification of its persistent rational plane, not just the intersection
with A. The existing theory inputs already supply this statement. Replacing
those inputs with an arbitrary pair of cycles having the same two pairings
would not establish the conclusion.

## Recipe correction and scope

Recipe v1 left the graph's translation symbol r to a nested pinned parameter
file. The operative v2 supplies

    r_iso=-64*(ell+1)/(ell^2-3)=(32/3)*(1-omega),
    ell=-1-omega, lambda=omega-2, omega=zeta8+zeta8^3.

I independently verified this equality and (3*r_iso-16)/8=lambda^2.
The namespace distinguishes r_iso from the requested marked coefficient.
Both signs d_s=d_t give the same graph because simultaneous negation of
both elliptic maps commutes with alpha. Retaining a_native^2 is sufficient:
changing a_native to -a_native is simultaneous X2,X5 multiplication by i,
which fixes the selected target characters. The sigma and tau choices,
unlike these simultaneous signs, remain required inputs.

Changed input (r,s)=(13/29,-17/31) was checked in all four branches, first
against v1's coefficient arithmetic and then against operative v2 including
the translation parameter. Six malformed/changed-receiver cases were rejected.
The group has 512 elements, with the signed companion giving the stated
1024 actions. Literal source substitutions and saturation are legitimate
finite ideal specifications, with rational cycle coefficients and algebraic
support coefficients. This does not compute an expanded minimal Groebner
basis, assert effectivity, prove rationality of the fourfold, or claim an
inverse for arbitrary Hodge classes. The 1/16 coefficient denominator is
relative to the retained equation cycles, which themselves carry rational
line and projector coefficients; it is not an integral saturation bound.

## NS compact forms and dimensions

The new checker derives valuations from actual Laurent expansions
p=k_l*s*(1+2/s^3)^(1/3) at all three infinity points and from the twelve
finite points s=0 or a=0. It does not simply reuse the author's valuation
integers. All nine (j,infinity) cases and all 36 finite point/character cases
give the claimed regularity. The omitted-f_j and added-s/cubic hostile
examples are real poles, not merely rank tests.

The seven quadratic characters have branch counts 8,8,8,12,4,4,4. Independently,
the degree-eight cover has twelve branch points, each with inertia order two;
their three inertia vectors span F2^3. Riemann–Hurwitz gives genus25.
The four polynomial coefficients H_j are independent because their degree
is below the cubic equation of E; the six degree-at-most-two coefficients
and the two coefficients for each v_j are independent for the same reason.
The actual deck characters separate these blocks. Regularity, independence,
and genus25 prove completeness of the 25 displayed forms.

The pinned Gale source, lines660–719, was read directly. Its faithful cyclic
character rank formula 2g+r-2 and Hodge-preserving idempotents support the
dimension mechanism used here; no determinant CM-supply or general Hodge
conclusion is imported. This review's expansions and Riemann–Hurwitz test
are independent verification of the implemented mechanism, not new corpus
conversion credit.

The result supplies actual algebraic holomorphic forms on C25, the expected
13- and 5-dimensional subfield blocks, and the 25 h-even forms on C49. The
24 h-odd forms, 98-cycle periods, integral cellular comparison, original
Work2/K3/18/84/134/octic markings, full Prym kernel and projective factor
equations remain missing. The denominator-eight projector does not remove
integral gluing.

## Bounded retained-pencil review

I additionally checked v3's exact degree-six quotient by a separate
6×6 companion-matrix realization over the actual degree16 field. Its
characteristic polynomial is the recorded factor, and the entire original
degree16 polynomial annihilates it. The complete factor product and the
identity other(T)=-target(i*T) were independently verified. Irreducibility
is the inherited exact Theory420 factorization input; the 165-second root
isolation was inspected rather than repeated without a failure signal.
The exact factor product together with interval exclusion of every other
factor proves that the retained root1 belongs to the selected factor.

The exclusion of all four i^k*root1 possibilities for root2 does not prove
that root2 is outside the degree96 field. It proves only that those four
simple expressions are wrong. The principal cube roots, their markings,
conic differences/subresultants, and the requested I2 intersections remain
unfinished. The receipt keeps those boundaries correctly.

## Effort and authority

Estimated substantive reviewer effort: 9 agent-minutes, plausible range
7–13. This includes mathematical reading, independent reconstruction,
hostile tests and correction review; it excludes waiting and administrative
sealing. Paper-to-execution credit: zero. Although source mechanisms were
checked, this task is independent review of existing producer implementations.
No atlas, grammar, global record, or Git mutation was made by this reviewer.

During development of the independent checker, four reviewer-only defects
were corrected: a transcribed native quartic coefficient, calling a power-
series conversion method on an existing Laurent series, a polynomial variable
name mismatch, and direct equality of polynomials with different variable
names. These were not producer failures. Final exact checks pass.
