# Theory281 two-parameter Mellin independent review

Recommendation: accept the displayed guarded family and contour-wall
mathematics. I found no blocking analytic sign, normalization or continuation
defect. The accompanying numerical diagnostics remain diagnostics, not proof.
`automatic_promotions=0`; root owns admission.

For `|epsilon|,|delta|<1/8`, `5/4<Re a<2`, and `|Im L|<2pi`, the line
`Re s=1/2` separates all left Gamma poles from the right family. Four Gamma
factors give vertical exponential decay `exp(-2pi |Im s|)`, while the
exponential factor contributes at most `exp(|Im L| |Im s|)`. On compact
parameter sets, derivatives add only polynomial/logarithmic factors. This
justifies joint holomorphy through the entire three-line collision locus.
It is a nonpinching discriminant: its arrangement alone cannot create
parameter holonomy of this fixed integral germ. The Gamma estimate was
checked against [DLMF 5.11](https://dlmf.nist.gov/5.11).

The homogeneous ODE has the correct sign. If `G(s)` is the four-Gamma product,
then `(a-s-1)G(s+1)=s(s-epsilon)(s-delta)G(s)`. The polynomial factors kill
the leading left poles before the unit contour shift; on the shift from
`1/4` to `-3/4`, the next left poles remain strictly further left. Thus
this is a pole-free shift of the **modified integrand**, not an assertion
that the original Gamma product has no enclosed poles. It gives
`D(D+epsilon)(D+delta)+e^L(D+a)`.

The Frobenius family has coefficient ratio `O(n^-2)` on compact parameter
and `r` sets away from denominator poles, so parameter differentiation is
legitimate. Divided differences have holomorphic confluent extension even
though the function itself depends on the moving parameters. The leading
Wronskian determinant is divided by exactly the Newton Vandermonde; Abel's
identity fixes the full Wronskian to `exp(-(epsilon+delta)L)`, including
collisions. No singular basis normalization is left behind.

For an explicit convention, use interpolation polynomials
`1,r,r(r+epsilon)`. Multiplication by `r` modulo
`r(r+epsilon)(r+delta)` has coefficient-column matrix

`T = [[0,0,0],[1,-epsilon,0],[0,1,-delta]]`.

The vector `(B0,B1,B2)^t`, viewed as the Newton interpolation coefficient
data of `F`, translates by `exp(2pi i T)`. At the triple collision this is
`[[1,0,0],[h,1,0],[h^2/2,h,1]]`, exactly the displayed solution transformation.
Coefficients multiplying a basis of solutions are a different dual convention;
they should not silently be assigned this same matrix. Under the supplied
small-parameter guard, distinct exponent roots cannot acquire integer
resonances that would confuse the stated partial/triple Jordan sizes.

Direct Laurent multiplication independently reconstructs the triple-pole
leading residue divided by `Gamma(a)` as

`L^2/2 + C L + (C^2+K)/2`,
`C=3 EulerGamma+psi(a)`, `K=psi1(a)+pi^2/2`.

Since `B2` leads with `L^2/2`, its coefficient is `Gamma(a)`, not
`Gamma(a)/2`. The simple residues at distinct nodes and their Newton
conversion have the stated signs. Shifting to `Re s=-1/2` leaves a remainder
of order `exp(Re L/2)` with two derivatives along negative real `L`. This
is faster than every displayed Frobenius mode; derivative isolation or
the inverse fundamental matrix identifies the actual integral germ with
the claimed combination. Holomorphic extension then handles collisions.

For the actual wall, the positive rectangle has its right edge upward.
Thus `H_c1-H_c0` is the **positive** residue at `epsilon`. Applying the ODE
to that exponential leaves `(a-epsilon)exp((1-epsilon)L)` times the Gamma
factor, so the residual of `H_c0` is its negative, as written. The wall
does change the germ and its forcing, unlike the nonpinching collision
discriminant. The straight line at the crossing is inadmissible; retaining
indentation side/history is necessary.

The dihedral spectral Mellin client is genuinely different from this
four-Gamma family: its exponent parameter is a positive integer, its
kernel-subtracted strip is `0<Re z<1/(2a)`, and its residue belongs to
`Gamma(z) zeta_a(z)`. Beta integration is the relevant standard input
([DLMF 5.12](https://dlmf.nist.gov/5.12)); shared contour algebra is not an
identification of native receivers or arbitrary Fox-H completeness.

The [independent receipt](theory281-mellin-review.json) records six exact
normalization checks and pins the inspected files. The author experiment
was not rerun. One reviewer-helper attempt used structural matrix equality
before polynomial expansion; its [failure receipt](theory281-mellin-review-attempt-001.json)
is preserved. After adding expansion, the check passes. No author proof or
experiment changed. Runs used the absolute audited interpreter, bytecode
disabled. Written analytic review and finite symbolic checks retain separate
authority levels; neither is a Lean proof of this analytic family.
