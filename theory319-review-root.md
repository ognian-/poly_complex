# Theory319 independent review — native hyperkähler and filtered transfer

Reviewer: fresh RDIC sentinel/attacker, reassigned after its blind packet and
RDIC/fold construction. This is an independent conditioned cross-review,
not another blind trial. No root-owned file was changed. Baseline
`1d72a693f`. Automatic promotions = 0.

## Verdict and one recommended interface correction

The central mathematical claims in the two reviewed proofs survive this
bounded review. The exact tests pass (6 hyperkähler, 5 transfer), and the
additional receiver-local reconstructions below pass. This does not promote
their geometric source premises to formal or executable analytic authority.

One non-blocking but worthwhile schema clarification is recommended in
`apoly/theory319_hyperkahler.py`: `chosen_connection_curvature_blocks`
currently lists `[U,V]`, `[U,U*]`, `[U,V*]`, `[V,V*]` without wedge bases.
These are a sufficient collection of vanishing observers, but are not a
fully labelled curvature tensor as presently serialized. Rename the field
to `chosen_connection_curvature_commutator_observers`, or give its wedge
bases and explain how the conjugate/dependent blocks are recovered. With
the order `dbar z_i wedge dz_j`, mixed coefficients are `-[U_i,U_j*]`;
reversing the wedge order changes that sign. No claimed vanishing test or
integrability verdict is affected. The input coefficient Q-in-C makes
transpose equal to adjoint; this guard must stay if complex inputs are added.

## 1. Hyperholomorphic line: actual lattice and curvature conventions

For the stated lattice multiplier, its logarithmic phase is
`lambda_m(x)=m1*y1-m2*y2`. Directly

    lambda_m(x+n)+lambda_n(x)-lambda_(m+n)(x)
      =m1*n_y1-m2*n_y2, an integer.

Thus the cocycle equality holds, rather than just equality of Chern numbers.
In the stated section convention `s(x+m)=g_m(x)s(x)`, equivariance of
`d+A` requires `A(x+m)=A(x)-g_m^-1 d g_m`, which is exactly satisfied by
`A=-2pi i(x1 dy1-x2 dy2)`. Its curvature is `-2pi i alpha`, and
`iF/(2pi)=alpha`. There is no sign discrepancy between this Chern convention,
the first factor's degree +1 and the second factor's degree -1.

The coordinate J is the real matrix of `(-bar z2,bar z1)` and anticommutes
with I. In the orientation `(x1,y1,x2,y2)`,
`star(dx1 wedge dy1)=dx2 wedge dy2`; hence alpha is anti-selfdual. Therefore
alpha is (1,1) for every compatible induced complex structure. Checking
I,J,K individually is consistent, and an additional exact mixed-direction
test for `(I+2J+2K)/3` verifies both its square -I and preservation of alpha.
The proof uses the actual anti-selfdual argument to cover all directions,
not this finite test. Constancy supplies integrability and descent through
translation overlaps. Only the fixed I fibre needs to be projective here.

The line is rank-one stable with slope zero for the product polarization,
since `(omega1-omega2)(omega1+omega2)=0`. Its holomorphic algebraicity on
the fixed projective torus is an admitted standard geometric premise;
this review does not claim an executed GAGA construction.

## 2. The actual matrix Dolbeault receiver and the fixed-Chern firewall

For E=L⊕L, End(E) is globally the trivial matrix bundle, including its
induced holomorphic structure. Constant matrix-valued (0,1) forms therefore
are genuine global perturbations. Expanding the Maurer–Cartan equation gives
`[U,V] dbar z1 wedge dbar z2`; the factor 1/2 in the DGLA bracket convention
is already accounted for by writing `a wedge a`.

If the commutator is nonzero, at least one matrix entry is a nonzero
constant harmonic (0,2) form. It is not barpartial-exact: wedging with
`dz1 wedge dz2` and integrating gives a nonzero constant multiple of
the volume, while an exact form integrates to zero. This proves obstruction
to the order-two equation for the specified first-order tangent, not an
assertion that all deformations are obstructed. The commuting nilpotent
example is an actual integrable operator but has nonzero unitary-curvature
observer `[U,U*]=diag(1,-1)`. The real diagonal example has all such
commutators zero. This checks the chosen Hermitian connection only.

The stable-line theorem input and the polystable direct sum are correctly
separated. No stable hyperholomorphic deformation theorem is being applied
to arbitrary integrable twists of L⊕L. In particular an integrable Dolbeault
operator does not force the chosen unitary connection to be hyperholomorphic.

All these twists keep the underlying smooth bundle fixed. Since
`alpha²=-2vol`, `ch(L)=1+alpha-vol` and
`ch(E)=2+2alpha-2vol`. Thus Chern characters of these deformations cannot
add a missing cohomology component on the fixed fibre. This is a precise
separator for this proposed producer, not a ban on new geometric
representatives or other cycles associated with a deformation.

## 3. Suspended shuffles and the all-arity morphism boundary

Read the inherited complete A-infinity proof and its exact service because
it is a necessary input to the new C-infinity assertion. Its support argument
is adequate: arity 3 reduces, off unit inputs, to the pair of equal terms
on (x,x,x); arity 4 has only the product of two p2 values in Qv, hence zero;
arity >=5 has no admissible nonzero source/target arity composition. The
arity 1/2 chain data is inherited with its actual SDR.

For the only nonzero p2 inputs x,x², both desuspended degrees are odd.
Thus the suspended shuffle sign is minus and the two equal p2 values cancel.
Every other basis-pair shuffle vanishes, and all higher shuffle components
vanish because pn=0 for n>=3. This proves the morphism shuffle condition
only after the A-infinity equations are supplied. The hostile p2 scaling
tests correctly preserve shuffles while failing the forced (y,x²) equation.
No full C-infinity homotopy between i p and identity is claimed.

## 4. F-filtered endpoint homotopy: degrees and signs

The actual endpoints are both complex F-filtered curvature maps, not the
inherited incompatible strict-real endpoint. The interval filtration must
keep F(dt)=0. With coefficient-first dt and a form z of degree n,

    D(z(t))=d z+(-1)^n z' dt.

Consequently `H(C)=eta_t-kappa dt` is closed when d kappa=delta, and

    H(C)^2-omega H(C)=R+U dt,
    R=eta_t²-omega eta_t,   U=(omega-2eta_t)kappa,
    dU=-R'.

For H(b)=beta+xi dt, beta has degree 3, so its interval derivative has a
minus sign. The required condition is exactly `d xi=U+beta'`, as stated.
The relation X³ is satisfied pointwise because omega is pulled back from
CP², so H(a)=0 is valid without an extra primitive.

The filtration types also match: kappa lies in F1 Omega1, beta in
F2 Omega3, xi in F2 Omega2, and dt does not raise F. Compact-Kähler E1
degeneration gives injectivity `H(F^r Omega)->H(Omega)` for the Hodge
filtration on the smooth complex de Rham algebra. This source premise
makes the exact F2 coefficients of R have F2 primitives; polynomial
coefficientwise choices and closed affine endpoint corrections are finite.
Since H³(Z)=0, the closed F2 form U+beta' has an F2 primitive xi. These
are genuine choice-parametric existence steps, not outputs of the finite
shuffle service. The proof correctly retains the unresolved W, rational
PL, relative-support and DB comparisons.

## Execution and provenance

Executed the two current unittest files with PYTHONPATH=apoly: 11 tests
passed. Additional independent inline Fraction/exterior calculations checked
the mixed quaternion direction; all 6,561 lattice pairs with entries in
{-1,0,1} at a rational base point by evaluating both cocycle phase sides;
the nilpotent adjoint-commutator witness; and `dU=-R'` in a free exterior
algebra. The written identities, not finite exhaustion, carry the universal
claims. No corpus was consulted in this cross-review and no literature
theorem was newly promoted.

Read-source SHA256 pins at review time:

```text
6edcbe700b7a6f5f12761129abfb74173422c50cab219545267af1a779f9dbc5  theory319-hyperkahler.md
d2e6f69b270a4d7100385d5a0e3cc1af6a8efddae2f718c08a5c2ae06f6da249  apoly/theory319_hyperkahler.py
c084f639894a9b4a58a094e3cbb5713d83ff1b70ccb1662f0cd47120c000f2b5  tests/test_theory319_hyperkahler.py
fffeee95b587e63a41b7988fc3e2b80b5cace42b0b1138644ec788f25d3f8df9  theory319-transfer.md
e84fc38251b739e990339025d4778cf66404ee6b737e969329baed43c6fd7d0b  apoly/theory319_transfer.py
b3911544a781a7e31d1a6cc64eaf1955e24cee6e4308a1a623f9bfad1958d6cf  tests/test_theory319_transfer.py
c568624ecd29a285c18d7dd5e04f493dfd1ae38da1a9102053dbda99f30b0c69  theory318-transfer.md
1ae77e89b91758e02c91e4b09cce27f1f0364f6622626154a985d3a8e3d7b314  apoly/theory318_transfer.py
```
