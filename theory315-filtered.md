# Theory315 — an actual spectral receiver for bracket memory

Theory314's Grushin vector fields now receive an analytic operator, measure
and domain. This is a direct separated-variable construction, not a claim
that the general singular groupoid calculus has been implemented.

On R_x times the circle R/(2pi Z)_y use measure dx dy/(2pi), X=partial_x,
Y=x partial_y and Z=partial_y. For epsilon>=0 take the closure of

    q_epsilon(f)=||Xf||²+||Yf||²+epsilon²||Zf||²

initially on C_c-infinity, and its nonnegative Friedrichs operator

    L_epsilon=-partial_x²-(x²+epsilon²)partial_y².

The vector fields are skew-symmetric on the core. Closability follows from
closedness of their distributional graph closures: if f_j->0 and each
derivative converges in L2, integration by parts against core tests makes
each limit zero. The closed form supplies the declared self-adjoint domain.
Fourier expansion in y is unitary; the form is the orthogonal sum of

    -d_x²+n²x²+epsilon²n², n in Z.

For n!=0 these are harmonic oscillators. Scaling x by sqrt(|n|) and using
Hermite polynomials gives a complete orthogonal eigenbasis with eigenvalues

    lambda_(n,k)=|n|(2k+1)+epsilon²n², k>=0.

The Hermite basis is complete by the usual Gaussian-polynomial density
argument (or the standard self-adjoint oscillator theorem). Thirty exact
differential identities independently test the displayed normalization.
The n=0 summand is the free real-line Laplacian: it has continuous spectrum
[0,infinity), no L2 zero eigenvector, and is unchanged by epsilon. Thus the
FULL cylinder does not have compact resolvent or a finite heat trace.

On the closed reducing subspace of zero y-average, the spectrum is discrete,
with compact resolvent, since only finitely many n,k lie below any fixed
energy. At epsilon=0 the multiplicity at positive integer lambda equals
twice the number of odd positive divisors of lambda. Its actual heat trace is

    2 sum_(n>=1) exp(-s*n-s*epsilon²*n²)/(1-exp(-2*s*n)), s>0.

Convergence follows by comparison with
2 sum exp(-sn)/(1-exp(-2s)). This receiver has a genuine heat observer;
retaining only the rank of Y evaluated at x=0 would erase it.

There is even a quantitative deformation statement with no unstated
operator-domain identification. The eigenvectors are independent of epsilon.
For a=lambda_(n,k)(0)+1>=|n|, the resolvent difference on that eigenvector is

    epsilon² n²/[a(a+epsilon² n²)] <= epsilon².

It is zero on n=0. Orthogonal decomposition therefore proves, on the full
Hilbert space,

    ||(L_epsilon+1)^-1-(L_0+1)^-1|| <= epsilon².

The bound concerns norm-resolvent convergence for the declared family; it
does not assert norm convergence of the unbounded operators, a Ricci flow,
or preservation of every approach-kernel datum. In fact epsilon Z is an
additional direction for epsilon>0, whereas [X,Y]=Z already records its
bracket origin at epsilon=0. The operator and the filtered geometric carrier
are related but are not identical invariants. Forgetting the zero Fourier
channel, the measure, or the boundary conditions changes the claim.
