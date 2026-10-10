# Weighted recorder adjoint and the historical separated-dissipation boundary

Fresh source2609.18201v1 lines1230–1267 explicitly assumes its reference nu
is invariant before cancelling the zeroth-order adjoint term. Its Gaussian
covariance and SPDE hypotheses are not the original geometric recorder.
This new reconstruction follows `constructor-choice-freeze-v2.json` and gives
the missing local adjoint criterion on a declared smooth finite-dimensional
weighted carrier. Root alone adjudicates; no prescribed-force solution follows.

Let dm=mu dx with mu positive smooth and G positive smooth, and use compact
support or periodic boundary conditions. For Bf=v dot grad f, integration by
parts gives

    B*_m g=-B g-mu^-1 div(mu v)g.

Thus B is skew on this test core exactly when div(mu v)=0. Flat div(v)=0
alone does not suffice. The positive symmetric viscous generator is
L=-mu^-1 div(mu G^-1 grad), with closed quadratic form after its declared
uniform ellipticity/domain conditions. For the scalar equation
partial_t f+Bf+nu Lf=F the actual energy identity is

    (1/2)d/dt ||f||_m^2+nu E_m(f)
      =<F,f>_m+(1/2)int f^2 div(mu v)dx.

Only the weighted-divergence condition removes the last term. The source
stationary reference hypothesis is therefore an ACTUAL operand, not a
consequence of bounded energy or of choosing a flat divergencefree recorder.
On an open Euclidean patch take mu=1+x1^2 and v=(1,0,0). Its flat divergence
is0 and weighted divergence2x1. A compactly supported divergencefree field
equal to this constant on a smaller ball is obtained by cutting off a vector
potential; the hostile persists on that ball. On the original nonconstant
graph volume the same criterion uses its actual mu and seams.

There is a constructive correction for the original flat recorder u=curl A:

    v=mu^-1 u,     div(mu v)=0.

On any compact region with0<m0<=mu<=m1 and bounded derivatives this remains
smooth, supported on the same region, and has controlled mixed derivatives.
Its weighted kinetic energy is int |u|^2/mu, between m1^-1||u||_2^2 and
m0^-1||u||_2^2. A detector supplied on the original u can recover it from
mu v exactly if the receiver retains mu and the detector's full domain;
the correction is not the same velocity or PDE forcing. A native marked
chain/detector comparison must declare this changed field.

For vector equations use the actual weighted Helmholtz/Hodge projection and
adjoint-compatible pressure term; applying the scalar identity componentwise
is justified only for the stated componentwise L and transport. Prescribing
v first and defining its force from the equation constructs a force; it does
not realize an externally prescribed force. Positive force work remains
visible. A viscosity/director system still has separate coefficients and
common coercivity min(mu_floor,1), rather than an arbitrary viscosity floor.

The inherited accepted manual action names `t145-work-5798`, whose exact
source is `theory145-separated-base-dissipation.md`. That claim states D(0,h)<0
for an orthogonal sum of two minimal rank-one source COMPLEXES, via Theory144.
Theory145's synthesis identifies its receiver as an A2 superconnection and
compact Hessian tube for coupled complexes. It supplies no kinetic velocity,
weighted divergence, pressure, prescribed force or Markov-domain comparison.
The frozen search name "Separated base dissipation" therefore cannot itself
instantiate a PDE theorem. The new weighted-adjoint calculation is a pertinent
pass on the requested interface: it identifies the exact missing map between
categorical D/metric mass and the actual weighted energy/form, and the missing
stationary-compatible prescribed force. Registered producers remain
`376-rdic-smooth-core` and `object-jacobian-metric-gamma-rdic`. This source-local
boundary is narrower than an impossibility theorem; an addressed common
receiver with two actual dissipative summands could reopen it.

Residuals: initialized machine-to-weighted detector conjugacy, original
cellular/prism map, prescribed/global fluid realization, the full vector
weighted pressure domain and a categorical-to-kinetic dissipation map remain.
The broader recorder/PDE/metric questions and manual-source commitment stay
pending. No old check was replayed as a trust ritual.
