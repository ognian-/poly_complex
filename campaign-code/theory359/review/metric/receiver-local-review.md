# Independent metric, original Gamma clock and local moment review

This is bounded root-adjudication advice with `automatic_promotions = 0`.
Questions were frozen before probes. Final module and literal profiles were
pinned after the root's notified draft corrections. The independent code uses
Gaussian rational arithmetic and an adjugate inverse, then compares new inputs
with the current port; the port does not supply the independent formulas.
There are 1,236 exact checks and 10 supportive numerical controls. Numerical
quadrature is not exact analytic authority.

## Actual full metric and weighted receiver

For the chosen three nonzero coordinates, put
`q_i=epsilon exp(2pi i theta_i)`, `h=1+sum q_i^3`, and
`z_remaining=eta h^(1/3)`. The strict radius guard gives
`Re(h)>=1-3epsilon^3>0`, so the principal root is globally smooth on this
actual torus. Projection to the three q-coordinates proves the embedding.
Differentiating the hypersurface equation gives
`dlog z_remaining=sum (q_i^3/h)dlog q_i`. Consequently, on real tangent
vectors in the normalized period-one theta coordinates, the pulled-back
metric is exactly `(2pi)^2 H`, where

`H=I+Re(w conjugate(w)^t)=I+uu^t+vv^t`.

This differentiation recovers the off-diagonal coefficients; the determinant
alone would not do so. The root eta cancels from the logarithmic derivative.
The independent checker covers 108 new combinations of rational radii,
grid phases, all four increasing three-index sets and all three root choices.
All full tensors, cofactor inverses, determinants and global bound fields
agree. Mixed chosen phases give rank two, and the equal-phase controls give
rank one. At each tested radius, equal phase 0 and equal phase 2 have different
exact determinants, so the actual density is nonconstant.

Uniformly over the unsampled torus, `|w|^2<=c`, with
`c=3epsilon^6/(1-3epsilon^3)^2`. For every real vector x,
`|x|^2 <= x^t H x <= (1+c)|x|^2`. The perturbation has at most two positive
eigenvalues a,b. Its trace bounds `a+b<=c`, while
`det(H)=(1+a)(1+b)<=1+c+c^2/4=(1+c/2)^2`.
Thus `1<=mu=sqrt(det H)<=M=1+c/2`. The rank-two determinant lemma also
gives `(1+|u|^2)(1+|v|^2)-(u.v)^2` exactly. These are quantified proofs,
independent of the finite point checks.

Use probability measure `mu dtheta/Z`, with `Z=integral mu`, and the closed
form on H1 given by
`(2pi)^(-2) integral mu <H^-1 grad f,grad f>/Z`.
Uniform ellipticity and smooth periodic coefficients give a compact-resolvent
self-adjoint operator with H2 domain. Integration by parts yields the stated
divergence operator. The form is conservative and Markov; its kernel consists
of constants because zero energy forces zero weak gradient on the connected
torus. No rational value of Z follows from a sampled determinant.

For every nonzero test function, the unnormalized Rayleigh quotient obeys

`R_flat/((1+c)M) <= R_g <= M R_flat`.

The numerator bounds follow from `mu H^-1`, and the denominator bounds from
`1<=mu<=M`; Z cancels. Min-max therefore compares all ordered eigenvalues,
including multiplicities. The flat physical metric `(2pi)^2 I` has eigenvalue
`|n|^2` on `exp(2pi i n.theta)`, so its first positive eigenvalue is 1.
The independent weighted-variance proof retains the correct weighted mean:
`Var_g(f)<=M Var_flat(f)/Z`, and
`E_g(f)>=E_flat(f)/(Z(1+c))`. Hence the same gap lower bound follows.

Multiplication by `sqrt(mu/Z)` is a Hilbert unitary to flat L2. It sends the
constant function 1 to `sqrt(mu/Z)`, while literal zero maps to zero. Since
the multiplier is nonconstant, it is not unital and cannot preserve products:
`U(fg)=a fg`, whereas `U(f)U(g)=a^2 fg`. This gives a direct falsifier to
casting the Hilbert unitary as the named RDIC algebra/trace adapter. The root
has incorporated this zero-mode wording correction.

## Original Gamma law, thresholds and zero sector

For a>0 the exact logarithmic identity under the original integral gives

`Psi(a)=1/2 log(3a/4)+gamma_E+R(a)`,

where `R(a)=1/2 integral e^-x log(1+4x^2/(3a)) dx`.
All terms are integrable: near zero, `|log x|` is integrable, and exponential
decay controls infinity. Positivity and `log(1+y)<=y` give
`0<R(a)<=4/(3a)` using `integral x^2 e^-x dx=2`. Consequently, for a>=1,

`exp(-u gamma_E)(3a/4)^(-u/2)exp(-4u/(3a))`
`<= exp(-u Psi(a)) <= exp(-u gamma_E)(3a/4)^(-u/2)`.

This is an exact two-sided asymptotic bound, not a numerical inference.
Five 60-digit quadrature controls check the factorization and remainder at
new a-values but add no theorem authority. The formula has domain a>0;
`Psi(0)=0` remains separate, with continuity at zero by dominated convergence.

One can independently verify existence of the probability clock by the
positive Levy representation

`Psi(a)=integral (1-exp(-at)) nu(t) dt`,
`nu(t)=(2t)^(-1) integral exp(-x-4x^2 t/3) dx`.

For t<=1, `t nu(t)<=1/2`; for t>=1, the Gaussian integral bounds
`nu(t)<=C t^(-3/2)`. Thus `integral min(1,t)nu(t)dt` is finite, which is
the subordinator condition. The original clock is retained rather than
replaced by a one-atom Gamma or stable clock. Subordinating the actual Markov
heat semigroup preserves the normalized state and constants and gives
positivity, including every finite commutative amplification. The divergence
of Psi at infinity implies no atom at zero for positive time.

The variable metric's ordered eigenvalues are bounded above and below by
constant multiples of the flat ones. On the exact flat shell `||n||infinity=k`,
there are `(2k+1)^3-(2k-1)^3=24k^2+2` points and
`k<=|n|<=sqrt(3)k`. Therefore the actual nonzero spectral trace is comparable
to `sum k^(2-u)`: Hilbert trace class holds exactly for u>3. At u=3 the
shell sum is harmonic. Taking the p-th power gives the exact finite-p
Schatten condition `up>3` for p>=1. The constant mode contributes precisely
one to the Hilbert trace, while the normalized volume probability state
exists and is conserved even when that Hilbert trace diverges. No actual
Hilbert trace value or optimal complete entropy constant was computed.

In spectral Sobolev scales, multiplication by this clock has magnitude
comparable to `(1+lambda)^(-u/2)` at high frequency. It is bounded from
H^s_L to H^(s+u)_L and fails every higher gain: for v>u the corresponding
weighted multiplier grows like `lambda^((v-u)/2)`. Smooth ellipticity
identifies the spectral and usual Sobolev scales on this carrier. This proves
exactly u spatial derivatives, not arbitrary spatial smoothing at fixed time.
No L-infinity analytic-action or Campanato hypothesis is inferred from L2.

For real s>0, positivity and Tonelli give
`E[S_u^(-s)]=Gamma(s)^(-1) integral a^(s-1) exp(-u Psi(a)) da`.
At zero, the Laplace transform tends to 1, so the integrand behaves like
`a^(s-1)`; at infinity it is comparable to `a^(s-1-u/2)`. Thus the negative
moment is finite exactly for `0<s<u/2`, and diverges at s=u/2 and above.
This proves the real negative-Mellin range without claiming Fox-H evaluation
or any source-specific Gamma quotient.

## Intrinsic local moment and integral Morse data

The local moment angle is `vartheta=2pi theta`, with period 2pi; the root
has now stated this conversion explicitly. On the actual punctured-polydisc
chart take `q_i=exp(s_i+i vartheta_i)`,
`omega=sum ds_i wedge dvartheta_i`, and
`lambda=sum(s_i-log epsilon)dvartheta_i`.
This is a chosen intrinsic logarithmic Kahler structure, separate from the
ambient pullback tensor. The radius torus has `lambda|L=0`. Choosing a
slightly larger punctured polydisc still satisfying the strict radius guard
gives a chart that radially retracts to L. Hence `pi2(U,L)=0`. More directly,
Stokes makes every disk's area zero; compatibility and positivity exclude
every nonconstant holomorphic disk contained in this chart. This statement
does not exclude disks leaving the chart or prove a Floer comparison.

For the rotation generator `X_i=partial/vartheta_i`, contraction gives
`i_X omega=-ds_i=d(-(s_i-log epsilon))`. Thus the retained convention
`i_X omega=dmu` forces `mu_i=-(s_i-log epsilon)`. With cotangent primitive
`p dalpha` and product primitive `p dalpha-lambda(q)+lambda(qprime)`,
the action graph pulls back to
`sum(p_i+s_i-log epsilon)dalpha_i`. The chosen graph p=mu makes it zero.
The parameter space has dimension 3+6=9, half the ambient dimension 18,
so this is an actual exact Lagrangian embedding. At changed radial values
`(1/7,-2/5,3/4)`, the opposite sign p=+s-log epsilon gives nonzero coefficients
`2(s_i-log epsilon)` and is a concrete exactness falsifier. The cotangent
symplectic convention is `d(p dalpha)`, consistent with the displayed primitive.

For `F=sum cos(vartheta_i)`, the eight critical points have each angle 0 or
pi. Its Hessian is diagonal with entries -1 at 0 and +1 at pi, giving Morse
indices equal to the number of zero angles and ranks `(1,3,3,1)`. On each
oriented circle the two descending arcs carry opposite endpoint signs.
The integral circle differential is zero; the signed tensor differential
on the product is therefore zero. This verifies the actual finite Morse data.
An appropriately small, supported cotangent graph supplies the stated local
Hamiltonian perturbation, with its support still a separate Floer guard.
No closed cyclic correspondence element, Floer chain equivalence, global
response or retained KS target follows from these local facts.

## Bounded recommendation

No counterexample was found to the guarded full metric, weighted spectral,
original-clock, local exact action or finite integral Morse claims. The 21
new cast/guard hostiles were rejected: source/output sorts, extra authority,
scalar-volume metric, branch and coordinate changes, booleans, radius loss,
ingress budget loss, altered clock, nonpositive time and changed primitive
or moment sign. If the radius guard is dropped, epsilon=1 with q-cube phases
`(-1,i,-i)` gives h=0, so the ambient chart itself leaves `(C*)^4`.

The finite native ingress has canonical strings of length<=64 and numerator
magnitude/denominator<=10^6. It is narrower than the quantified rational
radius and real analytic theorems. Physical metric, density normalization,
intrinsic primitive, angular units, operator domains, original law, exact
time thresholds and same-carrier guards must all remain visible.
Accept only these bounded receiver-local results after root adjudication.
Full affine metric/law/trace, named RDIC/global response, complete entropy,
non-Hilbert Campanato, Ricci convergence, Fox-H inversion and Floer/global
standing gates remain open.
