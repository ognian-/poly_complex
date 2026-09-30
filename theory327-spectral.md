# Theory327 — full cluster jets, a quantitative avoided crossing and cubic correction

Baseline `178580730367ed6e159134840d6da87153a1aced` (Theory326).
Post-blind native mathematics and read-only source intake. Written analytic
proofs and exact finite companions are separate authorities;
`automatic_promotions=0`. No new selfadjoint extension, first-order RDIC
producer, Kähler–Einstein metric or global building realization is claimed.

## 1. Common-domain three-parameter family

Retain the actual singular/Dirichlet operators on `(0,1)`:

```text
A_s(a)=-d²/dt²+2/t²+a t²,
D_s={v in H1: v(0)=0, v'+v/t in H1_0},
A_o(a)=-d²/dt²+a t², D_o=H2 intersect H1_0,
H(a,b,e)=diag(A_s(a)+b,A_o(a)-b)+e [[0,M_t],[M_t,0]],
X=H_a=diag(M_(t²),M_(t²)), Y=H_b=diag(I,-I), V=H_e.
```

All three perturbations are bounded selfadjoint on the Hilbert sum, with
norm at most one; `0<=X<=I`. The domain is exactly `D_s direct-sum D_o`.
In particular `V(D) subset D` is neither required nor asserted. The inherited
actual-domain min–max/trial argument gives a bottom rank-two cluster with
`lambda_2<=U`, `lambda_3>=g`, `gamma=g-U>0` throughout the declared box.
Its Riesz projection P and sum `S=Tr(HP)` are jointly real analytic. Internal
multiplicity is allowed; locally choose a contour enclosing the whole cluster.

Put `R(z)=(z-H)^-1`. For `Z_i` one of X,Y,V, differentiation of the
common-domain resolvent identity gives

```text
P_i=(1/(2 pi i)) integral R Z_i R dz,
P_ij=(1/(2 pi i)) integral
                 (R Z_i R Z_j R+R Z_j R Z_i R) dz.          (1)
```

The contour stays off the exterior spectrum, not off every internal
eigenvalue. These formulas do not differentiate a chosen eigenvector at a
crossing. Bounded resolvents into the common graph domain justify (1).

## 2. Full mixed Hessian and exact projector second variation

For actual eigenvectors indexed `l<=2`, `k>2`,

```text
S_i=Tr(P Z_i),
S_ij=-2 Re sum_(l<=2,k>2)
       <phi_l,Z_i phi_k><phi_k,Z_j phi_l>/(lambda_k-lambda_l). (2)
```

The series is absolutely convergent: its weighted Cauchy–Schwarz bound uses
only gamma and the finite rank of P. Thus the **entire** three-by-three
Hessian is negative semidefinite, since any real direction replaces both
Z's by the same bounded selfadjoint `Z=da X+db Y+de V` in (2).
Off-diagonal entries do not individually have a prescribed sign.

Writing `A_i=||Q Z_i P||_HS²`, `Q=I-P`, we have
`A_X<=1/2`, `A_Y,A_V<=2`. The first bound follows from
`<X²>-<X>²<=<X>-<X>²<=1/4` in each of two cluster states.
Consequently an entrywise absolute Hessian bound is

```text
              a       b       e
  a        1/gamma  2/gamma  2/gamma
  b        2/gamma  4/gamma  4/gamma
  e        2/gamma  4/gamma  4/gamma.                       (3)
```

The diagonal intervals are the negative of these bounds through zero.
There are no internal-gap denominators.

For a receiver-local second-projector formula set `A=PHP`, `C=QHQ`,
`B_i=Q Z_i P` and `T_i=Q P_i P`. The Sylvester operator
`L(T)=CT-TA` has inverse norm at most `1/gamma` in Hilbert–Schmidt norm,
by its decaying semigroup integral. Equations `P²=P` and `[H,P]=0` give

```text
T_i=-L^-1(B_i),
P P_ij P=-(T_i* T_j+T_j* T_i),
Q P_ij Q= T_i T_j*+T_j T_i*,
Q P_ij P=-L^-1(Q Z_i Q T_j-T_j P Z_i P
                         +Q Z_j Q T_i-T_i P Z_j P).       (4)
```

The other block is the adjoint. These are full second variations, including
the diagonal blocks forced by idempotency; keeping only exterior matrix
elements would lose them. For arbitrary bounded selfadjoint Z,W,
`||T_Z||_HS<=sqrt(2)||Z||/gamma`; the diagonal contribution is at most
`4||T_Z||_HS||T_W||_HS`, and the two off-diagonal blocks together are at
most `sqrt(2)*(2/gamma)(||Z||||T_W||_HS+||W||||T_Z||_HS)`.
Therefore the simple uniform bound

`||P_ZW||_HS <=16 ||Z||||W||/gamma²`                       (5)

is valid. The code tests (4) against the mixed second differentiated
idempotency and commutation identities on a degenerate finite cluster.
That algebraic shadow does not prove the analytic hypotheses of (1).

On any full parameter segment inside the box, integrating (2) supplies the
mixed quadratic remainder. In particular its absolute bound is
`2(|da|+|db|+|de|)²/gamma`, with nonpositive signed remainder. For the
physical operator `ell^-2 H`, sum derivatives/remainders divide by `ell²`;
the projection itself is unchanged. Coefficient fibre multiplicity remains
separate; sums multiply by the fibre dimension and tensor-projector HS norms
by its square root. No normalized coefficient trace is substituted for it.

## 3. A quantitative internal gap from actual-domain overlap

Let `P0` be the two scalar ground states of the uncoupled H0 at the same
a,b. They are indeed its bottom two states in the inherited box. The
uncoupled exterior gap is at least
`Delta=36-M-2B>0`. Set `c=|<phi_s,t phi_o>|`. The true compression
`P0 H P0` has two-by-two gap

`sqrt((mu_s1-mu_o1+2b)²+4 e² c²)>=2|e|c`.                (6)

This is a compression of actual ground states, not a trial spectrum used
as the operator. To bound its error, write H in P0/Q0 blocks. If
`2|e|<Delta`, for every relevant low spectral parameter z the Q0 block
obeys `Q0 H Q0-z >=Delta-2|e|`. Its Schur correction satisfies

`0<=P0 H Q0(Q0 H Q0-z)^-1 Q0 H P0
            <=e²/(Delta-2|e|) I`.                        (7)

The Schur inertia principle, first for resolvent z and then by a limiting
argument, and the Ritz upper bounds imply for i=1,2

`lambda_i(P0 H P0)-delta_e <=lambda_i(H)
                  <=lambda_i(P0 H P0)`,
`delta_e=e²/(Delta-2|e|)`.

In particular

`lambda_2(H)-lambda_1(H)>=2|e|c-delta_e`.                 (8)

Only one delta is needed: use the lower bound for lambda_2 and the upper
bound for lambda_1. The Q0 positivity needed here follows because min–max
places both low eigenvalues below `lambda_2(H0)+|e|`; it is not an assumed
individual gap.

We now supply c quantitatively. Normalize the inherited actual-domain
polynomial trials `psi_s,psi_o`. Their squared overlap q² is exact rational.
If their uniform scalar variances are v_j and uniform trial means at most
u_j<36, the scalar excited mass is
`eta_j<=v_j/(36-u_j)²`. Choose each ground phase to maximize its overlap
with its trial; then

`||phi_j-psi_j||<=sqrt(2 eta_j)`,
`c>=sqrt(q²)-sqrt(2 eta_s)-sqrt(2 eta_o)`.                 (9)

Convex variance endpoint maxima make (9) uniform on the entire inherited
a-window, not just its quadratic-field centre. Outward dyadic roots give
the default exact lower bound

`c>=21917/65536>1/3`.

Using (8), the native default radius `|e|<=1/4` and floor `|e|>=1/8`
give the exact certificate

`lambda_2-lambda_1 >=
 91114450942625004001800626099/1126718263564905792931624648704
 >1/16`.                                                 (10)

The lower-bound function `h(t)=2ct-t²/(Delta-2t)` is concave on
`0<=t<Delta/2`, so checking the two endpoints proves (10) throughout the
annulus and the entire a,b box. This is a quantitative avoided crossing.
The port returns zero if the floor is zero: the inherited exact uncoupled
crossing forbids a positive uniform internal bound on the full box.

For completeness, for any fixed nonzero e the cooperative real system
(change the sign of one component if needed) has a simple ground state.
Scalar Green kernels are positive in the open interval; a sufficiently
shifted inverse is a positive Neumann series with a strictly positive
off-diagonal multiplication-t term. It is positivity improving on the two
components. The compact ground-state variational argument then gives
simplicity. Thus compact nonzero-coupling parameter boxes have an existential
positive gap by continuity, even when (8) is inconclusive. This supplies no
additional numerical lower bound. Formula (10), not that qualitative fact,
is the implemented quantitative certificate.

## 4. A second native nonlinear residual family

Replace componentwise squaring by the cross-coupled vector cubic
`N(u)=|u|²u`. Use real vectors, `a>=0`, `|b|<=4`, `|e|<=1`,
`0<=kappa<=1/4`, and the same genuine domain trial

```text
u0=kappa*(t²-3t⁴/5,t-t²),
E0=eta*(t²(1-t),t(1-t)²),
f=H u0+|u0|²u0+E0,
L=H+|u0|² I+2u0 u0^T.
```

The added multiplication is bounded positive semidefinite, and leaves D
unchanged. With `delta=9-|b|-|e|>0`, the inherited form lower bound gives
`L>=delta I`. Its energy identity bounds `||u'||_2<=3||g||_2/delta` for
`u=L^-1g`. Both components vanish at0, so
`||L^-1||_(L-infinity->L-infinity)<=C=3/delta`.
No unknown eigenvalue or numerical inverse is used.

The trial obeys `||u0||_infinity<=kappa`: its components are bounded by
kappa/2 and kappa/4. Each residual component has maximum `4eta/27`,
so `||E0||_infinity<=eta/4`. Expanding the actual cubic gives

`R(v)=|v|²u0+2(u0 dot v)v+|v|²v`.

On the Euclidean-vector L-infinity ball of radius R,

`||R(v)-R(w)||<=alpha3 (||v||+||w||)||v-w||`,
`alpha3=3kappa+3R/2`.

For the cubic term this follows from
`a²+ab+b²<=(3/2)R(a+b)` when `a,b<=R`; the two quadratic
terms give `3kappa(a+b)`. Consequently
`T(v)=L^-1(E0-R(v))` is defined on the **entire** complete norm ball,
maps it into the actual operator domain, and is a contraction if

`C*(eta/4+alpha3 R²)<=R`, `q=2C alpha3 R<1`.

With the default `a=1,b=0,e=1/4,kappa=1/32,eta=1/8,R=1/16`,

```text
C=12/35, alpha3=3/16, q=9/1120,
invariant-image radius<=393/35840,
||u-u0||_infinity<=12/1111.
```

Iteration from zero has error at step k at most `q^k*(12/1111)`.
This proves a unique actual-domain solution in that ball to `Hu+|u|²u=f`.
It does not compute the infinite inverse, prove global uniqueness, or
produce a KE metric. Exact polynomial companions verify both residual
components and the forcing, including the singular endpoint condition.

## 5. Source challenge, evidence and authority

After blind freeze, the mirrored `2609.32655v1` INTRO and complete PERTURB
files were read without modification. The source fixed-point theorem requires
an invertible Banach-space linearization, a whole-ball nonlinear Lipschitz
bound and the two gates above. Its geometric receiver is the specified
third Del Pezzo metric, invariant `H5->H3` norms, geometric positivity and
certified source constants. None of those metric constants is imported here.
The local cubic proof independently reconstructs constants in a different
actual-domain receiver. Source global KE and computer-assisted estimates
remain source-scoped; no companion numerical repository was audited.

Source archive SHA256:
`43ac65a73524547bb62508848123b8631dfc681cf8fffab06fca42cd62cb1e66`;
INTRO `89ce9275471cb7d647387b2846066c3b2b1f5ec80836c30b684486f3d64961c8`;
PERTURB `199e005a4832af47e5f2b6fdeef6bf9b6ed21ae4c5a6996620cc2d32cafda74d`.
These are local mirror pins, not new downloads.

Strict APIs: `apoly/theory327_spectral.py` exports `fixture()/analysis()`,
`contraction_fixture()/contraction_analysis()` and the distinct trace APIs.
Unknown fields, arbitrary coupling matrices, changed domain/norm/nonlinearity,
user-supplied gaps, out-of-box floors and failed ball gates reject. The
default overlap/gap, mixed finite jets and cubic constants are recorded in
`theory327-spectral-evidence.json`. Finite tests neither kernel-check the
analysis nor discharge a broad categorical/discrete-Lie benchmark.

Remaining debt: global first-order/tracial RDIC producer, genuine geometry
for a KE interpretation, action-compatible building/boundary maps and a
native perfectoid comparison. A failed (8) outside its certified box is
inconclusive, not a gap-closing theorem.
