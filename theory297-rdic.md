# Projection-resolving RDIC incidence

## Exact operator theorem

Let (M,tau) be a finite von Neumann algebra with faithful normal finite
trace, and let E and E_i be finitely generated Hilbert M-modules. All maps
below are bounded adjointable M-linear maps. Put F=direct_sum E_i and let
W:F->E have blocks T_i. A projection-resolving incidence chart satisfies

    WW*=sum_i T_i T_i*=1_E.                              (1)

Then W* is isometric, Q=W*W is an orthogonal projection on F, and
F=im(W*) orthogonal_sum ker(W). In particular

    dim_M E = sum_i Tr_(E_i)(T_i* T_i),
    dim_M ker(W) = sum_i dim_M E_i - dim_M E.             (2)

Proof: (W*W)^2=W*(WW*)W=W*W; im(Q)=im(W*), ker(Q)=ker(W).
The trace identity follows by cyclicity of the canonical module traces.
Dimension additivity gives (2). If j:E->K is an isometry with jj*=p,
the ambient blocks jT_i satisfy sum_i(jT_i)(jT_i)*=p exactly.
These are standard operator-frame mechanisms, now proposed as an RDIC
receiver; their general existence is not an original theorem of this atlas.

Incidence count, full source-module dimension and weighted trace contribution
are different quantities. If each T_i is a partial isometry and (1) holds,
its final projections are pairwise orthogonal: multiply the sum by a final
projection on both sides and use positivity. Thus genuinely overlapping
redundancy requires general contractions, not an unweighted sum of projection
dimensions. The original orthogonal incidence partition in Theory200 is a
special case; no earlier evidence is replaced.

## Native real-rank Hamilton example

For M=M_3(C), tau=matrix_trace/3, take e=diag(1,0,0) and
E=(e L2(M))^4. Its module trace dimension is4/3. Its ordinary complex
dimension is12, not4/3. Let I,J,K be the usual real4x4 left quaternion
matrices acting on the four module summands. They commute with the right
M-action and satisfy I^2=J^2=K^2=IJK=-1.

Set W=(3/5 identity_E,4/5 identity_E). Then WW*=1_E, all incidence
maps intertwine I,J,K, and ker(W)={(4x/5,-3x/5):x in E} has trace
dimension4/3. The weighted trace contributions are12/25 and64/75,
whose sum is4/3; each full source has dimension4/3. This is an actual
matrix-module example, not a fractional basis or a new division algebra.
For a II1 factor with a projection e of trace t, the same construction has
rank4t. Using finite direct sums covers every finite nonnegative real rank.
The ordinary chain degree remains a separate integer when a chain differential
is supplied. No smooth varying finite-dimensional vector-bundle rank is claimed.

The standard real Cayley-Dickson derivation algebra stabilizes at g2 for
doublings from the octonions onward (dimension14, not algebra dimension14).
McCrimmon's Schafer derivation theorem is the source for that fact. This
does not automatically equip the modules above with an octonion product.

## Normalization, symmetry and spectral obstruction

For general incidence B:F->E put S=BB*. If S>=a 1_E with a>0,
bounded functional calculus gives W=S^(-1/2)B and WW*=1_E. For unitary
actions U_E,U_F with B U_F=U_E B, S commutes with U_E and the normalized
W still intertwines. The same applies to the quaternion unitary generators.
Intertwining only Lie-algebra generators requires the adjoint compatibility
needed to deduce commutation of S; it is not automatic for arbitrary actions.

The normalization has norm ||S^(-1/2)||<=a^(-1/2). If another positive
operator S' also has lower bound a, the resolvent integral gives

    ||S^(-1/2)-S'^(-1/2)|| <= ||S-S'||/(2 a^(3/2)).      (3)

Indeed use pi^-1 integral_0^infinity t^(-1/2)(S+t)^(-1)dt and the
resolvent identity; the scalar integral is pi/(2a^(3/2)). This is an
operator-norm stability estimate, not a Ricci-flow convergence theorem.

For finite rational matrices there is an exact dual alternative without
adjoining square roots. If p is the target projection and pB=B with full
target range, A=S+(1-p) is invertible, V=A^-1 B, and

    BV*=p,              Q=B* A^-1 B,              Q^2=Q. (4)

The resulting dual is not necessarily a Parseval chart. Formula (4) separates
rational reconstruction from metric normalization and supplies a literal
checker. Rational reconstruction need not be integral: B=[2] needs V=[1/2].

When B is multiplication by x on L2([0,1]), its range is dense but S=x^2
has no positive lower bound. Polar decomposition gives a bounded partial
isometry, but S^(-1/2) is unbounded and the inverse/normalization procedure
above is not norm-stable. Thus dense reachability is not a uniform reconstruction
certificate. This is a specific reopenable spectral guard, not nonexistence
of every possible coisometry.

## Fold and higher structure

The lossless linear fold retains W itself (or the identified isometry
im(Q)->E), Q including off-diagonal overlaps, ker(W), and the source metrics
and actions. Q alone does not retain addressed target transport: W and -W
have the same Q but differ as maps. Counting dimensions or retaining only the
spectrum of Q loses the addressed target. For example on H^2, projections
diag(1,0) and (1/2)[[1,1],[1,1]] have equal rank and commute with the same
Hamilton actions but are unequal. A Hamilton-compatible exact projection
is still not a multiplicative map: scalar incidence c identity obeys
T(xy)=cxy but T(x)T(y)=c^2 xy, generally different.

There is a precise chain-level bridge. Suppose W_q:F_q->E_q is coisometric
in each integer degree, d:F_q->F_(q-1) is a bounded chain differential,
and Q_q=W_q*W_q. Define delta_q=W_(q-1) d_q W_q*. Then

    delta_(q-1)delta_q
       = - W_(q-2)d_(q-1)(1-Q_(q-1))d_q W_q*.          (5)

Proof inserts Q=1-(1-Q) and uses d_(q-1)d_q=0. Hence exact projection
in every degree does not imply a boundary law. Invariance d_q Q_q =
Q_(q-1)d_q is sufficient; the displayed leakage is the exact residual.
This makes the additional higher-incidence obligation measurable without
pretending it follows from real rank. In the invariant case the decomposition
splits chainwise, but deleting ker(W) preserves homology only when that
kernel complex is acyclic; deleting its spectrum needs more retained data.

Sources: McCrimmon, Pacific J Math117 (1985),163–182, Theorem4.1;
https://msp.org/pjm/1985/117-1/pjm-v117-n1-p10-s.pdf .
Kaftal–Larson–Zhang, Operator valued frames on C*-modules, arXiv0707.3303,
https://arxiv.org/abs/0707.3303 . The exact finite pilots, residual identity
and atlas-facing distinctions are proved above and tested separately.

Scope: no all-real point-set cell definition, fractional division algebra,
automatic multiplication/coherence, group/tube trace or native directed filler.
