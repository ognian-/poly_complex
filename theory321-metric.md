# Theory321 — metric transport on the resolved ruler fold

Retain Theory320's actual perturbed ruler equations, s>0 and ε>0. All zeros
are on the smooth curve

    X(s)=(s+s⁻¹)/2, Y(s)=(s−s⁻¹)/2, δ(s)=(s−s⁻¹)²/2.

Use the signed coordinate q=Y. Then X=√(1+q²), s=√(1+q²)+q and δ=2q².
This parametrizes the whole positive-s configuration curve; q→−q exchanges
the two δ>0 branches. Equivalently s=e^t gives (X,Y)=(cosh t,sinh t).
The square root is the positive guarded constructor; the hyperbolic chart is
elementary local syntax, not a new universal root-selection theorem.

## Any supplied positive definite configuration metric

Let H be a constant real symmetric positive definite 3×3 matrix, in coordinate
order (X,Y,s). Its exact pullback is

    g_s = v(s)^T H v(s),
    v(s)=((1−s⁻²)/2,(1+s⁻²)/2,1).

The curve is regular since v₃=1. On a compact positive-s interval g_s has a
strictly positive lower bound. For example g_s≥λ_min(H). Changing H changes
lengths and conditioning, not the set of actual configurations, provided the
constraint-energy weights remain positive. We do not identify a configuration
metric H with the weights on the three equations.

Transporting this same metric to the δ coordinate gives

    g_δ = g_s/(s−s⁻³)².

At s=1 let h₀=(0,1,1)^T H(0,1,1)>0. Since δ=2(s−1)²+O((s−1)³),

    lim_(s→1) δ(s) g_δ(s) = h₀/8.

Thus every such metric has a logarithmically divergent squared branch-speed
integral against dδ, while each branch has finite geometric length down to the
collision. Reparametrizing by q or log s makes the curve regular but does not
remove the divergence if the original parameter measure and metric are
transported. This is the r=2 endpoint of Theory321's collision response law;
Theory320's quartic local model has the stronger power divergence r=4.

For H=I, g_t=cosh(2t)+e^(2t), whereas the branch-exchange pullback replaces t
by −t. It is not an isometry of this configuration metric except at t=0. The
two branches have the same algebraic δ but different oriented geometry. A fold
that keeps only δ must retain sign and metric transport as residual data.

## Exact service and controls

The service takes rational H and rational 3/4≤s≤5/4, verifies symmetry and
positive definiteness by the three Sylvester minors, reconstructs (X,Y,δ),
checks the actual equations and returns g_s, g_δ when defined, and h₀/8. It
also reports the dual branch 1/s, whether it is inside the service interval,
and the pullback metric under that exchange. No uniform inverse at s=1 is
reported. Semidefinite/indefinite H, an erased branch and ε=0 are rejected.
Finite examples use non-diagonal metrics as well as I, and exact rational
sequences test the limiting expression; the Taylor argument proves the limit.

Authority: written elementary proof and exact rational identities. This does
not claim a permitted ruler-and-compass construction for arbitrary parameters,
an algorithm for arbitrary polynomial zero sets, or an elliptic regularity
statement about an infinite-dimensional metric.
