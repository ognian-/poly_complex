# Theory317 — genuine projective charts and law transport

Advisory mathematical construction; root adjudication pending. Baseline
`f353c86b90853b7d9015e4554d85fa5a27730d79`. Blind packet was frozen before
the campaign plan and sources were read. Automatic promotions remain zero.

## 1. Three actual complex charts, not three abstract cells

On P²(C), put U_i={Z_i!=0}. In U_i use the two coordinates
`w_i,k=Z_k/Z_i`, k!=i in increasing index order, and let v_i be their
homogeneous lift with entry i equal to1. The actual overlap map is

    (phi_ji(w_i))_k = (v_i)_k/(v_i)_j,       k!=j.          (1)

It is holomorphic precisely on `(v_i)_j!=0`; it has inverse phi_ij.
Cancellation of homogeneous ratios proves `phi_kj phi_ji=phi_ki` on the
literal triple intersection, not merely at a sampled point. In U0=(x,y),
the U1 coordinates are (1/x,y/x), and the U2 coordinates are (1/y,x/y).
The threefold intersection is (C*)². Thus Čech overlap degree2 is genuinely
present, independently of P²'s complex dimension2 and real dimension4.

The derivative is supplied, not inferred from a toric exponent matrix:

    (J_ji)_(k,l) = [delta_kl (v_i)_j
                       -(v_i)_k delta_jl]/(v_i)_j².       (2)

Here k!=j,l!=i. The chain rule gives `J_kj J_ji=J_ki`, with J_ij evaluated
in the corresponding chart. For example det J_10=-1/x³, so this is an
invertible complex tangent map but generally not a unitary matrix in the
coordinate Euclidean metrics. A chart denominator cannot be zeroed out by
a dimension argument. Pullback on differential forms is the actual
substitution (1) and `dw_j=J_ji dw_i`; multiplicativity and the chain rule
give a morphism of local de Rham DGAs. No global rational geometric DB
comparison is inferred from that local analytic DGA statement.

## 2. Hermitian transport and a global nontrivial image bundle

Let n_i=1+sum|w_i,k|². In column tangent coordinates the Fubini–Study metric
matrix is

    H_i=(n_i I-w_i w_i*)/n_i².                           (3)

It is positive definite: Cauchy–Schwarz gives
`xi*H_i xi >= ||xi||²/n_i²>0` for xi!=0. The expression is the horizontal
quotient of the standard homogeneous metric, or directly the Hessian of
log n_i with column/conjugate conventions as in (3). Since
`n_i=|(v_i)_j|² n_j`, the potential difference is log of the squared modulus
of a nowhere-zero holomorphic function. Consequently

    H_i=J_ji* H_j J_ji,                                 (4)

and the local `(i/2pi) partial barpartial log n_i` forms glue to the same
closed Kähler form. Formula (4) is also checked exactly in Q(i) at supplied
fibres. It must not be replaced by `J*J=I`.

There is an actual global rank-one projection, unrelated to selecting a
line in the tangent bundle:

    P([Z])= Z Z*/(Z*Z) on the trivial bundle P²×C³.       (5)

Scaling Z by any nonzero complex number leaves P unchanged. Direct
multiplication gives P²=P=P*. Its image is exactly the tautological line
bundle O(-1); hence a real smooth global bundle is constructed, not just a
matching rank. The local holomorphic frame is e_i=v_i, with Hermitian
length h_i=n_i. Since e_j=e_i/(v_i)_j, fibre coordinates transform by
`t_ji=(v_i)_j` and `h_i=|t_ji|² h_j`. These are holomorphic line-bundle
transitions. In unit-length frames they become `t_ji/|t_ji|`, smooth unitary
transitions, generally not holomorphic. The orthogonal projector (5) is
smooth, not holomorphic: already on a P¹ coordinate line its matrix has
entries involving bar x/(1+|x|²). A holomorphic subbundle need not have a
holomorphic orthogonal projector.

Restricting any U_i to a supplied smaller open set restricts every formula,
and the comparison is literal restriction of coordinates/forms/metrics.
Thus cover refinement preserves these data functorially. This does not
identify Čech degree with a cell incidence degree or assert a comparison
with arbitrary PL subdivisions; the actual chain refinement is separate.

## 3. Projection gluing is an intertwining condition

For a supplied complex bundle with transitions g_ji and metrics satisfying
`H_i=g_ji* H_j g_ji`, supplied local endomorphisms P_i glue if and only if

    P_j g_ji = g_ji P_i                                (6)

on every overlap. This follows by requiring the image of a vector under P
to be independent of its chart representative; invertibility gives both
directions. Idempotence and H-selfadjointness are local and transport under
(6). Constant rank then yields a smooth image subbundle. Equal rank alone
does not give (6), and dimension alone does not construct a fold.

The finite receiver accepts three literal 2×2 tangent matrices, checks
idempotence and selfadjointness using (3), and returns every defect in (6).
Its positive fixture transports one H0-orthogonal projection by J_j0.
This is a compatible supplied fibre and a line distribution on the common
overlap where the formulas apply, **not a global splitting of TP²**. The
hostile fixture chooses the H_i-orthogonal projection onto the first
coordinate in each chart. All three have rank1 and are individually
orthogonal, but their overlap defects are nonzero. The program preserves
that failed-analysis flag rather than outputting a glued positive object.

## 4. Laws and their defect operators need their own transition data

Let a real orthogonal bundle have transitions U_ji satisfying their cocycle.
Local bilinear laws mu_i glue precisely when

    mu_j(U_ji x,U_ji y)=U_ji mu_i(x,y).                   (7)

For an actual positive family, take the trivial real rank8 bundle on P²,
choose three constant orthogonal unit-preserving sign gauges R_i, and set
`U_ji=R_j R_i^-1`,

    mu_i=R_i mu(R_i^-1 tensor R_i^-1),                    (8)

where mu is the inherited real octonionic tensor. Equations (7) and the
triple cocycle follow by cancellation and are literal bundle constructions.
This family is gauge-trivial; no nontrivial octonion bundle classification
is claimed. It is a distinct coefficient bundle, not TP² or O(-1).

If instead every local law is kept equal to the fixed mu, (7) requires
U_ji in Aut(O)=G2. General orthogonal changes are insufficient. Reflecting
e1 and fixing the remaining basis, including e0, is an exact hostile:
e1 e2=e3 in the inherited convention, but the two sides of (7) are -e3
and +e3. The service independently reconstructs the Cayley–Dickson tensor
and checks all64 products on nine overlaps, comparing transported laws
with the incorrectly held-fixed law.

For L_i(D)=D mu_i-mu_i(D tensor1+1 tensor D), conjugation
`C_ji(D)=U_ji D U_ji^-1` and output-tensor transport
`T_ji(B)=U_ji B(U_ji^-1 tensor U_ji^-1)` are isometries and satisfy

    L_j C_ji=T_ji L_i,  Q_j C_ji=C_ji Q_i, Q_i=L_i*L_i.  (9)

Thus the kernel projection, all spectral projections, and any fixed
polynomial in Q glue by the same intertwining criterion. This proves the
abstract supplied-bundle interface needed by the root weighted-law lane.
It does not supply a scalar weight or measure: the former must be a single
global function (local functions agree on overlap), and coordinate volume
densities must include the actual real Jacobian `|det_C J|²`. Trace
normalization, the law-operator domain, and positive lower weight bounds
are independent analytic data. Nonunitary holomorphic J changes require
the transported metrics, not unqualified Euclidean adjoints.

## 5. Exact receiver bounds and authority

`apoly/theory317_charts.py` takes canonical Gaussian-rational homogeneous
coordinates, three supplied tangent matrices and three unit-preserving
octonion sign gauges. All homogeneous entries are nonzero because the
service exercises the full triple overlap. Rational strings have length≤64
and numerator/denominator bit length≤128; floats, Booleans, expressions,
extra claimed certificates, wrong receiver IDs and malformed dimensions
are rejected. These are operational bounds, not bounds on the global
formula proofs (1)–(9).

The finite service verifies27 Jacobian cocycles, nine Hermitian metric
transports, the rank-one projector, and576 ordered basis-pair law tests.
The companion JSON is an executed fixture receipt, not independent training
data for each assertion. No atlas mutation, automatic theorem promotion,
standing benchmark discharge, or kernel-checked analytic theorem occurs.
