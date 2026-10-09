# Repairing an actual averaged conic projector before equivariant transport

Advisory new receiver-local derivation. Automatic promotions=0; root alone
adjudicates. This consumes the accepted actual conic bundle, rational
source CK projector e, actual hyperplane pi and Theory363 finite nilpotent
Chow correction as inputs. It does not replay those proofs.

The source-selected Ricci/RCD averaging passage2609.30153 explains a
useful cross-line operation: Reynolds averaging makes an object exactly
equivariant. Its analytic hypotheses and splitting estimates are not
imported to Chow. The local issue is that averaging idempotents does not
preserve idempotence, so a separate finite algebraic repair is essential.
André's accepted primary nilpotence theorem supplies the termination
premise on this actual Kimura motive; the polynomial below is proved here.

## 1. The actual group acting on both X and Y

Let L in X be Z0+Z1=Z2+Z3=Z4=0, Y=Bl_L X and b:Y->X. For a deck
representative r=(r0,r1,r2,r3,0), preservation of the literal L means
r0=r1 and r2=r3. Necessity follows by evaluating the generic point
[u:-u:v:-v:0] with u and v nonzero. Sufficiency is immediate. Thus its
stabilizer H has9 elements represented by(a,a,b,b,0), a,b in Z/3.
Each preserves the ideal sheaf of L and therefore acts on the literal
blowup by the universal property, with b H-equivariant. The full group
G of81 elements does not preserve L; rotation of coordinate0 alone is a
literal hostile. No full-G action on Y is invented.

All H automorphisms are over K=Q(zeta). H is Galois stable, with
conjugation h->h^-1. The source projector e is Q-defined. Let c be the
transpose blowdown graph and d the blowdown graph, and q=c pi d.
The accepted exact graph identity dc=Delta_X makes q idempotent. Pi
is H invariant exactly because every actual action preserves h as Chow
class. Consequently q is H invariant as a rational Chow correspondence
on Y. Both e and q realize the full middle projector on Y.

## 2. Reynolds averaging is not an idempotent operation

Define in End_Chow(h(Y))

                   A=(1/9) sum_(h in H) h e h^-1.             (1)

This is H invariant, Q-defined by Galois stability and rational transfer,
and realizes the same projector as e and q, because their realized
middle projector is canonical and H invariant. It need not satisfy A^2=A.
The defect B=A^2-A has zero realization and is numerical. The admitted
single-element nilpotence bound on h(Y) gives B^N=0 for N=4369. No ideal
nilpotence exponent or nonexistent multiplication of realization kernels
is being assumed.

The exact hostile is in M2(K[eps]/eps^3). Set

e=[[1-eps^2,eps],[eps,eps^2]], h=diag(1,zeta).

Then e^2=e, h^3=1, and all three conjugates agree at eps=0. Their average
is A=diag(1-eps^2,eps^2), with A^2-A=diag(-eps^2,-eps^2) nonzero. Its
square is zero. Thus even same-realization idempotents averaged by an
actual order-three group can fail idempotence. This exact ring fixture
is checked; it prevents a spurious source-averaging-to-Chow-projector cast.

## 3. A finite Hermite idempotent correction, with full polynomial proof

For any positive integer N put

P_N(x)=sum_(k=N)^(2N-1) binom(2N-1,k) x^k(1-x)^(2N-1-k).     (2)

Every term is divisible by x^N. By the binomial theorem the complementary
sum1-P_N has all its terms divisible by(1-x)^N. Hence
P_N=0 mod x^N and P_N=1 mod(1-x)^N. These two ideals are comaximal in
Z[x] (the binomial partition itself gives their Bézout identity), so
P_N^2-P_N is divisible by x^N(1-x)^N. Thus if(A^2-A)^N=0, evaluation
in any unital ring, with central integer coefficients and the one element
A, proves P_N(A)^2=P_N(A). This uses commuting powers of A, not a
commutative endomorphism ring. Also P_N-x is divisible by x(x-1), since
it vanishes at0 and1.

Set e_H=P_4369(A). Its degree is8737. It is an actual finite rational
Chow correspondence, exactly H invariant, Q-defined, and an idempotent.
Its realization is the same middle projector. Its difference from e is
numerical; the polynomial does not assert raw equality to e. The exact
checks instantiate the polynomial identities for N1 through6 and the
non-idempotent ring hostile. The general proof above, rather than those
finite examples or an enormous unexpanded coefficient file, establishes
the actual N4369 construction. For the hostile, P_2=3x^2-2x^3 repairs
A exactly to diag(1,0).

## 4. Finite equivariant conic-to-hyperplane comparison

Now BOTH e_H and q are actual H-invariant Chow idempotents. Put

U_H=q e_H+(1-q)(1-e_H)=1+r_H,
r_H=(q-e_H)(2e_H-1),
V_H=sum_(k=0)^4368(-r_H)^k.                                (3)

The realized r_H is zero, hence numerical, so r_H^4369=0 by the accepted
actual Kimura premise. The finite geometric series makes V_H a two-sided
inverse. Idempotent algebra gives q U_H=U_H e_H; all operands commute
with H, so U_H and V_H also commute with H exactly.

The actual maps

F_H=pi d U_H e_H : (Y,e_H)->(X,pi),
G_H=e_H V_H c pi : (X,pi)->(Y,e_H)                          (4)

satisfy G_H F_H=e_H and F_H G_H=pi exactly in rational Chow and commute
with every actual H action. The compositions are the same declared
covariant graph algebra, now with the corrected invariant projector;
b's H equivariance is supplied by the literal blowup action. This is an
honest rational H-equivariant comparison on actual carriers. It does not
silently assume the original source e already H invariant.

The original e is conjugate to e_H by the independent finite nilpotent
intertwiner recipe since their realizations agree. That conjugator need
not be H equivariant when e is not. Composing it retains an explicit
noncanonical comparison choice rather than asserting that the original
conic presentation and all its CM marks were equivariant. The averaged
projector is canonical relative to the specified H, source e and N;
changing any operand changes the retained construction fibre.

The full fibre remains visible: if U and U' are H-equivariant invertible
intertwiners e_H->q with the same realized identity, then W=U^-1 U'
commutes with e_H and H, has realized identity, and U'=UW. Conversely
such a W produces another comparison. W has two independent corner
operators e_H W e_H and(1-e_H)W(1-e_H), both invertible on their summands.
Thus equivariant comparisons form a torsor under the near-identity
centralizer, retaining kernel/image complement choices. A finite polynomial
choice supplies one point, not a proof that this choice fibre is trivial.

## Guards, hostiles and reopening

The construction uses rational1/9 averaging and the old rational Chow
inverse. It supplies no integral or Z_(3) comparison. The characteristic3
unipotent action h=I+[[0,1],[0,0]] on F3^2 is an order3 action whose
invariant line span(e1) has no invariant complement: a complementary line
has nonzero second coordinate and h moves it by a nonzero e1 component.
Thus a rational averaging construction cannot erase the actual integral
deck/parallel obstruction by changing coefficient rings.

Only the order9 line stabilizer is realized on Y. Full81deck equivariance
of the X projectors is established separately by the direct graph method;
that does not lift all81actions through the chosen blowup. Native GL10,
74-to10 and affine84/MHS matrices, arbitrary semistable family tracking,
principal polarization, marked field descent and standing Hodge target
correspondences remain missing operands. A changed geometric center or an
actual full-deck equivariant common resolution reopens the latter question.
