# The actual reduced CM tower has a nonzero solid comparison defect

Candidate for independent reconstruction. This addresses the actual modulo3
source with its valuation topology. It does not identify a full Ainf analytic
ring, nor lift a solid tensor comparison through all3-adic layers.

Keep R=O_(C3)^flat, m its positive-valuation ideal, k=R/m, and the two actual
Theory384 rows J_(s,j) with thresholds beta_(s,j) tending to finite attained
alpha_j. Give R and each ideal their valuation topologies, give R/J_s its
quotient topology (discrete), and take their associated condensed abelian
groups, denoted with underlines below. All cardinal bounds may be chosen
large enough for these objects and the countable diagrams.

These are solid abelian groups. Indeed a complete valuation ideal is the
inverse limit of its discrete quotients by any sequence of principal ideals
with valuations tending to infinity. The same holds for R. Every discrete
abelian group is solid: use a free presentation and the closure under colimits
from Scholze's Theorem5.8, starting with solid Z (Proposition5.7).
Theorem5.8 also gives closure under limits, kernels, cokernels and extensions,
and full faithfulness of D(Solid) into D(Cond(Ab)). We use modules over the
resulting solid ring underline(R), inside solid abelian groups; this is not
an unproved identification with every possible analytic R-ring structure.

Products are exact here. The countable Roos complex

    K_top=[ product_s underline(J_s) --(1-shift)--> product_s underline(J_s) ]

therefore represents the derived inverse limit in solid R-modules. The
principal ideals are identified with R by actual nonzero generators, with
their topology retained. For each row, the exact sequence into the constant
R tower gives

    H0(K_top)=underline(a_j R),
    Q_top=H1(K_top)=coker(underline(R) -> lim_s underline(R/J_s)).       (1)

The quotient tower has zero R1lim: over an extremally disconnected profinite
S, each continuous map to the discrete quotient has finite image and admits
a continuous lift by choosing lifts on its finitely many clopen fibres.
Thus its sectionwise transition maps are surjective. Evaluation on such S
is exact (Scholze Theorem2.2 and its proof), so this proves the assertion in
the condensed category, not just on underlying points. In particular exact
evaluation at the point gives Q_top(*)=Q from Theory384. The accepted
separability argument for C3 proves this group is nonzero. We do not assert
that Q_top is a discrete condensed group or is determined by its points.

The old almost-annihilation argument upgrades to a sheaf-level statement:

    underline(m) Q_top=0.                                          (2)

To prove it, take an extremally disconnected compact S, a continuous map
epsilon:S->m and a section represented by compatible maps x_s:S->R/J_s.
The compact image of epsilon lies in {v>=delta} for some delta>0: the
increasing open sets {v>1/n} cover m and finitely many cover its image.
Choose N with alpha-beta_N<delta. The finite-image x_N has a continuous
lift X_N:S->R. For s>=N, epsilon*(x_s-X_N) is zero in R/J_s by the valuation
inequality; compatibility handles s<N. Consequently the product section is
represented by epsilon*X_N. Every cokernel section on S has such a lift by
exact evaluation, establishing(2). Mere pointwise vanishing without this
uniform compactness step would not establish the condensed action identity.

There is an actual solid flat resolution

    0 -> underline(m) -> underline(R) -> underline(k) -> 0.          (3)

Choose positive valuations delta_n decreasing to0, with strictly decreasing
successive values. Then m is the filtered union of principal ideals t_n R
in condensed modules: any compact family in m factors through one such ideal
by the same compactness argument. Each t_n R is a free rank-one solid
R-module, including its topology, and filtered colimits are exact. Thus m
is flat. Moreover m tensor_R Q_top=0: in the presentation as the filtered
colimit of t_n R, the induced maps between the copies of Q_top are
multiplication by t_n/t_(n+1), which has positive valuation and vanishes by(2).
Hence (3) gives

    k tensor_R^L Q_top = Q_top[0]

for the solid tensor product. Applying it to the truncation triangle of
K_top, for both rows together, yields

    H0(k tensor_R^L K_top)=k²,
    H1(k tensor_R^L K_top)=Q_top,          all other Hi=0.             (4)

On the other hand k tensor_R^L J_s=k at every finite stage. Its transition
is multiplication by the original ideal ratio, hence zero whenever the
threshold strictly increases. Strict increases occur cofinally in each row,
including r=1 with repeated thresholds. Therefore the derived inverse limit
of this specialized finite tower is zero. The actual solid comparison map
from(4) to that tower limit is not an equivalence. Its cone has H^-1=k² and
H0=Q_top. With the original elliptic odd shift, all degrees increase by1.
This realizes the reduced obstruction in an actual topological/solid receiver.
It neither exchanges solid tensor with limits nor infers the full mixed-
characteristic statement from the reduced one.

## A specified infinite representative with retained valuation choices

Take a countable dense enumeration d_n of R (the accepted C3 separability
input) and a cofinal subsequence s_n on which beta strictly increases. Suppose
x_n+J_(s_n) has already been chosen. Choose an actual z_n in R of valuation
beta_(s_n), so z_n is not in J_(s_(n+1)). Of the two subcosets represented by
x_n and x_n+z_n modulo J_(s_(n+1)), at most one contains d_n. Choose the first
one that excludes d_n, calling its representative x_(n+1). The cosets stay
nested and define an inverse-limit point; fill omitted stages by compatibility.
If an x lay in all of them, x+intersection J_s would contain an open ball
and hence some d_n, a contradiction. This specifies a nonzero Q_top(*) class.
It is a recursion relative to the retained dense enumeration and exact
valuation/membership choices. It is not an unconditional numerical algorithm
for C3-flat elements. Any finite prefix still admits a representative in R.

The accompanying executable checks exact finite prefixes in a declared
characteristic3 monomial valuation model, varied depths and the actual
Nygaard thresholds. It verifies every prior exclusion and compatibility,
and rejects non-strict thresholds and a dense point deliberately reinserted
into its forbidden coset. It gives finite constructor evidence for the
recursion; the infinite nonvanishing is the preceding proof plus actual
separability, not extrapolation from those checks.

Remaining debt: lift this solid receiver through the actual Witt layers,
construct its analytic Ainf module and Galois action, and compare the full
geometric/prismatic source and original compiler receiver. A module over a
solid ring is explicitly named here; no unrelated analytic-ring completion
is silently substituted.
