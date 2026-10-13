# Independent reopening: compare resolvents before the density unitary

This is a reviewer-derived candidate for root adjudication, not an atlas change.
It uses the actual finite-survival prefix followed by the exact stationary Doob
P-tail, and exactly the massmetric PB forms in the sealed Theory395/398 inputs.

Let H=L2(mu), r_n=dmu_n/dmu, e_n=||r_n-1||infinity<1, and q the fixed closed
PB form. The positive kernel calculation gives, on the common cylinder core,

    alpha_n q <= q_n <= beta_n q,
    alpha_n=(1-e_n)^2/(1+e_n)^5,
    beta_n=(1+e_n)^2/(1-e_n)^5.

Equivalent L2 and graph norms imply that the closures have the same form domain
V as sets of measurable functions. This comparison precedes multiplication by
sqrt(r_n). It does not assert that this multiplication preserves V.

Put a=q+<.,.>_mu, a_n=q_n+<r_n ., .>_mu, and

    c_n=min(alpha_n,1-e_n),
    delta_n=max(1-alpha_n,beta_n-1)+e_n.

The positive kernel bound and Cauchy--Schwarz give
|a_n(v,w)-a(v,w)|<=delta_n ||v||_a ||w||_a. If R_n=(A_n+1)^-1
is regarded temporarily as a bounded operator on the SAME measurable-function
space H, v=R_n f satisfies

    a_n(v,w)=<r_n f,w>_mu,
    ||v||_a <= (1+e_n)/c_n ||f||_H.

For R=(A+1)^-1 and z=R_n f-Rf,

    a(z,w)=<(r_n-1)f,w>_mu+(a-a_n)(v,w).

Testing with z gives the explicit estimate

    ||R_n-R||_(H->H) <= K_n,
    K_n=e_n+delta_n(1+e_n)/c_n.

Now use U_n=sqrt(r_n):L2(mu_n)->H. Set
u_n=max(sqrt(1+e_n)-1,1-sqrt(1-e_n)) and
v_n=max(1/sqrt(1-e_n)-1,1-1/sqrt(1+e_n)). Then

    ||U_n R_n U_n^-1-R||
    <= sqrt((1+e_n)/(1-e_n))*K_n
       +u_n/sqrt(1-e_n)+v_n -> 0.

Thus uniform all-cylinder density/kernel comparison itself suffices for
qualitative norm-resolvent, indeed an explicit O(e_n) bound. Compactness and
the multiplier-energy threshold are unnecessary for this conclusion. The
compactness proof in Theory399 remains valid and gives another proof of its
121/100 sufficient result. This argument does not prove equality of transported
unbounded domains, form-domain invariance under U_n, or derivative/carre bounds.

For the frozen Doob continuation the exact density ratio depends on the first
and final symbols of the prefix. Its already derived uniform error tends to
zero whenever both burn-in and terminal buffers tend to infinity, with no
linear slope requirement. In particular, divergent logarithmic terminal
buffers are eligible. A nondivergent terminal buffer generally retains an
endpoint defect; neither it nor a different continuation is covered.

The receiver distinction is essential: this is the declared PB massmetric
operator. No original PF heat, native physical clock, canonical zeta-state
identification, or changed metric is supplied. The precise root decision is
whether to adopt this consequence now or carry it as a producer-sensitive
reopening. Automatic promotions remain zero.
