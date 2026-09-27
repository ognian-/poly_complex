# An intrinsic two-channel anchor recovers the word, but not its phase

Keep the exact Theory287 operator on F2:
L=4-x-x^-1-y-y^-1, B=[[L,c alpha w],[0,L]], Delta=B*B,
c>0, |alpha|=1. Group addresses are fixed. The two-channel frame is an
unknown CONSTANT scalar unitary V, so observed coefficients are

    A'_v = V* A_v V,  A_v=(tau(v^-1 Delta_ij))_ij.

Assume 2<=|w|<=R with integerR>=2. This is a genuine additional guard,
not a theorem for short words or arbitrary operator-valued frame changes.

## Exact anchor and recovery

Write d_v for the known scalar coefficient of L² and f_v for that of Lw.
Then

    A_v = d_v I + [[0,c alpha f_v],[c conjugate(alpha) f_(v^-1),c² 1_(v=e)]].

Since |w|>=2, f_e=f_(e^-1)=0, and d_e=20. Thus

    A'_e=20I+c²P,       P=V*diag(0,1)V.

The positive eigenspace of A'_e−20I determines P intrinsically; the channel
ordering is fixed by eigenvalues20 and20+c², not an arbitrary eigenbasis.
For every v!=e,

    q(v)=||(I-P) A'_v P|| = c |f_v|.

These rank-one operator norms equal4c at v=w, c at its four left neighbors,
and zero otherwise. Querying the same candidate ball B_R suffices to find
the unique maximum, without reconstructing V or a scalar phase. At v=e
the cross block is zero by construction. This strictly extends the old
known-frame observer on its stated long-word receiver.

## Noise with a proved eigengap budget

Suppose full matrix estimates have operator-norm error<=epsilon. Symmetrize
the identity-address estimate; this does not increase that error. Assume
epsilon<c²/2. Its upper eigenvalue after subtracting20I is >=c²−epsilon,
and its lower one is <=epsilon, so threshold c²/2 defines a unique rank-one
projector Ptilde. For its unit high eigenvector u,

    lambda (I-P)u = (I-P) E u,

where ||E||<=epsilon. Hence

    ||Ptilde−P|| <= d := epsilon/(c²−epsilon).          (1)

The equality between this projection norm and the sine of the angle follows
by writing the two rank-one projectors in the plane spanned by their unit
vectors. No unquantified eigenvector-continuity claim is needed.

For v!=e, ||A_v−d_v I||<=4c. The scalar identity vanishes between the two
complementary projectors, even after perturbation. Therefore the computed
qtilde obeys

    |qtilde(v)−q(v)| <= epsilon+8c d.                  (2)

At e set qtilde(e)=0. If the right side of(2) is strictly less than3c/2,
the center remains the unique maximum. Using M=(8+c)² and the Theory287
k-time response, a sufficient full-matrix error is

    epsilon=b_k t^k M^(k+1)+2 gamma_k eta/t,

where eta bounds EACH RAW scalar resolvent observation. All matrix entries
use (delta_(v,e) I−Q_v(t_j))/t_j, not the off-diagonal-only formula.
The coefficient map is contractive: compose left multiplication by the
group unitary with the matrix-valued conditional trace. The deterministic
bias is therefore bounded by the operator response bias, and the four-entry
noise contributes the displayed factor2. Cost is4k|B_R| scalar observations;
the identity-address anchor is already in this ball. These are sufficient
bounds, not an optimal query or statistical estimator theorem.

## Essential residuals and hostiles

Unknown diagonal phase remains invisible: the same observed matrices can
be obtained with alpha≠1,V=I or alpha=1,V=diag(conjugate(alpha),1).
Thus the word is recovered but the phase cannot be. A single-entry observer
cannot perform this construction. For |w|<=1 the identity coefficient has
an extra off-diagonal term and (A'_e−20I)/c² need not be a projector; the
present recipe must reject that unverified guard rather than silently apply
the old anchor. Variable or group-valued frames are outside the theorem.

The exact companion generates finite reduced-word coefficient matrices,
conjugates them by rational unitary frames, and reconstructs the word from
the anchor without supplying the word to the recovery function. These are
finite controls for the argument, not a proof by sampling or a new atlas
ranker. The broader discrete-Lie benchmark remains open.
