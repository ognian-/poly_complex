# Theory343 — a uniform Schur wall and its Fox–Mellin scaling kernel

The actual fixed operator, domain and distribution forces B,Q are those of
Theory342. Necessary inherited heat laws are EB=b0 t^-4(1+O(sqrt(t))),
EQ=q0 t^-3(1+O(sqrt(t))), CBQ=O(t^-3) and
Delta=b0 q0 t^-7(1+O(sqrt(t))), with b0,q0 positive. Constants come from the
fixed metric, cutoff and one relative OR absolute realization; this argument
does not change that operator or claim a metric deformation theorem.

## Uniformity across the singular force-basis wall

For epsilon complex set B_epsilon=epsilon B+Q and Q_epsilon=B. The constant
basis matrix [[epsilon,1],[1,0]] has determinant -1 for every epsilon. Thus
the exterior forcing measure and Delta are EXACTLY unchanged. Its first heat
norm is

    E_epsilon=|epsilon|² EB+EQ+2 Re(epsilon CBQ).

Put F=t^-4(b0|epsilon|²+q0 t). The two diagonal heat remainder terms divided
by F are O(sqrt(t)) uniformly in epsilon. For the cross term, weighted AMGM
gives

    2|epsilon| K t^-3/F <= K sqrt(t)/sqrt(b0 q0).

Therefore E_epsilon/F=1+O(sqrt(t)) with constants INDEPENDENT of epsilon.
Choose a common small-time interval on which this error is <=1/2, invert
the positive denominator, and use the Delta remainder to obtain

    Sigma_epsilon(t)= b0 q0 t^-3/(b0|epsilon|²+q0 t)
                      * (1+O(sqrt(t))).                 (1)

This is a uniform two-parameter asymptotic, unlike the earlier fixed-epsilon
laws. The weighted cross estimate proves it without interchanging the singular
limits. Its scaled profile is

    t^4 Sigma_epsilon ~ b0/(1+u),
    u=b0|epsilon|²/(q0 t).

It describes the crossover |epsilon|² comparable to t. Along epsilon=c t^r,
c nonzero and r>=0, the leading exponent is 3+2r for r<1/2 and 4 for
r>=1/2. At r=1/2 the coefficient is b0 q0/(b0|c|²+q0); above it is b0.
Along these paths the force itself changes with t. The corresponding local
integral threshold is a diagonal-family statement, not a fixed-force Mellin
spectral measure or ordinary spectral exponent of one new operator. At fixed
epsilon the old thresholds 3 (nonzero) and 4 (zero) remain correct.

## A genuine Mellin kernel, with its modeling boundary retained

The crossover kernel kappa(u)=1/(1+u) has

    Mellin(kappa)(w)=Gamma(w)Gamma(1-w), 0<Re(w)<1.        (2)

For real 0<w<1 this follows by substituting v=u/(1+u) in the beta integral;
the beta-gamma identity follows from the product gamma integral, positive
Fubini and polar-simplex change of variables. Absolute domination extends the
identity holomorphically to the strip. Mellin inversion on a vertical line
0<c<1 (the gamma product has exponential decay there) recovers kappa. Thus
kappa is the Fox H_1,1^1,1 macrocell with a=b=0 and both slopes 1. The branch
here is u>0 with its real logarithm; arbitrary complex contours/branches still
need their own convergence and pole-separation data.

This explicitly composes the metric wall with the existing Fox/factorization
line, but ONLY at the leading scaling kernel. The actual full Schur function
is not asserted to equal this Fox H function; the full heat remainders,
metric/cutoff coefficients and large-time contribution have not disappeared.

Let z=b0|epsilon|²/q0>0. The leading model's local moment is

    I_s(z)=b0 integral_0^1 t^(s-4)/(t+z) dt.

For fixed z it is admitted when Re(s)>3; at z=0 admission is Re(s)>4.
For real 3<s<4 substitution t=z u and monotone convergence give

    I_s(z) ~ b0 z^(s-4) Gamma(s-3)Gamma(4-s), z->0+.

At s=4, I_4=b0 log((1+z)/z). Integer moments satisfy
I_(s+1)=b0/(s-3)-z I_s. The receiver computes their exact rational/log
coefficients, not numerical logarithms or actual cutoff integrals.
For real 3<s<4, the difference between the ACTUAL local moment and this
model is lower order than z^(s-4): bound the relative error by C sqrt(t),
split the integral at a fixed small delta, then send z->0 and delta->0.
The model's t>=delta part is bounded, so the singular coefficient survives.
For the actual local moment, choose a fixed common upper endpoint t0 in
the admitted heat interval. On [delta,t0], heat Gram entries are continuous
and the Q norm is strictly positive. For epsilon in a sufficiently small
compact neighborhood of zero the B_epsilon denominator stays uniformly
positive there, so the actual integrals on that interval are bounded. The
same fixed-operator smooth heat premise supplies this compact-interval
control; it must not be replaced by a numerical fit of the leading model.
This conclusion is for the same actual force family and the stated heat
remainder. It does not give the entire Mellin transform as a gamma packet.

## Exact companions and guards

The finite receiver validates the inherited actual-domain packet, epsilon
and its invertible basis, the analytic hypothesis scope and separately
labelled rational model observations. It verifies exact AMGM squares, scaling
collapse, integer moment recurrence and a diagonal nonuniformity separator.
In the latter epsilon²=t and b0=2,q0=3, the true leading model is 2/5 of the
fixed-nonzero-epsilon approximation. The rational b0/q0 diagnostics are NOT
extracted values of the actual Abel cutoff integrals.

No fixed positive Schur measure, arbitrary nonisometric covariance, trace
determinant, Chow producer or benchmark discharge is inferred. The proof
above, exact diagnostic arithmetic and selective Lean kernels carry distinct
authority. Retain the constant basis and joint parameter in any fold or
Fox packet. `automatic_promotions=0`.
