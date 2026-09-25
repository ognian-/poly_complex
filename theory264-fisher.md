# Statistical folds retain a conditional-information residual

Authority: mathematical proof below, exact finite rational checker; not a
kernel-checked manifold theorem. This develops the Theory263 positive tree
factorization, not a claim to invent the Fisher data-processing inequality.

Let a finite support X have positive base masses c_x, feature vectors T_x in
R^d, and p_theta(x)=c_x exp(theta.T_x)/Z(theta). For a fixed, deterministic
surjection q:X→Y, put mu_y=E[T|q=y]. Differentiating the finite sum gives
the coarse score mu_y−E[T]. Therefore

    I_X = Cov(T) = Cov(E[T|Y]) + E[Cov(T|Y)] = I_Y + R_q.

The residual is positive semidefinite. More sharply, for any v,

    v^T R_q v = sum_y p(y) Var(v.T | y).

Strict positivity proves that its kernel is exactly the orthogonal
complement of the span of T_x−T_x' with q(x)=q(x'). Thus the loss rank is
independent of the positive weights and computable by rational linear
algebra when the features are rational. Full information survives precisely
when T is constant on each fibre. For a restricted parameter map
theta=theta0+L eta, replace R_q by L^T R_q L: losslessness means L^T T is
constant on each fibre. In this case the conditional law on a fibre is
independent of eta, so its retained reference distribution reconstructs the
whole restricted family from the marginal. A quadratic residual alone does
not reconstruct those distributions.

For X→Y→Z, conditional expectation is a nested projection. Applying total
covariance twice proves R_(X→Z)=R_(X→Y)+R_(Y→Z), where the second term is
computed from the intermediate score, not arbitrarily reparametrized
features. The exact checker evaluates this at a specified positive point;
the theorem applies throughout the finite exponential-family chart.
Lengths of parameter curves computed from coarse Fisher information cannot
increase. This is NOT Theory263's shortest-path metric on folded sample
points: the parameter and sample spaces have different types.

## Leaf-tree consequence and exact rank

Theory263's law is the product of a weighted core spanning-tree law and
independent categorical attachments. A fold retaining complete selected
blocks and forgetting the others has loss exactly the forgotten covariance
blocks. Its loss rank is the sum of their ranks: a forgotten attachment to
u core vertices contributes u−1; a forgotten nontrivial complete core
contributes binomial(u,2)−1. The u=1 deterministic case contributes zero.
The original gauges and suppressed leaf-leaf edge axes remain null.

The exact n=5, two-prescribed-leaf witness has 27 trees and full edge-chart
Fisher rank 6. Forgetting one attachment leaves rank 4 with residual rank 2.
This is an actual fold of probability objects, not a comparison of numerical
profiles. Arbitrary folds need not have additive ranks: the scalar features
0,1,2 with uniform mass, grouping the first two, have full, coarse and loss
ranks all 1. Positive factorized weights do not justify a parameter-rank
drop without an explicit parameter map.

## Search and reopening

`FiniteExponentialStatisticInput` supplies masses, features and fibre labels.
The native output retains both the marginal Fisher form and conditional
residual; zero/signed masses and malformed parameter data are rejected.
A supplied tropical flag fibre can use this receiver only after its finite
support, positive law, parameter map and statistic are constructed. No
arbitrary flag fibre, Ricci convergence or categorical Kähler conjecture is
claimed. For AC, a statistic on a bounded move graph may lose local search
information; this theorem is not a path-lifting theorem or AC obstruction.

## Source-native Plücker specialization

The inspected codimension-one formula in mirrored `2609.26525`,
`main.tex:677–723`, gives p_T=epsilon_T product_v q_hat(v)^(deg_T(v)−1)
on the source's linear L^S(X) chart. Over C with every q nonzero, take
x_v=|q_hat(v)|². Squared Plücker masses differ from the positive tree
edge-weight masses w_uv=x_u x_v by the single common factor product_v x_v.
Normalization cancels it. This supplies an actual guarded statistical
receiver for that source formula, not an inference from the paper's title.

The q=(1,2,3,5), n=4, S={first vertex} pilot has nine supported trees,
squared-coordinate normalizer1444 and vertex-log Fisher rank2. The checker
enumerates edge subsets and computes degree monomials independently of the
source's Prüfer argument. Projective rescaling cancels, but signs and phases
are deliberately lost. Recovering the Plücker point requires that residual
data; a probability measure alone is not a geometric reconstruction.
