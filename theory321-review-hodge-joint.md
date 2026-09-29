# Theory321 — independent Hodge-reader review of flat closure and atomic receiver

Conditioned independent reconstruction, baseline Theory320. Reviewed
`theory321-joint.md`, `theory321-atomic.md` and their Python companions.
No authoritative atlas mutation or automatic promotion.

## Flat collision closure

The saturation proof is correct for the stated actual charts. Write
f=(w-tau)a,g=wb,h=ab. The identity bf-ag=-tau h places h in I:tau^infinity.
With w first and tau a coefficient, all leading coefficients are1.
The three S-pairs are -tau h,-tau h,0, so reduction works for arbitrary
coprime coordinate monomials a,b, not just independent single variables.
The standard-monomial free Q[tau]-module proves torsion freedom and
the reverse inclusion. Squarefreeness proves reduced central support;
minimal primes are the stated pairs w=a_i,w=b_j,a_i=b_j. If a or b is
a unit the corresponding families disappear; if both are units the
ideal is the unit ideal and the local fibre is empty.

The geometric premise is present: x=2 has y^2=6, and x^2=5 avoids the
ramified x-levels0,+/-1. For y-levels2,3,4,5, ramification would require
3x^2=1 together with y^2=x^3-x, giving y^4=4/27, impossible for those
integer levels. Within each elliptic factor the named A/B levels are
disjoint. Near x1=2, d(x1^2)/dx1=4 is nonzero. Thus disjoint squarefree
coordinate monomials and the etale w-coordinate are justified.

Globally a general fibre decomposes as D(t).B+A.D_++A.B; D(t) and D_+
are disjoint for t!=4. The limiting moving divisor is D_++D_-, giving
exactly the proposed special cycle. All residual pair intersections are
proper. The missing ab generator is genuine torsion removal, not an
arbitrary cycle correction. No saturation error or extra component found.

## Atomic spectral receiver

For the right regular M_r module with trace alpha Tr, a rank-k left
kernel projection has module dimension alpha k, not ordinary dimension
rk. J_r^k has rank r-k and is a partial isometry; each of its two
Laplacians has k zero and r-k unit eigenvalues. The Jacobian
r J_r^(r-1) has rank1 and nonzero squared singular value r^2. This
independently gives the stated two spectral measures and cohomology.

For diffuse u^r=t the velocity exponent is2(r-1)/r, equal1 at r2 and
larger thereafter. Hence L2 divergence includes the logarithmic r2
case, while speed exponent(r-1)/r is always below1. Logarithmic moment
is finite; the inverse is not square integrable. Adding an independent
atom changes the receiver and correctly gives alpha(r-1) reduced
dimensions for the atomic Jacobian. The nilpotent polynomial algebra is
not incorrectly called a von Neumann algebra. No assertion of a
diffuse-to-atomic limit is made.

Verdict: accept these receiver-local arguments with their stated guards.
The review is written mathematics, not a new formal proof or an excuse to
broaden their nondivisor-Hodge or general L2 claims. The atomic nilpotent
kernel profile refers to powers of the underlying J_r, while the selected
operation may be its Jacobian; keep that distinction in downstream labels.
