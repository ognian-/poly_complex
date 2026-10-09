# Stronger exact-clock approximation and marked metric transport

Advisory proof following `question-proposal-freeze-v1.json` and its saved
fresh source search. The inherited exact law is unchanged. Physical
primary2609.17880v1 makes the Gamma scale and density-method domains visible;
its finite-moment transfer theorem is not applied to this clock. All bounds
below are independently reconstructed. Root alone adjudicates.

## Exact relative-scale Gamma smoothing

Use total variation `dTV(P,Q)=sup_A |P(A)-Q(A)|`, one half of density L1.
For alpha>0 and m>0 let g_m be the Gamma(alpha,scale m) density. Its
log-scale derivative is exactly

    derivative_(log m) g_m(z)=(z/m-alpha)g_m(z).

The L1 norm is independent of m and equals E|G-alpha|, G~Gamma(alpha,1).
Integrating the positive part, using `(t g_1(t))'=(alpha-t)g_1(t)`, gives

    E|G-alpha|=2 alpha^alpha exp(-alpha)/Gamma(alpha).

Therefore, with `c_alpha=alpha^alpha exp(-alpha)/Gamma(alpha)`, integration
of the density derivative yields

    dTV(Gamma_alpha(m),Gamma_alpha(m'))
                         <=min(1,c_alpha |log(m/m')|).

The integration is justified in L1 by the explicit derivative norm. For
0<p<1, `log(1+r)<=r^p/p`, r>=0: integrate
`1/(1+t)<=t^(p-1)`, which follows from `t^(1-p)<=1+t`.

## Geometric TV for the actual GEM law

Retain alpha=u/2, independent V_j~Beta(1,alpha), X_j~Exp(1),
Y_j=3/(4X_j^2), GEM masses P_j=V_j product_(i<j)(1-V_i),
M_n=sum_(j<=n)P_jY_j, and the inherited M=sum P_jY_j. Independent
G~Gamma(alpha,1) gives the SAME law `Z_u=G M`; put Z_n=G M_n.
For n>=1 the omitted mean is exactly `M-M_n=R_n M'`, where M' is
independent of the first n sticks/marks with the same law as M. It is not
a false Beta(n,alpha) remainder or a finite Gamma replacement.

Condition on the scales and use convexity of TV for mixtures:

    dTV(law Z_u,law Z_n)
      <=(c_alpha/p) E[((M-M_n)/M_n)^p],   0<p<1/2.

Since M_n>=V_1Y_1, the actual stick tail gives

    E[((M-M_n)/M_n)^p]
      <=E[M^p] E[((1-V_1)/(V_1Y_1))^p]
                            [alpha/(alpha+p)]^(n-1).

The first expectation has the inherited positive-sum bound

    E M^p <= Gamma(p)Gamma(alpha+1)(3/4)^p Gamma(1-2p)
                                           /Gamma(alpha+p).

The other is an elementary genuine Beta integral, not an asserted total
stick mass law:

    E[((1-V)/V)^p]=Gamma(1-p)Gamma(alpha+p)/Gamma(alpha),
    E Y^(-p)=(4/3)^p Gamma(1+2p).

All integrals are finite because p<1/2<1 and alpha+p>0. The product
cancels to give the explicit new bound

    epsilon_n=min(1,B_(alpha,p) [alpha/(alpha+p)]^(n-1)),
    B_(alpha,p)=(c_alpha alpha/p) Gamma(p)Gamma(1-p)
                                       Gamma(1-2p)Gamma(1+2p),
    dTV(mu_u,mu_(u,n))<=epsilon_n.

This controls every bounded measurable observer and every Borel probability
cell, strengthening the previous fractional displacement/bounded-Lipschitz
guarantee. It also gives `||f_u-f_n||_1<=2epsilon_n`. It supplies no W1
bound: the actual clock still has infinite first moment.

## Actual selection and its normalization

Select by the SAME independent Gamma(a,1) variable U, a>0, with weight
w_a(z)=P(U<=z) in[0,1]. Let A=E w_a(Z_u)>0 and A_n=E w_a(Z_n)>0.
Monotonicity of the coupled Z_n gives A_n<=A, but TV supplies the stronger
observer bound `|A-A_n|<=epsilon_n`. For selected normalized measures,
signed-measure L1 and division by the actual normalization give

    dTV(mu_u^sel,mu_(u,n)^sel)<=min(1,2epsilon_n/A).

Indeed `||w_a(mu_u-mu_n)||_1<=2epsilon_n`, and
`|A-A_n|<=epsilon_n`; the triangle inequality actually gives3epsilon_n/(2A).
The displayed2epsilon_n/A is a convenient weaker constant. Unlike the old
Hölder-weight displacement bound, the new TV proof imposes no p<a: any
0<p<1/2 works because selection is a bounded measurable reweighting.
For a wholly finite certificate use an independently certified lower
`ell_n<=A_n` and replace A by ell_n. This is actual conditional selection,
not the original cell law or a Beta/Gamma surrogate.

## Uniform normal-channel and ancillary transport

Let T_t be the actual normal-UCP joint heat for
`A_geo,deck=L_geo+q L_deck`, with actual full graph metric and normalized
state. Define the written integral channels

    Q_u=integral T_t mu_u(dt),
    Q_(u,n)=integral T_t mu_(u,n)(dt).

Normality uses the ACTUAL predual continuity of this heat, not an exchange
of integration with arbitrary increasing nets. On the finite normalized
crossed receiver, the actual heat is strongly continuous on L2. L2 is dense
in L1 and `||x||_1<=||x||_2`; its predual maps are L1 contractions. This
proves norm continuity of `t->(T_t)_* phi` for every normal functional phi.
Each bounded continuous orbit has separable range and is Bochner integrable
against either clock probability. Define the bounded preadjoints
`(Q_u)_* phi=integral (T_t)_*phi mu_u(dt)` and similarly for Q_(u,n).
Their adjoints are normal. Positivity and unitality follow directly from
the corresponding pointwise heat properties; the same predual construction
at each matrix level proves complete positivity. At each matrix level,
`||T_t||=1`; integrating the signed difference proves

    ||Q_u-Q_(u,n)||_cb <=2epsilon_n.

For an arbitrary ancillary von Neumann R, actual normal spatial
amplification has the same predual norm continuity. On finite sums of
product normal functionals this follows from the just-proved base
continuity. Such sums are norm dense: in a faithful normal spatial
representation, approximate the vectors defining a normal functional by
finite sums of elementary tensor vectors (and use norm-summable vector
representations for general normal functionals). Contractivity of the
amplified predual then extends continuity to every normal functional.
The same Bochner preadjoint construction applies to Id_R tensor T_t,
including typeIII R, without an ancillary trace. Therefore for normal omega

    ||omega composed(Q_u)_R-omega composed(Q_(u,n))_R||
                                                  <=2epsilon_n.

No finite ancillary trace, finite first clock moment, flat eigenpair or
summed-clock replacement is used. The selected-time channels have the
corresponding bound4epsilon_n/A. The approximants need not themselves be
a semigroup in u; no law composition identity for the finite approximants
is asserted.

Araki entropy is not uniformly continuous in this state norm on arbitrary
infinite receivers. A concrete commutative normal-state hostile already
suffices. On l-infinity(N_0), fix the faithful normal reference
`pi(k)=2^(-k-1)`, put rho_0=delta_0, and, for n>=2, put
`rho_n=(1-1/n)delta_0+(1/n)delta_(n^2)`. Every rho_n is normal, with finite
relative entropy against the SAME pi, and `||rho_n-rho_0||_1=2/n->0`.
Nevertheless

    D(rho_n||pi)=(1-1/n)log[2(1-1/n)]
                      +(1/n)[(n^2+1)log2-log n] ->infinity,
    D(rho_0||pi)=log2.

This is the ordinary commutative case of Araki entropy. It refutes a uniform
state-norm entropy error without additional reference/domain assumptions.
It does not assert that these particular rho_n are outputs of our heat.
Therefore the channel norm estimates do NOT transport the exact
entropy-decay inequality to the approximate channels with an additive
entropy error. Exact Q_u still has the inherited quantitative normal-state
decay theorem; trace production still has its inherited smooth tracial
domain. This distinction is retained in the hostile controls.

## Full marked Jacobian and metric, not only a scalar marginal

The finite marked positive-real object has coordinates
`(g,v_1,...,v_n,x_1,...,x_n)`, dimension2n+1, with g,x_j>0 and0<v_j<1.
Its state is the declared product Gamma/Beta/Exp law. The rational map

    F(g,m)=(z=g M_n(m),m)

has M_n>0 and inverse g=z/M_n, so it is a global diffeomorphism on that
positive marked chart. Put d=gradient_m M_n. The complete differential and
pullback Euclidean metric are

    J=[[M_n, g d^T],[0,I]],
    J^T J=[[M_n^2, M_n g d^T],
           [M_n g d, I+g^2 d d^T]],
    det J=M_n>0,   det(J^T J)=M_n^2.

The inverse metric is

    (J^T J)^(-1)=
      [[(1+g^2|d|^2)/M_n^2,-g d^T/M_n],[-g d/M_n,I]].

These are complete marked metric coefficients. They differ from retaining
only M_n or using the one-dimensional marginal density as a metric.
At every exact rational positive point these formulas can be checked with
the independent expected z, scale, full Jacobian and full metric. The
constructor in this directory does exactly that bounded task, retaining
coefficient/domain/orientation/mark/variance and expected-goal guards.

The product probability state is transcendental even though this coordinate
map is rational. The written total-variation completion supplies the exact
infinite original clock; it does not turn the finite object into a finite
complex original-poly generator, a global analytic EML primitive or an exact
finite native law sampler. Such a native receiver requires explicit random
primitive semantics, a completion policy and map into its named target.
