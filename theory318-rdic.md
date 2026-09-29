# Theory318 — actual module coboundaries, diffuse filling, and chart transport

Advisory mathematical construction for main-agent adjudication. Baseline
`bd5b584933c11071ea4db19db7654c45ce461434`. The strict-blind packet
`theory318-blind-rdic.md` was frozen before this lane read the campaign plan.
Automatic promotions = 0. No broad benchmark discharge is claimed.

## 1. The actual inherited complex, not an arbitrary law Gram matrix

At the singular marked-ruler stop of Theory306, its three constraints F and
redundant fourth constraint G4 = X F1 + Y F2 give the actual matrices

    J = [ -1  1 -1 ]       S = [ -1  0  0  1 ].
        [ -1 -3  3 ]
        [  2  0  0 ]
        [ -1  1 -1 ]

The polynomial relation (-X,-Y,0,1)G = 0 gives S J = 0 at the native stop.
Here rank J = 2, rank S = 1, and the cochain degrees are 0,1,2. Put

    v = (0,1,1)^T,       h = (3,2,4,3)^T,
    P0 = v v^T/2,       P1 = h h^T/38,
    K = (J^T J + P0)^(-1) J^T,        B = S^T/2.

All these are rational matrices. Direct multiplication proves

    K J = I3-P0,        J K + B S = I4-P1,        S B = I1.       (1)

Thus this is a split cochain complex, with a supplied contraction onto one
copy of the coefficient module in degrees 0 and 1, and zero in degree 2.
It is not just a dimension computation. The harmonic kernel vectors above
and the exact contraction are returned by the finite service.

For the genuine Theory306 second-order residual r = (1,-1,1,1)^T,

    S r = 0,       ell J = 0,       ell r = 4,
    ell = (3,1,2,0),               P1 r = (4/19) h.              (2)

The obstruction survives the coefficient extensions below. A different
closed cycle z = J e1 = (-1,-1,2,-1)^T has zero harmonic projection. These
two cycles deliberately distinguish a genuine cohomology obstruction from
failure to find an actual primitive in a nonclosed image.

## 2. A noncentral right module and a central weighted differential

Fix 0<t<=1, n>=1, and an actual nonzero orthogonal projection p in M_n(C).
Let

    A = L-infinity((0,t), M_n(C)),
    tau(f) = integral_0^t Tr_n(f(u))/n du,       E = pA.

The trace is not renormalized by 1/t. For rank(p)=k, dim_tau(E)=kt/n.
The finite receiver supplies a rational real-symmetric idempotent p, n<=4;
the written proof applies to every complex orthogonal projection. Neither
rank alone nor an unverified matrix is a module realization.

The coefficient action is right multiplication. Every displayed cochain
matrix acts on the coordinate index by scalar left coefficients, so it
commutes with the right A-action even when p is noncentral. For c>0,a>=0,
put w(u)=c u^a and define

    E^3 --d0=wJ--> E^4 --d1=S--> E.                           (3)

The weight is central, bounded and positive almost everywhere. Consequently
these are bounded adjointable right-module maps and d1 d0=0. The same maps
are bounded on the Hilbert spaces obtained by completing with norm
sum integral Tr(x_i^*x_i)/n. No nonlinear product on pA is used or asserted.

In the L2 realization, ker d0 = range P0. Also

    closure_L2(im d0) = range J = ker S intersect (range P1)^perp. (4)

To prove density, for y in range J use
`x_N = 1_{w>=1/N} K y / w`. This lies in L2 and d0 x_N converges to y by
dominated convergence, while range J is closed because it is the image of
a fixed finite-dimensional coordinate projection. The L2 reduced cohomology
is therefore represented by P0, P1, 0, with trace dimensions

    (kt/n, kt/n, 0),           chain trace dimensions (3kt/n,4kt/n,kt/n). (5)

These trace values do not replace the integer cochain degrees. Equation (4)
uses L2 norm closure (or the corresponding von Neumann support projection),
not operator-norm closure of the bounded-section image.

## 3. A reduced-zero class need not have an actual primitive

Consider the bounded closed cycle y = z tensor p. Since Kz=e1 and e1 is
orthogonal to ker J, every L2 solution of d0 x=y has the unique minimal-norm
part

    x_min(u) = e1 tensor p /(c u^a).                         (6)

Any other solution differs by a section in range P0; pointwise orthogonality
prevents this kernel term from canceling the singularity. Thus (6) belongs
to L2 if and only if a<1/2, with exact squared norm

    (k/n) t^(1-2a) / (c^2(1-2a)).                           (7)

For a>=1/2 the cycle y defines a nonzero *unreduced* cohomology class, while
its reduced class is zero by (4). For 0<a<1/2 the L2 primitive exists but
is not essentially bounded. A primitive in E^3 exists exactly when a=0.
For a>0, y is not even in the L-infinity-norm closure of the bounded image:
for every bounded x, wJx tends uniformly in essential bound to zero on
sufficiently small intervals near 0, whereas y has constant nonzero norm.

The statement about one test cycle must not be confused with surjectivity
onto all reduced-zero L2 cycles. For every a>0, the cycle

    y_a(u) = u^(a-1/2) z tensor p

belongs to L2 (its squared scalar norm has exponent 2a-1>-1), but its
minimal primitive is `u^(-1/2) e1 tensor p/c`, which is not in L2. Thus all
reduced-zero cycles admit primitives exactly when a=0. Even then not all
closed cycles fill: r tensor p remains obstructed by (2), and its harmonic
projection has squared norm `(32/19) kt/n` for every a.

## 4. Closed range, uniform filling, and the actual cochain Laplacian

On the kernel complement the two eigenvalues of J^T J are

    lambda_- = (29-sqrt(233))/2,   lambda_+ = (29+sqrt(233))/2.

For an exact reconstruction, J^T J has rank 2, trace 29, and satisfies
`Q^3-29Q^2+152Q=0`. Its nonzero eigenvalues are the two positive roots of
`lambda^2-29lambda+152`, with product 152. No inherited octonionic law
eigenvalue is substituted here: these are the native marked-ruler arrows.

For a=0, K/c gives a bounded contraction on the image and the optimal
minimal-filling constant is `1/(c sqrt(lambda_-))`. For a>0, take

    x_epsilon = 1_(0,epsilon) e1 tensor p / sqrt((k/n)epsilon),
    0<epsilon<t.

Then x_epsilon is perpendicular to ker d0, has norm 1, and

    ||d0 x_epsilon||^2 = 7 c^2 epsilon^(2a)/(2a+1) -> 0.     (8)

Hence no positive uniform lower bound on the kernel complement exists.
Together with the explicit missing primitive, this proves nonclosed image
for every a>0. A bounded filling operator does not follow from fixed trace
dimensions, dense image or vanishing reduced class.

The actual degree-one Hodge Laplacian of (3) is

    Delta1 = d0 d0^* + d1^* d1 = w^2 J J^T + S^T S.

The two summands have orthogonal ranges. The branches are

    0 on span(h),   2 on span(S^T),   w^2 lambda_-, w^2 lambda_+.

Each branch is tensored with E. The positive spectral gap is
`min(2,c^2 lambda_-)` when a=0 and zero when a>0. For a>0 and lambda>=0,
the trace distribution is

    N1(lambda) = (k/n) [t + t 1_{lambda>=2}
                    + sum_{sigma=+,-} min(t,(lambda/(c^2 lambda_sigma))^(1/(2a)))]. (9)

At a=0 replace the two power cutoffs by `t 1_{lambda>=c^2 lambda_sigma}`.
In particular the kernel trace is kt/n, not an empirical small-eigenvalue
count. The reduced logarithmic determinant is finite and equals

    (k/n) [t log(304) + 4t log c + 4a(t log t-t)].          (10)

Indeed log 2 plus log(lambda_- lambda_+) is log 304, and the two weight
branches contribute four integrals of log w. This is the determinant of
the positive Laplacian on its kernel complement; the full determinant is
zero because of its genuine harmonic kernel. This spectral observer now
belongs to a supplied square-zero complex, not merely to a law-defect Gram
operator. No arbitrary group or II1 cohomology theorem follows.

## 5. A real three-chart cover with nonconstant chain intertwiners

Take the actual interval cover

    U0=(0,3t/4), U1=(t/4,t), U2=(t/8,7t/8).

Use coordinates x_i=u-b_i with b=(0,t/4,t/8). Then x_j=x_i+b_i-b_j,
the common triple overlap is (t/4,3t/4), and all coordinate measures satisfy
dx_i=du. The global trace is integrated once; overlap multiplicity is not
another trace weight. These are one-dimensional real charts, with Cech
overlap degree 2 and independent cochain degrees 0,1,2.

For s real let R_m(s) act by

    1/(1+s^2) [ 1-s^2  -2s ]
              [ 2s      1-s^2 ]

on the first two coordinate axes and as identity elsewhere. Choose rational
parameters k_i^0,k_i^1 and put

    B_i^0(u)=R_3(k_i^0 u), B_i^1(u)=R_4(k_i^1 u), B_i^2=1.

These are smooth orthogonal fields. In chart i set

    d_i^0 = w B_i^1 J (B_i^0)^T,      d_i^1 = S (B_i^1)^T,
    T_ji^q = B_j^q (B_i^q)^T.                                (11)

Cancellation proves, on actual overlaps,

    T_kj^q T_ji^q = T_ki^q,
    d_j^q T_ji^q = T_ji^(q+1) d_i^q,
    d_i^1 d_i^0 = 0.                                         (12)

Thus harmonic projections, adjoints, Laplacians and actual primitives
transport unitarily with the same coefficient module. This is a genuine
nonconstant gauge presentation of a trivial bundle, not a claim of nontrivial
bundle classification or fractional point-set chart dimension. The service
checks all 81 cocycles and 18 chain equations at a supplied rational fibre;
the global assertion follows from formula cancellation, not these samples.
An independently supplied degreewise transition is required to match this
field and satisfy the chain equations; equal ranks alone are insufficient.

## 6. Spatial differentiation is a separate operation

For a nonconstant T, ordinary differentiation obeys
`(T f)' = T f' + T' f`. The nonzero second term is an exact hostile to
gluing plain derivatives by (11). On smooth local sections, supply instead

    A_i^q = -(B_i^q)'(B_i^q)^T,       nabla_i^q = d/du + A_i^q.

Direct differentiation proves

    A_j^q = T_ji^q A_i^q (T_ji^q)^T - (T_ji^q)'(T_ji^q)^T.

The service checks all 27 transformation equations. This covariant derivative
is a connection, not a right A-linear bounded map on all measurable sections:
`nabla(fa)=(nabla f)a+f a'` on its smooth coefficient domain. It neither
replaces d0,d1 nor supplies a total bicomplex. In fact

    nabla_Hom(d_i^0)=w'(u) B_i^1 J (B_i^0)^T,

which is generally nonzero. The derivative can also be unbounded near the
excluded endpoint. Spatial differentiability, fibrewise module linearity,
cochain square-zero and chart overlap coherence are separate verified types.

## 7. Receiver guards and authority

`apoly/theory318_rdic.py` accepts only the named receiver and exact fields:
actual nonzero rational projection, right handedness, literal inherited J,S,
0<t<=1, c>0, rational a>=0, three rational gauge pairs, a rational fibre in
the common triple overlap, and three degreewise maps on overlap 0->1. All
rational inputs are canonical strings of length<=64 and bit size<=128.
Floats, Booleans, expression syntax, tuple aliases, extra asserted certificate
fields, false projections, nonzero d1d0, wrong coefficients or handedness,
unsupported replacement complexes, and failed intertwiners reject.

The implementation contains exact finite rational checks and symbolic formula
classification. Equations (4), (7)--(10) have written integration/operator
proofs, not numerical convergence certificates or kernel-checked analytic
proofs. The nonlinear obstruction is inherited as an actual residual class;
no matrix-valued nonlinear polynomial lift is asserted. The fresh blind
nilpotent-matrix counterexample separately explains why that distinction
matters. A changed weight, coefficient action, closure topology or spatial
domain must reopen the receiver rather than reusing its output labels.
