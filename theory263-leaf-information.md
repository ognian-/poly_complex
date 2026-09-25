# Theory263 — the information geometry of prescribed tree leaves

This is a current manual synthesis prompted by the actual S05 retrieval of
`rj-tree-Fisher` and `rj-tree-cumulant`, combined with the newly proved
[leaf-tree factorization](theory263-leaf-trees.md). Both historical contacts
were returned in both frozen search arms: this is not evidence that enlarging
the reviewed registry caused a retrieval gain. It is not claimed as a new
literature theorem. The historical sources are [Work1206](work-1206.md) and
[Work1207](work-1207.md), with their pinned native evidence and implementations;
no historical generator is replayed. Main adjudication remains required and
`automatic_promotions=0`.

## Positive receiver and product law

Let n>=2, let S be a proper subset of [n], put U=[n]\S, u=|U|>=1 and s=|S|.
Every undirected edge of K_n has a strictly positive real weight
`w_e=exp(theta_e)`. The theta_e are independent coordinates; this does not
mean that the random edges within a tree are independent. For trees T with
every prescribed s in S a leaf, use the Gibbs law

    P_theta(T) = exp(sum_(e in T) theta_e) / Z(theta).

Deleting the prescribed leaves gives a tree on U plus one independent
attachment choice A_s in U for each s. The proved weight-preserving bijection
therefore gives

    Z = Z_core * product_(s in S) a_s,
    a_s = sum_(v in U) w_sv,
    P(T_core,(A_s)) = P_core(T_core) * product_s p_(s,A_s),
    p_sv = w_sv/a_s.

The word independent applies to these **factor blocks**: the core tree and
the different leaf attachments. Edges internal to S occur in no such tree;
they are loop directions of this basis matroid, although not graph self-loops.
For u=1, the core is the empty tree with partition 1 and every attachment is
forced. For n=2 the proper-subset assumption excludes the exceptional case
where both vertices are prescribed leaves.

Write psi=log Z. Direct differentiation of this finite positive exponential
sum gives `grad psi=E[X]` and `Hess psi=Cov(X)`, where X is the full K_n edge
indicator vector. Equivalently these are the score covariance/Fisher matrix.
Since

    psi(theta) = log Z_core(theta_core) + sum_s log a_s(theta_s),

the full Hessian, after ordering the edge blocks, is

    H = H_core direct_sum (direct_sum_s [diag(p_s)-p_s p_s^T])
        direct_sum 0_(binom(s,2)).

This is positive semidefinite. All mixed cumulants involving distinct blocks
vanish at every order, by differentiating the displayed sum. Each block-scale
gauge kills every derivative tensor of order at least two; higher tensors
are not asserted to be positive metrics.

For exact evaluation without runtime tree enumeration, choose a grounded
incidence vector b_e for each core edge and the positive definite reduced
Laplacian `L=sum_e w_e b_e b_e^T`. Matrix-tree plus differentiation of log det
gives

    p_e = w_e b_e^T L^-1 b_e,
    (H_core)_ef = delta_ef p_e
                  - w_e w_f (b_e^T L^-1 b_f)^2.

The 0-by-0 determinant is 1 for u=1. This is the inherited transfer identity
instantiated in this named receiver, not a formal substitution of an atlas
node for an executable construction.

## Exact kernel and rank

For an attachment block, strict positivity gives

    a^T [diag(p)-pp^T] a = sum_v p_v (a_v - sum_j p_j a_j)^2.

It vanishes exactly for constant a_v, including the one-element block. Thus
each prescribed leaf contributes exactly one scale-gauge direction and
rank u-1.

For u>=3, a vector a on the core edges is null exactly when the tree sum
`sum_(e in T_core) a_e` is constant on all core trees: its variance is zero,
and every core tree has positive probability. On any triangle a,b,c, attach
all other vertices to a by the same fixed edges. Choosing any two of the
three triangle edges gives three valid core trees. Equality of their sums
forces the three a_e to coincide. Any two incident edges lie in a triangle,
and arbitrary core edges are joined by a chain of such comparisons, so all
a_e are equal. Conversely a constant coefficient has tree sum `(u-1)a`.
For u=2 there is just one core edge, and its entire one-dimensional parameter
space is the same constant gauge. For u=1 there are no core-edge parameters
and **no nonzero core gauge to count**.

Consequently, when u>=2 the exact full kernel is the direct sum of:

- arbitrary coordinates on the binom(s,2) suppressed S-S edges;
- the all-ones vector on the core-edge block;
- one all-ones vector on each of the s disjoint attachment blocks.

These supports are disjoint and nonempty. Therefore

    nullity H = binom(s,2)+1+s,
    rank H = binom(u,2)-1+s(u-1)                  (u>=2).

When u=1 the tree is the unique star, so H=0 on all binom(n,2) edge
parameters. Empty S is allowed: for u=n>=3 the rank is binom(n,2)-1, and for
n=u=2 it is 0. In particular no negative rank arises from erroneously
substituting u=1 into the first formula.

This also gives exact global identifiability within the positive chart.
Two edge-log parameter vectors define the same tree law iff their difference
belongs to this kernel: equality of probabilities makes the difference of
their tree sums constant, and the independent choices/triangle exchanges
give exactly the gauges above. Thus the Fisher form is positive definite on
the corresponding parameter quotient, not on graph vertices.

## Different receiver: vertex-product weights

Do not retain the independent-edge rank after specializing
`w_ab=x_a x_b`, `x_v=exp(eta_v)>0`. The leaf-tree polynomial becomes

    Z = (product_v x_v) (sum_(v in U) x_v)^(n-2),
    psi = sum_v eta_v + (n-2) log(sum_(v in U) exp eta_v).

Hence its Hessian in vertex-log coordinates is zero on S and
`(n-2)[diag(q)-qq^T]` on U, with q_v=x_v/sum_U x. Its rank is u-1 when
n>2, and 0 when n=2; this includes rank0 at u=1. The affine log-parameter
map `theta_ab=eta_a+eta_b` also gives this as `B^T H B` without an acceleration
term. For n=4,S empty the edge rank5 drops to vertex rank3; for n=5,|S|=2
it drops from6 to2. This loss is parameter identification, not a failure of
the product law in its original coordinates.

## Independent exact checks and boundaries

[The bounded implementation](apoly/theory263_leaf_information.py) evaluates
the Laplacian/attachment formula over rational weights for 2<=n<=10. Its
independent checker lists edge subsets of size n-1 and uses union-find for
2<=n<=6; it does not use the factorization, the predecessor's Pruefer routine,
or the old information generator. It compares partition, full mean, full
covariance and exact rational rank. The full nullspace basis is also checked
by exact matrix multiplication and independent rank.

The [tests](tests/test_theory263_leaf_information.py) cover all 56 proper leaf
sets for n=2..5, a six-vertex case, u=1/u=2/empty-S, normalized probability
factorization, third mixed cumulants and gauge contractions, finite gauge
invariance, and the vertex-log pullback. Ten tests pass. The
[receipt](theory263-leaf-information.json) records nine representative exact
panels, including rank0, and pins the source/search/code/argument bytes.

Zero and signed weights are valid polynomial specializations of the earlier
tree identity but outside this strictly positive full-support chart. Zero
weights can support a boundary probability law with smaller rank: a triangle
with one zero edge has only one positive-mass tree. Signed triangle weights
2,3,-1 have tree masses6,-2,-3 and positive partition1, which still does not
make those masses probabilities. Both cases are rejected by this information
constructor. The theorem does not treat arbitrary graphs, coupled edge
coordinates, signed Pluecker coefficients, tropical circuit equivalence,
Kahler geometric realization, or singular-boundary information limits.

No atlas/grammar publisher is changed and no formal proof is claimed. The
new result is the receiver-local product, exact nullspace/rank and parameter
specialization argument above; the finite checks are supporting evidence,
not a replacement for those proofs.
