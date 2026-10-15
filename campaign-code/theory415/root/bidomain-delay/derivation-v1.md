# Delayed positivity on the actual Work2 bidomain receiver

This new candidate addresses the actual81-by81 rational B from the integral
lane. It changes no conductance, coordinate-positive cone or matrix. The
prospective question and actual atlas query were saved before implementation.
The query returned related classical entropy and RDIC records; it is not an
exhaustive absence test, and it did not contain the unpublished new B result.
This is an internal cross-line construction with zero protected source credit.

Write Li for the transported original-conductance Laplacian and Le for the
uniform Laplacian on the same actual graph. The conductances are1,36/25,49/25,
up to the signed Poincare-dual permutation. Thus

    Li-Le = boundary (conductance-I) boundary^T >= 0.

The actual Le has eigenvalues0,3,6,9,12 with multiplicities1,8,24,32,16.
The exact characteristic polynomial checks the named graph; equivalently
it is the Cartesian fourth power of the three-cycle. In particular
Le >= 3(I-Pi), where Pi is the matrix all of whose entries are1/81.

The primary proved minimum-energy identity, on this same receiver, gives

    x^T B x = min_y ((x-y)^T Li(x-y) + y^T Le y)
             >= min_y ((x-y)^T Le(x-y) + y^T Le y)
              = (1/2) x^T Le x.

The final identity follows by completing the square at y=x/2; constants
cause no difficulty. Hence B >= (3/2)(I-Pi). B is symmetric and B Pi=0, so
its spectral theorem gives

    ||exp(-tB)-Pi||_2 <= exp(-3t/2).

Applying this operator between the projected coordinate vectors, each of
norm sqrt(80/81), yields the entrywise bound

    |exp(-tB)[i,j] - 1/81| <= (80/81) exp(-3t/2).

Consequently K_t=exp(-tB) has strictly positive entries for
t>(2/3)log80. Every t>=3 satisfies this sufficient condition. No floating
point hypothesis is needed: the partial Taylor sum through degree10 proves
exp(9/2)>80 with exact rational arithmetic. Independent Arb enclosures in
the probe display bounds at t=3,4,7/2. The exact Schur operator is checked
against the saved B on an80-column mean-zero basis as a necessary input to
this new result. Two preliminary runs failed on Sage API spelling before
completion; their logs remain, and only the third run supplies the PASS.

K_t preserves constants and total mass. For t>=3 it is therefore a doubly
stochastic Markov operator on the original coordinate cone, even though the
continuous family is not a Markov semigroup for all t>=0. The old exact
positive off-diagonal B entry remains a short-time hostile. At time2 the
present lower bound is negative: that is an inconclusive sufficient bound,
not a proof of a negative heat entry at time2 or a sharp positivity threshold.

Put alpha(t)=80 exp(-3t/2) and ell(t)=1-alpha(t). Then

    K_t = ell(t) Pi + alpha(t) R_t,

where R_t is doubly stochastic and entrywise nonnegative for t>=3. For any
probability column p, relative entropy to the uniform law satisfies

    D(K_t p || uniform) <= alpha(t) D(p || uniform).

Convexity gives the first mixture inequality and the log-sum inequality for
a stochastic matrix gives D(R_t p || uniform)<=D(p || uniform). The claim
includes zero coordinates by0log0=0. For a fixed sampling interval tau>=3,
the actual chain K_tau^m=exp(-m tau B) therefore has contraction factor
alpha(tau)^m and D(K_tau^m p || uniform)<=alpha(tau)^m log81. Its output
density relative to uniform lies between ell(t) and1+alpha(t).

This supplies a concrete sampled-time entropy construction on the previously
non-Markov bidomain receiver and a real comparison point for the classical
Gamma--Haar minorization mechanism. It does not establish instantaneous
entropy production for -B, all-time cone positivity, a sharp delay, a
continuous physical clock, or an identification with the cable/PF/UHF state.
The distinction between a sampled Markov chain and a Markov generator is an
essential guard, not a discarded counterexample.

The next question is to compute tighter actual entrywise positivity bounds,
compare the retained uniform state with the requested RDIC/PF state through
an explicit map, and test whether the sampled construction survives a changed
allowed conductance or actual graph refinement. No such comparison follows
solely from the finite spectral gap.
