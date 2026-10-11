# An unbounded entangled normal family with exact whole-clock entropy balance

Advisory Theory376 scoped construction. This is a NEW explicit block
receiver with the ORIGINAL whole exponent Psi. It is not a claimed map
onto original81 or the ambient matched-face generator. It supplies a
strictly larger endpoint test class than bounded scalar/product states.

Let N=l-infinity(N>=1) tensor M2_ancilla tensor M2_system, with finite
normalized trace tau=sum_(j>=1) 2^(-j) tr2 tensor tr2. Let E average only
the system M2, retaining the classical block and the quantum ancilla.
In block j define base L_j=lambda_j(Id-E_system), lambda_j=exp(j).
The direct-sum symmetric normal Markov semigroup is conservative, and its
whole subordination has decay r_j(t)=exp(-t Psi(lambda_j)) on the
system-centered part. All functional calculus is on this specified direct
sum, rather than a fictitious original81 spectrum.

Let P be the rank-one Bell projection in M2 tensor M2 and H=4P-I4. Its
normalized trace is zero, its eigenvalues are 3,-1,-1,-1, and E(H)=0.
Fix 1/3<eta<1 and define

    v_j=1/(zeta(2)j²), a_j=2^j/(zeta(2)j²),
    sigma_j=a_j I4,
    rho_j(t)=a_j[I4+eta r_j(t)H].                        (1)

These are positive normal L1 densities with tau(rho)=tau(sigma)=1 and
E(rho)=sigma. Sigma is faithful, unbounded, outside L2, and has infinite
absolute tau-entropy: the latter sum has terms asymptotic to a positive
constant/j. Rho has the same obstructions. There is no subtraction of
two infinite absolute entropies in the following conditional calculation.

For eta>1/3, each initial 4-by-4 block is entangled across ancilla/system:
the partial transpose of P has eigenvalue -1/2, so the partial transpose
of I+eta(4P-I) has minimum 1-3eta<0. This is an actual entanglement test,
not a noncommuting scalar analogy.

## Exact relative entropy and whole-jump form

Put

    F(z)=[(1+3z)log(1+3z)+3(1-z)log(1-z)]/4,
    F'(z)=3/4 log[(1+3z)/(1-z)].

The normal relative entropy disintegrates exactly as

    D(rho(t)||sigma)=sum_j v_j F(eta r_j(t))<infinity.   (2)

This can be established first on finitely many central blocks and then by
normal monotone direct-sum additivity. Scalar homogeneity cancels a_j in
the log ratio before summing, so no infinite-entropy cancellation is used.

The exact original Levy representation has
Psi(lambda)=integral_(s>0)(1-exp(-s lambda))nu(ds). In block j the heat
jump changes zH into exp(-s lambda_j)zH. The actual entropy-production
integrand, paired with log rho-log sigma, is therefore

    I_j(t)=Psi(lambda_j) z_j(t)F'(z_j(t)),
    z_j(t)=eta exp(-t Psi(lambda_j)).                    (3)

This is the WHOLE nonlocal integral, since (1-exp(-s lambda_j)) is
integrated over all s with the exact nu. Every term is nonnegative. Direct
differentiation of the finite-dimensional F gives

    F(eta r_j(T))+integral_0^T I_j(t)dt=F(eta).

Multiply by v_j and apply Tonelli to the nonnegative energies. Since
sum v_j=1, (2) yields the exact unbounded entangled endpoint identity

    D(rho(T)||sigma)+integral_0^T sum_j v_j I_j(t)dt
       =D(rho(0)||sigma)=F(eta).                        (4)

In particular there is no endpoint entropy/energy defect for this family.
The instantaneous energy at t=0 is infinite: Psi(exp(j)) is comparable
to j/2 for large j by the original logarithmic asymptotic, so its sum
against j^(-2) diverges. Nevertheless the time-integrated energy in (4)
is finite, and for every t>0 the exponential r_j(t) gives finite energy.
This is a useful hostile to imposing finite initial energy as a necessary
condition for an integrated entropy equality.

## A reference-preserving approximation with two explicit error bounds

Let rho^(J) agree with rho on blocks j<=J and equal sigma on the remaining
blocks. Every approximant keeps EXACTLY the same reference sigma and E.
Both its conditional entropy and integrated energy increase to those in
(4), and separately

    0<=D(rho(t)||sigma)-D(rho^(J)(t)||sigma)
         <=F(eta)/(zeta(2)J),
    0<=integral_0^T [I(rho(t))-I(rho^(J)(t))]dt
         <=F(eta)/(zeta(2)J).

Thus the missing endpoint and energy convergence operands are both
constructively supplied for this unbounded normal entangled family. An
L2 core claim is still false: sigma and rho remain outside L2, and this
proof uses normal direct sums and positive entropy contributions instead.

Original81, ambient fullB/weighted torus, matched-H1 histories and general
unbounded normal states require their actual generator/reference/core
maps. This example does not close those broader questions. A map from
this block receiver would have to realize the unbounded lambda_j spectrum,
the preserved block/ancilla expectation, normal state and the exact
relative-entropy limits, which are distinct named producer obligations.
