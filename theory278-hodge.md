# Theory278 — the actual affine Milnor receiver and its two cycle coordinates

ADVISORY proof and exact bookkeeping, pending independent review and main
admission. Baseline `56c4207159f7116aa81ad7d44ff27d1cbebd8709`;
`automatic_promotions=0`. The Theory278 blind packet was frozen first.
Coefficients are Q, with C used to diagonalize finite automorphisms.
The actual first-block affine receiver and actual proper maps of Theory277
are retained. No Chow vanishing/nonvanishing or projective extension is proved.

## 1. A proper radial exhaustion, with all its critical levels

Put

    H=a^2+(b^4-d^4)^2-q^8-h^8,       X=H^-1(-1),
    f=a^2-q^8-h^8,                   g=(b^4-d^4)^2,
    rho=|a|^2+|b|^8+|d|^8+|q|^8+|h|^8.

The positive weights are (4,1,1,1,1), and H and rho both scale by t^8
under real weighted dilation t. Rho is smooth, proper and positive away
from the origin. Its positive level boundaries are smooth. The critical
locus of H has a=q=h=0 and b^4=d^4, hence critical value zero only.
In particular every F_c=H^-1(c), c!=0, is smooth.

At a critical point of rho restricted to F_c there is lambda in C such that
rho_(bar z)=lambda overline(H_z) for each variable. An active a, q or h
forces |lambda|=1/2. Write B=b^4-d^4. For active b and d respectively,
the two remaining Lagrange equations simplify to

    b^4=2 lambda bar(B),             d^4=-2 lambda bar(B).       (1)

For example multiply 4b|b|^6=8lambda bar(b)^3 bar(B) by b^3
and cancel |b|^6. If both are active, B!=0 and B=4lambda bar(B),
so |lambda|=1/4 and necessarily a=q=h=0. If only one is active,
|lambda|=1/2. At least one variable is active since c!=0.
The weighted antiholomorphic Euler identity gives

    4rho = lambda overline(sum_z weight(z) z H_z)
         = 8 lambda bar(c).

Consequently every critical value of rho|F_c is exactly one of

    |c|/2, |c|.                                               (2)

Both occur: take only a active for the second, and a=q=h=0,
b^4=-d^4!=0 for the first. Thus there are no unexamined critical points
at infinity. The same argument with unused variables omitted gives the
corresponding bound rho<=|c| for f and g separately.

For every R>|c|, the negative normalized gradient of rho|F_c gives a
deformation retraction onto rho<=R: on each compact band it is smooth,
exists until reaching R, and decreases rho at unit speed. There is no
completeness assertion on an infinite-time trajectory. The flow commutes
with every finite unitary symmetry preserving H and rho, by taking the
invariant induced metric. This includes all automorphisms in Section 4.

The weighted balls rho<epsilon form a cofinal neighborhood basis at zero.
For 0<|c|<epsilon, the local truncated fibre includes into F_c by a
homotopy equivalence, since epsilon>|c|. Scaling a fixed nonzero fibre
by a chosen eighth root of c/(-1) identifies its sufficiently large
sublevel with that local fibre. This constructs the global/local
comparison for THIS polynomial, including equivariance; it is not an
appeal to weighted homogeneity without an infinity check.

## 2. The mixed-Hodge bridge is an algebraic nearby-cycle morphism

The flow itself is not a Hodge morphism. Here is the additional algebraic
map needed for that conclusion. Make the finite base change c=-t^8 and set

    Y={H(z)=-t^8},      pi:Y->A1_t,
    m:X x A1->Y,       (x,t) |-> (t^4 a,t b,t d,t q,t h,t).     (3)

This is an algebraic map, an isomorphism over t!=0. Its special-fibre map
is the constant map X->{(0,0)}. Use the natural nearby-cycle pullback
morphism, in the derived category of algebraic mixed Hodge modules,

    m_0^* psi_pi Q_Y  ->  psi_pr m^* Q_Y = Q_X.                (4)

No arbitrary-pullback base-change ISOMORPHISM is invoked. Formula (4)
is only the canonical natural morphism, which exists without properness.
If V is the stalk of psi_pi Q_Y at (0,0), its left side is the constant
mixed-Hodge complex on X with fibre V. The adjunction unit and (4) give
an actual morphism of mixed-Hodge complexes

    V -> R Gamma(X, V_X) -> R Gamma(X,Q).                       (5)

Topologically, restrict (5) to any compact sublevel X_R, R>1. For small
t, m identifies X_R with the corresponding sublevel in the local fibre
H=-t^8. Naturality of nearby cycles identifies the induced map with
restriction of local Milnor cohomology to this scaled sublevel. Section 1
shows that this is an isomorphism, and X_R->X is also a homotopy
equivalence. Therefore (5) is a quasi-isomorphism on underlying rational
complexes. Conservativity of the rational realization and strictness of
morphisms of mixed Hodge structures make its cohomology isomorphisms
genuine MHS isomorphisms. Properness of m is neither true nor used.

The finite base change kills the finite monodromy, retaining its deck
action; the fibre and local nearby MHS are compared with this action
recorded. The same construction applies to f and g. All the finite
automorphisms used below commute with (3), so the MHS comparison remains
equivariant. This paragraph is a separate proof obligation for review:
if (4)-(5) were unavailable in the declared receiver, Sections 1, 3 and
the six-dimensional topological sector below survive, while the final
two-Hodge-coordinate conclusion must be withheld.

## 3. Shifted Thom–Sebastiani in the now-identified receiver

Saito, arXiv:2605.05782v1, Theorem 2.5, applies to constant rational
complexes: Crit(f)={0}, Crit(g)={b^4=d^4}, and both critical values are
zero. The nonisolated g is allowed. Retain phi[-1], which yields

    Htilde^n(X,Q) = directsum_(p+q=n-1)
                    Htilde^p(F_f,Q) tensor Htilde^q(F_g,Q).   (6)

The isomorphism is natural for our factorwise automorphisms. For f,
apply the same theorem to a^2, -q^8 and -h^8. Their reduced H0 ranks
are 1,7,7, so F_f has reduced cohomology only in degree 2, rank49.
The global fibre g=1 is the disjoint union C_+ and C_- of
b^4-d^4=+1,-1. Each is a smooth projective plane quartic of genus3
with four distinct points at infinity removed. Hence Htilde^0(F_g)
has rank1 and H^1(F_g) has rank18, with no other reduced cohomology.
The actual X is connected and therefore

    H^0(X,Q)=Q,        H^3(X,Q)=Q^49,        H^4(X,Q)=Q^882,   (7)

with all other positive-degree groups zero. This computation is now a
global-fibre statement because Section 1 supplied the missing comparison.
It is NOT a cycle-class computation.

The intrinsic MHS of H^1(F_g) has weight1 dimension12 and weight2
dimension6. Indeed, the localization sequence for each compact quartic
adds the three-dimensional kernel of Q(-1)^4->Q(-1). In contrast,
H^1 of Theory277's compact genus9 curve is pure weight1, dimension18.
Thus these two dimension18 receivers cannot be isomorphic as MHS.
Equality of Betti dimensions is an explicit false friend, not a transport.

## 4. Symmetries of the ACTUAL proper correspondence

Retain the full proper graph maps P_+,P_-:Gamma->X of Theory277, with
P_-=tau_q P_+, tau_q:q->i q. The actual residual classes obey

    z=[K_+]-[K_-]=(P_+* - P_-*)[Gamma]/4,
    j_*c=-z/2=-(P_+* - P_-*)[Gamma]/8.                       (8)

For the original residual equations, direct substitution shows:

    tau_q:q->i q                    exchanges K_+,K_-;
    beta:b->-b                      exchanges K_+,K_-;
    delta_d:d->-d                   exchanges K_+,K_-;
    sigma:(b,d,h)->zeta8(b,d,h)      fixes each K_s;
    kappa:(a,b,d)->(-a,d,b)          fixes each K_s.           (9)

These are automorphisms of the actual X. In particular z, and hence
cl(j_*c), is odd under tau_q,beta,delta_d and invariant under sigma,kappa.
No source-only invariant or guessed class replaces these maps.

For a smooth complex fourfold, the Borel–Moore class of a complex surface
is identified by Poincare duality with ordinary H^4(X,Q(2)). Proper
pushforward of cycles agrees with proper Borel–Moore pushforward; under
an automorphism the latter corresponds to inverse pullback on ordinary
cohomology. The signs and invariant eigenvalues in (9) are unchanged
under inversion. Thus (9) imposes the stated pullback conditions on the
ordinary cycle class, with the Tate twist retained when asserting type.

Over C, label the 49 one-dimensional f-characters by (j,k), 1<=j,k<=7.
They have q->zeta8 q eigenvalue zeta8^j, h->zeta8 h eigenvalue zeta8^k,
and a->-a eigenvalue -1. This follows directly from the reduced
cohomology of the eight-point fibres and naturality of (6).

For C_+ and C_-, use the nine quartic de Rham character classes

    omega_rs=(1/4)b^(r-1)d^(s-4) db,        1<=r,s<=3.       (10)

They extend across d=0 using dd=b^3 d^-3 db. The nine nontrivial
coordinate characters form a basis, equivalently from shifted TS for
b^4-d^4; their period residues give these representatives. For r+s<4
the class is of type(1,0), for r+s>4 of type(0,1), and for r+s=4
of type(1,1), weight2, coming from infinity. Let T_g denote geometric
pullback by (b,d)->zeta8(b,d), which exchanges the two components.
On their omega_rs copies its off-diagonal entries are
zeta8^(r+s-4). Therefore its two eigenvalue exponents are

    l=r+s or r+s+4 (mod8).                                 (11)

The sign maps b->-b and d->-d act by (-1)^r and (-1)^s.
The transposition S:(b,d)->(d,b) exchanges components and sends
omega_rs to omega_sr: substitute dd=b^3 d^-3 db in its pullback.
On the T_g eigenvalue zeta8^l, its component-exchange sign is
zeta8^(l-r-s+4), equal to +1 or -1, followed by (r,s) transposition.

The first four conditions in (9) impose

    j in {2,6},       r,s odd,       k+l=0 (mod8).            (12)

They leave a 12-dimensional sector. Since a-flip acts by -1, kappa
invariance requires S=-1. This leaves exactly the following six lines:

| j | k | quartic mode | l |
|---|---|---|---|
| 2 or 6 | 6 | (r,s)=(1,1) | 2 |
| 2 or 6 | 2 | (r,s)=(3,3) | 6 |
| 2 or 6 | 4 | symmetric (1,3)+(3,1) | 4 |

For the mixed modes l=0 would require k=0 and is absent. For equal
r,s, the alternative l gives the wrong S sign. These are actual-cycle
constraints: (8) has six possible ordinary cohomological coordinates,
not 882 unconstrained coordinates. H^3(X) has no beta-odd part, since
beta fixes both connected components of F_g and acts trivially on its
reduced H0. This last fact is not an injectivity assertion for a Gysin map.

## 5. The twisted Hodge calculation leaves TWO possible coordinates

Use Saito Theorem 5.3 and equations (5.1)-(5.3), not an ordinary tensor
of filtrations. Our eigenvalue exponents e describe GEOMETRIC pullback.
Local-system continuation around the parameter is its inverse: transport
from one fibre to the next acts on cohomology by inverse pullback of the
geometric transport. Thus Saito's eigenvalue exp(-2pi i alpha) has
alpha=e/8-1 for e!=0, and alpha=0 for e=0. This convention is tested by
the affine curve x^2+y^2=1: two (-1)-eigen H0 objects produce H^1=Q(-1),
not Q(0). Reversing convention without also reversing characters gives
incorrect holomorphic/antiholomorphic labels.

For two one-dimensional modes with types(p_1,q_1),(p_2,q_2), weights
w_1,w_2, and these alpha,beta, (5.1)-(5.2) gives

    p_out=p_1+p_2+1_(alpha+beta<=-1),
    w_out=w_1+w_2+eta,
    eta=0 if alpha*beta=0;
        2 if alpha+beta=-1;
        1 otherwise.                                        (13)

Starting with the type(0,0) reduced cohomology of the one-variable finite
fibres computes every f-character by two applications of (13). Its
weight is2 except geometric monodromy1 characters, whose weight is3.
Combine these with the actual intrinsic quartic types above. All relevant
monodromies are finite, so N=0. The beta correction (5.3) is not discarded:
it fixes the rational/de Rham comparison and period normalization. It is
a nonzero scalar on these semisimple lines and does not change their
dimensions or Hodge types. No numerical period is calculated here.

| j | k | quartic mode | Hodge type in H4(X) | weight |
|---|---|---|---|---|
| 2 | 6 | 11 | (3,1) | 4 |
| 2 | 2 | 33 | (2,2) | 4 |
| 2 | 4 | 13+31 | (3,2) | 5 |
| 6 | 6 | 11 | (2,2) | 4 |
| 6 | 2 | 33 | (1,3) | 4 |
| 6 | 4 | 13+31 | (2,3) | 5 |

These calculations use the actual MHS comparison (3)-(5). The six
character lines are stable under the algebraic automorphisms, and the
listed weight-graded lines are distinct characters; no nonsplit extension
between them is being silently split. A codimension-two algebraic cycle
class is a morphism Q(-2)->H^4(X,Q), so strictness forces it into weight4
and type(2,2). Therefore cl(j_*c), equivalently the actual proper signed
pushforward (8), has at most the TWO conjugate coordinates

    (j,k;quartic,l)=(2,2;33,6), (6,6;11,2).                  (14)

Their geometric full monodromy eigenvalues are -i and +i respectively.
Over Q the potential receiver has dimension2; its existence does not
force either coordinate to be nonzero, or provide rational generators
realized by cycles. This is a sharpened native receiver, not a numerical
coincidence with an earlier rank2 support observer.

## 6. What the actual correspondence still has to do

Functoriality of cycle classes gives a literal version of (8) in the
receiver (14). But neither the weighted radial retraction nor the TS
isomorphism computes the image of the noncompact proper-over-X graph
Gamma's fundamental Borel–Moore class. To finish that response one must
evaluate either of the two actual equivariant period/intersection
coordinates, with the rational comparison scalar and the same P_+ kept.
The common abstract product source does not identify its two embeddings.
The genus9/affine-quartic weight mismatch above actively forbids using
the matching dimension18 as this missing map.

Even simultaneous vanishing of the two ordinary cohomology coordinates
would prove only homological triviality, not z=0 in CH_2(X)_Q. Nonzero
evaluation would imply affine Chow nonvanishing for this supplied class,
but would still not calculate the full support-pushforward kernel or
extend an observer over projective infinity. Second-block transport and
all fifteen standing hard obligations remain unchanged and open.

## 7. Exact validation and authority

`apoly/theory278_hodge.py` checks weighted Euler degrees, the consequences
of the proved Lagrange magnitudes, all finite character selections, the
twisted Hodge table, conjugation, the Tate control and the weight18
false friend. Four unit tests pass. It does not execute analytic flows,
mixed-Hodge-module functors, Chow groups, or any cycle coordinate.

Origin: the exhaustion, native algebraic contraction bridge and actual
cycle-symmetry reduction were derived manually from the supplied equations.
The shifted and twisted TS mechanism is source-scoped to the pinned Saito
paper, with all stated hypotheses checked. The two-coordinate bound is
an advisory mathematical argument for separate skeptical review; it is
not an automatically promoted theorem, a formal kernel or an evaluated
period. The corpus packet separately records a source-local Hilbert-series
inconsistency found in the orthogonal reader lane, without importing it.
