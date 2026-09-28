# Theory305 — independent mathematical review of four native lanes

Reviewer role: skeptical mathematical attacker, independent of the draft
author. Baseline `8feaa4480de8d777be641dea8927a838a231c082`; no mirror or
external literature read. This is advisory main-agent input, not an atlas
promotion or an external-source revalidation. Automatic promotions are zero.

Verdict: accept the four bounded mathematical conclusions after two explicit
wording corrections, both now present. The finite quadratic object and its
abstract extension, the four reduced integral special-fiber components, the
ordered integral Massey comparison, and the first/second-moment separator
have valid receiver-local arguments. None proves the broad saturation,
Hilbert-scheme, formality-comparison, or general Kähler claims excluded by the
drafts. The review additionally discovered a complete order-two isotropy
count through a small quadratic quotient; that new packet requires main-agent
review independently of this verdict.

## Reviewed pins

The following SHA256 values identify the reviewed mathematical text and code.
The family and Massey hashes include the communicated wording corrections.

| File | SHA256 |
| --- | --- |
| theory305-integral.md | 9ddfa18f50d8391da2f5f060d7b0c56b87b0c9da6a7ca379c6565c8428ac4984 |
| theory305-family.md | 72796f1a14848f87a0c5c345832168bbc6dd3494100a39d788ec91087f4180fc |
| theory305-massey.md | 6ace060accd901a0379e14bc0b0fabdd25fbd5c981f5ec61be9fab5920fda22a |
| theory305-discrepancy.md | 86fb622f0c0462af094f39f18e27a0d5fda6a78b00ae64b41fd0bb84e3fdb87c |
| apoly/theory305_lattice.py | 290434be26e36855436734672e81ad54aaa9540ce579c4702ab7048fe1e311bd |
| apoly/theory305_family.py | 47d32708382d2d6b25b8b92e1104cfc89931842cd37deff13b4a3578a30f94ca |
| apoly/theory305_massey.py | 10857bf0264f7edc4ab2a3e4ea7f36818e493f5a255d810f01eeee896e108e89 |
| apoly/theory305_discrepancy.py | 04f21f0cbcf4c3d891e4e859200f36df3b9bb4a84ca5c09c3a7ae9dd270d83f6 |
| theory305-integral.json | 83c1d544106d4d17c9d9d463b9aab59295b32dec9eb82b78c77cbd59a36bc318 |

## 1. Integral discriminant and exclusion witnesses

The presentation Z^175/BZ^175 with inverse-Gram bilinear and quadratic forms
is correct for the actual integral basis. The evenness computation makes q
well-defined modulo2Z, not just moduloZ. Independent exact Sage arithmetic
checked B*C=64I for the stored numerator C, and C has an odd entry; thus64
is the actual minimal common denominator, not merely a possible denominator.

The half-vector criterion is exact: a nonzero binary v with Bv even gives a
nonzero order-two discriminant class, and v^t Bv divisible by8 is precisely
quadratic isotropy. There is no missing odd-prime case for this discriminant,
but that fact does not classify the many remaining2-primary candidates.

The selected extension was checked more strongly than by its determinant.
For its frozen row-basis Q=H/2, Q^-1 is integral, so N is contained in the
extension; (v/2)Q^-1 is integral, so the displayed half-vector is contained
too. The binary row span of2Q together with v has dimension1, proving that
the extension contains no additional half-vector coset beyond the intended
one. Its determinant is1/2, the Gram is integral and even, and v²/4=-8.
Thus it is precisely N+Z(v/2), not an unrelated lattice with the same
discriminant.

An independent bounded reconstruction used only W_ii and W_ij, with the
formula -(W_ii+W_jj +/-2W_ij)/4 for signed pair lifts. It recovered5539
isotropic classes and190 short-witness classes. Their smallest attained
norms in this portfolio are42 classes of norm8,4 of norm10, and144 of
norm12; the smallest is8. These are counts of witnesses in the declared
portfolio, not proven global coset minima.

The geometric exclusions have two authority levels. Norm8 and norm10 are
excluded by the inherited primitive smooth-octic bound. Norm12 additionally
uses the inherited equality classification and the all-lines proof: an
actual such class would already be a skew-line difference in N, contradicting
its nonzero coset. This review checked the logic and the named receiver
hypotheses, but did not reopen the external-source proofs during the blind
gate. The2026 equality premise remains source-authorized, not locally proved
by the numerical lattice data.

No new short-vector exclusion follows merely from quadratic isotropy, from
LLL, or from the rank. No native lattice symmetry has been proved or used.

## 2. Special-fiber components and invariant-ring proof

The row change at t=i has determinant -2i and is invertible. Its factors
lambda_j=i^j eta^-1 satisfy lambda_j^4=-i and are pairwise distinct, giving
the stated quartic product. The two-quadric parametrization is valid over C:
the invariant generators u²,v²,sqrt(a)uv have their sole relation
x0²=a x1x2, and similarly in the second block. The coefficient sqrt(a)
is harmless over the explicitly fixed complex receiver, but it is not a
descent claim over the smaller named number field.

The pulled-back polynomial i(u^8+v^8)+r^8+s^8 is irreducible: its projective
gradient has no zero, whereas distinct positive-degree projective surface
factors in P3 would meet and give a gradient zero. Repeated factors are also
excluded by smoothness. Thus its polynomial quotient is a domain.

The invariant ideal contraction is correct. If invariant h=Fg with F
invariant, averaging g over the finite sign group gives h=F average(g).
Therefore the two-quadric/quartic quotient D embeds in the domain above and
is itself a domain. Each component then has domain ring D[x_(2,3)]. The
complete-intersection and saturation statements hold at the stated positive
dimensions; no low-dimensional irrelevant-ideal exception is being used.

Each linear factor is prime in D[x_(1,3),x_(2,3)]. Since distinct factors
do not divide one another, repeated primality proves that their principal
ideal intersection is their product, without assuming D is a UFD. Hence
the fiber really is reduced, has exactly four integral components, and
has multiplicity one on each. The common intersection is Proj(D), an
integral surface. These arguments are written geometry, not consequences
of the short symbolic companion's factor check alone.

Correction requested and implemented: the chosen P1 parameter curve is
smooth; no smoothness of the ambient Hilbert scheme follows from this
calculation. The integral Chow identity follows from the inherited actual
flat P1 family and the just-proved fundamental-cycle multiplicities. Degree64
is compatible with four degree16 components, but the degree equality alone
would not establish that identity.

An available later geometric experiment is explicit: the actual Fermat
automorphism x_(1,3) -> i*x_(1,3) fixes each R/Q equation and cyclically
permutes the four components. This supplies an honest component permutation,
not equality of the four Chow classes. Its projector/membership consequences
still require the intended receiver and are not integrated by this review.

## 3. Ordered group cochains, periods, and full ambiguity

The multiplication, integral binomial primitive U=-binom(x,2), and
C=-z give delta U=A cup A and delta C=A cup B for every integer input.
The representative R=A cup C+U cup B is a normalized integral cocycle.
Its omitted-U defect is exactly -x1*x2*y3. The rational alternative differs
by delta(C/2), which is a rational, not necessarily integral, coboundary;
the draft keeps that coefficient distinction.

For commuting g,h, the bar chain [g|h]-[h|g] is a genuine2-cycle. The
four selected tori detect rational and integral H²: the circle-bundle Gysin
sequence with primitive Euler class gives H¹=Z² and H²=Z² without torsion;
fiber integration identifies the two central-horizontal torus pairings.
Kunneth with the extra circle adds exactly the two horizontal-circle
pairings. Thus the four displayed periods determine the cohomology class,
and period -1 proves its integral primitivity.

Correction requested and implemented: Theory304 displayed the opposite
orientation dz wedge dx on the detecting torus, giving+1; the ordered
(X,Z) bar torus here is oriented dx wedge dz, giving-1. These are the same
class after the explicit orientation change, not conflicting signs. The
underlying form c=xdy-dz and differential dc=ab agree exactly.

The whole ambiguity is also justified. In normalized group cochains with
trivial coefficients, degree-zero coboundaries vanish; closed1-cochains
are exactly homomorphisms from the abelianization. Hence all possible U,V
changes are precisely the stated closed1-cochains, with no unaccounted
choice of cohomologous degree-one input representatives. The exact cup
squares, AB and BA leave only the integral rank-two span of AT and TB on
the product. Their zero central-horizontal periods cannot cancel R's -1.
This verifies the entire affine Massey set, not only one nonzero element.

The scaling defect q(p-p²)/2 is integral for every integer p,q and multiplies
the explicit coboundary delta C. Naturality is therefore asserted at the
correct cohomological level. The fixed-complex-structure conditions remain
separate; a group homomorphism is not automatically holomorphic.

No finite triangulation, strict multiplicative de Rham integration map, or
comparison of every higher operation is supplied or needed for this named
cohomology-class/affine-set comparison.

## 4. Canonical first moment and volume second moment

On a blowup at distinct collinear points, an irreducible curve different
from the common line has sum of point multiplicities at most its degree
by Bezout. This proves the stated positive intersection bound; the line
and exceptional curves are checked separately. The square is positive
because sum(t_i²)<=(sum t_i)²<1. The surface ampleness argument is valid
for the specified positive real divisor classes (or rational approximation
within this open coefficient region), not for arbitrary blowup centers.

The canonical pairing sign is correct: K_(Y/P2)=sum E_i and
beta.E_i=t_i, so the relative observable is sum t_i. The identity
N sum(t_i²)-(sum t_i)²=sum_(i<j)(t_i-t_j)² is exact. It proves the
uniformly bounded-N convergence result, and does not contradict the
varying-N example.

The two-point pairs have the claimed equal sum of squares1/5 and distinct
sums3/5 and13/25. Both lie in the ample region. One explicit rational
orthogonal transformation carrying (1/5,2/5) to (11/25,2/25) is
[[3/5,4/5],[-4/5,3/5]], so the same-carrier ambiguity is genuine.
The effective-support statistic is not being reinterpreted as a categorical
dimension. General Fujita existence and the broader correspondence gate
remain untouched.

## Validation, surprise, and residuals

The reviewer ran the11 geometry/Massey tests independently: all passed.
The existing lattice aggregate was already being run by the main agent;
the reviewer instead ran the separate exact extension-containment and
inverse-denominator checks above, plus the independent bounded count.

The useful surprise is in `theory305-quadratic-quotient.md/.json` and
`apoly/theory305_quadratic_quotient.py`: the integer-valued two-torsion
quadratic form has a111-dimensional singular radical and a nonsingular
12-dimensional quotient of Arf invariant0. Exact enumeration of that
quotient gives2080 zeros and2016 ones, hence all nonzero isotropic order-two
classes number2^122+2^116-1. A separate literal-Python implementation,
small-form exhaustive controls, and actual-input reconstruction give six
passing tests. This is complete isotropy counting but still bounded
short-vector knowledge. Its proof and executable are newly authored by this
reviewer and require main-agent adjudication rather than self-promotion.

Outstanding debt is unchanged where it matters: no full saturation or NS
generation, no new surface-lattice classes from the sixfold components,
no native symmetry quotient of N, no ambient Hilbert-scheme smoothness,
no universal higher-operation comparison, and no broad Kähler benchmark
solution. The inherited geometric norm/equality theorems remain explicit
external premises. Main-agent integration owns recurring-lane accounting,
evidence publication, atlas/grammar decisions and commits.
