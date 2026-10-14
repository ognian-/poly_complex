# Theory405: the actual original correspondence matrix

This discovery extends `derivations-v1.md` without changing that earlier
evidence. The previously pending four-by-sixteen correspondence is now a
computed candidate with a complete finite isolation argument. Fresh review
must check the geometric premises and the independent reconstruction before
root admission. Named divisor coordinates and full compact gluing remain.

## Primitive elliptic cycles with fixed phases

The actual Eplus equation is

    Z²=(T+2)(T³−3T+10/3),  omega_plus=dT/Z.

Set x=1/(T+2), y=Z/(T+2)², X=(4/3)x, Y=(4/3)y. Direct substitution gives

    Y²=X³+9X²−8X+16/9,  omega_plus=−dX/Y.

The other factor is Eomega:Y²=X³−1 with omega_omega=dX/Y. Each cubic has
one real root e1, an upper root e2 and a lower root e3. Put s=e1−e3 and
m=(e2−e3)/s. Algebraic root isolation followed by outward ball conversion
is used; roots are not guessed from floating approximations.

Normalize X=e3+s*z and Y=s^(3/2)*v, so v²=z(z−1)(z−m).
On the real Legendre model m=1/2,s=1 choose the usual primitive oriented
cycles with periods 4K(m) and 4iK(1−m) for dz/v. Here K uses the parameter
m, not the modulus sqrt(m). This is twice the differential convention
dX/(2Y). The two cycles have intersection+1.

For both actual target cubics, 0<Re(m)<1 and Im(s)>0. Transport the
Legendre cycles along the straight paths from1/2 to m and from1 to s.
The first path avoids0,1 and the branch cuts for K(m),K(1−m); the second
avoids zero and the principal square-root cut. The cycles remain primitive
and symplectic. Their actual periods for dX/Y are therefore

    a=4K(m)/sqrt(s),  b=4iK(1−m)/sqrt(s).

The standard elliptic identities are documented in NIST DLMF23.6.16–17
and23.6.34–36. The preceding explicit path supplies the receiver-specific
branch and primitiveness argument; the reference alone does not fix them.
Both Eplus cycles are negated to account for omega_plus=−dX/Y, so their
omega_plus periods equal the displayed a,b. On Eomega replace beta by
beta−alpha. This is an integral symplectic change, and its periods obey
b_omega=zeta3*a_omega. Thus the actual order-three action has matrix
[[0,−1],[1,−1]], matching the geometric compiler convention.

These choices specify actual Betti cycles. They are not an unnamed numerical
lattice fit. In product order aa,ab,ba,bb the integral W intersection Gram is
S=−J tensor J, J=[[0,1],[−1,0]]. The minus sign is the Koszul sign in the
product of two degree-one intersection pairings. The period row w consists
of the four products of the elliptic periods.

## A finite bound from the actual Hodge norm

For an actual original integral vector lambda, y=C lambda belongs to the
integral lattice W. Its holomorphic period is already certified by

    z = −12/c² * integral_lambda Omega_S,  c=positive cube_root3.

The previously proved correspondence polarization, combined with the new
original projector, determines its exact square:

    y² = 12 * lambda^t N Pi lambda.

Put Q=w S^-1 conjugate(w)^t. Here S^-1=S and Q>0. The positive real plane
spanned by the real and imaginary parts of the holomorphic two-form is
orthogonal to the negative(1,1) plane in W_R. If Omega=a+i b then
a²=b²=Q/2 and a.b=0. The square of y's positive projection is2|z|²/Q.
Changing the sign on the negative plane gives the positive Hodge norm

    ||y||_H² = 4|z|²/Q − y²,
    H_ij = 4 Re(w_i conjugate(w_j))/Q − S_ij.

This formula uses the actual polarized Hodge structure of the elliptic
product. All leading principal minors of its interval Gram are also
certified positive in the probe. Cauchy–Schwarz in this positive metric gives

    |y_i|² <= (H^-1)_ii * ||y||_H².

Taking outward upper bounds and ceilings yields a finite integer box
containing every possible actual C lambda. No rational-relation search
without a bound is being used. The largest coordinate bound for the sixteen
original basis vectors is12.

## Exhaustive isolation and exact comparison

For each original column, enumerate the first two integer coordinates in
their certified ranges. The last two coordinates are determined as real
numbers by the invertible two-by-two matrix of real and imaginary parts of
w2,w3. Interval inversion encloses them. Each enclosure is contained in a
single half-unit neighborhood; if it excludes that integer, no integral
candidate is possible. Surviving vectors must also have the exact required
intersection square. A zero column of Pi is already killed exactly and is
not inferred from a near-zero period.

All sixteen columns have a unique integral candidate. Only3156 first-pair
cases are needed; the full bounds, periods, norms and candidates are retained
in `original-correspondence-period-bound-v1.json`. For example the original
cycle0 has actual target coordinates (1,−4,−1,−2), square12, and the same
certified period −24.7684872402−64.5384785862i as the inherited comparison.
The actual correspondence exists and is integral independently, so it must
equal this unique bounded candidate.

Let M be the resulting4-by16 integer matrix. Its adjoint in the actual
intersection forms is D=N^-1 M^t S. It is integral. Exact rational and
integer calculations verify

    M D=12I4,  D M=12Pi,  M^t S M=12N Pi.

The integral kernel is exactly the primitive12-lattice already reconstructed
by symmetry. D's image has index3 in the full primitive T lattice. These
independent exact checks would reject a wrong form factor, product sign or
arbitrary integer fit. They supplement, rather than replace, the actual
period-basis and finite-bound proof.

In the compiler's geometric T basis D(w_i)/12, the original vector lambda
has coordinates M lambda. This now supplies the original-to-geometric
transcendental comparison. The original divisor component still needs its
coordinates against the named18 actual divisor cycles before arbitrary
marked H4 inputs can be sent to the full40 ideal constructor. The historical
unspecified Poincare orientation and full compact gluing remain distinct
obligations. No general inverse Hodge procedure or novelty over the complete
literature is claimed.
