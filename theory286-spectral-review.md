# Theory286 spectral — independent mathematical reconstruction

Reviewer: the Hodge/cycles lane, not the spectral author. Advisory review;
`automatic_promotions=0`. Scope and hostiles were frozen in the design
receipt before review experiments. The author's files were not modified.

Verdict: accept the quantitative finite-window theorem with explicit
integer-radius and positive-noise optimization guards below. No substantive
inequality, orientation, or receiver error was found.

## Operator and scalar proof

In the inherited regular representation, ||B||<=||L||+c and
||L||<=4+2sqrt(3)<=8, since the off-diagonal monomial is unitary.
Thus both declared M bounds are legitimate upper bounds for ||B*B||.
No finite matrix or quotient is used to establish this norm inequality.

For heat, independently forming 2 A(t/2)-A(t)-x gives
[3-4 exp(-tx/2)+exp(-tx)-tx]/t. Its numerator derivative in a=tx is
-(1-exp(-a/2))^2. Integrating the all-a>=0 estimate
0<=1-exp(-a/2)<=a/2 proves the coefficient 1/12 and negative remainder
sign. For resolvent, direct common-denominator reduction gives
-t^2 x^3/[2(1+tx/2)(1+tx)]. Positivity bounds the denominator below
by two, proving coefficient 1/2. Functional calculus applies on the
entire spectrum [0,M]. These are all-positive-time proofs, not bounded
tests extrapolated to a theorem.

The two first-order bounds likewise follow from the integral heat
remainder and tx^2/(1+tx). Every error bound in the note is in operator
norm before applying the addressed coefficient functional.

## Measurement error and finite-query recovery

The functional T -> tau(v^-1 T12) has norm at most one: taking a matrix
corner, multiplying by a unitary, and applying the normalized trace are
all contractions. With raw heat/resolvent observations, the two-time
coefficients are -4/t and +1/t, because the off-diagonal identity corner
is zero. Thus 5 eta/t is correct for deterministic absolute complex
errors at both times; no independence or cancellation of measurement
errors is assumed. If eta instead measured an already divided response,
this would be a different model.

All five exact response addresses lie in the radius R+1 ball whenever
|w|<=R. For nonnegative INTEGER R its cardinality is 2*3^(R+1)-1.
The measured center has modulus at least 4c-delta, and every competitor
at most c+delta. Therefore delta<3c/2 proves a unique maximizer even
against correlated/adversarial errors. The strict inequality is essential:
at equality two adversarially adjusted coefficients may tie. Dividing the
center by 4c yields error delta/(4c), exactly as claimed. This recovers an
un-normalized phase estimate; no unjustified unit-circle normalization
bound is included.

The cost is TWO times the ball cardinality in raw addressed observations,
not five unlocated coefficients and not constant-query unknown-support
recovery. Finite positive-time coefficients need not vanish far away;
the proof only needs uniform norm control, so it does not inherit a false
exact-blindness theorem from first-order coefficients.

For eta>0 the derivative of t^2 M^3/12+5 eta/t has its unique positive
zero at t^3=30 eta/M^3. Substitution gives the explicit minimum
30^(2/3) M eta^(2/3)/4. The first-order balance is proportional to
M sqrt(eta). For eta=0 the infimum is approached as t decreases to zero;
there is no positive minimizing time. A real-valued radius bound should
be replaced by its integer floor before using the exact ball count.
These two harmless scope conventions should remain explicit downstream.

## Tails and computational authority

Taylor's scalar Lagrange remainder for exp(-a), a>=0, is at most
a^(N+1)/(N+1)!, because the derivative has magnitude at most one on
[0,a]. The finite geometric identity for (1+a)^-1 has remainder
(-a)^(N+1)/(1+a), so the stated bound a^(N+1) holds at every a>=0.
An infinite geometric-convergence conclusion would additionally need
tM<1; the note only claims a finite truncation bound and does not make
that invalid extrapolation. Dividing by t gives each individual A_F
approximation bound. Any combined Richardson polynomial truncation must
retain its -4/t,+1/t weights too; the note's main analytic bound does not
depend on such a truncation.

The companion's degree-two Richardson expression cancels exactly in the
group ring, but this is not analytic exactness. Its factors 1/2 and 1 are
the respective heat and resolvent degree-two Taylor coefficients. The
bounded census contains all 53 reduced words of length<=3, c=1,2, and
alpha=+/-1, hence 212 cases. It does not test all complex phases or
implement analytic heat measurements; the written all-phase theorem
does not rely on that finite census.

I replayed all 212 cases with the installer intercepted in memory, so
the author's receipt was not rewritten. Independently reconstructed the
resolvent formula and optimizer; checked ball counts for radii0..5 and
finite geometric identities for degrees0..11. All passed in the audited
SymPy runtime. Source/proof/code digests are in the review JSON. No new
external paper was required: the added scalar inequalities were proved
here, while the free adjacency norm and addressed response are inherited
necessary inputs. The reviewer does not promote atlas entries or close
global benchmark obligations.
