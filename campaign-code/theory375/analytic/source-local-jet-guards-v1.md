# Local source guards tested by new analytic producers

These are receiver-local advisory checks, not a proof of the imported source
theorems. Every literal source action and its full original references remains
in `literal-source-candidates-v1.json`.

For the order-three jet source2609.33710, let ordinary derivatives be
v=(v1,v2), a=(a1,a2), b=(b1,b2), W=v1*a2-v2*a1 and V=v1*b2-v2*b1.
Its weight5 expressions are F_i=v_i*V-3*a_i*W. The actual shear
(z1,z2)->(z1,z2+z1²) acts by

    v2'=v2+2*z1*v1,
    a2'=a2+2*z1*a1+2*v1²,
    b2'=b2+2*z1*b1+6*v1*a1.

For q2/weight10 the highest-b-degree symbols S_i=v_i*V give the ordered
basis(S1²,S1*S2,S2²). The exact symbol transition is

    [[1,0,0],[2*z1,1,0],[4*z1²,4*z1,1]].

This was checked by direct polynomial substitution in `literal_controls_v1.py`.
At z1=0,v=(1,1),a=b=0 all original symbols are zero. The shear gives
a2'=2,b2'=0, W'=2,V'=0, F2'=-12, so F2² changes0 to144. Thus even a valid
q2 highest-symbol transition does not retain the full nonlinear jet law.
The source's smooth complex characteristic0, ordinary-derivative, constant-rank,
weight and dual-bundle conventions remain obligatory. The actual global ruled-S
bundle and completeness dependencies are not supplied by this local test.

For the weighted fluid sources2609.23760/2609.23738, on a smooth positive
measure mu and an admissible common boundary/test core, B=v·grad has adjoint

    B*=-B-mu^-1 div(mu*v).

Consequently the skew correction B+(1/2)mu^-1 div(mu*v) sends1 to the scalar
half-divergence; it does not preserve the unit unless weighted divergence is
zero. A matched H1 spatial density does not change this algebraic test. The
actual viscosity and tension terms keep their coefficients, source common
coercivity min(mu,1), and prescribed force work. The transpose on the
derivative-on-test term and every seam/boundary term stay in the receiver test.
No arbitrary density or force invented from a chosen field supplies the
original initialized machine.

For source2609.21368, real positive-semidefinite graph coefficients and the
declared KMS reference are premises for its star-preserving corrected generator.
A complex coefficient substitution is not licensed by positivity of a scalar
Gram. The two-feature Gram computed in `literal-controls-v1.json` has determinant
(-m*y+n*x)², but is a damped scalar Stein covariance calculation, not the
original two-mode KMS accessibility witness. The full original finite-corner
action remains pending.
