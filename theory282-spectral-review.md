# Theory282 spectral receiver — independent review

Advisory verdict: accept the displayed guarded receiver mathematics. No
blocking normalization, spectral-law, heat-prefactor or determinant defect
was found. Root owns admission; `automatic_promotions=0`. This review imports
no author campaign module and does not rerun its experiment.

The four independent forward branches give `h=(z-3h)^-1` and
`G=(z-4h)^-1=h/(1-h^2)`. The branch `h~1/z` fixes the resolvent sheet.
Stieltjes inversion yields exactly `2 sqrt(12-x^2)/(pi(16-x^2))` on
`[-2sqrt(3),2sqrt(3)]`; its total mass is one. Apparent denominator zeros at
`x=+/-4` do not produce poles on this resolvent branch. The compact support
and positive gap `4-2sqrt(3)` are genuine free-tree data, not abelianization.
The primary [Bauerschmidt–Huang–Yau PDF](https://arxiv.org/pdf/1609.09052)
is accessible; the author's HTML URL did not load during this review.

For a scalar spectral value `u>0`, the matrix characteristic polynomial is
`lambda^2-(2u^2+c^2)lambda+u^4`. Both displayed eigenvalue branches are
positive; differentiating gives `2u +/- 2cu/sqrt(4u^2+c^2)`, positive for
both signs. Half the two pushforwards is the correct normalized matrix trace.
Thus the log determinant is `2 tau log L`, not `4 tau log L`; the latter
would use the unnormalized matrix trace. Integrating `G dz` in the h variable
gives `-log h-log(1-h^2)` with the correct constant at infinity, hence
`log det=2 log(27/8)` and `det=729/64`. The moment `20+c^2/2` and addressed
corner distinction `20` versus `20+c^2` are also correctly normalized.
Invertibility of the triangular B follows from invertibility of L, so this
particular two-term chain has zero homology; group homology is not inferred.

At the upper x endpoint, the density coefficient is
`sqrt(2a)/(2pi)` because `16-a^2=4`. On the lower eigenvalue branch the
positive derivative `k` converts the edge density by `k^-3/2`; the matrix
trace contributes another factor one-half. Watson/Laplace endpoint scaling
then gives exactly the printed heat prefactor. The c=0 edge collision
requires both branches and doubles it. No finite-time error bound uniform
in c is part of this asymptotic statement.

Since the spectrum of Delta lies in a compact positive interval,
`exp(-z log lambda)` and all z derivatives have compact-uniform integrable
bounds. Therefore the spectral zeta is entire. Fubini applies to heat Mellin
for `Re z>0`; subsequent poles come from Gamma at nonpositive integers and
have the printed signed moment residues. Positive moments prevent accidental
cancellation there. No finite Gamma-ratio or Fox-H packet follows merely
from this Mellin identity.

For a connected finite four-regular graph, the constant block has eigenvalues
`0,c^2`, and every nonconstant block contributes `u^4`. Matrix-tree therefore
gives `pdet Delta=c^2(N trees)^4`, with kernel mass `1/(2N)`. The primary
[Lyons paper, Theorem 2.1, p. 305](https://rdlyons.pages.iu.edu/pdf/trent-published.pdf)
requires finite connected graphs of bounded average degree and a random
weak limit on infinite rooted graphs. Supplied four-regular graphs with
girth tending to infinity satisfy these hypotheses. Their tree entropy limit
is `log(27/8)`; dividing the log pseudodeterminant by `2N` gives the displayed
limit. No tower is constructed, and no general matrix determinant
approximation theorem has been smuggled in. Exact finite moments under the
girth condition are a separate polynomial/walk statement and alone would
not justify the logarithmic limit.

The independent helper uses raw word enumeration (87,381 words through
length eight) and Cayley–Hamilton power-trace recurrence, instead of the
author's radial/polynomial matrix implementation. It checks all twenty
`c=1..4,p=0..4` moment values, including the constructor's c=4 and p=4
boundaries; twelve coincide with the author's frozen reported panel. Four
finite checks include both K5 and the bipartite hostile K4,4. Separate exact
checks verify the characteristic polynomial and resolvent primitive.

One first review attempt passed the exact stages but failed this reviewer's
optional 3% finite-time heat diagnostic at `t=2000,c=2`. That failed attempt
and its original frozen design/helper remain. A read-only c=1 diagnostic
confirmed the exact derivative and gave ratio `0.985345...`. A separately
versioned second review at `t=20000` passed, giving ratios `0.998503...`
and `0.995311...` for c=1,2. This is a finite-time tolerance correction,
not an author proof correction or a fitted asymptotic claim. Both complete
review executions and the intervening diagnostic are disclosed. Numerical
mass/log/heat checks supplement the written proof and remain diagnostics.

No infinite functional calculus, heat limit, supplied cover tower or general
determinant theorem was executed by the checker. The finite checks and
written analytic reconstruction have distinct authority classes.
