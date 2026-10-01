# Theory342 — native forcing covariance and a basis-dependent Schur wall

Baseline `1d3fb6acfc80014f4af381f503bdc185569cbb58`; prospective foundation
`09c4989bb`. Root read all twelve prospective declarations before native
constructors. The fresh blind packet was frozen before corpus exposure at
`0f69e729f8cc39e41fa2ac51e10713da41a38e42c9dfafcec72a81416f3bd2cb`.
`automatic_promotions=0`. This written analytic argument is distinct from
exact finite Gaussian checks and selective Lean scalar kernels.

Necessary inputs are Theory341's actual compact interior distribution forces
`B=dF_R` (exact normal order3), `Q=F_H-B` (exact normal order2), their complete
metric/cutoff jet arrays, the same relative OR absolute 2-form realization
`A=1+Delta_beta,2`, and its actual product generator `L=A tensor I+I tensor A`.
The scalar Gram determinant is not an operator or Fuglede–Kadison determinant.
The cutoff integral and Abel radius remain symbolic/noneffective. A finite
vector below is explicitly NOT a coefficient extraction for the actual force.

## 1. Transport the operator domain, not just the eigenvalues

Let `phi(x)=Rx+v` be an orientation-preserving Euclidean isometry in the
six real normalized chart coordinates. Transport the entire domain:
`Omega'=phi(Omega)`, the metric, oriented marked frame, sheets, forms, cutoff,
all coefficient jets, and one chosen boundary condition beta. The cube may
be rotated; it is NOT silently replaced by the old coordinate cube.

Pushforward on forms defines a unitary `U:L2(Omega;Lambda2)->L2(Omega';Lambda2)`.
Because phi is an isometry, it intertwines the exterior differential, its
metric adjoint and relative/absolute boundary traces. Equivalently it
intertwines the closed quadratic form `||d u||^2+||delta u||^2+||u||^2` and
its form domain. Uniqueness of the associated selfadjoint realization gives

    U D(A)=D(A'),  A'=UAU^-1,  exp(-tA'/2)U=U exp(-tA/2).       (1)

The last identity extends to these compact finite-order distributions by
duality on smooth graph domains; the transformed distribution coefficient
growth and interior support are retained. This does not presume boundedness
of a distribution as an L2 vector. Every heat-smoothed vector is in L2.
On the product, `U2=U tensor U` intertwines the actual tensor domains and
`L'=U2 L U2^-1`. Consequently every bounded spectral projection is
`1_J(L')=U2 1_J(L)U2^-1`.

With `W=B tensor Q-Q tensor B` on separate variables, the transported force
is `W'=U2 W`. The positive forcing measure of341, equivalently
`mu(J)=1/2||1_J(L)W||^2` for bounded spectral J, is unchanged. Projection
onto bounded spectrum acts on the polynomial-growth distribution by the
locally finite spectral expansion, so this formula has actual finite L2
meaning. Then `Delta'=Delta` for all t>0 and every Mellin coefficient/residue
agrees. All-orders coefficients agree by uniqueness of finite asymptotic
expansions. Boundary domains and force projection weights are essential:
matching eigenvalues alone does not establish this law.

The native literal checks rational `R^T R=I, det R=1` and translation. The
written theorem applies to every such real isometry, not only rational ones.
It does not assert covariance under arbitrary deformation of the metric or
unchanged marking. Orientation reversal is outside this receiver rather
than falsely declared mathematically impossible.

## 2. Constant force-basis law and a genuine threshold change

After the same domain transport, take a constant invertible complex matrix

    C=[[a,b],[c,d]],  B'=a UB+b UQ,  Q'=c UB+d UQ.

Bilinearity gives `W'=det(C) U2 W`, hence the exact native relations

    mu'=|det(C)|^2 mu,
    Delta'=|det(C)|^2 Delta,
    Sigma'=|det(C)|^2 Delta / ||exp(-tA'/2) B'||^2.              (2)

This is a change of the analytic force pair; its first component is not
necessarily `dF_R`. The Hermitian convention is linear in the first slot.
Thus `G'=C G C*`, with

    E_B'=|a|^2 E_B+|b|^2 E_Q+2 Re(a conjugate(b) C_BQ).         (3)

From341, `E_B~b0 t^-4`, `E_Q~q0 t^-3`, `C_BQ=O(t^-3)` and
`Delta~b0 q0 t^-7`, with actual positive b0,q0. If a is nonzero, the
normal3 symbol cannot cancel against the order2 force, so

    Sigma'~(|det C|^2/|a|^2) q0 t^-3.                        (4)

If a=0, invertibility forces b,c nonzero; now the first force has normal2
and `E_B'=|b|^2 E_Q`. Instead

    Sigma'~(|det C|^2/|b|^2) b0 t^-4=|c|^2 b0 t^-4.          (5)

This is an actual basis-sensitive Schur wall, not a numerical analogy:
swapping B,Q leaves Delta and its forcing measure unchanged while moving
the positive Schur Mellin integral threshold from3 to4. At a≠0 every finite
coefficient is obtained by inverting the t^-4 bracket of(3); at a=0 invert
the t^-3 bracket instead. Positive leading terms give a small-t lower bound,
so finite reciprocal remainders, not only formal series, justify division.

At large time, orthogonal projection of the second heat force off the first
gives `Sigma'_dot=-<A' w_t,w_t><=-Sigma'` by the same graph-domain argument
as341. Thus Mellin convergence is exactly `Re(s)>3` or `>4` respectively.
Subtracting every finite asymptotic order and Gamma-normalizing gives the
same meromorphic continuation construction, with possible positive poles
1..3 or1..4 and the respective leading pole guaranteed. Continued values
are not admission at excluded positive-integral endpoints. Neither formula
asserts a fixed positive Schur spectral measure; the existing finite hostile
to that general inference remains relevant. The wall has no uniform a→0
asymptotic claim: fixed nonzero a and the singular limit do not commute.

## 3. A full cutoff residual instead of spectral proportionality

Fix the actual metric/operator/domain and change rho to rho+eta, where eta
is smooth compactly supported in the same interior. Linearity in the cutoff
gives the exact distributions

    deltaB=d T1(eta M1^-1 R),
    deltaQ=T2[eta M2^-1 dR-d(eta M1^-1 R)].                   (6)

These retain derivatives of eta AND the existing metric-dependent correction.
Even locally constant eta does not generally remove deltaQ. No central jet
sample is substituted for the force. On the separate-variable product,

    deltaW=B tensor deltaQ+deltaB tensor Q+deltaB tensor deltaQ
           -Q tensor deltaB-deltaQ tensor B-deltaQ tensor deltaB. (7)

The quadratic term is required for a finite change, not just infinitesimal
response. For each bounded spectral J the exact measure difference is

    mu_new(J)-mu_old(J)
      =1/2[2 Re<1_J(L)W,1_J(L)deltaW>+||1_J(L)deltaW||^2].    (8)

At t>0 the same formula with heat in place of the projection gives the
full determinant response. It is not a positive signed difference in
general and not a constant scalar multiplier. The full jet machinery from
341 supplies its finite local coefficients, but the receiver supplies no
actual numerical cutoff integral or complete eigencoefficient list.

An orthogonal hostile isolates what is lost by norm-only projection:
`A=diag(1,2,4)`, `B=e1`, with `Q=e2` or `Q=e3`. Both pairs have identical
unheated individual norms and Gram determinant1. Their exterior measures
are respectively a unit atom at3 and at5, giving `Delta=e^-3t` versus
`e^-5t`. These finite positive-operator pairs refute a general inference
from equal norms/Betti data to equal forcing spectra; they are NOT claimed
to arise from the actual Abel cutoff family.

## 4. Receiver and constructive consequences

The three modes expose the same guarded operator theorem, basis wall and
cutoff residual through a literal native packet. Controls independently
expand complex minors, Hermitian Gram determinants, collisions of spectral
atoms, quadratic residuals, invalid rotations, singular force bases and
changed boundary/authority fields. Written proofs carry the domain and
asymptotic authority; Python proves only its finite exact controls and
schema rejection. A symbolic output string is not a computed global spectrum.

Fold must retain the force basis, full residual and the spectral projection
weights. Metrics can transport a genuine receiver exactly under isometry,
while arbitrary metric deformations remain separate research. Fox/Mellin
observes the new threshold wall without changing its elementary syntax.
The Hodge benchmark obtains no Chow producer, global span or period square
from these analytic facts. The next native frontier is controlled nonisometric
metric variation with explicit domains/remainders and a geometric producer
for any claimed cutoff-spectrum relation.
