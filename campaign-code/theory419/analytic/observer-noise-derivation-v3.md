# Observer correction: image units and three distinct noise events

This append-only correction preserves the v1 and v2 evidence and explicitly
rejects their claimed image guarantee for the original raw-coordinate event.
The original declared Gaussian Fisher matrices remain valid pointwise matrices.
The receiver is the four original log-Laplace observations at 1/4, 1/2, 1, 2,
at the inherited Euler-sheared center theta0 = (5/2, 3/4, 2, 2). Let F0 = F(theta0),
J0 = DF(theta0), and A = J0 inverse. The new code encloses the actual J0 and A,
using the full certified Jacobian from Theory412, at 240-bit Arb precision.

The Theory417 uniform Hessian argument gives H = 640 on the outer chart and
||A||infinity < N = 16623. Thus, on the closed parameter box of radius

    r = 1/(32 N H) = 1/340439040,

the preconditioned fixed-point map has contraction at most q = 16 N H r = 1/2.
To see the constants, a Hessian entry bound H in four coordinates gives a
Jacobian row-sum variation at most 16 H ||h||infinity. Multiplying by A gives
16 N H ||h||infinity. For observations y = F0 + epsilon, use

    T(h) = A epsilon - A(F(theta0+h) - F0 - J0 h).

If ||A epsilon||infinity <= r/2, T maps the radius-r box into itself and is a
contraction. Its unique fixed point satisfies F(theta0+h) = y and

    ||h||infinity <= 2 ||A epsilon||infinity.

The sufficient raw-coordinate condition is therefore

    ||epsilon||infinity <= r/(2N) = 1/11318236323840,

not ||epsilon||infinity <= r/2. This was the units error in v2. The inherited
Hessian proof and its domain remain premises; this correction does not add a
formal proof or a global inverse claim.

## Explicit original rejection

For the original independent Gaussian errors, the standard deviations are
either (1,2,3,4) times 10^-14 or (4,1,2,3) times 10^-14. Both original common
boxes used eta = 6 max sigma = 2.4 times 10^-13, which exceeds r/(2N).
The sharper anisotropic boxes |epsilon_j| <= 6 sigma_j also fail the sufficient
image condition: exact row support-function bounds give

| Standard deviation order | max_i 6 sum_j abs(A_ij) sigma_j | Required r/2 |
| --- | --- | --- |
| (1,2,3,4) | 2.1562255323495051 times 10^-9 | 1.4686917 times 10^-9 |
| (4,1,2,3) | 2.0903083750319440 times 10^-9 | 1.4686917 times 10^-9 |

The JSON retains certified intervals and rational hostile vectors, with signs
chosen from the second row of A. Each hostile vector belongs to both the
original common box and its anisotropic box, but its second preconditioned
coordinate exceeds r/2. This disproves the claimed implication from either
old event to the certified image condition. It does not prove that the
nonlinear inverse fails outside this sufficient image region.

## New event, same original covariance

For epsilon distributed as the original independent centered Gaussian errors,
Z = A epsilon is centered Gaussian with covariance A Sigma A transpose. Its
four coordinates generally are correlated. For each coordinate let

    s_i^2 = sum_j A_ij^2 sigma_j^2.

The code encloses each s_i and chooses explicit rational rho_i >= 6 s_i by
outward rounding to a denominator of 10^30. For each of the two original
covariances it verifies max rho_i < r/2. The maxima are respectively

    1236272763914334576761 / 10^30,
    294275032035684330051 / (25 times 10^28).

These are approximately 1.236273 times 10^-9 and 1.177101 times 10^-9.
Define the new event E_A by all four inequalities |Z_i| <= rho_i. For a centered
Gaussian coordinate, the two-sided Chernoff bound gives

    P(|Z_i| > rho_i) <= 2 exp(-rho_i^2/(2 s_i^2)) <= 2 exp(-18).

The union bound therefore gives P(E_A complement) <= 8 exp(-18), approximately
1.218399 times 10^-7. Independence of the transformed coordinates is not
required. On E_A the contraction theorem yields

    ||theta_hat - theta0||infinity <= 2 max_i rho_i < r.

This is a different event from either original raw-coordinate event. It
rescues a probability statement for the same covariance without repairing
the rejected implication or reusing the old raw error estimate 2 N eta.

The truth in this probability statement is exactly theta0 and the observations
are F(theta0) + epsilon. For another true parameter theta*, the sufficient
condition is instead

    ||A(F(theta*) - F0)||infinity + ||A epsilon||infinity <= r/2.

An explicit remaining image margin is therefore required. The full r/2 noise
budget is not available uniformly at arbitrary nearby truth. Likewise the
Fisher matrix J0 transpose Sigma inverse J0 is pointwise at theta0.

## Separately changed smaller-noise receiver

For an elementary raw-coordinate event, the code also constructs a changed
receiver with each original sigma divided by 40, so max sigma = 10^-15. Its
covariance is Sigma/1600 and its Fisher matrix is exactly 1600 times the
original Fisher matrix. With eta_small = 6 times 10^-15 it checks

    N eta_small = 49869/500000000000000 < r/2.

Thus the common raw event ||epsilon||infinity <= eta_small has failure
probability at most 8 exp(-18) and parameter error at most 2 N eta_small,
again at theta0. This explicitly changes the noise model and does not replace
the original receiver. Positive leading principal minors of both original
and changed Fisher matrices are certified with outward intervals.

## Scope and propagation

The qualification applies to observer and metric consumers in test ordinals
8, 13, 14, 35, 41, 49, 64, 65, 70, including their full literal, source and
discovery joins. Original questions, completion predicates and other family
results are retained. No density Fisher/score/RKHS identification, geometric
polarization comparison, Mellin-to-original-observer adapter, global inverse,
native executable admission, or formal proof follows. The reviewer identified
the error independently; root remains the sole adjudication boundary, with
automatic_promotions = 0.
