# Theory348 — actual-cell metric transport and four-cell response

Baseline `4a6c622c89bf83ec4c8e1172121af56cefdd0141`; Theory345's addressed
three-skeleton and the separately constructed Theory348 completed receiver
remain distinct. This application uses their actual signed cellular boundaries
over Q, extended to finite real inner-product spaces. No old public receiver
dimension cap changes. No geometric Hodge/deRham identification, affine
positive-perturbation concavity, Ricci trajectory, or diffuse Gamma realization
follows. All traces below are ordinary finite-dimensional traces.

Write Bk:Ck→C(k−1) for the increasing-axis-wedge boundaries, and Dq=B(q+1)^T
for cochain differentials. The retained dimensions are (81,324,486,324); the
completed dimensions are (81,324,486,324,81). The evidence freezes every sparse
column of B1 through B4, including the 81 actually adjoined oriented four-cells.
The executable reconstructs these columns from the new integral constructor,
checks all 891 boundary-square columns, and checks all 1296 completed unit
Laplacian columns against the scalar product-circle graph. These are actual
cell checks, rather than a small pilot or a rank digest.

For one three-edge circle, both degree-zero and degree-one unit Laplacians
are 3I−J, with eigenvalues 0,3,3. Tensoring four circles makes the completed
unit Laplacian the same scalar graph operator on each increasing-axis block.
Consequently its degree-k eigenvalues are 3j with multiplicities
binom(4,k)binom(4,j)2^j, j=0,…,4. The differential at a frequency with j>0
is exterior multiplication by a vector of squared length 3j. A unitary basis
change taking that vector to the first coordinate splits its exterior algebra
into an exact pair: the rank of the incoming degree-three map is binom(3,2)=3,
and that of the outgoing degree-three map is binom(3,3)=1. The retained degree
three spectrum therefore has zero multiplicity 84 and eigenvalue 3j
multiplicity 3binom(4,j)2^j for j>0. The completed zero multiplicities are
(1,4,6,4,1), the retained ones (1,4,6,84). The lower degrees share actual
differentials, so attachment does not change their operators at a fixed metric.

The completed unit spectral projector E_j has entries zero between different
axis blocks and, within a block, coefficient
[z^j](1+2z)^e(1−z)^(4−e)/81, where e counts equal origin coordinates.
The retained degree-three zero projector is P0 below; for j>0 its projector
is (B3^T B3)E_j/(3j). The incoming and outgoing exact pairs in the exterior
algebra prove these are idempotents with the stated ranks. The evidence keeps
the complete five-by-five coefficient table and verifies resolution of the
identity, idempotence and the actual Laplacian eigen-equation in all five
sectors on an addressed nonconstant input in each receiver.

Let L0=B4^T B4 on the 81 four-cell coordinates. For two origins having e
equal coordinates, its mean-zero Green matrix is

    L0+(v,w) = (1/243) sum_{j=1}^4 c_j(e)/j,
    sum c_j(e)z^j = (1+2z)^e(1-z)^(4-e).

This comes from tensoring the spectral idempotents J/3 and I−J/3, whose
entries are respectively 1/3 and 2/3 on the diagonal, −1/3 off the diagonal.
Thus L0 L0+=I−J81/81 and L0+1=0; all 81 columns are checked exactly.
Put Pb=B4 L0+ B4^T, F0=four axis-constant J81/81 blocks, P0=Pb+F0 and
Q0=I−P0. The actual equation B3 B4=0 and the constant-block equations show
that Pb and F0 have orthogonal ranges in ker B3. Their ranks are 80 and 4,
respectively, so P0 is exactly the retained harmonic projector and Q0
projects onto E=im D2=im B3^T. This keeps the lost attachment classes
distinct from an effect of changing a positive metric.

Only degree three changes its Gram matrix. Take U=(e0,e1), the two addressed
cells at origin (0,0,0,0) with axes (0,1,2) and (0,1,3), and

    G(t)=I+U K(t) U^T,  K(t)=[[t²,t],[t,0]],  |t|≤1/4.

The active block has determinant one and inverse [[1,−t],[−t,1+t²]]. Its
perturbation has operator norm at most its maximum absolute row sum 5/16;
therefore (11/16)I≤G≤(21/16)I uniformly. At t=1/4 and s=−1/4 its commutator
has active block [[0,−1/32],[1/32,0]]. This is a genuinely noncommuting
family, with exact positive-definiteness guards throughout the interval.

For the actual addressed cells, direct Green reconstruction gives

    A=U^T Q0 U=[[20/27,17/162],[17/162,20/27]],
    B=U^T Pb U=[[20/81,−17/162],[−17/162,20/81]].

Define C(t)=(I+K A)^−1 K, which is symmetric. To project x=e+s, e∈E,
s∈ker B3, G-orthogonally away from E, solve
(I_E+Q0 U K U^T|E)v=Q0 U K U^T s. The solution is v=Q0 U C U^T s.
It follows, with the order and sign fixed by this local normal equation, that

    Q_G=Q0+Q0 U C U^T P0,
    R_G=I−Q_G=P0−Q0 U C U^T P0.

R_G is the actual retained harmonic projector: its kernel is E, its image is
E^⊥G, and G R_G is symmetric. In particular R_G²=R_G and Tr R_G=84.
The evidence contains the full 324×2 addressed P0 U and Q0 U factors,
not just their digests. It checks B3 G R_G=0 on all 324 input columns.

Let H0 be the four axis-constant columns, with H0^T H0=81I4. Since D3 E=0,
H_G=R_G H0 remains closed for the completed differential. These four
independent columns represent the unchanged four completed cohomology classes,
and their exact Gram matrix and projector are

    H_G^T G H_G=81I4+diag_block(C,0_2),
    F_G=H_G(H_G^T G H_G)^−1 H_G^T G.

All four actual harmonic columns satisfy D3 H_G=0 and B3 G H_G=0 exactly.
The evidence preserves the entire 324×4 H_G, its 4×4 Gram matrix and inverse;
this specifies the actual rank-four projector without a large dense inverse.
In degrees 0,1,2 and completed degree 4 the harmonic projectors remain the
axis-constant blocks, because their cocycle space, incoming image and own
Gram matrix are unchanged. If a column is normalized instead to unit period
on a minimal coordinate three-torus, divide H_G by 27; its baseline squared
norm is then 1/9, not 81. These are cochain norms and finite cellular periods.

There is also a second exact construction of the attachment projector.
Write J(t)=I−G(t)^−1 on the active block, so J=[[0,t],[t,−t²]], and W=B4^T U.
The actual completed degree-four Laplacian is

    L4(G)=L0−W J W^T,
    L4(G)+=L0+ +L0+ W (I−J B)^−1 J W^T L0+.

This is the Woodbury identity on the mean-zero subspace; W has mean zero.
All 81 weighted Green columns are checked against the actual differential.
The coexact degree-three projection is

    A_G=G^−1 B4 L4(G)+ B4^T=R_G−F_G.

The last equality is checked on every one of the 324 addressed input columns.
It also follows intrinsically: im(G^−1 B4) lies in E^⊥G because B3 B4=0,
and its G-orthogonal complement within that space is the completed harmonic
space. Hence R_G=F_G+A_G is a G-orthogonal splitting into ranks 4 and 80.
For x in the retained harmonic space,

    ||x||_G²=||F_G x||_G²+||A_G x||_G²,
    D3 A_G x=D3 x,   ||A_G x||_G²≤(7/16)||D3 x||².

Indeed D3 maps im A_G bijectively to mean-zero C4, and its positive squared
singular values are at least 3/(21/16)=16/7. This is an attachment residual
and norm law; the eighty lost harmonic dimensions are not metric instability.

Apply the proved universal finite-metric theorem of Theory346 to these
actual differential matrices, without routing them through its dimension-24
pilot receiver. Its general ordered positive spectral comparison factors
are 11/21 and 21/11. Since only G3 changes here, the stronger adjacent-map
comparisons are [11/16,21/16] for D2 and [16/21,16/11] for D3. Thus the
uniform complement gaps are 3 in degrees 0 and 1, 33/16 in degrees 2 and 3,
and 16/7 in completed degree 4. These are certified lower bounds, not claims
that the deformed eigenvalues equal those numbers. For every τ≥0,

    b_k≤Tr exp(−τ L_k(G))≤b_k+(dim Ck−b_k)exp(−τ γ_k).

There is an exact finite heat comparison across attachment, beyond the
dimension statement. The positive degree-three spectrum in the retained
receiver is the D2 singular spectrum; the completed receiver adds the D3
singular spectrum and drops eighty harmonic zeros. The completed degree-four
operator has that D3 spectrum and one harmonic zero. Therefore, at every
parameter value and τ≥0,

    Tr exp(−τ L3_ret)−Tr exp(−τ L3_full)
      =81−Tr exp(−τ L4_full),
    80(1−exp(−16τ/7))≤this difference≤80(1−exp(−192τ/11)).

At the unit metric this difference is 81−(1+2exp(−3τ))^4. No infinite heat
trace or Mellin/logarithmic-tail statement is inferred from this finite law.

The positive pseudodeterminants likewise obey
det_positive L3_full=det_positive L3_ret·det_positive L4_full. Sylvester's
determinant identity on the fixed unit exact image and the mean-zero Green
update give the metric multipliers

    r(t)=det(I+K A)=1+(17/81)t+(5329/26244)t²,
    a(t)=det(I−J B)=1+(17/81)t+(1723/8748)t²,
    det(H_G^T G H_G)/81^4=a(t)/r(t),
    r(t)−a(t)=(40/6561)t².

The unit retained factor is ∏_{j=1}^4(3j)^{3binom(4,j)2^j}; the unit attachment
factor is ∏_{j=1}^4(3j)^{binom(4,j)2^j}. The harmonic Gram identity follows
also from det(I+C/81)=det(I+K(A+I/81))/det(I+KA), because A+I/81=I−B and
det(I+K)=1. This supplies an alternate quotient-norm derivation and is
checked exactly. At t=1/4 the multipliers are 447265/419904 and 149035/139968.

Metric transport has a useful exact cocycle law. Define T(t←s)=R_t on the
retained harmonic representatives at s. Since R_s x−x∈E and every R_t
annihilates E, R_t R_s=R_t, so transports compose exactly and have inverse
T(s←t). They preserve the cohomology class and D3 detector. On completed
harmonics R_t H_G(s)=H_G(t), so the same law holds on the closed subspace.
Their squared-norm comparison is between 11/21 and 21/11: each representative
minimizes the corresponding Gram norm within its fixed class.

One can bound their coordinate change without taking a matrix square root.
With V=Q0 U, (I+KA)^−1=I−K V^T(G|E)^−1V, so its norm is at most
1+(5/16)/(11/16)=16/11. Differentiating C gives
C'=(I+KA)^−1 K' (I+AK)^−1. Since ||K(t)−K(s)||≤(3/2)|t−s|,
||R_t−R_s||≤(384/121)|t−s|. This bound respects noncommuting Grams.

The G-orthogonal attachment projection on an arbitrary nonclosed retained
class need not commute with transport. The executable hostile control takes
x=R_0 e0 and compares F_(1/4) R_(1/4)x with R_(1/4) F_0 x; their first
address differs by −5277176/13331627855. Compatibility on completed closed
classes remains exact. Thus class transport, attachment detection and
metric best approximation are separate typed operations.

Authority is receiver-local mathematical proof with exact rational
reconstruction of actual cells and projectors; `automatic_promotions=0`.
The strict literal packet admits only these two receivers, fixed orientation,
fixed differential recipe and compact Gram interval. SPD degeneration, altered
dimensions, normalized/center-valued trace and an illicit four-cell omission
are rejected. The finite construction does not discharge standing geometric
or polynomial realization clients. Reopening requires a changed differential,
coefficient/period/orientation receiver, a broader metric family, or a separately
verified geometric or analytic producer.
