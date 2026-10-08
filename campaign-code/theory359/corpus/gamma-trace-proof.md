# Original Gamma clock: new compact-metric trace and Mellin boundary

This is an advisory written derivation for root adjudication. It uses the exact original clock, not a one-atom Gamma substitute. Parents are frozen in `gamma-trace-question-before-proof.json`. No benchmark or broad parent is discharged.

For a>0 retain

Psi(a) = (1/2) integral_0^infinity e^(-x) log(1 + 3a/(4x^2)) dx.

The identity 1+3a/(4x^2) = (3a/(4x^2))(1+4x^2/(3a)), and integrability of e^(-x)|log x|, give exactly

Psi(a) = (1/2) log(3a/4) + gamma_E + R(a),

R(a) = (1/2) integral_0^infinity e^(-x) log(1+4x^2/(3a)) dx.

Here gamma_E = -integral_0^infinity e^(-x)log x dx. Positivity and log(1+y)<=y yield 0<R(a)<=4/(3a), using integral e^(-x)x^2 dx=2. No asymptotic interchange is needed. In particular, for every fixed u>0 and a>=1,

exp(-u gamma_E) (3a/4)^(-u/2) exp(-4u/(3a))
<= exp(-u Psi(a)) <= exp(-u gamma_E) (3a/4)^(-u/2).

Therefore the two positive functions are comparable to a^(-u/2) at infinity, with explicit constants for fixed u. Psi(0)=0 remains a separate zero sector; the logarithmic formula has domain a>0.

Let L be the nonnegative self-adjoint Laplace–Beltrami operator of an actual smooth compact d-dimensional torus with fixed smooth metric, with constants as kernel, and assume an explicit two-sided comparison with the flat torus Dirichlet form and L2 norm. Min-max then bounds its nonzero eigenvalues above and below by positive constants times the ordered flat eigenvalues. Flat lattice counting implies sum_{k!=0}lambda_k^(-s) is finite exactly when 2s>d. This avoids assuming eigenvalue growth from homotopy, determinant, dimension metadata or a one-way Lipschitz map.

For this actual carrier, the positive operator exp(-u Psi(L)) is Hilbert-space trace class exactly when u>d. More generally it is in Schatten p for finite p>=1 exactly when up>d. The constant mode contributes precisely one to the unnormalized operator trace. At u=d divergence is logarithmic (lattice-shell comparison); u<d also diverges. On the new actual SNC torus d=3 this means trace class exactly when u>3. Its invariant normalized volume state still exists for every u>0: that state and the Hilbert-space operator trace are different receivers.

For the exact original probability clock S_u with Laplace transform exp(-u Psi(a)), positive Tonelli gives, for real s>0,

E[S_u^(-s)] = (1/Gamma(s)) integral_0^infinity a^(s-1) exp(-u Psi(a)) da.

The integral near a=0 is finite because 0<=exp(-u Psi(a))<=1. The infinity comparison above gives finiteness exactly when 0<s<u/2; it diverges at and above s=u/2. There is no atom at zero since exp(-u Psi(a))->0 as a->infinity. This is the actual inner-Mellin convergence strip for negative moments, but it does not evaluate the integral into a Gamma quotient or a Fox-H function. The corresponding Gamma/Fox-H producer remains pending.

The source mechanism 2609.23481v1 expresses negative moments by positive Tonelli and a subordinator Laplace transform; its stable-clock Gamma quotient is source-specific and is not substituted here. Complete-Bernstein closed-form/domain comparisons from 2609.24892v1 require a common declared Hilbert receiver. Campanato results of 2609.22898v1 require bounded analytic action on the actual von Neumann algebra, not only L2 self-adjoint functional calculus. The trace-class result does not infer that latter L-infinity analytic hypothesis, optimal complete entropy, Ricci convergence or an infinite-tower construction.
