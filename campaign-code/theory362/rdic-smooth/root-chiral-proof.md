# Smooth chiral densities on the actual original-clock crossed receiver

This written receiver-local construction follows the frozen and actually run
`relative-smooth-joint-entropy` request in the Theory362 root discovery packet.
The actual carrier, probability state, form and crossed heat extension are
the proved inputs in Theory361's `root-crossed-carrier-proof.md`. The result
below is a restricted family statement. It does not import a primitive channel
theorem or determine the optimal relative/complete constant on all densities.
Independent reconstruction and root atlas admission are still required.

## A genuine smooth spectral operand

Keep K=T^3 times C3, its full pullback logarithmic metric H, and probability
d tau_K=mu(theta)dtheta/(3Z). Keep M=L-infinity(K) crossed C3^4, its canonical
trace, and the actual L_geo and L_deck. Fix q>0. Their joint positive generator
A=L_geo+q L_deck has fixed algebra C[C3^4], rather than scalars. Its conditional
expectation is

    E_infinity(sum_s f_s lambda_s)=sum_s integral_K f_s d tau_K lambda_s.

The scalar geometric kernel is the three branch constants; finite deck
averaging then makes their coefficients equal across branches. This proves
the displayed formula for the joint fixed projection. The heat extension is
normal, unital, completely positive and trace preserving, so its invariant
projection is the trace-preserving conditional expectation onto that algebra.

Take the nontrivial angular character chi(g)=omega^(-g1), with trivial fourth
character, and u0=exp(2pi i theta1), equal on all three branches. The actual
metric and measure are G-invariant, so the chi-isotypic subspace is preserved
by L_geo. It is nonzero and contains no geometric zero mode. Smooth compact
ellipticity gives a discrete positive spectrum in this subspace. Let ell be
the least eigenvalue whose spectral projection of u0 is nonzero, and set
f=P_ell u0 / ||P_ell u0||_infinity. This is an exact spectral construction on
the named operator, not a claim that plain Fourier functions are eigenvectors
of the nonconstant metric. It gives smooth nonzero f, ||f||_infinity=1,
L_geo f=ell f, alpha_g(f)=chi(g)f, and integral_K f d tau_K=0. Complex
conjugation preserves the same real eigenvalue. L_deck(f lambda_s)=3 f lambda_s
for every displacement s. Thus f lambda_s and its adjoint have A-eigenvalue
ell+3q.

Use the original Bernstein clock Psi, without replacing it by a finite law or
adding separately clocked operators. Set L=Psi(A) and r=Psi(ell+3q)>0. Then
L(f lambda_s)=r f lambda_s. Generally r differs from Psi(ell)+Psi(3q); the
strict nonadditivity guard proved in Theory361 still applies.

## Faithful finite ancillary densities and domains

Let W=f lambda_s and, in M2 tensor M, let

    V = [[0,W],[W*,0]],        rho_a = I + a V,        0<a<1.

V is selfadjoint, has norm1, and anticommutes with the constant chiral grading
J=diag(1,-1). Hence rho_a is faithful with spectrum in [1-a,1+a], its normalized
trace is1, and (Id tensor E_infinity)(rho_a)=I. Since |f| is G-invariant,
WW*=W*W=|f|^2 and V^2=|f|^2 I2. These formulas use global smooth coefficients
f lambda_s. They do not use discontinuous Borel matrix units as form inputs.

The same construction embeds in every Mn, n>=2, as one active2-by2 block and
n-2 identity blocks; the normalized trace multiplies both entropy and
production by2/n. Constant ancillary unitary conjugations preserve all
statements. These companions are one mathematical family, not independent
training observations.

All coefficients of V and rho_a are smooth on the actual compact branches
and match every geometric seam. The logarithm is also smooth: its diagonal
part is (1/2)log(1-a^2|f|^2), and its off-diagonal scalar factor is the analytic
power series sum_(n>=0) a^(2n+1)|f|^(2n)/(2n+1), multiplied by W or W*.
There is no singularity at a zero of f. Smooth vectors belong to every
geometric spectral-power domain. A Bernstein function satisfies
Psi(t)<=Psi(1)max(1,t), so these vectors belong to the clock-generator domain
as well. Entropy and production below are finite genuine trace expressions.

The exact evolution is rho_a(t)=I+a exp(-rt)V. Faithfulness and E_infinity
marginal remain valid at every t>=0.

## Sharp restricted entropy-production estimate

With normalized ancillary trace, define

    D(a)=tau(rho_a log rho_a),
    I(a)=tau(L rho_a log rho_a).

The conditional marginal is I, so D is the actual relative-to-E_infinity
entropy for this family. Chiral symmetry cancels every odd moment. For
|x|<1 put

    h(x)=((1+x)log(1+x)+(1-x)log(1-x))/2
        = sum_(n>=1) x^(2n)/((2n)(2n-1)),
    k(x)=x atanh(x)=sum_(n>=1) x^(2n)/(2n-1).

Uniform absolute convergence at |x|<=a<1 permits the trace/interchange, and

    D(a)=integral_K h(a|f|)d tau_K,
    I(a)=r integral_K k(a|f|)d tau_K.

Termwise k>=2h, because the nth coefficient ratio is2n. Consequently

    I(a)>=2r D(a),        D(a(t))<=exp(-2rt)D(a).

Since f is nonzero and the actual state is faithful, integral|f|^2>0. As a
tends to0, D(a)=(a^2/2)integral|f|^2+O(a^4) and
I(a)=r a^2 integral|f|^2+O(a^4). Thus2r is sharp within this complete finite
ancillary chiral single-eigenmode family. It is not an all-density CMLSI
constant, nor an evaluated numerical geometric eigenvalue.

The symmetry guard is essential. For the normalized three-point density
(3/2,3/4,3/4) under the depolarizing eigenmode generator of rate1,
D=(1/2)log(9/8) and I=(1/6)log2. Here I<2D because (9/8)^6>2. A spectral-gap
argument alone cannot promote this restricted constant to all densities.

## A noncommuting detector on the same carrier

Take h=e1 and U=lambda_h. Then U W U*=omega^(-1)W. With the unitary detector
I2 tensor U, normalized trace gives

    ||[I2 tensor U,rho_a]||_2^2=3a^2 integral_K |f|^2 d tau_K >0.

Thus these are faithful smooth densities with an actual noncommuting
crossed-algebra detector, not just scalar spectral probabilities. The finite
deck and geometric components, normalized full state, fixed expectation and
original joint clock are all bound to the same literal carrier.

## Retained debt and hostile guards

This integrates one smooth-domain/faithful-density and finite-ancillary
operand left by Theory361. Full relative/complete optimal entropy, multiple
noncommuting modes, global affine or diffuse-factor domains, all law/metric
adapters and standing clients remain pending. No Haar/arcsine marginal is
asserted for the nonconstant full metric, and no Borel selector is promoted
to a smooth section. An exact coefficient/finite-address checker is a
computational receipt; it does not numerically construct the smooth
geometric eigenfunction or formalize the analytic spectral/entropy proof.
